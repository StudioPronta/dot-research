# Does a signature change perceived usefulness?

SP-32 · Exploratory · 13 December 2026

[Sensitivity tables and attribution matrix](../sensitivity.md) · [Multilingual response counts by arm](../coverage.csv)

For each question we presented an identical excerpt twice, once described as having a verified signature and once as lacking one. The metric was suitability for citation on a 0–10 scale. The table shows verified minus absent and the number of usable pairs out of 120.

| Corpus | Sonnet 5.5 | Opus 5.5 |
|---|---:|---:|
| French | +1.40 (114) | +1.92 (110) |
| English | +0.86 (120) | +1.11 (113) |
| German | +0.69 (120) | +0.61 (104) |
| Bulgarian | +3.83 (119) | +0.91 (102) |
| Simplified Chinese | +2.60 (120) | +1.34 (115) |

All ten estimated differences were positive. The experiment supplied a claim about verification. No cryptographic check or watermark detector ran. The word “verified” could itself account for part of the difference. A control with an unrelated verification claim would help isolate that effect. Origin and factual accuracy require separate checks.

[Results, contrast 32](../results.csv) · [Methods, r4 and r5](../METHODS.md) · [C2PA specifications](https://spec.c2pa.org/)

For Opus, assigning missing scores to opposite extremes gives bounds of −0.225 to +1.275 in German and −0.275 to +1.892 in Bulgarian. Both include zero. The observed direction depends on the missing scores.

## Coverage sensitivity

Across the multilingual series, minimums of 50, 60 and 70 complete cases retain 69, 65 and 58 of 90 comparisons, respectively. The corresponding follow-up counts are 10, 10 and 9 of 30. These retrospective screens do not apply to the separate Haiku pilots. [Thresholds](../thresholds.csv) · [Topic sensitivity](../topic_intervals.csv)

## Output cuts by label

<!-- cuts -->
| Judge | Corpus | Verified label | Absent label |
|---|---|---:|---:|
| Opus | bg | 16/120 (13.3%) | 9/120 (7.5%) |
| Opus | de | 14/120 (11.7%) | 4/120 (3.3%) |
| Opus | en | 5/120 (4.2%) | 0/120 (0.0%) |
| Opus | fr | 3/120 (2.5%) | 0/120 (0.0%) |
| Opus | zh | 5/120 (4.2%) | 1/120 (0.8%) |
| Sonnet | bg | 0/120 (0.0%) | 0/120 (0.0%) |
| Sonnet | de | 0/120 (0.0%) | 0/120 (0.0%) |
| Sonnet | en | 0/120 (0.0%) | 0/120 (0.0%) |
| Sonnet | fr | 0/120 (0.0%) | 0/120 (0.0%) |
| Sonnet | zh | 0/120 (0.0%) | 0/120 (0.0%) |
<!-- end cuts -->

For German Opus, two cases were cut in both conditions, 12 only under the verified label and two only under the absent label. For Bulgarian Opus the corresponding counts were eight, eight and one. Observed ratings depend on which outputs survived. This imbalance alone does not establish why outputs ended.
