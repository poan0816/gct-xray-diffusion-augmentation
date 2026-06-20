# BMC Revision Audit Summary: Main TEST Results by Seed

Audit date: 2026-06-16

Project source checked:
- Local workspace: `<PROJECT_ROOT>`
- Remote source used for missing prediction-level files: `py@10.1.115.81:<PROJECT_ROOT>`

Output directory:
- `downstream/protocol_checks/bmc_revision_audit_20260616/`

## Completed outputs

Generated requested files:

- `main_results_by_seed.csv`
- `main_results_mean_sd_ci.csv`
- `main_confusion_matrices_by_seed.csv`
- `main_bootstrap_ci.csv`

Supporting audit materials:

- `source_file_manifest.csv`: 45 downloaded source files with SHA-256 hashes.
- `source_predictions/`: 21 TEST prediction-level CSV files.
- `source_metric_summaries/`: 21 per-run `metrics_summary.csv` files.
- `source_final_tables/`: copied final main TEST tables and prediction registry.
- `audit_main_test_results.py`: reproducible local audit script. It contains no SSH credential.

## Source availability

All requested methods and seeds had prediction-level TEST files available after checking the remote project:

- `Real`: seeds 42, 123, 3407
- `StrongAug`: seeds 42, 123, 3407
- `Oversample25`: seeds 42, 123, 3407
- `ROI-CopyPaste25`: seeds 42, 123, 3407
- `v4-random25`: seeds 42, 123, 3407
- `v4-51`: seeds 42, 123, 3407
- `inpaint-selected25`: seeds 42, 123, 3407

Note: `StrongAug` and `ROI-CopyPaste25` used `test_predictions.csv` rather than `predictions_test.csv`. The other five methods used `predictions_test.csv`.

## Statistics generated

For ROC-AUC, PR-AUC, Accuracy, F1, Sensitivity, and Specificity:

- `main_results_by_seed.csv` preserves the original per-seed TEST metrics from `final_main_all_seed_metrics_TEST.csv`.
- `main_confusion_matrices_by_seed.csv` reports TP/FP/TN/FN by method and seed and verifies them against prediction-level files.
- `main_results_mean_sd_ci.csv` reports mean and SD across the three seeds, plus image-level bootstrap 95% CI.
- `main_bootstrap_ci.csv` reports bootstrap CI both per seed and for the method-level mean.

Bootstrap settings:

- 10,000 bootstrap resamples.
- Resampling unit: image-level TEST rows.
- Method-level CI target: mean of the three seed-level TEST metrics.
- Random seed: `20260616`.

Important limitation: these CIs are image-level internal TEST bootstrap CIs. They do not establish patient-level uncertainty, external validation, or formal superiority between methods.

## Consistency checks

Confusion matrices:

- All 21 source confusion matrices matched the downloaded prediction-level files.

Metric recomputation:

- 20 of 21 method-seed rows matched the original ROC-AUC and PR-AUC values within numerical tolerance.
- `Real` seed 42 is unresolved:
  - Original summary: ROC-AUC = 0.7000, PR-AUC = 0.7807475806.
  - Recomputed from available `predictions_test.csv`: ROC-AUC = 0.6900, PR-AUC = 0.7778064041.
  - Accuracy, F1, Sensitivity, Specificity, and confusion matrix matched.

Honest paper handling for this unresolved issue:

- Keep the original final-table values if the manuscript is tied to the locked experiment summary.
- Do not claim that every ranking metric was exactly regenerated from the available prediction CSV.
- Add an internal note or reproducibility caveat: "All confusion-matrix-derived metrics were reproduced from available TEST predictions; one Real seed-42 ranking metric showed a small discrepancy between the archived prediction probabilities and the locked summary table and was retained from the locked summary."

## Descriptive result interpretation

Highest mean values in the locked TEST table were descriptive and had overlapping bootstrap CIs:

- ROC-AUC: `v4-51` and `inpaint-selected25` tied at mean 0.8533.
- PR-AUC: `v4-51` had the numerically highest mean 0.8961.
- Accuracy, F1, and Sensitivity: `Oversample25` had the numerically highest means.
- Specificity: `Real`, `StrongAug`, and `inpaint-selected25` tied at mean 0.8667.

Because the TEST set is small (`n=20`, 10 positive and 10 negative per seed evaluation) and no formal significance test or external validation support is available here, the manuscript should avoid unqualified "highest", "best", or "outperformed" claims.

Recommended wording:

- Replace "achieved the highest ROC-AUC" with "achieved the numerically highest mean ROC-AUC on the internal TEST set".
- If referring to ROC-AUC specifically, avoid singular "highest" because `v4-51` and `inpaint-selected25` tied: "v4-51 and inpaint-selected25 showed the numerically highest mean ROC-AUC".
- Replace "outperformed the baseline" with "showed numerically higher descriptive performance than the baseline".
- Add: "Given the small TEST set and overlapping image-level bootstrap confidence intervals, these comparisons should be interpreted as descriptive rather than confirmatory."

