
from pathlib import Path
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

ROOT = Path(__file__).resolve().parents[1]
DATA = pd.read_csv(ROOT / "dataset" / "processed_data" / "05_common_model_dataset_2008_2025.csv")

X = sm.add_constant(DATA[["JSR", "GHSR", "LR"]])
rows = []
for i, name in enumerate(X.columns):
    if name == "const":
        continue
    vif = variance_inflation_factor(X.values, i)
    rows.append({"Variable": name, "VIF": vif, "Tolerance": 1.0 / vif})

out = pd.DataFrame(rows)
out.to_csv(ROOT / "dataset" / "model_outputs" / "vif_results_recomputed.csv", index=False)
print(out)
