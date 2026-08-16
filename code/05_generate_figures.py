
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)

# -----------------
# Figure: M2 model performance
# -----------------
df = pd.read_csv(ROOT / "dataset" / "model_outputs" / "04_stage2_M0_M3_performance.csv")
m2 = df[df["Configuration"]=="M2"].copy()
metrics = ["MAE","MSE","RMSE","DTW"]

fig, axes = plt.subplots(2,2,figsize=(11,7))
for ax, metric in zip(axes.ravel(), metrics):
    means = m2[f"{metric}_mean"].to_numpy()
    sds = m2[f"{metric}_sd"].fillna(0).to_numpy()
    labels = m2["Model"].tolist()
    y = np.arange(len(labels))[::-1]
    for yi, mean, sd in zip(y, means, sds):
        ax.hlines(yi, 0, mean, linewidth=1.4)
        ax.plot(mean, yi, "o", markersize=5)
        if sd > 0:
            ax.errorbar(mean, yi, xerr=sd, fmt="none", capsize=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_title(metric, fontweight="bold")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

fig.tight_layout()
fig.savefig(OUT / "Figure_M2_Model_Performance.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# -----------------
# Figure: Naive persistence illustration to 2028
# -----------------
hr = pd.read_csv(ROOT / "dataset" / "raw_data" / "01_happiness_rate_2003_2025.csv")
sub = hr[hr["Year"].between(2021,2025)]
fig, ax = plt.subplots(figsize=(9,5))
ax.plot(sub["Year"], sub["HR"], marker="o", label="Observed series")
years_f = [2025,2026,2027,2028]
vals_f = [53.3,53.3,53.3,53.3]
ax.plot(years_f, vals_f, marker="o", linestyle="--", label="Naive persistence forecast")
ax.set_xlabel("Time")
ax.set_ylabel("Happiness Rate")
ax.set_xticks(range(2021,2029))
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "Figure_Naive_Persistence_2026_2028.png", dpi=300, bbox_inches="tight")
plt.close(fig)

print("Figures generated.")
