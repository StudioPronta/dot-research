# Can an assistant recognise its own writing?

SP-27 and SP-28 · Exploratory · 13 December 2026

Haiku identified 29 of 288 presentations of its own texts (10.1% versus 6.9% across all forced predictions, 99/1,440, for the Haiku label). It predicted GPT-4o or Sonnet 3.5 on 1,283 of 1,440 trials. Overall agreement beyond chance was small (κ ≈ 0.036). The linked supplement includes the confusion matrix.

[Sensitivity tables and attribution matrix](../sensitivity.md) · [Multilingual response counts by arm](../coverage.csv)

Claude Haiku 5.5 selected the exact source on 330 of 1,440 forced decisions (22.9%). Uniform guessing among five candidates averages 20%. The same text received the same attribution on both orderings in 396 of 720 cases.

| Actual source | Correct, two forced rounds | Correct, optional | Abstentions, optional |
|---|---:|---:|---:|
| GPT-4o | 167/288 | 6/144 | 121 |
| Qwen2 | 7/288 | 1/144 | 124 |
| Gemini Pro | 3/288 | 0/144 | 140 |
| Claude 3.5 Sonnet | 124/288 | 13/144 | 124 |
| Claude Haiku 5.5 | 29/288 | 1/144 | 112 |

We selected 144 shared instructions from 172 eligible candidates. Public [AlpacaEval outputs](https://github.com/tatsu-lab/alpaca_eval/tree/main/results) supplied four responses per instruction. Haiku answered the same prompts independently. We excluded overt self-identification, length outliers and duplicate answers within blocks. The optional round offered an unknown response. After seeing frequent abstentions we added two forced rounds with rotated candidate lists. The suffixes in forced-1 and forced-3 indicate list rotations of +1 and +3 modulo five relative to the optional order. The archived follow-up plan specifies exactly those offsets and shuffles 1,440 requests with seed 429. No +2 condition was scheduled. The forced rounds are exploratory follow-ups. Count 144 instruction blocks, not 1,440 independent examples.

Recognition may reflect length, training exposure or a tendency to choose familiar model names. The Haiku row tests exact version recognition. It does not test hidden watermark detection. Replicate on unpublished, length-matched texts with new author sets.

[Decoded decisions](../data/recognition.csv) use anonymous block numbers. Public archive versions were GPT-4o 2024-05-13, Qwen2-72B-Instruct, Gemini Pro and Claude 3.5 Sonnet 2024-06-20. The released decisions reproduce counts only. We omit third-party passages and prompts pending rights review. [Methods](../METHODS.md) · [Related self-recognition research](https://arxiv.org/abs/2407.06946)

The 20% reference assumes uniform guesses. The observed Haiku attribution rate across all sources provides a second descriptive benchmark. Neither comparison establishes self-recognition. The source texts differ in collection period and origin.

## Coverage sensitivity

Across the multilingual series, minimums of 50, 60 and 70 complete cases retain 69, 65 and 58 of 90 comparisons, respectively. The corresponding follow-up counts are 10, 10 and 9 of 30. These retrospective screens do not apply to the separate Haiku pilots. [Thresholds](../thresholds.csv) · [Topic sensitivity](../topic_intervals.csv)
