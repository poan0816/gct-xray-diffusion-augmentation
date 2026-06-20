from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import METHOD_ORDER, METRIC_LABELS, apply_style, load_main, save_figure, write_trace

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    df = load_main(ROOT)
    metrics = ["roc_auc", "pr_auc", "accuracy", "f1", "sensitivity", "specificity"]
    rows = []
    for metric in metrics:
        sub = df[(df["metric"] == metric) & (df["group"].isin(METHOD_ORDER))].copy()
        sub["rank"] = sub["mean"].rank(ascending=False, method="min")
        for _, r in sub.iterrows():
            rows.append({"method": r["group"], "metric": METRIC_LABELS[metric], "rank": r["rank"]})
    rank_df = pd.DataFrame(rows)
    pivot = rank_df.pivot(index="method", columns="metric", values="rank").loc[METHOD_ORDER]
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="viridis_r", cbar_kws={"label": "Rank (1 = highest)"}, ax=ax)
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.set_title("Metric-dependent method ranking")
    fig.tight_layout()
    save_figure(fig, outdir / "figure3_metric_divergence")
    write_trace(
        outdir / "figure3_source_trace.json",
        sources=["results/main/main_results_mean_sd_ci.csv"],
        outputs=["figures/main/figure3_metric_divergence.pdf", "figures/main/figure3_metric_divergence.png"],
        notes=["Ranks are descriptive and computed from mean TEST metrics."],
    )


if __name__ == "__main__":
    main()
