# Nomenclature

Shared symbol table referenced by all Method pages.

## Latin symbols

| Symbol | Meaning | Units |
|---|---|---|
| $`D`$ | packed-bed / column equivalent diameter | m |
| $`L`$ | packed-bed length | m |
| $`D_p`$ | particle volume-equivalent diameter | m |
| $`U_s`$ | superficial gas velocity (reference state) | m/s |
| $`G_m,\,G_v`$ | mass / volumetric flow rate | kg/s, m³/s |
| $`A_\text{cs}`$ | bed cross-sectional area | m² |
| $`\Delta P`$ | pressure drop | Pa |
| $`Re_p,Re_m`$ | particle / modified Reynolds number | — |
| $`v_i^{(m)}, v_i`$ | per-model / final champion validity | — |
| $`v_{\mathrm{phys}},v_{HC},v_A`$ | physics / hard-constraint / A-rule validity | — |
| $`v_\text{cov},v_\text{exp}`$ | coverage reliability / experimental accuracy | — |
| $`v_E,v_e`$ | dataset trust score / point vote weight | — |
| $`v_\text{synth},v_\text{complete},v_\text{plot},v_\text{instr},v_\text{consistency},v_\text{density}`$ | data-validity factors | — |
| $`b_i`$ | blind-spot indicator | — |
| $`q_e,\delta_e`$ | per-point agreement / relative deviation | — |
| $`w_E,w_e,\kappa`$ | dataset / point vote weight, quality scaling | — |
| $`\rho_i`$ | local Spearman rank correlation | — |
| $`\rho_0,\rho_\text{flat}`$ | strong-contradiction / noise-floor thresholds | — |
| $`\tau_A`$ | A-rule sensitivity threshold | — |
| $`p_i^\text{target}`$ | validity-network target | — |
| $`\xi,\psi`$ | statistically scaled / physically transformed variable | — |
| $`\delta_g,\delta_r,\epsilon`$ | global / facility-specific / noise residual | — |
| $`\mathcal{L}_B,\mathcal{L}_R,\mathcal{L}_V`$ | baseline / residual / validity loss | — |
| $`S(\text{Reg}),C(\text{Reg})`$ | blind-region size / confidence | — |
| $`m`$ | Sobol exponent / refinement level | — |
| $`d_{es},K_{es}`$ | Mahalanobis-type distance / support kernel | — |

## Greek symbols

| Symbol | Meaning | Units |
|---|---|---|
| $`\varepsilon`$ | bed void fraction | — |
| $`\phi_s`$ | particle sphericity | — |
| $`\rho_G,\mu_G`$ | gas density / viscosity | kg/m³, Pa·s |
| $`\rho_\text{ref},\mu_\text{ref}`$ | reference air density / viscosity | kg/m³, Pa·s |
| $`\tau`$ | champion admissibility threshold (0.5) | — |
| $`\tau_\text{abs}`$ | hard-constraint tolerance (0.1 Pa) | Pa |
| $`\sigma_{e,j}`$ | instrumental uncertainty | per quantity |
| $`\sigma_\text{repro},\sigma_\text{floor}`$ | reproducibility floor / domain minimum | per quantity |
| $`\epsilon_\text{val}`$ | CFD validation relative error | % |
| $`\epsilon_\text{check},\sigma_\text{check}`$ | consistency residual / noise ruler | — |
| $`\lambda_r`$ | facility-offset $`L_2`$ penalty coefficient | — |
| $`\zeta`$ | A-rule control parameter ($`Re_m`$) | — |

## Sub- and superscripts

| Marker | Meaning |
|---|---|
| $`i`$ | design point |
| $`e,s`$ | experimental / supporting data point |
| $`m`$ | source model (or refinement level for $`m`$ in Sobol context) |
| $`m^*`$ | selected champion |
| $`r`$ | A-rule index / facility |
| $`j`$ | input feature |
| $`\text{cons}`$ | considered (manufacturable) design space |
| $`\mathrm{phys}/\mathrm{cov}/\mathrm{exp}`$ | physics / coverage / experimental validity factors |
| $`B/R/V`$ | baseline / residual / validity network |

## Conventions

- Experimental accuracy $`v_\text{exp}`$ may be negative; it is clipped at zero when converted to a network target. Final champion validity is $`v_i=\text{clip}(v_i^{(m^*)},0,1)`$.
- Blind indicator: $`b_i=1`$ iff $`v_i<0.5`$ or no champion prediction exists.
- Model IDs are assigned in ascending order of publication year.
- $`\mathcal{I}`$ is the full Sobol index set; $`\mathcal{I}_\text{cons}`$ the considered subset after manufacturability cuts.
