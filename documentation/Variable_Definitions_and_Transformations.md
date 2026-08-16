# Variable Definitions and Transformations

| Variable | Meaning | Role | Coverage used in modelling |
|---|---|---|---|
| HR | Happiness Rate | Dependent variable | 2003–2025 |
| LR | Literacy Rate | Educational exogenous indicator | 2008–2025 |
| GHSR | General Health Satisfaction Rate | Health-related exogenous indicator | Observed 2003–2022; extended thereafter |
| JSR | Job Satisfaction Rate | Occupational exogenous indicator | 2008–2025 |

## Progressive Integration
Standardized ARIMAX beta coefficients:
1. LR: +0.579
2. GHSR: +0.554
3. JSR: -0.062

The ranking is used only to determine the M1–M3 integration order.

## GHSR Linear-Trend Extension
Using the observed 2003–2022 GHSR series:
- 2023: 71.883684
- 2024: 72.257368
- 2025: 72.631053
- 2026: 73.004737
- 2027: 73.378421
- 2028: 73.752105

## LR Future Linear-Trend Extension
Using the observed 2008–2025 LR series:
- 2026: 99.001176
- 2027: 99.301125
- 2028: 99.601073

Because LR is percentage-like and naturally bounded, linear extrapolation should be interpreted only
over the short forecast horizon used in the study.
