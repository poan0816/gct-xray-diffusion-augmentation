from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import apply_style, save_figure, write_trace

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    df = pd.read_csv(ROOT / "results/supplementary/external_pilot_v6_summary_case_level.csv")
    plot_df = df.melt(id_vars=["method"], value_vars=["roc_auc_mean", "pr_auc_mean"], var_name="metric", value_name="mean")
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    sns.barplot(data=plot_df, x="method", y="mean", hue="metric", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_xlabel("")
    ax.set_ylabel("Mean")
    ax.set_title("External pilot summary")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    save_figure(fig, outdir / "figureS3_external_v6")
    write_trace(
        outdir / "figureS3_source_trace.json",
        sources=["results/supplementary/external_pilot_v6_summary_case_level.csv"],
        outputs=["figures/supplementary/figureS3_external_v6.pdf", "figures/supplementary/figureS3_external_v6.png"],
        notes=["External pilot data are not redistributed; only derived summary metrics are used."],
    )


if __name__ == "__main__":
    main()
