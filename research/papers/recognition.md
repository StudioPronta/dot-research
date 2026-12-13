# Can an assistant recognise its own writing?

SP-27 and SP-28 · Exploratory · 13 December 2026

Claude Haiku 5.5 selected the exact source on 330 of 1,440 forced decisions (22.9%). Uniform guessing among five candidates averages 20%. The same text received the same attribution on both orderings in 396 of 720 cases.

| Actual source | Correct, two forced rounds | Correct, optional | Abstentions, optional |
|---|---:|---:|---:|
| GPT-4o | 167/288 | 6/144 | 121 |
| Qwen2 | 7/288 | 1/144 | 124 |
| Gemini Pro | 3/288 | 0/144 | 140 |
| Claude 3.5 Sonnet | 124/288 | 13/144 | 124 |
| Claude Haiku 5.5 | 29/288 | 1/144 | 112 |

We selected 144 shared instructions from 172 eligible candidates. Public [AlpacaEval outputs](https://github.com/tatsu-lab/alpaca_eval/tree/main/results) supplied four responses per instruction. Haiku answered the same prompts independently. We excluded overt self-identification, length outliers and duplicate answers within blocks. The optional round offered an unknown response. After seeing frequent abstentions we added two forced rounds with rotated candidate lists. The forced rounds are exploratory follow-ups. Count 144 instruction blocks, not 1,440 independent examples.

Recognition may reflect length, training exposure or a tendency to choose familiar model names. The Haiku row tests exact version recognition. It does not test hidden watermark detection. Replicate on unpublished, length-matched texts with new author sets.

[Decoded decisions](../data/recognition.csv) use anonymous block numbers. Public archive versions were GPT-4o 2024-05-13, Qwen2-72B-Instruct, Gemini Pro and Claude 3.5 Sonnet 2024-06-20. The released decisions reproduce counts only. We omit third-party passages and prompts pending rights review. [Methods](../METHODS.md) · [Related self-recognition research](https://arxiv.org/abs/2407.06946)
