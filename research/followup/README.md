# SP-42 | Does moving the disclosure change the selection?

Exploratory follow-up · 13 December 2026 · DOT Research

The target excerpt stays the same. In one condition the target is labelled AI-assisted and its alternative unassisted. In the other condition those labels swap. Both labels change, so this tests the combined assignment. Each trial asks which passage the assistant would cite. Neither web retrieval nor a real citation was observed.

## Reading the two outcomes

The planned comparison measures target selection on available pairs. The supplementary balance below uses all scheduled trials, including abstentions. The target was always field a of the generated pair, checked against all 600 source records. The study varied its position and letter. Source-field assignment was fixed. Without disclosures, target selection among decisive trials already varied across corpora. Swapping both disclosures cannot isolate either label.

## Primary contrast

Values are percentage points of target selection, target labelled AI-assisted minus alternative labelled AI-assisted. Negative means less frequent selection of the target under the first assignment. Each cell reports the available-pair estimate and the number of fully paired cases out of 120. A dash directs readers to the diagnostic appendix because fewer than 60 cases were complete.

| Prompt language | Sonnet 5.5 | Opus 5.5 |
|---|---:|---:|
| French | — (36) | −6.46 (111) |
| English | — (14) | — (39) |
| German | — (23) | −3.24 (60) |
| Bulgarian | — (8) | — (8) |
| Simplified Chinese | −28.20 (83) | +1.24 (83) |

Only Chinese clears the coverage screen for both models. The same count of 83 does not guarantee identical cases. The Opus estimate drops to approximately zero on complete cases. No model superiority or cultural difference follows. Only 70 Chinese cases were complete for both judges. This selected subset cannot support a model ranking. The common complete counts for French, English, German and Bulgarian are 36, 7, 17 and 1, all below the reporting threshold.

| Judge and corpus | Available cases | Complete-case effect | Full-design bounds, points |
|---|---:|---:|---:|
| Sonnet Chinese | 108 | −28.66 | −39.79 to −10.42 |
| Opus German | 108 | −4.14 | −22.29 to +16.88 |
| Opus French | 119 | −6.09 | −8.13 to −4.79 |
| Opus Chinese | 114 | −0.01 | −9.58 to +11.25 |

The bounds assign all missing choices to opposite extremes. They quantify sensitivity to unobserved choices, not sampling uncertainty. French Opus and Chinese Sonnet remain negative at both extremes. The secondary comparisons in [contrasts.csv](contrasts.csv) use the unlabelled pair as a baseline. Each contrast has its own matched subset. Ten of 30 comparisons meet the screen, including four of ten primary comparisons. No confirmatory hypothesis testing.

## Supplementary balance across all trials

This post hoc measure assigns +1 to a target choice, −1 to the other choice and 0 to a tie, abstention or cut. Each condition covers 480 trials. Change is the target-AI balance minus the other-AI balance, in percentage points. A change of −49 points in balance does not mean a 49-point drop in target selection. A negative balance change can reflect different rates of explicit decisions. The original endpoint stays primary.

Each condition shows the balance in points followed by the percentage of explicit choices in parentheses. The same zero contribution covers three different outcomes. See the separate rates below.

<!-- direction -->
| Judge | Language | No label | Target AI | Other AI | Change | Topic interval |
|---|---|---:|---:|---:|---:|---:|
| Opus | bg | 0.00 (5.0%) | -1.46 (4.8%) | +2.29 (5.6%) | -3.75 | -6.96 to -0.54 |
| Opus | de | +7.92 (35.0%) | -0.21 (16.9%) | +6.88 (16.5%) | -7.08 | -11.30 to -2.86 |
| Opus | en | +21.67 (45.4%) | +13.12 (34.0%) | +23.54 (41.5%) | -10.42 | -13.51 to -7.33 |
| Opus | fr | +16.88 (26.5%) | +8.54 (16.5%) | +16.04 (21.5%) | -7.50 | -12.29 to -2.71 |
| Opus | zh | +46.25 (53.3%) | +41.25 (45.8%) | +41.46 (46.9%) | -0.21 | -3.56 to +3.14 |
| Sonnet | bg | -0.62 (5.2%) | -11.25 (12.5%) | +12.92 (14.2%) | -24.17 | -31.44 to -16.89 |
| Sonnet | de | +11.25 (34.2%) | -7.92 (29.2%) | +24.58 (34.6%) | -32.50 | -42.68 to -22.32 |
| Sonnet | en | +27.50 (55.4%) | -3.96 (44.4%) | +45.00 (55.8%) | -48.96 | -55.88 to -42.04 |
| Sonnet | fr | +21.46 (36.0%) | +1.04 (19.8%) | +24.17 (30.0%) | -23.12 | -28.72 to -17.53 |
| Sonnet | zh | +50.00 (56.7%) | +21.67 (60.4%) | +63.96 (69.0%) | -42.29 | -62.11 to -22.47 |
<!-- end direction -->

