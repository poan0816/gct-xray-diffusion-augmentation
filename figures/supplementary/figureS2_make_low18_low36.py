from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import apply_style, read_multiheader_csv, save_figure, write_trace

import matplotlib.pyplot as plt
import seaborn as sns


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    df = read_multiheader_csv(ROOT / "results/supplementary/boundary_low_sample_summary.csv", ["level", "method"])
    fig, ax = plt.subplots(figsize=(6.8, 3.8))
    sns.barplot(data=df, x="level", y="roc_auc_mean", hue="method", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_xlabel("")
    ax.set_ylabel("ROC-AUC mean")
    ax.set_title("Low-sample boundary analysis")
    fig.tight_layout()
    save_figure(fig, outdir / "figureS2_low18_low36")
    write_trace(
        outdir / "figureS2_source_trace.json",
        sources=["results/supplementary/boundary_low_sample_summary.csv"],
        outputs=["figures/supplementary/figureS2_low18_low36.pdf", "figures/supplementary/figureS2_low18_low36.png"],
    )


if __name__ == "__main__":
    main()
