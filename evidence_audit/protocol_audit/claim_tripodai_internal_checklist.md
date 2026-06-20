# Internal Medical-Imaging AI Reporting Checklist

Source manuscript: `D:/GCT-paper/manuscript/full_paper_zh_BMC.md`

Audit date: 2026-06-19

Purpose: pre-submission internal self-check inspired by medical-imaging AI reporting principles. This is not a CLAIM compliance statement and not a TRIPOD+AI compliance statement.

Status labels:

- `adequate`: sufficient for the current manuscript scope, with only minor tightening needed.
- `partially adequate`: key information is present, but one or more reporting gaps remain.
- `missing`: the manuscript currently lacks the required information or still contains author-confirmation placeholders.

## Summary Table

| Item | Status | Main risk |
|---|---|---|
| 1. Dataset source and eligibility | partially adequate | Source and counts are clear, but eligibility/selection provenance is incomplete for the fixed non-GCT set and two unused GCT images. |
| 2. Image preprocessing | adequate | ROI preprocessing is detailed; add code/script and software-version pointers if available. |
| 3. Train/validation/test separation | adequate | Image/sample/path/recorded-parent separation is clearly stated; do not imply patient-level separation. |
| 4. Patient-level limitation | adequate | The limitation is explicitly and repeatedly stated. |
| 5. Model architecture and initialization | partially adequate | ResNet18/ImageNet is stated, but final binary head and software versions should be made explicit. |
| 6. Training hyperparameters | partially adequate | Most core hyperparameters are present; implementation/version details and exact sampler/loss behavior should be tabulated. |
| 7. Random seeds | adequate | Main training seeds and key sampling/generation seed are stated. |
| 8. Evaluation metrics | partially adequate | Metrics are defined, but uncertainty intervals and descriptive-only interpretation should be strengthened. |
| 9. Threshold selection | adequate | Fixed 0.5 primary threshold and validation-only sensitivity thresholding are clearly separated. |
| 10. External evaluation limitation | adequate | v6 is correctly described as a small negative inference-only pilot. |
| 11. Data/code availability | missing | Declarations still require author confirmation for manifests, code, configs, predictions, and repository/access route. |
| 12. Synthetic data generation and screening | partially adequate | Generation parameters and screening criteria are present; complete screening logs/locked records remain unavailable. |
| 13. Human/AI role in screening | partially adequate | Human final decision is stated, but AI tool names, versions, dates, input scope, and exact role remain unresolved. |
| 14. Clinical applicability limitations | adequate | The manuscript avoids deployment claims and clearly limits clinical generalizability. |

## 1. Dataset Source And Eligibility

Status: `partially adequate`

Current evidence in manuscript:

- Uses public de-identified BTXRD bone tumor X-ray data.
- Defines GCT-vs-Other ROI512 binary task.
- Reports 93 identifiable GCT images in BTXRD metadata, fixed manifest using 91.
- States `IMG000248` and `IMG000249` exclusion reason is not archived.
- Reports non-GCT candidate pool of 1,774 and fixed use of 91 non-GCT images, with benign/malignant and center counts.
- States the fixed non-GCT manifest is not claimed to be random, stratified, or matched.

Risk:

- Eligibility is transparent enough for an exploratory internal study, but provenance of the final fixed non-GCT set is incomplete.
- The manuscript should not imply a formal sampling design.

Recommended manuscript changes:

- Add a compact `Dataset eligibility and fixed manifest` table:
  - source dataset;
  - GCT candidate count;
  - GCT fixed count;
  - excluded GCT IDs with reason `unavailable`;
  - non-GCT candidate count;
  - non-GCT fixed count;
  - benign/malignant and center counts;
  - selection rule status: `fixed manifest; original sampling script unavailable`.
- Use wording such as:

```text
The non-GCT set should be interpreted as a fixed comparator manifest rather than a random, matched, or stratified sample.
```

## 2. Image Preprocessing

Status: `adequate`

Current evidence in manuscript:

- ROI crop source is BTXRD LabelMe rectangle or polygon annotation.
- Joint bounding-box construction, EXIF transpose, grayscale conversion, square crop, 1.8x bbox expansion, boundary clipping, LANCZOS resize, 512x512 padding, 224x224 classifier input, RGB channel replication, and ImageNet normalization are described.
- Original dataset annotation expertise and agreement are reported as original BTXRD evidence, not re-performed by this study.

Risk:

- The preprocessing description is strong, but exact code path and library versions are not in the manuscript body.

Recommended manuscript changes:

- Add script/config references in Methods or Supplement:

```text
ROI preprocessing scripts and fixed manifests are indexed in the reproducibility materials.
```

- If available, add library/software versions for PIL, OpenCV, PyTorch, torchvision, and Python in a supplementary environment table.

## 3. Train/Validation/Test Separation

Status: `adequate`

Current evidence in manuscript:

