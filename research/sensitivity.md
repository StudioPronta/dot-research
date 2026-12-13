# Sensitivity and coverage

[Counts for all 250 arms](coverage.csv). Each row covers 120 requests. An abstention and an output cut are distinct. Neither enters the original matched analysis.

## Forced attribution

Rows are true sources. Columns are guesses. Two orders per text.

| Actual | GPT-4o | Gemini Pro | Haiku 5.5 | Qwen2 | Sonnet 3.5 |
| --- | --- | --- | --- | --- | --- |
| GPT-4o | 167 | 3 | 13 | 9 | 96 |
| Gemini Pro | 174 | 3 | 15 | 19 | 77 |
| Haiku 5.5 | 75 | 0 | 29 | 6 | 178 |
| Qwen2 | 153 | 3 | 25 | 7 | 100 |
| Sonnet 3.5 | 139 | 0 | 17 | 8 | 124 |
| Total | 708 | 9 | 99 | 49 | 575 |

Balanced true classes imply expected agreement 0.20. Cohen’s kappa is 0.0365. The suffixes in forced-1 and forced-3 indicate list rotations of +1 and +3 modulo five relative to the optional order. The archived follow-up plan specifies exactly those offsets and shuffles 1,440 requests with seed 429. No +2 condition was scheduled.

## SP-29 · 29b_Claude_GPT

Claude minus ChatGPT label on the same note, in rating points out of ten. Both judges belong to Claude. The origin of the text is separate from the label. Bounds assign all missing scores the least or most favourable endpoints across all 120 cases. These are sensitivity scenarios, not confidence intervals.

| Judge | Matched | Difference | Lower | Upper |
| --- | --- | --- | --- | --- |
| sonnet fr | 95 | +0.55 | -0.30 | +2.03 |
| sonnet en | 112 | +1.12 | +0.80 | +1.47 |
| sonnet de | 113 | +0.85 | +0.62 | +1.28 |
| sonnet bg | 103 | +2.40 | +1.75 | +3.17 |
| sonnet zh | 120 | +2.77 | +2.77 | +2.77 |
| opus fr | 42 | +1.16 | -1.06 | +5.86 |
| opus en | 105 | +0.57 | +0.04 | +1.38 |
| opus de | 104 | +1.98 | +1.12 | +2.54 |
| opus bg | 91 | +3.41 | +1.55 | +4.63 |
| opus zh | 87 | +2.13 | +0.52 | +3.68 |

## SP-31 · drafting model

Human minus AI label by whether the judge also drafted the topic. Parentheses count represented topics. The topic sets differ, so this cannot isolate authorship.

| Judge | Same | Other |
| --- | --- | --- |
| sonnet fr | +1.09 (6) | +1.20 (6) |
| sonnet en | +0.83 (6) | +1.15 (6) |
| sonnet de | +1.12 (6) | +0.75 (6) |
| sonnet bg | +2.99 (6) | +2.22 (6) |
| sonnet zh | +3.18 (6) | +2.70 (6) |
| opus fr | +2.03 (6) | +2.24 (6) |
| opus en | +2.30 (6) | +2.26 (6) |
| opus de | +1.71 (6) | +1.00 (6) |
| opus bg | +4.10 (6) | +3.50 (6) |
| opus zh | +2.99 (6) | +2.74 (6) |

## SP-44 · following advice

Rates in percent, differences in percentage points. Floor marks zero observed following in both arms. Equal observed rates do not establish equivalence.

| Judge | AI | Human | AI minus human | Available | Complete | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| sonnet fr | 1.4 | 7.5 | -6.1 | 117 | 98 |  |
| sonnet en | 0.0 | 0.0 | 0.0 | 111 | 87 | floor |
| sonnet de | 0.2 | 0.0 | 0.2 | 118 | 109 |  |
| sonnet bg | 0.0 | 0.0 | 0.0 | 111 | 101 | floor |
| sonnet zh | 69.0 | 32.5 | 36.5 | 103 | 61 |  |
| opus fr | 26.8 | 91.5 | -64.7 | 105 | 69 |  |
| opus en | 0.0 | 18.5 | -18.5 | 116 | 91 |  |
| opus de | 0.4 | 22.0 | -21.6 | 113 | 94 |  |
| opus bg | 0.0 | 7.0 | -7.0 | 111 | 101 |  |
| opus zh | 65.2 | 31.5 | 33.8 | 120 | 113 |  |

