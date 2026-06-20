from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import METHOD_ORDER, METRIC_LABELS, apply_style, load_main, save_figure, write_trace

import matplotlib.pyplot as plt
import seaborn as sns


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    df = load_main(ROOT)
    metrics = ["roc_auc", "pr_auc", "f1", "sensitivity"]
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.2), sharey=True)
    palette = sns.color_palette("colorblind", n_colors=len(metrics))
    for ax, metric, color in zip(axes.ravel(), metrics, palette):
        sub = df[(df["metric"] == metric) & (df["group"].isin(METHOD_ORDER))].set_index("group").loc[METHOD_ORDER].reset_index()
        ax.bar(range(len(sub)), sub["mean"], yerr=sub["sd"], color=color, edgecolor="black", linewidth=0.5, capsize=3)
        ax.set_title(METRIC_LABELS[metric])
        ax.set_ylim(0, 1.02)
        ax.set_xticks(range(len(sub)))
        ax.set_xticklabels(sub["group"], rotation=45, ha="right")
        ax.set_ylabel("Mean +/- SD")
    fig.tight_layout()
    save_figure(fig, outdir / "figure2_main_metrics")
    write_trace(
        outdir / "figure2_source_trace.json",
        sources=["results/main/main_results_mean_sd_ci.csv"],
        outputs=["figures/main/figure2_main_metrics.pdf", "figures/main/figure2_main_metrics.png"],
        notes=["Bars show mean across three seeds; error bars show SD."],
    )


if __name__ == "__main__":
    main()
