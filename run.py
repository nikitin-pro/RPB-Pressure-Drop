"""Local dry ΔP pipeline with optional incremental Sobol refinement."""
import argparse
import os
import shutil
import sys
import time
import traceback

import config

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)


def banner(text):
    print(f'\n{"="*72}\n{text}\n{"="*72}', flush=True)


class Report:
    def __init__(self, path):
        self.path = path
        self.lines = []
        self.save()

    def writeln(self, text=''):
        self.lines.append(str(text).replace('\r\n', '\n').replace('\r', '\n')+'\n')
        self.save()

    def write(self, text):
        self.lines.append(str(text))
        self.save()

    def save(self):
        with open(self.path, 'w', encoding='utf-8', newline='') as f:
            f.writelines(self.lines)


class Tee:
    """Fan sections out to the master report and a per-level report."""

    def __init__(self, reports):
        self.reports = list(reports)

    def writeln(self, text=''):
        for r in self.reports:
            r.writeln(text)

    def write(self, text):
        for r in self.reports:
            r.write(text)


def wipe_outputs():
    for path in (config.REPORTS_DIR, 'data'):
        shutil.rmtree(path, ignore_errors=True)
    if os.path.exists('.config_hash'):
        os.remove('.config_hash')


def run_level(m, args, report, resources):
    """Run one refinement level; sections land only in Report (m=X).md."""
    config.SOBOL_EXPONENT = m
    level_report = Report(os.path.join(
        config.REPORTS_DIR, f'Report (m={m}).md'))
    level_report.writeln(f'# Refinement iteration m={m}\n')
    tee = Tee([level_report])
    banner(f'SOBOL m={m} — MODEL EVALUATION')
    from src import dataset_generation
    with resources.stage(f'm={m}: model evaluation'):
        ds = dataset_generation.run(report=tee, resume=not args.no_resume)

    banner(f'm={m} — EXPERIMENTAL DATA + CROSS-VALIDATION')
    from src import experimental_data, cross_validation
    with resources.stage(f'm={m}: experimental data'):
        ds = experimental_data.run(ds, report=tee)
    with resources.stage(f'm={m}: cross-validation + A/HC/global scores'):
        cv = cross_validation.run(ds, report=tee)
    outputs = {**ds, **cv}

    banner(f'm={m} — GAP DETECTION')
    from src import gap_detection
    with resources.stage(f'm={m}: gap detection'):
        outputs = gap_detection.run(outputs, report=tee)
    return outputs, level_report


