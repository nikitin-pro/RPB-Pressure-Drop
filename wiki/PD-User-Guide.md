# User Guide

Practical guide to installing and running the framework.

## Installation

The project is managed with [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/nikitin-pro/whr-optimization-framework.git
cd whr-optimization-framework
uv sync
```

## System requirements

- **Python 3.14** (`>=3.14, <3.15`).
- Dependencies: numpy, pandas, scipy, scikit-learn, bottleneck, tqdm, matplotlib, tabulate, pyyaml, psutil, torch.
- The default run (`m=12`, ~4096 design points) is modest; incremental refinement (`--refine`, up to `m=25`) grows the sample exponentially and is memory- and time-intensive. Parallelism defaults to `min(4, CPU count)`.

## Quick start

Full pipeline (design space → cross-validation → gap detection → surrogate):

```bash
uv run python run.py
```

Inference with the exported surrogate:

```bash
uv run python predict.py --demo
uv run python predict.py D=1 L=2 D_p=0.01 phi_s=0.85 eps=0.55 U_s=1.5
uv run python predict.py --csv inputs.csv -o predictions.csv
```

## Configuration flags

Main `run.py` switches (one line each):

| Flag | Effect |
|---|---|
| `--sobol M` | starting Sobol exponent (default: latest checkpoint, else `config.SOBOL_EXPONENT=12`) |
| `--refine` | double the sample from `--sobol` until stability or `--max-m` |
| `--max-m M` | refinement ceiling (default 25) |
| `--patience N` | consecutive stable levels required to stop (default 2) |
| `--no-nn` | stop after gap detection (skip surrogate training) |
| `--no-resume` | wipe outputs and start fresh instead of resuming checkpoints |

Environment overrides: `FRAMEWORK_SOBOL_EXPONENT`, `FRAMEWORK_N_WORKERS`, `FRAMEWORK_CHECKPOINT_WALL_SECONDS`. Deeper constants (validity threshold `VALIDITY_THRESHOLD=0.5`, A-rule parameters, refinement tolerances, NN hyperparameters) live in `config.py`.

## Expected artifacts

| Artifact | Location | Meaning |
|---|---|---|
| Master report | `reports/Report.md` | run overview, one line per refinement level |
| Per-level report | `reports/Report (m=X).md` | full detail for each level |
| Model scores | `data/csv/model_scores.csv` | per-model physics / coverage / experimental scores |
| Champion selection | `data/csv/champion_selection.csv` | champion assignment over the design space |
| Blind-spot rules | `reports/` (gap section) | detected gap rules with size and confidence |
| Refinement history | `reports/refinement_history.csv` / `.json` | per-level stability metrics |
| Surrogate | `models/production_composite.pt2` | exported composite model for `predict.py` |
| Plots | `reports/report_images/` | figures referenced by the reports |
| Corpus import report | `reports/exp_data/` | dataset table and machine-readable import details |