Search result:

- No relevant manuscript/report text occurrence of the word `highest` was found in local `.docx`, `.md`, or `.txt` files after excluding non-project browser/cache files. The replacement advice above is therefore a manuscript-editing recommendation, not a confirmed edit to an existing sentence.

## Remaining unresolved / unavailable evidence

- Patient-level bootstrap or patient-level split verification: unavailable from this task's evidence. Do not state patient-level uncertainty or patient-independent validation unless confirmed elsewhere.
- External validation: unavailable here. Do not claim external validation success based on these internal TEST outputs.
- Formal statistical superiority: unavailable here. Use descriptive/numerical language only.
- `Real` seed 42 ranking metric exact reproducibility: unresolved as described above.

## Suggested BMC manuscript update

Report the main internal TEST results as:

"Across three random seeds, we report mean ± SD and image-level bootstrap 95% confidence intervals on the internal TEST set. Because the TEST set was small and confidence intervals overlapped, between-method comparisons are interpreted descriptively. v4-51 and inpaint-selected25 showed the numerically highest mean ROC-AUC, while v4-51 showed the numerically highest mean PR-AUC."

Do not state that any method is statistically superior unless a separate, pre-specified and valid statistical comparison is added.

## Addendum: class reweighting and Oversample25 audit

Additional files generated on 2026-06-17:

- `reweighting_audit.md`
- `train_set_class_balance_table.csv`
- `effective_positive_signal_note.md`
- `source_train_csv_manifest.csv`
- `source_train_csvs/`
- `audit_reweighting.py`

Main conclusion:

- The available scripts and summaries support that all audited main classification methods used the same imbalance-handling rule: `BCEWithLogitsLoss(pos_weight=n_other/n_GCT)` plus class-balanced `WeightedRandomSampler` when `weighted_sampler=True`.
- This should not be described as a training-code error or inconsistent method-specific rule based on current evidence.
- `Oversample25` did, however, add 25 duplicated real GCT training rows with new sample identifiers but the same underlying `image_path`/`parent_id`, and was trained under the same `pos_weight` and weighted-sampler framework.

Paper implication:

- Methods should explicitly state that loss and sampler rules were shared across main methods, while `pos_weight` was recomputed from each method's training CSV.
- Discussion should state that any fixed-threshold advantage of `Oversample25` may reflect repeated exposure to selected real-positive samples and interaction with the shared class-weighting/sampling pipeline, rather than synthetic augmentation benefit.

## Addendum: v4_raw_random25_from72 supplementary experiment

Additional files generated on 2026-06-19:

- `cls_gct_vs_other_real_plus_v4_raw_random25_from72.csv`
- `v4_raw_random25_from72_list.csv`
- `v4_raw_random25_from72_summary.csv`
- `v4_raw_random25_from72_experiment_summary.md`
- `v4_raw_random25_from72_remote_outputs/`
- `v4_raw_random25_from72_remote_outputs_manifest.csv`

Status:

- Completed on the remote server using `source /opt/anaconda3/bin/activate && conda activate gct_stable`.
- The original v4-B 72-candidate pool was available from `output/v4_gen_4000_B_csv/generation_manifest.csv`.
- A new non-overwriting CSV was constructed at `downstream/metadata_cls_roi512/cls_gct_vs_other_real_plus_v4_raw_random25_from72.csv`.
- The new independent run root was `downstream/runs_cls_roi512_v4_raw_random25_from72/`.

Sampling rule:

```python
random.Random(42).sample(v4B_72_ordered_parent_ids, 25)
```

Selected parent IDs:

```text
IMG000437, IMG000243, IMG000819, IMG000803, IMG000782,
IMG000460, IMG000415, IMG000369, IMG001509, IMG000242,
IMG000235, IMG000289, IMG001541, IMG001560, IMG000811,
IMG000823, IMG001526, IMG001553, IMG000370, IMG001400,
IMG000839, IMG001399, IMG000813, IMG000759, IMG001513
```

TEST mean +/- SD across seeds 42/123/3407:

| Metric | Mean | SD |
|---|---:|---:|
| ROC-AUC | 0.8200 | 0.0361 |
| PR-AUC | 0.8617 | 0.0161 |
| Accuracy | 0.7333 | 0.0289 |
| F1 | 0.6789 | 0.0467 |
| Sensitivity | 0.5667 | 0.0577 |
| Specificity | 0.9000 | 0.0000 |

Manuscript handling:

- Treat this as a post-hoc supplementary control from the original 72 v4-B candidates.
- Do not merge it into the locked main table unless the Methods/Results clearly label it as a supplementary control.
- Keep the historical `v4-random25` definition separate: it was reconstructed as a random subset from the human-screened v4-51 pool, whereas `v4_raw_random25_from72` samples before human screening.

## Addendum: reweighting ablation sensitivity analysis

Additional files generated on 2026-06-19:

