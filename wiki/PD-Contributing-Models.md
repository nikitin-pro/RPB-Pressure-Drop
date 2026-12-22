# Contributing Models

How to add a new pressure drop correlation to the framework.

## Requirements

Each contribution must specify:

- **Model type** — `analytical` (pure math, no empirical coefficients), `semi-empirical` (generalized correlation with empirical coefficients), or `empirical` (tight validity ranges, limited physical basis).
- **Input parameters** — the optimization-context inputs (e.g. `Re_p`, `L`, `D`, `phi_s`, `ε`). Do not list `Re_p` together with its components ($`Re_p=\rho U_s D_p/\mu`$).
- **Output parameters** — what the model computes (e.g. `ΔP`).
- **Source DOI** — the original publication introducing the model.

## Implementation template

Implement a numpy-vectorized function that applies the original validity mask (out-of-range → `NaN`) and returns a dict. Based on `xu2026`:

```python
def xu2026(D, L, D_p_eff, ε_eff, Re_p, phi_s, ρ_G_avg, U_s_G_in, **kwargs):
    """Pressure drop via Xu et al. (2026), doi:10.1016/j.powtec.2025.121784"""
    D_p, ε = D_p_eff, ε_eff
    Re_m = Re_p / (1 - ε)
    valid = (
        (Re_m >= 350) & (Re_m <= 4980)
        & (L / D >= 1.8)
        & (D / D_p >= 13)
        & (phi_s >= 0.578) & (phi_s <= 0.846)
        & (ε >= 0.57) & (ε <= 0.64)
    )
    k1 = 902.27 - 43.33 * np.exp(D_p / 22.28)
    k2 = 8.7 - 0.3 * np.exp(D_p / 14.8)
    F_s = k1 / Re_m / phi_s + k2
    ΔP = L * F_s * ρ_G_avg * U_s_G_in**2 / D_p / phi_s * (1 - ε) / ε**3
    return {'ΔP': np.where(valid, ΔP, np.nan)}
```

Document every validity bound with a reference to the original publication (section/equation/table).

## Registration

Add an entry to the `src_models` list in `config.py` with the correct `inContext` / `outContext`, and add the function name to `__all__` in the source-models module.

## Quality checklist

- [ ] Function follows the template and conventions.
- [ ] All validity ranges documented with references to the original publication.
- [ ] DOI provided and verified.
- [ ] Registered in `config.py` with correct contexts; name added to `__all__`.
- [ ] Special parameters (e.g. liquid holdup for two-phase models) handled.
- [ ] Outputs checked against known values from the publication where possible.

## Submission

Open the new-model issue template, implement and register the model, run the pipeline to confirm it evaluates and masks correctly, then open a pull request.
