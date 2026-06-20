from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 20 * 1024 * 1024
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".dcm", ".dicom", ".nii", ".gz"}
WEIGHT_EXTS = {".pt", ".pth", ".ckpt", ".safetensors", ".bin", ".onnx"}
ARCHIVE_EXTS = {".zip", ".rar", ".7z", ".tar", ".gz"}
RAW_DIR_NAMES = {"images", "annotations", "models", "checkpoints", "runs", "wandb", "tensorboard", "outputs"}

PATTERNS = [
    ("windows_project_root", re.compile("D:" + r"\\" + "GCT_Project|D:/" + "GCT_Project", re.IGNORECASE)),
    ("linux_project_root", re.compile("/data/py/" + "GCT_Project", re.IGNORECASE)),
    ("external_source_dir", re.compile("wai" + "buyan" + "zhen", re.IGNORECASE)),
    ("external_source_phrase", re.compile("external " + "raw", re.IGNORECASE)),
    ("environment_file", re.compile(r"\." + "env" + r"\b", re.IGNORECASE)),
    ("credential_word", re.compile("to" + "ken|se" + "cret|pass" + "word|pri" + "vate", re.IGNORECASE)),
]

TEXT_EXTS = {".md", ".tex", ".bib", ".json", ".csv", ".py", ".mmd", ".txt", ".yml", ".yaml", ".cff", ".svg"}


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def allowed_image(path: Path) -> bool:
    p = rel(path)
    return (
        path.suffix.lower() == ".png"
        and (p.startswith("figures/main/") or p.startswith("figures/supplementary/"))
    )


def is_text(path: Path) -> bool:
    return path.suffix.lower() in TEXT_EXTS or path.name in {".gitignore", "LICENSE"}


def allowed_policy_text(path: Path, pattern_name: str) -> bool:
    if path.name == ".gitignore" and pattern_name in {"environment_file", "credential_word"}:
        return True
    return False


def main() -> int:
    problems: list[str] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if not path.is_file():
            continue
        p = rel(path)
        lower_parts = {part.lower() for part in path.relative_to(ROOT).parts}
        ext = path.suffix.lower()
        if path.name.lower().endswith(".tar.gz"):
            ext = ".gz"
        if path.stat().st_size > MAX_BYTES:
            problems.append(f"large file >20MB: {p}")
        if ext in WEIGHT_EXTS:
            problems.append(f"model weight file: {p}")
        if ext in ARCHIVE_EXTS and not path.name.lower().endswith(".nii.gz"):
            problems.append(f"archive file: {p}")
        if ext in IMAGE_EXTS and not allowed_image(path):
            problems.append(f"image or medical-image file outside allowed figures: {p}")
        if lower_parts & RAW_DIR_NAMES:
            problems.append(f"disallowed raw/cache directory name: {p}")
        if is_text(path):
            text = path.read_text(encoding="utf-8", errors="replace")
            for name, pattern in PATTERNS:
                if pattern.search(text) and not allowed_policy_text(path, name):
                    problems.append(f"sensitive text pattern {name}: {p}")
    if problems:
        print("Release validation failed:")
        for item in problems:
            print(f"- {item}")
        return 1
    print("Release validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
