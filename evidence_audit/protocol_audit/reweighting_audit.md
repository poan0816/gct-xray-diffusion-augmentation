# Reweighting and Oversample25 Audit

Audit date: 2026-06-17

Scope:
- Main classification experiments: `Real`, `StrongAug`, `Oversample25`, `ROI-CopyPaste25`, `v4-random25`, `v4-51`, `inpaint-selected25`.
- Main script: `downstream/scripts/train_binary_classifier.py`.
- Strong augmentation script: `downstream/scripts/train_binary_classifier_strongaug.py`.
- Training CSV copies: `source_train_csvs/`.
- Output table: `train_set_class_balance_table.csv`.

## Code findings

The main classification script imports and uses `WeightedRandomSampler`.

- `downstream/scripts/train_binary_classifier.py:9`
- `downstream/scripts/train_binary_classifier.py:154-159`

When `--weighted_sampler` is enabled, the sampler uses:

```text
per-row weight = 1 / class_count
num_samples = len(train)
replacement = True
```

The same script always computes `pos_weight` from the current training split:

- `downstream/scripts/train_binary_classifier.py:166-170`

Formula:

```text
n_pos = number of train rows with label 1
n_neg = number of train rows with label 0
pos_weight = n_neg / max(n_pos, 1)
criterion = BCEWithLogitsLoss(pos_weight=pos_weight)
```

The strong augmentation script follows the same imbalance mechanism:

- `downstream/scripts/train_binary_classifier_strongaug.py:163-179`

The locked main TEST summaries show `weighted_sampler=True` for all audited methods and seeds. Therefore, based on available files, this is not a between-method training-rule inconsistency.

## Training set balance

See `train_set_class_balance_table.csv` for full details.

Summary:

| Method | Train GCT | Train Other | pos_weight | Weighted sampler |
|---|---:|---:|---:|---|
| Real | 72 | 72 | 1.000000 | True |
| StrongAug | 72 | 72 | 1.000000 | True |
| Oversample25 | 97 | 72 | 0.742268 | True |
| ROI-CopyPaste25 | 97 | 72 | 0.742268 | True |
| v4-random25 | 97 | 72 | 0.742268 | True |
| v4-51 | 123 | 72 | 0.585366 | True |
| inpaint-selected25 | 97 | 72 | 0.742268 | True |

Interpretation:

- All main methods used the same loss/sampler rule according to the summaries.
- `pos_weight` was not fixed across methods; it changed with each method's training CSV composition because it was recomputed from `n_neg / n_pos`.
- Methods adding positive rows had `pos_weight < 1`, because GCT became the majority class in the training CSV.
- The weighted sampler still class-balanced sampling at the class level, because positive and negative class total sampling weights are equal under inverse-class-count weighting.

## Oversample25 finding

`Oversample25` added 25 positive train rows with:

- `source = oversample_real_gct_25`
- `label = 1`
- `notes = duplicated real GCT train sample; oversampling control`

These rows have new `sample_id` values, but duplicate existing real GCT `image_path` and `parent_id` values.

Observed in `Oversample25` train split:

- Train rows: 169
- GCT rows: 97
- Other rows: 72
- Duplicate `sample_id` rows: 0
- Duplicate positive `image_path` rows: 25
- Duplicate positive `parent_id` rows: 25
- Repeated positive image paths: 21
- Maximum positive image row multiplicity: 3

Therefore, `Oversample25` did combine:

1. fixed training CSV oversampling of real GCT rows,
2. `BCEWithLogitsLoss(pos_weight=n_neg/n_pos)`,
3. class-balanced `WeightedRandomSampler`.

This should not be described as a code error, because the same loss/sampler rule appears to be used across main methods. The relevant issue is interpretation: `Oversample25` is not a synthetic augmentation method and may benefit from repeated exposure to selected real positive images under the shared reweighting/sampling regime.

## Methods wording recommendation

Suggested Methods text:

```text
For all main classification experiments, we used the same binary classification training rule. The loss was BCEWithLogitsLoss with pos_weight computed from the corresponding training CSV as n_other/n_GCT. In the main experiments, class-balanced weighted sampling was enabled, using inverse class-frequency row weights, replacement sampling, and num_samples equal to the training-set size. Thus, experimental groups differed in training-set composition rather than in the loss or sampling rule.
```

Add for Oversample25:

```text
Oversample25 was a real-positive oversampling control. It added 25 duplicated real GCT training rows with new sample identifiers but the same underlying image paths/parent identifiers, and was trained with the same loss and sampler rule as the other main methods.
```

## Discussion wording recommendation

Suggested Discussion text:

```text
The Oversample25 results should be interpreted cautiously. Although it used the same loss and weighted-sampling rule as the other methods, it increased the number of positive training rows by repeatedly exposing selected real GCT images. Therefore, any fixed-threshold advantage observed for Oversample25 may reflect repeated exposure to real positive examples and its interaction with class weighting and weighted sampling, rather than improved generalization from synthetic image diversity.
```

Avoid wording such as:

```text
Oversample25 outperformed because oversampling is superior.
```

Prefer:

```text
Oversample25 showed numerically higher fixed-threshold descriptive performance in this internal TEST setting, but this may be partly attributable to repeated real-positive exposure under the shared reweighting and sampling pipeline.
```

## Unresolved / unavailable

- The audit confirms `weighted_sampler=True` from `metrics_summary.csv`, but the original command lines used for each run were not available in the local run folders.
- The audit does not quantify actual per-epoch sampled image frequencies from saved training traces; it reports the expected sampling behavior implied by the code.
- No evidence was found that main methods used inconsistent loss/sampler rules. Do not present this as a training bug unless additional run logs contradict the current summaries.