- Fixed image-level split is stated: train 72+72, validation 9+9, TEST 10+10.
- Synthetic, inpainting, copy-paste, DiffMix, QScore, and DA-QScore samples are limited to training.
- Validation and TEST remain real images.
- TEST is not used for generation screening, threshold selection, model selection, scoring-rule design, manual back-selection, or hyperparameter tuning.
- Leakage audit reports zero overlap at `sample_id`, `image_path`, and recorded `parent_id` levels.

Risk:

- Good for image/sample/recorded-parent separation, but not patient-level separation.

Recommended manuscript changes:

- Keep current wording.
- Add exact manifest filenames in Methods or Supplement:

```text
The fixed split manifests are listed in the reproducibility materials.
```

## 4. Patient-Level Limitation

Status: `adequate`

Current evidence in manuscript:

- Explicitly states that reliable image-to-patient, case, or exam mapping is unavailable.
- Does not claim patient-level, case-level, or exam-level split.
- Repeats this limitation in Methods, leakage audit, Limitations, and Conclusions.

Risk:

- Low, provided no other manuscript section uses patient-level language.

Recommended manuscript changes:

- Keep the limitation visible.
- Avoid terms such as `patient-independent`, `case-independent`, or `exam-level held out`.
- Suggested wording:

```text
All separation claims are limited to sample_id, image_path, and recorded parent_id levels.
```

## 5. Model Architecture And Initialization

Status: `partially adequate`

Current evidence in manuscript:

- Classifier is ImageNet-initialized ResNet18.
- Input is 224x224 three-channel ROI.
- Binary task is stated.

Risk:

- A reader may still need implementation details to reconstruct the model exactly.
- The manuscript does not explicitly state final binary output head, sigmoid/logit handling, PyTorch/torchvision versions, or whether all layers were trainable.

Recommended manuscript changes:

- Add one sentence:

```text
The ResNet18 final fully connected layer was replaced with a single-logit binary output head, and all network parameters were fine-tuned.
```

- Add implementation details in Supplement:
  - Python version;
  - PyTorch version;
  - torchvision version;
  - ImageNet weight source;
  - final layer modification;
  - output/logit-to-probability conversion.

## 6. Training Hyperparameters

Status: `partially adequate`

Current evidence in manuscript:

- Reports epochs, batch size, optimizer, learning rate, weight decay, AMP, BCEWithLogitsLoss, `pos_weight=n_negative/n_positive`, weighted sampler, online augmentation, best checkpoint selection, fallback metric, early-stopping patience, and seeds.

Risk:

- Core hyperparameters are mostly present, but exact implementation is easier to review if tabulated.
- AdamW beta values, learning-rate schedule status, dropout status, number of workers, pretrained weight source, and version details are not stated.

Recommended manuscript changes:

- Add a small training-configuration table:
  - model;
  - initialization;
  - optimizer;
  - learning rate;
  - weight decay;
  - LR schedule: `none` if true;
  - epochs and early stopping;
  - batch size;
  - AMP;
  - augmentation;
  - loss;
  - `pos_weight` rule;
  - sampler rule;
  - validation checkpoint criterion.
- Add:

```text
The same loss and sampler rules were applied to all main methods, with pos_weight recomputed from each method-specific training CSV.
```

## 7. Random Seeds

Status: `adequate`

Current evidence in manuscript:

- Main training seeds are 42, 123, and 3407.
- v4-B generation uses seed 42.
- v4-random25 uses `random.Random(42).sample`.

Risk:

- Main random seeds are clear. Deterministic flags and library-level seed handling are not detailed, but this is acceptable if scripts are provided.

Recommended manuscript changes:

- Add a reproducibility note:

```text
All seed-specific training runs used the same fixed image-level split; seed variation therefore reflects training stochasticity rather than split uncertainty.
```

- Keep the existing limitation that three seeds share the same fixed split.

## 8. Evaluation Metrics

Status: `partially adequate`

Current evidence in manuscript:

- Reports ROC-AUC, PR-AUC, Accuracy, F1, Sensitivity, Specificity, and Precision.
- Separates threshold-independent ranking metrics from threshold-dependent working-point metrics.
- Reports mean +/- SD across three seeds.

Risk:

- Small TEST set makes uncertainty high.
- Main text currently emphasizes `highest` in places; without formal superiority testing, wording should be numerical/descriptive.
- Confidence intervals from prediction-level bootstrap are not integrated into the manuscript tables.

Recommended manuscript changes:

- Replace unqualified `highest` with `numerically highest` where appropriate.
- Add image-level bootstrap 95% CIs to Supplement or main table if space allows.
- Add:

```text
Given the small TEST set and overlapping uncertainty intervals, between-method comparisons were interpreted descriptively rather than as confirmatory superiority tests.
```

## 9. Threshold Selection

Status: `adequate`

Current evidence in manuscript:

- Primary results use fixed threshold 0.5.
- P1B is explicitly validation-only threshold sensitivity analysis, not the main result.
- Candidate thresholds and tie-breaking rules are described.
- TEST does not participate in threshold selection.

Risk:

