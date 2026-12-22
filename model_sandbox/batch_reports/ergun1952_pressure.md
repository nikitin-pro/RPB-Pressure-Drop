# ergun1952 — pressure sandbox

**Verdict: INCONCLUSIVE**

- Probe points: 126; geo-valid: 21; claimed/finite in geo: 1.
- Negative-pressure violations (< -0.1 Pa): 0 (0.0%).
- Seed: 20260108; runtime: 0.01 s.
- Direct correlation evaluation only: no wet solver, heat/mass partners, consensus, experimental support or NN stage.

- ΔP q05/median/q95: [74.38355537 74.38355537 74.38355537] Pa.

Too few testable points (<25): narrow or incompatible claim. Use `--m 16` for a higher-resolution coverage probe.

## Next actions

- Review source validity translation if expected coverage is missing.
- Use `--m 16` to estimate claimed coverage over a larger Sobol sample.
- `--carve NAME` inspects failures clustered by sampled input features.
