"""Local inference for the exported dry ΔP surrogate.

Examples:
  python predict.py --demo
  python predict.py --list
  python predict.py D=1 L=2 D_p=0.01 phi_s=0.85 eps=0.55 U_s=1.5
  python predict.py --csv inputs.csv -o predictions.csv
"""
import argparse
import os

import numpy as np
import pandas as pd
import torch

import config

INPUT = [p['name'] for p in config.input_params]
ALIASES = dict(config.INPUT_ALIASES)
DEMO = {'D': 1.0, 'L': 2.0, 'D_p': 0.01, 'phi_s': 0.85, 'ε': 0.55,
        'U_s_G_in': 1.5}


class Surrogate:
    def __init__(self, path=None):
        if path is None:
            for name in ('production_composite.pt2', 'production_composite.pt'):
                candidate = os.path.join(config.NN_MODELS_DIR, name)
                if os.path.exists(candidate):
                    path = candidate
                    break
        if path is None or not os.path.exists(path):
            raise FileNotFoundError('no model in models/; run python run.py first')
        self.path = path
        self.model = (torch.export.load(path).module() if path.endswith('.pt2')
                      else torch.jit.load(path))

    def predict(self, points):
        cols = []
        for name in INPUT:
            if name not in points:
                raise KeyError(f"missing input '{name}' (see --list)")
            cols.append(np.atleast_1d(np.asarray(points[name], dtype=float)))
        n = len(cols[0])
        if any(len(c) != n for c in cols):
            raise ValueError('all inputs must have equal length')
        X = np.column_stack(cols)
        with torch.no_grad():
            out = self.model(torch.from_numpy(X.astype(np.float32)))
        result = {k: out[k].numpy() for k in ('y', 'y_baseline', 'p', 'valid')}
        return {'ΔP': result['y'][:, 0],
                'ΔP_baseline': result['y_baseline'][:, 0],
                'p': result['p'][:, 0], 'valid': result['valid'][:, 0].astype(bool)}

    def warn_domain(self, points):
        for p in config.input_params:
            name = p['name']
            x = np.atleast_1d(points[name])
            lo, hi = p.get('range', config.GEOMETRIC_BOUNDS.get(name, (-np.inf, np.inf)))
            bad = (x < lo) | (x > hi)
            if bad.any():
                print(f'[warn] {name}: {bad.sum()} point(s) outside [{lo}, {hi}]',
                      file=__import__('sys').stderr)


def _resolve(token):
    name, value = token.partition('=')
    if not value:
        raise SystemExit(f'expected name=value, got {token}')
    name = ALIASES.get(name, name)
    if name not in INPUT:
        raise SystemExit(f"unknown input '{name}'; valid: {', '.join(INPUT)}")
    return name, float(value)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pairs', nargs='*')
    ap.add_argument('--csv')
    ap.add_argument('-o', '--out')
    ap.add_argument('--model')
    ap.add_argument('--demo', action='store_true')
    ap.add_argument('--list', action='store_true')
    args = ap.parse_args()
    if args.list:
        for p in config.input_params:
            if p['type'] == 'dependent':
                base = p['base']
                print(f"{p['name']:<12} {p['name']}/{base} ∈ {p['ratio_range']}; "
                      f"absolute {config.GEOMETRIC_BOUNDS[p['name']]} {p.get('units') or ''} "
                      f"— {p['desc']}")
            else:
                print(f"{p['name']:<12} {p['range']} {p.get('units') or ''} — {p['desc']}")
        print('Aliases:', ', '.join(f'{a}→{b}' for a, b in ALIASES.items()))
        return
    if sum(bool(x) for x in (args.pairs, args.csv, args.demo)) != 1:
        ap.error('give exactly one of name=value, --csv, --demo')
    s = Surrogate(args.model)
    if args.csv:
        df = pd.read_csv(args.csv)
        points = {}
        for name in INPUT:
            col = name if name in df.columns else next(
                (a for a, b in ALIASES.items() if b == name and a in df.columns), None)
            if col is None:
                ap.error(f"CSV missing column '{name}' or alias")
            points[name] = df[col].to_numpy()
        s.warn_domain(points)
        pred = s.predict(points)
        for key, vals in pred.items():
            df[key] = vals
        if args.out:
            df.to_csv(args.out, index=False)
            print(f'wrote {len(df)} predictions → {args.out}')
        else:
            print(df.to_string(index=False))
        return
    points = dict(DEMO) if args.demo else dict(_resolve(t) for t in args.pairs)
    missing = [n for n in INPUT if n not in points]
    if missing:
        ap.error('missing inputs: '+', '.join(missing))
    s.warn_domain(points)
    pred = s.predict(points)
    for i in range(len(np.atleast_1d(points[INPUT[0]]))):
        print(f'ΔP={pred["ΔP"][i]:.6g} Pa  p={pred["p"][i]:.3f}  '
              f'{"valid" if pred["valid"][i] else "INVALID"}')


if __name__ == '__main__':
    main()
