# Structure-constrained diffusion augmentation for small-sample GCT X-ray ROI classification

## Overview

This repository is a reproducibility and evidence-tracing package for a BMC manuscript. The study evaluates GCT-vs-Other ROI crop image-level internal validation on the public BTXRD dataset, with emphasis on whether structure-constrained diffusion augmentation provides useful training-side signal under a small-sample protocol.

## Important scope statement

- This repository does not redistribute original BTXRD radiographs.
- This repository does not include external pilot data.
- This repository does not include trained model checkpoints or Stable Diffusion/ControlNet weights.
- The study evaluates augmentation utility, not clinical diagnostic deployment.

## Dataset

Original BTXRD images must be obtained from the official dataset source:

- BTXRD data DOI: https://doi.org/10.6084/m9.figshare.27865398
- BTXRD data paper DOI: https://doi.org/10.1038/s41597-024-04311-y

## Reproducibility

The repository includes fixed manifests and derived summaries needed to audit the manuscript claims:

- Fixed train/validation/TEST manifests.
- Train-only synthetic rule.
- Real-only validation and TEST.
- Three random seeds: 42, 123, and 3407.
- Source-trace files for figures and tables.
- A claim-evidence matrix linking manuscript claims to frozen evidence.

Original radiographs, external pilot data, generated image files, checkpoints, and large model weights are intentionally excluded.

## Repository structure

- `data/`: data access notes and public fixed manifests only.
- `data/manifests/`: fixed split manifests, synthetic selection lists, and public manifest traces without image redistribution.
- `configs/`: experiment configuration index and release notes.
- `scripts/`: lightweight validation and shared plotting helpers.
- `results/main/`: main summary CSV files used by manuscript tables and main figures.
- `results/supplementary/`: boundary, threshold, and external-pilot summary CSV files.
- `figures/main/`: manuscript figures and portable figure-generation scripts.
- `figures/supplementary/`: supplementary figures and portable figure-generation scripts.
- `manuscript/`: manuscript drafts, bibliography, tables, checklist files, and revision notes.
- `supplementary/`: supplementary-material notes.
- `evidence_audit/`: claim-evidence matrix, source traces, leakage/protocol audit files, and traceability notes.
- `docs/`: public-release audit reports and manual repository instructions when needed.
- `.github/workflows/`: CI validation workflow for release hygiene.

`manuscript/submission_pending_items_internal_template.md` is retained as an administrative template because it contains author-confirmation items. It is not a final submission declaration.

## How to regenerate figures/tables

Run commands from the repository root after installing the minimal requirements:

```bash
python figures/main/figure2_make_main_metrics.py
python figures/main/figure3_make_metric_divergence.py
python figures/main/figure4_make_boundary_summary.py
```

Supplementary figures can be regenerated similarly:

```bash
python figures/supplementary/figureS1_make_segmentation.py
python figures/supplementary/figureS2_make_low18_low36.py
python figures/supplementary/figureS3_make_external_v6.py
```

## How to compile manuscript

If TeX Live or MiKTeX is installed:

```bash
latexmk -pdf manuscript/full_paper_BMC_revised_final.tex
```

If compilation fails, see `manuscript/latex_compile_report.md`.

## License

Code is released under the MIT License. The BTXRD data follow the original BTXRD dataset license and original radiographic images are not redistributed here. Manuscript text and generated statistical figures/tables may be treated as CC BY 4.0 unless the author later chooses different terms.

## Citation

PY. Structure-constrained diffusion augmentation for small-sample GCT X-ray ROI classification. Manuscript in preparation.

## Contact

PY, 1002788146@qq.com
