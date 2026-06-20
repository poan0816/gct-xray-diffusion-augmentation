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
    df = read_multiheader_csv(ROOT / "results/supplementary/boundary_segmentation_summary.csv", ["group"])
    plot_df = df.melt(id_vars=["group"], value_vars=["dice_mean", "iou_mean"], var_name="metric", value_name="mean")
    fig, ax = plt.subplots(figsize=(6.8, 3.8))
    sns.barplot(data=plot_df, x="group", y="mean", hue="metric", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_xlabel("")
    ax.set_ylabel("Mean")
    ax.set_title("Segmentation boundary analysis")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    save_figure(fig, outdir / "figureS1_segmentation")
    write_trace(
        outdir / "figureS1_source_trace.json",
        sources=["results/supplementary/boundary_segmentation_summary.csv"],
        outputs=["figures/supplementary/figureS1_segmentation.pdf", "figures/supplementary/figureS1_segmentation.png"],
    )


if __name__ == "__main__":
    main()
