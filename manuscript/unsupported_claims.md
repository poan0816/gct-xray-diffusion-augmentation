# Unsupported Claims and Overclaim Controls

The following claims are not supported by the frozen evidence and must not appear as factual assertions in the manuscript.

## C02: Diffusion augmentation improves F1 or Sensitivity across methods.
- Support level: `overclaim`
- Risk level: `high`
- Evidence checked: `results/downstream/protocol_checks/bmc_revision_audit_20260616/main_results_mean_sd_ci.csv`
- Required revision: Do not claim comprehensive fixed-threshold improvement by diffusion methods.
- Safe wording: The diffusion signal was concentrated in ranking metrics, whereas Oversample25 remained numerically strongest for fixed-threshold F1 and Sensitivity.

## C03: Patient-level or case-level split was performed.
- Support level: `unsupported`
- Risk level: `high`
- Evidence checked: `audit/manuscript_revision_actions.md; audit/claim_tripodai_internal_checklist.md`
- Required revision: State image-level internal validation only.
- Safe wording: The split was fixed at the image level; patient-, case-, and examination-level separation could not be verified.

## C04: External v6 pilot validated external generalization.
- Support level: `overclaim`
- Risk level: `high`
- Evidence checked: `results/external_pilot_v6/metrics/external_results_summary_case_level.csv`
- Required revision: Describe external v6 only as negative exploratory pilot.
- Safe wording: The external v6 pilot was a negative inference-only exploration and did not establish external generalization.

## C05: v4-51 was selected by blinded experts.
- Support level: `unsupported`
- Risk level: `high`
- Evidence checked: `v4/V4B_to_V451_audit/v4B_to_v4_51_candidate_audit_full.csv; audit/declarations_missing_items.md`
- Required revision: Use human-screened subset; do not claim blinded expert screening.
- Safe wording: v4-51 was a human-screened subset, with AI used only for organization or review support where applicable.

## C06: v4-random25 was sampled from the original 72 v4-B candidates.
- Support level: `overclaim`
- Risk level: `high`
- Evidence checked: `v4/v4_random25_source_audit.md; v4/v4_random25_list.csv`
- Required revision: Always define v4-random25 as random subset from the human-screened v4-51 pool.
- Safe wording: v4-random25 was a random subset from the human-screened v4-51 pool.

## C09: Validation threshold calibration was primary evidence.
- Support level: `overclaim`
- Risk level: `medium`
- Evidence checked: `results/downstream/final_results/threshold_calibration_p3_lite_20260603/calibrated_threshold_summary.csv`
- Required revision: Keep threshold calibration as sensitivity analysis.
- Safe wording: Validation-calibrated thresholds were evaluated as sensitivity analysis because the validation set was small.

## C10: Synthetic realism was independently clinically validated.
- Support level: `unsupported`
- Risk level: `high`
- Evidence checked: `audit/claim_tripodai_internal_checklist.md; audit/manuscript_revision_actions.md`
- Required revision: State visual plausibility screening only.
- Safe wording: Synthetic candidates were screened for visual plausibility, but independent blinded clinical realism validation was unavailable.

## C11: The method is ready for clinical deployment.
- Support level: `unsupported`
- Risk level: `high`
- Evidence checked: `audit/manuscript_revision_actions.md; results/external_pilot_v6/metrics/external_results_summary_case_level.csv`
- Required revision: Avoid clinical deployment language.
- Safe wording: These findings support further evaluation of diffusion augmentation as a training-side research strategy, not clinical deployment.

## Figure-source availability

- Figure 1 source: supported by manuscript and freeze manifest.
- Figure 2 source: supported by `main_results_mean_sd_ci.csv`.
- Figure 3 source: supported by `main_results_mean_sd_ci.csv`.
- Figure 4 source: supported by full-image, segmentation, low18/low36, and external v6 CSV files in the freeze.
- Supplementary Figures S1-S3 sources: supported by frozen segmentation, low-sample, and external v6 CSV files.
