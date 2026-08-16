# Türkiye Happiness Rate Forecasting – Reproducibility Package

## Study Title
Forecasting Türkiye's Happiness Rate Using Statistical, Additive, and Recurrent Deep-Learning Time-Series Models

## Overview
This repository contains the study-specific datasets, preprocessing workflow, validation materials,
forecasting-performance outputs, model templates, figures, and supplementary documentation used
in the Türkiye Happiness Rate forecasting study.

The study compares ARIMA/ARIMAX, Prophet, LSTM, and GRU models and examines whether
Literacy Rate (LR), General Health Satisfaction Rate (GHSR), and Job Satisfaction Rate (JSR)
provide incremental out-of-sample predictive information beyond the historical Happiness Rate (HR).

## Repository Structure
- `dataset/raw_data/` – study-specific source series
- `dataset/processed_data/` – common-period dataset and projected exogenous inputs
- `dataset/model_outputs/` – VIF results, ARIMAX beta ranking, Stage I/II performance tables, and exploratory forecasts
- `code/` – dataset construction, VIF analysis, model templates, evaluation helpers, and figure generation
- `documentation/` – methodology, variable definitions, data availability, and reproducibility notes
- `figures/` – study figures and reproducible figure outputs
- `outputs/` – optional execution outputs

## Study Design

### Stage I – Univariate baseline comparison
- Dependent variable: Happiness Rate (HR)
- Period: 2003–2025
- Evaluation: expanding-window rolling backtesting
- 11 one-step-ahead forecast windows
- Models: Naive Persistence, ARIMA, Prophet, LSTM, and GRU

### Stage II – Progressive integration of exogenous variables
- Common period: 2008–2025
- 8 one-step-ahead forecast windows
- M0: HR
- M1: HR + LR
- M2: HR + LR + GHSR
- M3: HR + LR + GHSR + JSR

The progressive integration order follows the standardized ARIMAX beta coefficients:
- LR = +0.579
- GHSR = +0.554
- JSR = -0.062

The coefficients are used only to define the order of variable integration and are not interpreted
as causal effects or universal feature-importance estimates.

## Validation Strategy
- **Naive Persistence Baseline:** benchmark comparison
- **Expanding-window rolling backtesting:** out-of-sample evaluation across multiple historical forecast origins
- **Five-seed robustness analysis:** training-stability assessment for LSTM and GRU under different random initializations
- LSTM and GRU performance is reported as **mean ± standard deviation** across five independent runs

## Evaluation Metrics
- MAE
- MSE
- RMSE
- DTW

Lower values indicate better forecasting performance.

## Main Historical Result
Under the M2 configuration (HR + LR + GHSR), Prophet produced the lowest reported MAE,
MSE, RMSE, and DTW values among the evaluated models and also outperformed the Naive
Persistence Baseline on all four metrics.

## Missing and Extended Values
GHSR is observed through 2022. Values for 2023–2025 were generated using a linear trend fitted
to the observed 2003–2022 GHSR series. For the exploratory 2026–2028 forecasting exercise,
future LR and GHSR values were generated using linear-trend extrapolation. These values are
projected model inputs rather than observed data.


## Reproducibility
Suggested execution order:

```bash
pip install -r requirements.txt
python code/00_create_datasets.py
python code/01_vif_analysis.py
python code/05_generate_figures.py
```

Reusable ARIMA/ARIMAX, Prophet, LSTM, and GRU model constructors are provided in
`code/03_model_training_templates.py`.

## Interpretation
The results should be interpreted as exploratory, particularly because the analysis is based on a
relatively short annual national time series. Mean ± SD values from LSTM and GRU represent
variability across random initializations and are not prediction intervals.

## Data Ethics
Only public, secondary, aggregated national indicators are included. No individual-level,
identifiable, private, or sensitive personal data are contained in this repository.
