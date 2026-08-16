# Reproducibility Guide

## Recommended Execution Order
1. `python code/00_create_datasets.py`
2. `python code/01_vif_analysis.py`
3. Configure the final local forecasting environment according to the manuscript.
4. Use `code/03_model_training_templates.py` as the model-construction reference.
5. Use the Stage I and Stage II output tables under `dataset/model_outputs/` for reported results.
6. Generate repository figures with `python code/05_generate_figures.py`.

## Rolling Backtesting
- Stage I: 11 expanding-window one-step-ahead forecast windows
- Stage II: 8 expanding-window one-step-ahead forecast windows

## Multi-Seed Robustness
LSTM and GRU are evaluated across five independent random initializations while keeping all other
experimental settings fixed. Reported neural-network metrics are mean ± sample standard deviation.

## Scaling
When scaling is used within rolling evaluation, the scaler should be fitted on the corresponding
training fold only and then applied to the test observation to avoid information leakage.


## Interpretation
The multi-seed standard deviation reflects training variability due to random initialization.
It is not a prediction interval.
