from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_helpers import apply_style, save_figure, write_trace

import matplotlib.pyplot as plt


def main() -> None:
    apply_style()
    outdir = Path(__file__).resolve().parent
    nodes = [
        ("BTXRD public data", 0),
        ("ROI crop\n512x512", 1),
        ("Fixed image-level split\ntrain/validation/TEST", 2),
        ("Train-only augmentation", 3),
        ("Classifier training\n3 seeds", 4),
        ("Real-only validation/TEST", 5),
        ("Boundary analyses", 6),
    ]
    fig, ax = plt.subplots(figsize=(11, 2.3))
    ax.axis("off")
    for text, x in nodes:
        ax.text(x, 0, text, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#333333"))
        if x < len(nodes) - 1:
            ax.annotate("", xy=(x + 0.38, 0), xytext=(x + 0.62, 0), arrowprops=dict(arrowstyle="->", lw=1.0))
    ax.set_xlim(-0.55, 6.55)
    ax.set_ylim(-0.8, 0.8)
    fig.tight_layout()
    save_figure(fig, outdir / "figure1_workflow", svg=True)
    write_trace(
        outdir / "figure1_source_trace.json",
        sources=["README.md", "data/manifests/fixed_split_real.csv"],
        outputs=["figures/main/figure1_workflow.pdf", "figures/main/figure1_workflow.png", "figures/main/figure1_workflow.svg"],
        notes=["Workflow schematic regenerated from public release metadata."],
    )


if __name__ == "__main__":
    main()