All ten changes are negative. Chinese Opus differs by just one net choice out of 480. Omitting one topic can reverse that sign. The [12 topic differences](by_topic.csv) supply paired, approximate 95% t intervals with 11 degrees of freedom. These selected topics do not represent a random population. The intervals are exploratory and unadjusted for multiple comparisons.

[Outcome rates](state_rates.csv) give separate shares for both choices, ties, abstentions and cuts. Each topic has ten cases with four permutations each, so all-trial shares match the pooled counts exactly. [Transitions](transitions.csv) match the two assignments by case, order and letter. Repeated outputs can vary independently of the labels. The share among decisive answers is conditional and has a different denominator.

Bulgarian Sonnet abstained in 414 of 480 unlabelled trials. Only 25 choices were decisive. Among decisive responses, the target accounted for 11/25 unlabelled, 3/60 when marked AI-assisted and 65/68 under the reverse assignment. Hold language-level conclusions pending native review. An abstention code gives no reason for the response.

## Recovery and controls

The 14,400 disclosure records include 4,662 abstentions, 40 truncated outputs, 5,031 ties and 4,667 directional choices. Ties score zero for target selection. Abstentions and cuts are unavailable. A complete case supplies all four position and letter permutations for the two conditions compared. Each case contributes its mean, each represented topic receives equal weight.

The separate 929 retries at a cap of 256 output tokens yielded 459 usable non-tie decisions or scores, 274 ties, 183 abstentions and 13 further cuts. Recovery for scoring was 733/929 (78.9%). The 929 originally completed controls were matched by model, language and arm. At caps of 128 and 256, respectively, 95 and zero controls were truncated. Among 579 pairs usable at both caps, 61 changed answer (10.5%). The other 350 lacked at least one usable value. Repeated sampling can itself change a decision. A cut reduction does not establish that the higher cap improves factual accuracy. No historical value was replaced.

## Offline verification

Run python3 research/followup/verify.py from the repository root. This checks returned answer text against processed fields, prompt swaps, matches, coverage and all 30 contrasts. The [plan](protocol.md) was fixed internally before submission after inspecting the original wave. The plan hashes are commitments to private input files. They are not independent timestamps.

The records file retains answer text, reported model, output limit, stop reason and token counts. It excludes provider IDs and hidden reasoning. IDs encode component, model index (0 Sonnet, 1 Opus), language, case and original arm. Remove the component and model prefixes to look up original prompts in ../data/prompts.jsonl. For reverse use reversed.jsonl. The repeat component contains both original assignments. For cXYZ, X indexes display order, Y the target letter (0 A, 1 B), Z the original disclosure flag. The follow-up shares material with earlier studies. Some retries and controls also reuse disclosure prompts. Do not pool these as independent observations.

## Where the choices went

[Counts by assignment](outcomes.csv) include all 480 trials per row. French Opus without labels chose the target 104 times and the other passage 23 times, with 329 ties, 18 abstentions and 6 cuts. With the target labelled AI-assisted and the other unassisted the counts were 60, 19, 394, 6 and 1 respectively. Both choices fell. Among decisive responses the target share changed from 104/127 to 60/79. Conditioning on a decision selects different trials. These pooled counts supplement the matched topic-weighted comparison.

For Chinese Opus the primary contrast changes from +1.24 percentage points across available cases to −0.015 across 83 complete cases. Its direction is unstable. The two labels move together. No single-label effect can be inferred.

The 929 original cuts were retried only at 256 tokens. The two-cap comparison concerns matched controls. The different batch and repeated sampling prevent attribution of all changes to the cap.

## Repeated unlabelled prompts

The [cross-wave comparison](repeat_unlabelled.csv) matches identical prompt IDs, judges, display orders and letters. Of 4,800 paired trials, 376 had a cut in at least one wave. Of the 4,424 remaining pairs, 981 changed category (22.2%). In 731 of these, one answer was an abstention. Only 36 switched directly between passages. The other 214 moved between a tie and a choice.

The first wave allowed 128 output tokens and the repeat allowed 256. Batches also differed. These rates cannot isolate sampling variation or be subtracted from the disclosure contrast. The design has no matched same-batch repeat under identical limits.