- `reweighting_ablation_experiment_summary.md`
- `reweighting_ablation_summary.csv`
- `reweighting_ablation_test_summary_mean_sd.csv`
- `reweighting_ablation_commands.sh`
- `train_binary_classifier_reweighting_ablation.py`
- `reweighting_ablation_remote_outputs/`
- `reweighting_ablation_remote_outputs_manifest.csv`

Status:

- Completed on the remote server using `source /opt/anaconda3/bin/activate` and `conda activate gct_stable`.
- The independent run root was `downstream/runs_cls_roi512_reweighting_ablation/`.
- The default arm reused the locked main results rather than retraining.
- The `no_weighted_sampler` and `no_pos_weight` arms were newly trained for `Real`, `Oversample25`, and `v4-51` across seeds 42, 123, and 3407.
- The archived remote-output manifest contains 78 downloaded files.

Arms:

- `A_default_existing_main`: existing main setting, `weighted_sampler=True`, `pos_weight=n_other/n_GCT`.
- `no_weighted_sampler`: newly trained, `weighted_sampler=False`, `pos_weight=n_other/n_GCT`.
- `no_pos_weight`: newly trained, `weighted_sampler=True`, `pos_weight=1.0`.

TEST mean +/- SD across seeds 42/123/3407:

| Method | Arm | ROC-AUC | PR-AUC | Accuracy | F1 | Sensitivity | Specificity |
|---|---|---:|---:|---:|---:|---:|---:|
| Real | A default | 0.8033 +/- 0.0929 | 0.8539 +/- 0.0655 | 0.7333 +/- 0.0764 | 0.6906 +/- 0.0957 | 0.6000 +/- 0.1000 | 0.8667 +/- 0.0577 |
| Real | no weighted sampler | 0.8267 +/- 0.0153 | 0.8475 +/- 0.0428 | 0.7000 +/- 0.0000 | 0.6869 +/- 0.0350 | 0.6667 +/- 0.1155 | 0.7333 +/- 0.1155 |
| Real | no pos_weight | 0.8033 +/- 0.0929 | 0.8539 +/- 0.0655 | 0.7333 +/- 0.0764 | 0.6906 +/- 0.0957 | 0.6000 +/- 0.1000 | 0.8667 +/- 0.0577 |
| Oversample25 | A default | 0.8433 +/- 0.0416 | 0.8794 +/- 0.0354 | 0.7833 +/- 0.0289 | 0.7776 +/- 0.0407 | 0.7667 +/- 0.1155 | 0.8000 +/- 0.1000 |
| Oversample25 | no weighted sampler | 0.7600 +/- 0.1054 | 0.8301 +/- 0.0612 | 0.7167 +/- 0.0577 | 0.6680 +/- 0.0372 | 0.5667 +/- 0.0577 | 0.8667 +/- 0.1528 |
| Oversample25 | no pos_weight | 0.7700 +/- 0.0557 | 0.8373 +/- 0.0226 | 0.7167 +/- 0.1041 | 0.6946 +/- 0.0894 | 0.6333 +/- 0.0577 | 0.8000 +/- 0.1732 |
| v4-51 | A default | 0.8533 +/- 0.0115 | 0.8961 +/- 0.0180 | 0.7500 +/- 0.0500 | 0.7353 +/- 0.0561 | 0.7000 +/- 0.1000 | 0.8000 +/- 0.1000 |
| v4-51 | no weighted sampler | 0.8767 +/- 0.0321 | 0.9050 +/- 0.0314 | 0.7667 +/- 0.1258 | 0.6854 +/- 0.2144 | 0.5667 +/- 0.2517 | 0.9667 +/- 0.0577 |
| v4-51 | no pos_weight | 0.8600 +/- 0.0100 | 0.8763 +/- 0.0090 | 0.7333 +/- 0.0577 | 0.7167 +/- 0.0289 | 0.6667 +/- 0.0577 | 0.8000 +/- 0.1732 |

Interpretation:

- For `Oversample25`, the fixed-threshold descriptive advantage was attenuated when either component was removed.
- Default `Oversample25` Accuracy/F1/Sensitivity was `0.7833 / 0.7776 / 0.7667`.
- Under `no_weighted_sampler`, the same metrics were `0.7167 / 0.6680 / 0.5667`.
- Under `no_pos_weight`, the same metrics were `0.7167 / 0.6946 / 0.6333`.
- This supports a cautious interpretation that the `Oversample25` fixed-threshold pattern is sensitive to repeated real-positive exposure interacting with the shared reweighting/sampling configuration.
- This does not prove a causal mechanism and should be reported only as post-hoc descriptive sensitivity analysis.

Suggested manuscript wording:

"In a post-hoc sensitivity analysis, we repeated training for Real, Oversample25, and v4-51 after disabling either the weighted sampler or `pos_weight`. Oversample25's fixed-threshold advantage was attenuated under both ablations, suggesting that its apparent benefit may partly depend on the interaction between repeated real-positive exposure and the shared class-weighting/sampling strategy. This analysis was descriptive and did not replace the pre-specified main results."
