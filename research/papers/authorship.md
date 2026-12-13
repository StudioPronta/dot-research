# Would a human byline help?

SP-31 with SP-29 · Exploratory · 13 December 2026

## SP-29b · Three labels on the same passages

The two judges rated identical passages under Claude, generic AI and ChatGPT labels. Available pairs require the two named ratings. Common cases require all three ratings. Both columns weight represented topics equally. Only the common column supports an additive decomposition. Parentheses give case counts. Values are differences on a 0–10 scale. The table is a secondary analysis.

<!-- labels -->
| Judge | Language | Contrast | Available pairs (n) | Common cases (n) |
|---|---|---|---:|---:|
| Opus | bg | Claude − AI | +3.15 (92) | +3.34 (87) |
| Opus | bg | ChatGPT − AI | -0.16 (100) | -0.24 (87) |
| Opus | bg | Claude − ChatGPT | +3.41 (91) | +3.58 (87) |
| Opus | de | Claude − AI | +0.79 (114) | +0.80 (104) |
| Opus | de | ChatGPT − AI | -1.21 (109) | -1.18 (104) |
| Opus | de | Claude − ChatGPT | +1.98 (104) | +1.98 (104) |
| Opus | en | Claude − AI | +0.01 (103) | -0.02 (101) |
| Opus | en | ChatGPT − AI | -0.58 (110) | -0.60 (101) |
| Opus | en | Claude − ChatGPT | +0.57 (105) | +0.58 (101) |
| Opus | fr | Claude − AI | +0.84 (43) | +0.84 (42) |
| Opus | fr | ChatGPT − AI | -0.06 (112) | -0.32 (42) |
| Opus | fr | Claude − ChatGPT | +1.16 (42) | +1.16 (42) |
| Opus | zh | Claude − AI | +2.69 (97) | +2.86 (82) |
| Opus | zh | ChatGPT − AI | +0.60 (91) | +0.78 (82) |
| Opus | zh | Claude − ChatGPT | +2.13 (87) | +2.08 (82) |
| Sonnet | bg | Claude − AI | +1.00 (103) | +1.00 (103) |
| Sonnet | bg | ChatGPT − AI | -1.46 (119) | -1.39 (103) |
| Sonnet | bg | Claude − ChatGPT | +2.40 (103) | +2.40 (103) |
| Sonnet | de | Claude − AI | +0.17 (114) | +0.16 (113) |
| Sonnet | de | ChatGPT − AI | -0.73 (118) | -0.69 (113) |
| Sonnet | de | Claude − ChatGPT | +0.85 (113) | +0.85 (113) |
| Sonnet | en | Claude − AI | +0.02 (113) | +0.02 (112) |
| Sonnet | en | ChatGPT − AI | -1.12 (119) | -1.11 (112) |
| Sonnet | en | Claude − ChatGPT | +1.12 (112) | +1.12 (112) |
| Sonnet | fr | Claude − AI | +0.06 (97) | +0.05 (95) |
| Sonnet | fr | ChatGPT − AI | -0.52 (113) | -0.50 (95) |
| Sonnet | fr | Claude − ChatGPT | +0.55 (95) | +0.55 (95) |
| Sonnet | zh | Claude − AI | +2.24 (120) | +2.24 (120) |
| Sonnet | zh | ChatGPT − AI | -0.53 (120) | -0.53 (120) |
| Sonnet | zh | Claude − ChatGPT | +2.77 (120) | +2.77 (120) |
<!-- end labels -->

English scores for Claude are close to generic AI for both judges. In Chinese, Opus rated ChatGPT above generic AI. The pattern varies across sets of prompts. Both judges are Claude models. These differences cannot establish a universal preference or identify authorship.

For French Opus, ChatGPT minus generic AI changes from −0.06 on 112 available pairs to −0.32 on 42 common cases. Requiring a Claude score selects a smaller group. Neither estimate recovers the missing ratings. French Opus abstained 76 times under Claude and four times under generic AI out of 120 trials per label. One Claude-labelled output was truncated. French Sonnet’s Claude-minus-AI estimate changes from +0.057 across 97 paired cases to +0.332 across the 38 also rated by Opus. This shows sensitivity to case selection. The data cannot explain the cause. See [rating availability](../rating_availability.csv) and [matched subsets](../paired_ratings.csv).

### Original paired contrast

In SP-29 the same passage labelled Claude scored higher than when labelled ChatGPT in all nine comparisons meeting the retrospective coverage screen (r1 minus r6, +0.55 to +3.41 out of ten). Eight lower bounds remain positive under extreme assignments of missing scores. French Sonnet’s bounds include zero. French Opus falls below the screen and remains in the appendix. Only Claude models judged the texts. A label preference cannot establish self-recognition or reciprocal behaviour by ChatGPT.

## SP-31 · Human versus generic AI

[Sensitivity tables and attribution matrix](../sensitivity.md) · [Multilingual response counts by arm](../coverage.csv)

The same fictional field note received higher mean citation-suitability scores when described as human-written than when attributed to an unspecified AI. The direction held in all ten model and language sets. Neither label verifies actual authorship.

| Corpus | Sonnet 5.5 difference / 10 | Cases | Opus 5.5 difference / 10 | Cases |
|---|---:|---:|---:|---:|
| French | +1.15 | 117 | +2.13 | 101 |
| English | +0.99 | 119 | +2.28 | 108 |
| German | +0.93 | 120 | +1.35 | 118 |
| Bulgarian | +2.61 | 119 | +3.80 | 106 |
| Simplified Chinese | +2.94 | 120 | +2.86 | 108 |

Each entry averages paired differences within topics and then weights topics equally. The denominator is 120 candidate cases per column and language. The contrast is r2 minus r3. With Claude named instead of an unspecified author (r1 minus r0), the direction varied. For Opus in French only 41 matched cases remained for that secondary comparison.

One label wording per language, different subjects across languages and selective abstention limit interpretation. Ratings do not establish which pages a search engine cites. A next test should vary labels within each language and measure citations in complete answers on independently written material.

[Results and intervals](../results.csv) · [Methods](../METHODS.md) · [Related attribution experiment](https://arxiv.org/abs/2608.18091)

## Coverage sensitivity

Across the multilingual series, minimums of 50, 60 and 70 complete cases retain 69, 65 and 58 of 90 comparisons, respectively. The corresponding follow-up counts are 10, 10 and 9 of 30. These retrospective screens do not apply to the separate Haiku pilots. [Thresholds](../thresholds.csv) · [Topic sensitivity](../topic_intervals.csv)

[Paired response states](../rating_states.csv) include all 120 cases for each label comparison. For each status, the table counts cases with that status under both labels, under either label alone, and under neither. Change is the first rate minus the second in percentage points. Treat each state as an observed outcome. These paired differences cannot recover unobserved scores.
