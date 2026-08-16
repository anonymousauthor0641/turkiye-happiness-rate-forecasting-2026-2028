
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "dataset" / "raw_data"
OUT = ROOT / "dataset" / "processed_data"
OUT.mkdir(parents=True, exist_ok=True)

hr = pd.read_csv(RAW / "01_happiness_rate_2003_2025.csv")
jsr = pd.read_csv(RAW / "02_job_satisfaction_rate_2008_2025.csv")
ghsr = pd.read_csv(RAW / "03_general_health_satisfaction_rate_2003_2022.csv")
lr = pd.read_csv(RAW / "04_literacy_rate_2008_2025.csv")

# Linear trend extrapolation of GHSR from observed 2003-2022 data
g_slope, g_intercept = np.polyfit(ghsr["Year"], ghsr["GHSR"], 1)
g_future = pd.DataFrame({
    "Year": list(range(2023, 2029)),
    "GHSR": [g_slope*y + g_intercept for y in range(2023, 2029)]
})

ghsr_complete = pd.concat([ghsr, g_future[g_future["Year"] <= 2025]], ignore_index=True)
ghsr_complete["GHSR_status"] = np.where(
    ghsr_complete["Year"] <= 2022, "Observed", "Linear_trend_extrapolated"
)

# Common Stage II period: 2008-2025
common = (hr.merge(lr, on="Year", how="inner")
           .merge(ghsr_complete, on="Year", how="inner")
           .merge(jsr, on="Year", how="inner"))
common = common[(common["Year"] >= 2008) & (common["Year"] <= 2025)]
common.to_csv(OUT / "05_common_model_dataset_2008_2025.csv", index=False)

# Future exogenous inputs for the exploratory 2026-2028 exercise
l_slope, l_intercept = np.polyfit(lr["Year"], lr["LR"], 1)
future = pd.DataFrame({
    "Year": [2026, 2027, 2028],
    "LR": [l_slope*y + l_intercept for y in [2026, 2027, 2028]],
    "GHSR": [g_slope*y + g_intercept for y in [2026, 2027, 2028]]
})
future["LR_status"] = "Linear_trend_extrapolated"
future["GHSR_status"] = "Linear_trend_extrapolated"
future.to_csv(OUT / "06_future_exogenous_inputs_2026_2028.csv", index=False)

print("Datasets created successfully.")
