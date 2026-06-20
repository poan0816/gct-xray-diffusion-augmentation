from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


METHOD_ORDER = [
    "Real",
    "StrongAug",
    "Oversample25",
    "ROI-CopyPaste25",
    "v4-random25",
    "v4-51",
    "inpaint-selected25",
]

METRIC_LABELS = {
    "roc_auc": "ROC-AUC",
    "pr_auc": "PR-AUC",
    "accuracy": "Accuracy",
    "f1": "F1",
    "sensitivity": "Sensitivity",
    "specificity": "Specificity",
}


def repo_root(script_file: str | Path, levels: int = 2) -> Path:
    return Path(script_file).resolve().parents[levels]


def apply_style() -> None:
    sns.set_theme(style="whitegrid", context="paper")
    mpl.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "font.family": "DejaVu Sans",
            "font.size": 8.5,
            "axes.titlesize": 9,
            "axes.labelsize": 8.5,
            "xtick.labelsize": 7.5,
            "ytick.labelsize": 7.5,
            "legend.fontsize": 7.5,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )


def ensure(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def load_main(root: Path) -> pd.DataFrame:
    path = root / "results/main/main_results_mean_sd_ci.csv"
    return pd.read_csv(path)


def save_figure(fig, outbase: Path, *, svg: bool = False) -> None:
    ensure(outbase.parent)
    fig.savefig(outbase.with_suffix(".pdf"), bbox_inches="tight")
    fig.savefig(outbase.with_suffix(".png"), dpi=300, bbox_inches="tight")
    if svg:
        fig.savefig(outbase.with_suffix(".svg"), bbox_inches="tight")
    plt.close(fig)


def write_trace(path: Path, *, sources: list[str], outputs: list[str], notes: list[str] | None = None) -> None:
    trace = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_files": sources,
        "outputs": outputs,
        "notes": notes or [],
    }
    ensure(path.parent)
    path.write_text(json.dumps(trace, indent=2), encoding="utf-8")


def read_multiheader_csv(path: Path, first_columns: list[str]) -> pd.DataFrame:
    df = pd.read_csv(path, skiprows=[1, 2])
    rename = {}
    unnamed = [c for c in df.columns if c.startswith("Unnamed")]
    for old, new in zip(unnamed, first_columns):
        rename[old] = new
    for col in list(df.columns):
        if col.endswith(".1"):
            rename[col] = col[:-2] + "_std"
        elif col not in rename and col not in first_columns:
            rename[col] = col + "_mean"
    return df.rename(columns=rename)
