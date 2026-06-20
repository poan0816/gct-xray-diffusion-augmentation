# CLAIM/TRIPOD-AI Inspired Internal Alignment Check

This is an internal checklist only and does not claim formal CLAIM or TRIPOD-AI compliance.

| Domain | Status | Note |
|---|---|---|
| Dataset source and eligibility | partially adequate | BTXRD described; two excluded GCT images and non-GCT sampling remain partly unresolved. |
| Image preprocessing | adequate | ROI crop protocol stated. |
| Train/validation/test separation | adequate for image level | No patient-level claim. |
| Model architecture | adequate | ResNet18 and initialization stated. |
| Hyperparameters | adequate | Main protocol summarized. |
| Random seeds | adequate | 42, 123, 3407. |
| Evaluation metrics | adequate | Formulas added. |
| Threshold selection | adequate | Fixed threshold and validation-only sensitivity analysis stated. |
| External evaluation | partially adequate | Negative pilot retained, not validation success. |
| Data/code availability | partially adequate | BTXRD DOI and release boundaries are stated; replace [GITHUB_URL] before submission. |
| Synthetic screening role | partially adequate | Human screening disclosed; blinded expert validation unavailable. |
| Clinical applicability | adequate | No deployment claim. |