def main():
    ap = argparse.ArgumentParser(description='Dry packed-bed pressure-drop framework')
    ap.add_argument('--sobol', type=int, default=None,
                    help='starting m (default: latest checkpoint m, else config=12)')
    ap.add_argument('--workers', type=int, default=None, help=argparse.SUPPRESS)
    ap.add_argument('--no-resume', action='store_true')
    ap.add_argument('--show-mem', action='store_true', help=argparse.SUPPRESS)
    ap.add_argument('--refine', action='store_true',
                    help='double N from --sobol until stability or --max-m')
    ap.add_argument('--max-m', type=int, default=config.REFINE_MAX_M)
    ap.add_argument('--patience', type=int, default=config.REFINE_PATIENCE)
    ap.add_argument('--no-nn', action='store_true',
                    help='stop after gap detection (useful for refinement studies)')
    args = ap.parse_args()
    if args.sobol is None:
        manifest_path = os.path.join(config.REPORTS_DIR, 'model_checkpoints', 'manifest.json')
        args.sobol = config.SOBOL_EXPONENT
        if os.path.exists(manifest_path) and not args.no_resume:
            import json
            try:
                with open(manifest_path, encoding='utf-8') as f:
                    args.sobol = int(json.load(f)['sobol_exponent'])
            except Exception:
                pass
    if args.workers is not None:
        config.N_WORKERS = args.workers
    if args.sobol < 6:
        print('WARNING: m<6 breaks the Sobol structural minimum.')

    started = time.time()
    if args.no_resume:
        wipe_outputs()
    os.makedirs(config.REPORTS_DIR, exist_ok=True)
    os.makedirs('data/csv', exist_ok=True)
    report = Report(os.path.join(config.REPORTS_DIR, 'Report.md'))
    report.writeln('# Dry Packed-Bed Pressure-Drop Cross-Validation Report\n')
    report.writeln(f'Run started {time.strftime("%Y-%m-%d %H:%M:%S")}. '
                   f'Refinement={"on" if args.refine else "off"}.\n')

    from src.resources import ResourceJournal
    resources = ResourceJournal()
    from src import refinement
    history = []
    prior_by_m = {}
    history_path = os.path.join(config.REPORTS_DIR, 'refinement_history.json')
    if os.path.exists(history_path) and not args.no_resume:
        import json
        try:
            with open(history_path, encoding='utf-8') as f:
                history = json.load(f)
            prior_by_m = {int(h['m']): h for h in history}
        except Exception:
            history = []
    previous = None
    resume_row = (prior_by_m.get(args.sobol)
                  if not args.refine and not args.no_resume else None)
    if history:
        preceding = [h for h in history if int(h['m']) < args.sobol]
        if preceding:
            previous = preceding[-1]
            stable_streak = 0
            # Re-evaluate structural stability with the current criteria:
            # stored flags from older runs may include the replaced CI gate.
            prior_prev = None
            for row in preceding:
                if prior_prev is None:
                    structurally_stable = False
                else:
                    structurally_stable, _ = refinement.stability(
                        row, prior_prev, check_precision=False)
                stable_streak = stable_streak+1 if structurally_stable else 0
                prior_prev = row
    else:
        stable_streak = 0
    status = 0
    m = args.sobol
    final_outputs = None

    try:
        last_level_report = None
        while True:
            outputs, level_report = run_level(m, args, report, resources)
            last_level_report = level_report
            # Only the first level honors --no-resume; later levels extend the
            # new prefix from the checkpoint just written.
            args.no_resume = False
            summary = (dict(resume_row) if resume_row is not None
                       else refinement.summarize(outputs, m, len(outputs['X']), previous))
            summary['_outputs'] = outputs
            if resume_row is not None:
                structurally_stable = bool(resume_row.get(
                    'structurally_stable', resume_row.get('stable')))
                reasons = [str(resume_row.get('reasons', 'restored from history'))]
            else:
                # Patience counts structural/drift stability only. Blind CI
                # precision is a current-level stopping gate, not a repeated
                # requirement across consecutive levels.
                structurally_stable, reasons = refinement.stability(
                    summary, previous, check_precision=False)
            resume_row = None
            precision_ok, ci_halfwidth = refinement.blind_precision_ok(summary)
            summary['structurally_stable'] = structurally_stable
            summary['blind_precision_ok'] = precision_ok
            summary['blind_ci_halfwidth'] = ci_halfwidth
            summary['stable'] = structurally_stable and precision_ok
            if not precision_ok:
                reasons.append(
                    f"blind CI halfwidth {100*ci_halfwidth:.3f}pp>"
                    f"{100*refinement.blind_ci_tolerance(summary):g}pp")
            summary['reasons'] = '; '.join(reasons)
            stop_after = False

            decision = None
            if args.refine:
                if previous is not None:
                    stable_streak = (stable_streak+1 if structurally_stable
                                     else 0)
                if stable_streak >= args.patience and precision_ok:
                    stop_after = True
                    decision = (f'**Refinement stop at m={m}**: {args.patience} '
                                f'consecutive structurally stable increments; '
                                f'blind-rate CI halfwidth '
                                f'{100*ci_halfwidth:.3f}pp. '
                                f'{summary["reasons"]}.')
                elif m >= args.max_m:
                    stop_after = True
                    decision = (f'**Refinement limit reached at m={m}** '
                                f'(--max-m={args.max_m}); last decision: '
                                f'{"stable" if summary["stable"] else "not stable"} — '
                                f'{summary["reasons"]}.')
                else:
                    decision = f'**m={m} refinement continues**: {summary["reasons"]}.'
            else:
                stop_after = True
            if decision:
                report.writeln(decision + '\n')
                last_level_report.writeln('\n' + decision + '\n')
            # Master report stays an overview: one line per level only.
            report.writeln(
                f"- **m={m}** — considered points: {summary.get('n_cons', '?')}, "
                f"blind: {summary.get('blind_n', '?')} "
                f"({(summary.get('blind_rate') or 0):.2%}), "
                f"{'stable' if summary['stable'] else 'not stable'}.")

            summary['stop_after'] = stop_after
            history = [h for h in history if int(h['m']) != m]
            history.append({k: v for k, v in summary.items() if k != '_outputs'})
            history.sort(key=lambda h: int(h['m']))
            previous = summary
            final_outputs = outputs
            df = refinement.write_history(history)
            if stop_after:
                break
            m += 1

        # Insert the full history before the final NN section. The report writer
        # is incremental, so append a dedicated section and link to the table.
        if len(history) > 1 and (args.refine or prior_by_m):
            history_block = ('\n' + refinement.report_table(df) +
                             '\nDetailed machine-readable history: '
                             '[CSV](refinement_history.csv) · '
                             '[JSON](refinement_history.json).\n')
            report.writeln(history_block)
            # The last iteration report must carry the refinement history.
            if last_level_report is not None:
                last_level_report.writeln(
                    '\n## Refinement history\n' + history_block)

        if not args.no_nn:
            banner(f'm={m} — NN SURROGATE')
            from src import nn_surrogate
            with resources.stage(f'm={m}: NN training/export/diagnostics'):
                final_outputs = nn_surrogate.run(final_outputs, report=report)
        else:
            report.writeln('\n`--no-nn`: stopped after gap detection as requested.\n')
    except Exception as exc:
        status = 1
        traceback.print_exc()
        report.writeln('\n## PIPELINE ERROR\n')
        report.writeln(f'```\n{traceback.format_exc()}\n```')
        print(f'Pipeline failed: {type(exc).__name__}: {exc}', file=sys.stderr)

    report.writeln('\n## Completion\n')
    report.writeln(f'Total wall time: {time.time()-started:.1f} s.')
    resources.write(report)
    print(f'\nReport: {os.path.join(config.REPORTS_DIR, "Report.md")}')
    print(f'Wall time: {time.time()-started:.1f} s')
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(status)


if __name__ == '__main__':
    main()