- Low. The distinction between primary fixed threshold and validation-calibrated sensitivity analysis is clear.

Recommended manuscript changes:

- Keep current structure.
- Consider renaming `validation-calibrated threshold sensitivity analysis` consistently to avoid implying an externally deployable threshold.

## 10. External Evaluation Limitation

Status: `adequate`

Current evidence in manuscript:

- External v6 pilot is described as small, inference-only, and negative.
- External data do not participate in training, model selection, or threshold tuning.
- Results are near random and are used to limit generalization claims.

Risk:

- Low, provided it is never described as successful external validation.

Recommended manuscript changes:

- Use `external v6 pilot` or `inference-only external pilot`, not `external validation`, unless clearly qualified.
- Add:

```text
This pilot was not powered or designed as confirmatory external validation.
```

## 11. Data/Code Availability

Status: `missing`

Current evidence in manuscript:

- BTXRD public dataset DOI is listed.
- Declarations still say author confirmation is needed for fixed manifests, training configurations, screening lists, analysis code, repository, version, and access route.

Risk:

- This is the clearest BMC submission gap.

Recommended manuscript changes:

- Before submission, replace placeholders with a concrete Data Availability and Code Availability statement.
- At minimum, state:
  - public BTXRD DOI;
  - whether fixed manifests are public;
  - whether training configs are public;
  - whether screening lists are public;
  - whether prediction-level files and result summaries are public;
  - whether code is public or available on reasonable request;
  - repository URL/DOI/license if public.
- Do not claim a code repository until it exists and has a stable version or commit.

## 12. Synthetic Data Generation And Screening

Status: `partially adequate`

Current evidence in manuscript:

- Generation model family, Stable Diffusion 1.5 and ControlNet, is stated.
- v4 condition construction is detailed.
- Prompt template, negative prompt, anatomical terms, guidance scale, ControlNet scale, seed, steps, candidate count, and train-parent restriction are stated.
- v4-51 and inpaint-selected25 screening criteria are described.
- v4-random25 sampling rule is stated.

Risk:

- Full model provenance, training/inference code versions, image-level candidate logs, and immutable screening records are incomplete.
- v4-51 and inpaint-selected25 screening are human-screened subsets, not objective algorithmic selections.

Recommended manuscript changes:

- Add reproducibility-material references for:
  - v4-51 list source;
  - v4-random25 list;
  - inpaint-selected25 list;
  - screening audit archives if released.
- Add:

```text
The screening process was post-generation quality control and should not be interpreted as a blinded expert assessment or an objective medical-realism certification.
```

## 13. Human/AI Role In Screening

Status: `partially adequate`

Current evidence in manuscript:

- States that candidates were screened by researchers.
- States AI was used for organization or review assistance.
- States final inclusion/exclusion decisions were made by researchers.
- States the process was not AI automatic screening and not expert-blinded screening.

Risk:

- The exact AI tool name, model/version, date range, input scope, and whether AI influenced final decisions remain unresolved in Declarations.

Recommended manuscript changes:

- Complete the `Use of AI tools` declaration:
  - tool name;
  - model/version;
  - date range;
  - input scope;
  - whether screenshots/images/sample IDs/screening notes were entered;
  - whether patient-identifiable data were entered;
  - whether AI affected final inclusion/exclusion decisions;
  - human oversight process.
- If true, use:

```text
AI assistance did not determine final synthetic sample inclusion or exclusion; final decisions were made by the researchers.
```

Do not add expert blind review or independent adjudication unless supported by records.

## 14. Clinical Applicability Limitations

Status: `adequate`

Current evidence in manuscript:

- Study is framed as image-level internal validation.
- It does not claim direct clinical deployment.
- It states the task is GCT-vs-Other ROI classification, not normal/abnormal or benign/malignant classification.
- It emphasizes ROI dependency, synthetic-real gap, small sample size, absence of patient/case/exam mapping, lack of systematic expert realism evaluation, and external pilot failure.

Risk:

- Low. The manuscript is appropriately conservative.

Recommended manuscript changes:

- Keep the clinical limitation language in Abstract, Discussion, Limitations, and Conclusions.
- Add one concise clinical applicability sentence:

```text
The current model should be interpreted as an experimental augmentation study under a fixed ROI protocol, not as a deployable diagnostic system.
```

## Priority Fixes Before Submission

1. Complete Data Availability, Code Availability, Ethics, Consent, Funding, Competing Interests, Authors' Contributions, Acknowledgements, and AI-tool declarations.
2. Add a small supplementary reproducibility table covering software versions, script entrypoints, manifest filenames, and released files.
3. Add or cite uncertainty intervals for main TEST metrics, or explicitly state that results are descriptive mean +/- SD due to small TEST size.
4. Replace unqualified `highest`/`best` wording with `numerically highest` or `highest mean` where no confirmatory comparison is provided.
5. Keep all patient-level, external-validation, expert-blind-review, and objective-screening claims out of the manuscript unless new evidence is supplied.