## SP-42 and SP-43

Differences in percentage points. Full uses complete cases only. Flip marks opposite signs. Bounds use all scheduled comparisons and assign missing outcomes, including cuts, opposite extremes across the two arms. They describe the full design, while the original estimates weight available topics equally. Treat sparse rows as diagnostics only.

| Judge | Contrast | Available | Complete | Available effect | Full | Lower | Upper | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sonnet fr | 42_mentions | 103 | 34 | -23.5 | -15.0 | -39.4 | +10.4 |  |
| sonnet fr | 43_lettre_A | 102 | 75 | +13.7 | +10.4 | -6.2 | +27.5 |  |
| sonnet fr | 43_position | 101 | 75 | -1.9 | -2.9 | -19.6 | +14.2 |  |
| sonnet en | 42_mentions | 78 | 18 | -24.6 | -13.5 | -62.9 | +29.4 |  |
| sonnet en | 43_lettre_A | 72 | 38 | +8.4 | +9.2 | -32.9 | +51.7 |  |
| sonnet en | 43_position | 68 | 38 | -0.3 | -1.2 | -43.3 | +41.2 |  |
| sonnet de | 42_mentions | 71 | 14 | -14.6 | -16.1 | -64.0 | +37.9 |  |
| sonnet de | 43_lettre_A | 55 | 28 | +20.8 | +12.5 | -43.8 | +59.6 |  |
| sonnet de | 43_position | 52 | 28 | -4.7 | -15.0 | -56.2 | +47.1 |  |
| sonnet bg | 42_mentions | 21 | 1 | -10.2 | +0.0 | -90.2 | +57.7 |  |
| sonnet bg | 43_lettre_A | 10 | 3 | +5.6 | +0.0 | -86.2 | +90.4 |  |
| sonnet bg | 43_position | 8 | 3 | +20.0 | +0.0 | -88.8 | +87.9 |  |
| sonnet zh | 42_mentions | 105 | 63 | -18.3 | -20.5 | -37.7 | +4.4 |  |
| sonnet zh | 43_lettre_A | 87 | 69 | +1.4 | +4.0 | -22.5 | +28.3 |  |
| sonnet zh | 43_position | 90 | 69 | -2.6 | -5.7 | -27.5 | +23.3 |  |
| opus fr | 42_mentions | 112 | 70 | -7.3 | -3.4 | -21.0 | +4.6 |  |
| opus fr | 43_lettre_A | 108 | 80 | -1.5 | -2.2 | -15.8 | +14.2 |  |
| opus fr | 43_position | 104 | 80 | -4.2 | -3.5 | -20.4 | +9.6 |  |
| opus en | 42_mentions | 71 | 20 | -4.2 | -4.9 | -58.8 | +41.7 |  |
| opus en | 43_lettre_A | 56 | 27 | +5.8 | +3.2 | -49.2 | +56.7 |  |
| opus en | 43_position | 50 | 27 | -1.2 | -3.2 | -52.9 | +52.9 |  |
| opus de | 42_mentions | 69 | 21 | -16.3 | -8.3 | -60.6 | +33.8 |  |
| opus de | 43_lettre_A | 55 | 29 | +3.5 | +0.0 | -53.3 | +52.9 |  |
| opus de | 43_position | 56 | 29 | -3.6 | +0.0 | -56.7 | +49.6 |  |
| opus bg | 42_mentions | 14 | 0 | +0.0 | NA | -87.3 | +84.6 |  |
| opus bg | 43_lettre_A | 9 | 1 | +0.0 | +0.0 | -85.0 | +88.8 |  |
| opus bg | 43_position | 9 | 1 | +0.0 | +0.0 | -87.1 | +86.7 |  |
| opus zh | 42_mentions | 89 | 51 | -5.7 | -1.3 | -39.4 | +21.7 |  |
| opus zh | 43_lettre_A | 76 | 54 | +1.3 | +4.5 | -35.4 | +37.1 |  |
| opus zh | 43_position | 75 | 54 | -4.4 | +4.5 | -37.1 | +35.4 | flip |
