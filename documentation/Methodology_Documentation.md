# Methodology Documentation

## 1. Dependent Variable
Happiness Rate (HR) is the annual national happiness indicator used as the forecasting target.

## 2. Independent Variables
- LR: Literacy Rate
- GHSR: General Health Satisfaction Rate
- JSR: Job Satisfaction Rate

## 3. Stage I
Stage I uses HR alone over 2003–2025. Model performance is assessed with expanding-window
rolling backtesting using 11 one-step-ahead forecast windows.

## 4. Stage II
Stage II uses the common 2008–2025 period:
- M0 = HR
- M1 = HR + LR
- M2 = HR + LR + GHSR
- M3 = HR + LR + GHSR + JSR

Eight one-step-ahead forecast windows are used.

## 5. Multicollinearity Assessment
Variance Inflation Factor (VIF) is used before progressive variable integration.
Tolerance is calculated as 1/VIF.

Reported results:
- JSR: VIF 5.530; Tolerance 0.181
- GHSR: VIF 2.033; Tolerance 0.492
- LR: VIF 4.846; Tolerance 0.206

These values indicate no severe multicollinearity, although JSR requires cautious interpretation.

## 6. ARIMAX-Based Integration Order
The standardized ARIMAX beta coefficients were:
- LR = +0.579
- GHSR = +0.554
- JSR = -0.062

Their absolute magnitudes are used only to determine the progressive variable-integration order.
The coefficients are not interpreted causally and are not treated as universal feature importance.

## 7. Validation Strategy
Naive Persistence is used as a benchmark. Expanding-window rolling backtesting evaluates
out-of-sample forecasting performance across multiple historical forecast origins.

LSTM and GRU are additionally trained with five different random seeds while keeping the data,
preprocessing, architecture, hyperparameters, input-window structure, and evaluation procedure
constant. Their performance is summarized as mean ± sample standard deviation.

## 8. Evaluation Metrics
MAE, MSE, RMSE, and DTW are used. Lower values indicate better performance.

## 9. Projected Exogenous Inputs
GHSR values after 2022 and future LR/GHSR values used in the exploratory 2026–2028 exercise
are obtained through linear-trend extrapolation and must be interpreted as projected inputs.

## 10. Interpretation
The forecasting results are exploratory. Multi-seed standard deviations reflect sensitivity to random
initialization and do not represent prediction intervals or full forecast uncertainty.
