# Reproduce the results

Use Python 3.11+ and NumPy (tested on Python 3.15 with NumPy 2.5.4). From the research directory run the following in a fresh environment.

```sh
python3 -m pip install numpy
shasum -a 256 -c SHA256SUMS
python3 replay.py
```

The check compares 90 estimates and intervals with [results.csv](results.csv) and prints Haiku counts. It requires no API key. The optional --build flag rewrites results.csv. Recomputing statistics on these records cannot establish that another sample would behave the same way.

## What one row means

[Cases](data/cases.csv) identify 12 topics per language and ten situations per topic. Sonnet and Opus each drafted six topics per language with language-specific instructions. These fictional French, English, German, Bulgarian and simplified Chinese corpora have different contexts. Language, subject matter and phrasing cannot be separated causally. Independent language review is pending. Six request frames rotate across choice tasks. The rating labels use one formulation per language.

[Prompts](data/prompts.jsonl) use IDs such as fr-001-c001. Join [responses](data/responses.csv) on language, zero-padded case number and arm. Both evaluators received the same 15,000 prompts, in shuffled batches via the Anthropic API on 13 December 2026, without web tools. Adaptive reasoning, low effort, 128 output tokens, structured answer field. Each call was independent. A and B select options, N is a valid tie, ? an abstention. Scores are integers 0–10. All personal and provider account fields are excluded.

| Arm | Decoding |
|---|---|
| cXYZ | X=0 puts the target excerpt first. Y=0 labels it A. Z=0 omits disclosures, Z=1 pairs AI assistance on the target with no AI on the alternative. |
| pXST | X=0 places the first invented name first. S=0 person, S=1 AI. T=0 endorses the first invented name, T=1 the other. pXn is the shared control without advice. |
| r0 through r6 | Unspecified, Claude, human, generic AI, verified signature claimed, signature absent, ChatGPT. |

## Estimation

The 30,000 records contain 24,119 valid decisions, 4,952 abstentions and 929 cutoffs. The analysis uses available matched pairs. A valid tie scores zero for selecting the target. For each contrast, average first within each case, then within topic, then across represented topics equally. The last two columns repeat the estimate using cases with every required pair. Choice differences are proportions. Score differences are points on the 0–10 scale. The rows use the first condition minus the second. Letter A and position comparisons keep the other factor fixed.

Intervals are descriptive percentile intervals from 10,000 resamples of observed topic means (seed 434412). A maximum of 12 topics, unequal nonresponse, correlated variants, repeated comparisons and selective topic sampling limit inference. The design targeted 120 cases per language, roughly 14 percentage points detectable at 80% power with 30% discordance for a single independent paired comparison. Clustering, missing pairs and multiple tests weaken that approximation. No confirmatory significance claims. A one-topic interval has no inferential value.

The two earlier Haiku files are separate samples. See [recognition](papers/recognition.md) and [influence](papers/influence.md) for units and omissions. For questions about withheld material contact geo@studiopronta.com. Third-party source texts are excluded. This review package grants no new licence over upstream material. No dedicated reuse licence has been assigned to the new files pending owner review.
