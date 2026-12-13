# Reproduce the results

The numerical replay used Python 3.15 and NumPy 2.5.4. The registry checks ran separately with jsonschema 4.26.0 and PyYAML 6.0.3. From the research directory run the following in a fresh environment.

```sh
python3 -m pip install -r requirements.lock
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

The 30,000 records contain 24,119 valid decisions, 4,952 abstentions and 929 cutoffs. The analysis uses available matched pairs. A valid tie scores zero for selecting the target. For each contrast, average first within each case, then within topic, then across represented topics equally. The complete_cases and complete_difference columns repeat the estimate using cases with every required pair. Choice differences are proportions. Score differences are points on the 0–10 scale. The rows use the first condition minus the second. Letter A and position comparisons keep the other factor fixed.

Intervals are descriptive percentile intervals from 10,000 resamples of observed topic means (separate NumPy generators seeded with the full SHA-256 digest of model|language|contrast, UTF-8, unsigned big-endian). Revision 2 changes bootstrap draws only. The original seed 434412 and intervals are preserved at commit 12155f6a89757d87d631faa2714ae55dd6e589a4. A maximum of 12 topics, unequal nonresponse, correlated variants, repeated comparisons and selective topic sampling limit inference. The design targeted 120 cases per language, roughly 14 percentage points detectable at 80% power with 30% discordance for a single independent paired comparison. Clustering, missing pairs and multiple tests weaken that approximation. No confirmatory significance claims. A one-topic interval has no inferential value.

The two earlier Haiku files are separate samples. See [recognition](papers/recognition.md) and [influence](papers/influence.md) for units and omissions. For questions about withheld material contact geo@studiopronta.com. Third-party source texts are excluded. This review package grants no new licence over upstream material. No dedicated reuse licence has been assigned to the new files pending owner review.

## Audit supplement

Run `python3 audit_tables.py` from research/ to regenerate [coverage](coverage.csv) and [sensitivity](sensitivity.md). This separate calculation checks matched rating contrasts 29b and 31 against results.csv. Replay checks consistency with a stored output. Neither procedure authenticates the original API responses. The checksum list is unsigned.

Private batch records show 903 Opus and 26 Sonnet max_tokens stops in 15,000 requests per model. The same 128-token cap led to unequal missingness. Comparisons among retained responses cannot isolate a model effect. No missing output was silently replaced. The public CSV remains a processed extract.

[Stop reasons and token counts](data/stop_counts.csv) retain the model string reported by the provider. No separate system message was supplied. No per-response timestamp or more precise model revision appears in these result objects. The custodian can run `python3 verify_batches.py PRIVATE_BATCH_DIRECTORY` offline to cross-check every prompt, model, reply and stop against the processed export. The optional --metadata switch rebuilds the counts. Private IDs and provider files remain outside this package.

The sp_id field links each contrast to its catalogue entry. SP-29 covers both r1 versus r0 and r1 versus r6. The latter is a suitability rating and does not resolve SP-30 on perceived correctness. See [catalogue revision history](catalogue-history.json).

## Release checks

Run `python3 check_claims.py` from research/ to match the five paper tables to results.csv and the Haiku records, verify their frozen paper_values.json snapshot, check SP links and compare all stop records. Prose still requires editorial review. Only refresh the snapshot with --snapshot after deliberately reviewing table changes. Run `python3 sofia/test_synthetic.py` on fabricated inputs. From the repository root, `python3 check_registry.py` uses jsonschema and PyYAML to validate the catalogue, manifest, five protocols and example objections. The checks do not prove independent replication.

## Follow-up design considered before submission

SP-42 used two disclosure conditions. To test the reverse assignment, start from the same 120 pairs in each of five languages. Cross both excerpt orders with both A/B assignments. The new condition declares no AI assistance on the target and AI assistance on the alternative. Verify native wording before data collection. One added condition requires 4,800 calls across two models. A contemporaneous three-condition run requires 14,400 calls. Use the same settings across all three conditions, shuffle within language and model, and hold the excerpts fixed. Report abstention, ties, cuts and target choices separately. Compare the two opposing disclosures within each case and then topic. A joint swap still cannot estimate each label separately.

For the 929 truncated calls, retain all original records. Any rerun with a higher cap is a separate sensitivity series. Link it to the original request, store its own stop reason and model string, and compare with a sample of originally complete requests at both caps. Replacing just the failed rows would mix protocols. No rerun or minimum-coverage rule was registered before the first series.

## Second calculation and follow-up status

Run `python3 independent_check.py` to check the 90 original point estimates, sample sizes, pair counts, complete-case results and missing-data bounds using rational arithmetic and topic IDs from cases.csv. This implementation uses the same processed records. It does not validate bootstrap uncertainty independently. The [appendix](robustness.csv) reports conservative bounds over scheduled comparisons, in raw score or proportion units. Repeated observations of a shared control can make these bounds loose. The threshold is retrospective for the original series and fixed before the new run.

On 13 December 2026 the team submitted 14,400 disclosure trials, 929 retries and 1,858 matched control requests. [The follow-up analysis](analyse_followup.py) runs on the private batch folder after all ten files arrive. Use --test for synthetic data only. Model index 0 denotes Sonnet and 1 denotes Opus. A tie counts as zero, an abstention is unavailable. The same item may recur across components. The estimates remain separate from results.csv. See the [separate follow-up report](followup/README.md) for the returned records and offline checks.

## Offline review checks

From research/ run python3 replay.py, python3 audit_tables.py, python3 independent_check.py, python3 check_claims.py, python3 followup/verify.py and python3 review_checks.py. The last command checks the [additional tables](review.md) without rewriting them. Use --write on review_checks.py to regenerate. The repository-level check_registry.py requires PyYAML and jsonschema with Draft 2020-12 support. analyse_followup.py and verify_batches.py require private inputs and are outside the portable checks. Checksums detect file changes only. They are unsigned.

The original 128-token cap led to unequal exclusions. Complete-case filtering cannot remove selective abstention. The follow-up used a distinct batch. Interpret each corpus separately. Topic, language, drafting model and phrasing vary together. Neither the rating scales nor the choice instructions have been validated as equivalent across languages.

## Supplementary analysis after the second review

Run python3 topic_checks.py, python3 render_review.py and python3 check_baseline.py from research/ after the original checks. The first two support --write for explicit rebuilding. Normal verification reads the checked-in supplementary tables. The frozen hashes in review_baseline.json come from commit 275407c. A legitimate change requires a documented reason, the previous and proposed hashes, a fresh calculation and review of the diff before replacing the baseline. Generation never updates it.

[Topic intervals](topic_intervals.csv) use available matched pairs within cases, then equal case means within each represented topic. The estimate is the mean of topic means. Units match results.csv and followup/contrasts.csv. The approximate 95% Student interval uses the sample standard deviation of topic means divided by the square root of the number of topics, with degrees of freedom equal to that number minus one. Omission limits drop each topic once. Fewer than two topics leaves uncertainty fields blank. The model assumes exchangeable independent topic means. Deliberate topic selection, shared texts, small samples, multiple comparisons and nonresponse limit interpretation. These intervals describe sensitivity, without replacing the original bootstrap or resolving selection bias.

The supplementary SP-42 contrast uses all planned responses. Average the four orders within case, then ten cases per topic and twelve topics per language. The same procedure applies separately to the five response states. Conditional target shares among decisive trials use pooled counts and are labelled separately. Changes in answer frequency can alter the balance even without a preference change. The 600 source records were checked against the unlabelled c000 prompts. In every case the target came from field a. Future designs should randomise target assignment before collection and vary the two labels independently.

The case files identify the drafting model. No private Sofia response, unblinding key or raw job identifier is required for these checks. All additions were made after collection. The follow-up protocol appears verbatim below a public status note to preserve its original date and endpoint.

The rating-state analysis pairs all 120 cases within each judge and corpus for each of six contrasts. Its three state indicators sum to one per trial. Each state change is averaged within topic and then across topics. Intervals are marginal and unadjusted. This analysis does not assume missing scores are random. No prompt manipulation isolated a possible personal-name interpretation of Claude.

## Revision after 2e7420a

The original bootstrap remains the reference for the original 90 comparisons. The Student intervals are supplementary sensitivity checks. The new directional balance reports only a topic-based Student interval. SciPy supplies the quantile for the observed degrees of freedom. For individual state shares the displayed interval is intersected with [0,1]. This enforces the parameter range without repairing small-sample coverage. An observed constant share can produce a degenerate interval. The sensitivity code shares the decoder in independent_check.py and cannot independently validate that decoder.

Run python3 repeat_check.py for the descriptive comparison of unchanged unlabelled prompts across batches. Codes A, B, N and ? are separate outcomes. A cut in either wave excludes the pair. All rates in repeat_unlabelled.csv use the remaining pairs. No new requests were submitted.
