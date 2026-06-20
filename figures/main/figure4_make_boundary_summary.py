from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import apply_style, read_multiheader_csv, save_figure, write_trace

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    res = ROOT / "results/supplementary"
    full = pd.read_csv(res / "boundary_full_image_summary.csv")
    low = read_multiheader_csv(res / "boundary_low_sample_summary.csv", ["level", "method"])
    ext = pd.read_csv(res / "external_pilot_v6_summary_case_level.csv")
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.4))

    fsub = full[full["group"].isin(["Real", "Real+v4-B 51", "Real+v4-B random25"])]
    sns.barplot(data=fsub, x="group", y="roc_auc_mean", ax=axes[0, 0], color="#4c78a8")
    axes[0, 0].set_title("Full-image ROC-AUC")
    axes[0, 0].set_ylim(0, 1)
    axes[0, 0].tick_params(axis="x", rotation=25)

    lsub = low[low["level"] == "low36"]
    sns.barplot(data=lsub, x="method", y="roc_auc_mean", ax=axes[0, 1], color="#59a14f")
    axes[0, 1].set_title("Low36 ROC-AUC")
    axes[0, 1].set_ylim(0, 1)

    esub = ext[ext["method"].isin(["Real", "Oversample25", "v4-51", "inpaint-selected25"])]
    sns.barplot(data=esub, x="method", y="roc_auc_mean", ax=axes[1, 0], color="#f28e2b")
    axes[1, 0].set_title("External pilot ROC-AUC")
    axes[1, 0].set_ylim(0, 1)
    axes[1, 0].tick_params(axis="x", rotation=25)

    sns.barplot(data=esub, x="method", y="pr_auc_mean", ax=axes[1, 1], color="#e15759")
    axes[1, 1].set_title("External pilot PR-AUC")
    axes[1, 1].set_ylim(0, 1)
    axes[1, 1].tick_params(axis="x", rotation=25)

    for ax in axes.ravel():
        ax.set_xlabel("")
        ax.set_ylabel("Mean")
    fig.tight_layout()
    save_figure(fig, outdir / "figure4_boundary_summary")
    write_trace(
        outdir / "figure4_source_trace.json",
        sources=[
            "results/supplementary/boundary_full_image_summary.csv",
            "results/supplementary/boundary_low_sample_summary.csv",
            "results/supplementary/external_pilot_v6_summary_case_level.csv",
        ],
        outputs=["figures/main/figure4_boundary_summary.pdf", "figures/main/figure4_boundary_summary.png"],
        notes=["Boundary figure summarizes exploratory negative/limited-transfer evidence."],
    )


if __name__ == "__main__":
    main()
