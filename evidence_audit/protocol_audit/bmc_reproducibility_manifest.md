# BMC Reproducibility Pack Manifest

Date: 2026-06-19

Project root used for this audit: `<PROJECT_ROOT>`

Output directory:

```text
downstream/protocol_checks/bmc_revision_audit_20260616/
```

## Purpose

This reproducibility pack is an index of minimal materials needed to understand and reproduce the reported internal ROI512 GCT-vs-Other classification analyses. It does not include large model weights, Stable Diffusion/ControlNet weights, browser/cache files, or large image archives.

The pack is designed for BMC submission transparency. It records what exists locally or in the archived audit copies, what was only available on the remote project path during the previous audit, and what is missing.

## Files Generated

| File | Purpose |
|---|---|
| `bmc_reproducibility_manifest.md` | Human-readable overview of the reproducibility pack. |
| `data_manifest_files.csv` | Index of fixed split manifests, synthetic/inpaint selection lists, leakage-audit files, and external v6 pilot files. |
| `experiment_config_index.csv` | Main and supplementary experiment configuration index with command-template identifiers. |
| `result_file_index.csv` | Index of summary, per-seed, prediction-level, bootstrap, and audit result files. |
| `code_entrypoints.md` | Training, inference/evaluation, summarization, and leakage-audit command templates. |

## What Is Included By Reference

The following are indexed as minimum reproducibility materials:

- Fixed train/validation/TEST CSV manifests, archived in `source_train_csvs/`.
- v4-51 list evidence, available through the v4-51 training CSV rows with `source=synthetic_v4_B_51`; a legacy rows-only file also exists at `xiayouyanzhen/synthetic_v4_strict51_rows_only.csv`.
- v4-random25 reconstructed list at `v4_random25_list.csv`.
- inpaint-selected25 list evidence, available through the inpaint training CSV rows with `source=v4_inpaint_selected25`; screening audit ZIPs are indexed separately.
- Main result CSVs and per-seed prediction/summary archives.
- Leakage-audit files under `downstream/protocol_checks/leakage/`.
- External v6 pilot/search files under `external_pilot_v6/_external_work_v6/`, where present.

## What Is Not Included

The reproducibility pack intentionally does not include:

- `best_model.pt`, `.pt`, `.pth`, checkpoint, optimizer, scheduler, or random-state files.
- Stable Diffusion or ControlNet model weights.
- Large image archives such as full BTXRD images, synthetic image ZIPs, or external image ZIPs.
- Browser profile/cache files under `external_pilot_v6/.chrome-cdp-profile/`.
- Any unverified patient-level identifiers.

## Evidence Boundary

The local workspace does not contain the original `downstream/metadata_cls_roi512/` directory. However, six main training CSVs were previously archived from the remote project into:

```text
downstream/protocol_checks/bmc_revision_audit_20260616/source_train_csvs/
```

The original remote/project-relative paths and the archived local copies are listed in `data_manifest_files.csv`.

The existing leakage-audit files reduce the risk of sample/path/parent-derived leakage in the fixed CSVs. They should not be used to claim confirmed patient-level, case-level, or exam-level split unless a reliable patient/case/exam mapping is separately verified.

External v6 materials are indexed because they exist locally, but the previous manuscript audit characterized v6 as a small inference-only pilot. It should not be presented as successful external validation.

## Recommended Data Availability Wording

Fill in repository details only after the authors decide what will be public:

```text
The BTXRD dataset analysed during the current study is publicly available in figshare at https://doi.org/10.6084/m9.figshare.27865398. The fixed manifests, train/validation/TEST split files, synthetic sample lists, screening records, result summaries, and analysis scripts generated or analysed during the current study are available at [repository name], [persistent URL/DOI], under [license/access terms].
```

If derived materials are not public:

```text
The fixed manifests, derived metadata, training configurations, prediction files, and analysis scripts generated or analysed during the current study are not publicly available because [reason], but are available from the corresponding author on reasonable request subject to [conditions/restrictions].
```

## Quick File Map

Main audit outputs:

```text
downstream/protocol_checks/bmc_revision_audit_20260616/main_results_by_seed.csv
downstream/protocol_checks/bmc_revision_audit_20260616/main_results_mean_sd_ci.csv
downstream/protocol_checks/bmc_revision_audit_20260616/main_confusion_matrices_by_seed.csv
downstream/protocol_checks/bmc_revision_audit_20260616/main_bootstrap_ci.csv
downstream/protocol_checks/bmc_revision_audit_20260616/bmc_revision_audit_summary.md
```

Locked final result tables:

```text
downstream/final_results/final_main_all_seed_metrics_TEST.csv
downstream/final_results/final_main_summary_TEST.csv
downstream/final_results/final_main_all_seed_metrics.csv
downstream/final_results/final_main_summary.csv
```

Archived prediction-level evidence:

```text
downstream/protocol_checks/bmc_revision_audit_20260616/source_file_manifest.csv
downstream/protocol_checks/bmc_revision_audit_20260616/source_predictions/
downstream/protocol_checks/bmc_revision_audit_20260616/source_metric_summaries/
```

Code entrypoints:

```text
downstream/scripts/train_binary_classifier.py
downstream/scripts/train_binary_classifier_strongaug.py
downstream/scripts/export_predictions_from_best_model.py
downstream/scripts/evaluate_cls_thresholds.py
downstream/scripts/build_final_main_table_testonly.py
downstream/scripts/check_patient_level_leakage.py
```

