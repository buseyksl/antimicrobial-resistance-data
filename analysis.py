from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path("amr_data.csv")
OUT_DIR = Path("figures")
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

for col in [
    "year",
    "resistance_pct",
    "resistance_pct_lower_ci",
    "resistance_pct_upper_ci",
    "trend_2018_2023_annual_pct_change",
    "countries_reporting",
]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

valid = df.dropna(subset=["resistance_pct"]).copy()
valid["pathogen"] = valid["pathogen"].str.strip()
valid["who_region_name"] = valid["who_region_name"].str.strip()

print(f"Loaded {len(df)} rows; {len(valid)} rows have valid resistance_pct.")

top5 = valid.sort_values("resistance_pct", ascending=False).head(5)
print("\nTop 5 highest resistance records:")
print(
    top5[["who_region_name", "pathogen", "key_antibiotic", "resistance_pct"]].to_string(
        index=False
    )
)

# Trend summary table (2018-2023 annual % change by pathogen)
trend_df = valid.dropna(subset=["trend_2018_2023_annual_pct_change"])
if not trend_df.empty:
    trend_summary = (
        trend_df.groupby("pathogen")["trend_2018_2023_annual_pct_change"]
        .agg(records="count", mean_annual_pct="mean")
        .sort_values("mean_annual_pct", ascending=False)
    )
    print("\n2018-2023 annual % change summary by pathogen:")
    print(trend_summary.round(2).to_string())

# 1. Pathogen mean resistance
by_pathogen = (
    valid.groupby("pathogen")["resistance_pct"].mean().sort_values(ascending=True)
)
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.barh(by_pathogen.index, by_pathogen.values, color="#2b5c8f")
ax.set_title("Mean Resistance Rate by Pathogen")
ax.set_xlabel("Mean Resistance (%)")
ax.set_ylabel("Pathogen")
ax.grid(axis="x", linestyle="--", alpha=0.4)
fig.tight_layout()
fig.savefig(OUT_DIR / "resistance_by_pathogen.png", dpi=300)
plt.close(fig)

# 2. WHO region mean resistance
by_region = (
    valid.groupby("who_region_name")["resistance_pct"].mean().sort_values(ascending=True)
)
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.barh(by_region.index, by_region.values, color="#3b7a57")
ax.set_title("Mean Resistance Rate by WHO Region")
ax.set_xlabel("Mean Resistance (%)")
ax.set_ylabel("WHO Region")
ax.grid(axis="x", linestyle="--", alpha=0.4)
fig.tight_layout()
fig.savefig(OUT_DIR / "resistance_by_region.png", dpi=300)
plt.close(fig)

# 3. Heatmap: Pathogen vs. WHO Region
pivot = valid.pivot_table(
    index="pathogen",
    columns="who_region_name",
    values="resistance_pct",
    aggfunc="mean",
)
fig, ax = plt.subplots(figsize=(10.5, 5.5))
im = ax.imshow(pivot.values, cmap="YlOrRd", aspect="auto")

ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels(pivot.columns, rotation=30, ha="right")
ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index)

for r in range(pivot.shape[0]):
    for c in range(pivot.shape[1]):
        val = pivot.values[r, c]
        if pd.notna(val):
            ax.text(
                c,
                r,
                f"{val:.1f}",
                ha="center",
                va="center",
                color="black",
                fontsize=8.5,
            )

fig.colorbar(im, ax=ax, label="Mean Resistance (%)")
ax.set_title("Mean Resistance Rate: Pathogen vs. WHO Region (%)")
fig.tight_layout()
fig.savefig(OUT_DIR / "summary_heatmap.png", dpi=300)
plt.close(fig)

# 4. Trend: 2018-2023 annual % change by pathogen
if not trend_df.empty:
    by_trend = (
        trend_df.groupby("pathogen")["trend_2018_2023_annual_pct_change"]
        .mean()
        .sort_values(ascending=True)
    )
    colors = ["#b83a2d" if v > 0 else "#2b5c8f" for v in by_trend.values]

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.barh(by_trend.index, by_trend.values, color=colors)
    ax.axvline(0, color="#444444", linewidth=1)
    ax.set_title("Mean Annual Resistance Trend by Pathogen (2018–2023)")
    ax.set_xlabel("Mean Annual % Change")
    ax.set_ylabel("Pathogen")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "trend_by_pathogen.png", dpi=300)
    plt.close(fig)

print("\nSaved figures to 'figures/'")