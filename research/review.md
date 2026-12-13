# Sensitivity checks after external AI feedback

These post hoc checks use the frozen inputs of 818b462. They do not constitute independent replication. The AI reviewers received a text extract without the large response files. No reviewer score is a measure of validity.

[Coverage thresholds](thresholds.csv) retain 69, 65 and 58 of 90 original comparisons at 50, 60 and 70 complete cases. The screen counts complete cases while the primary estimate uses available matched pairs. Inspect both estimates in [results](results.csv) and [follow-up contrasts](followup/contrasts.csv). A reversal means opposite nonzero signs. These are exploratory comparisons without multiplicity adjustment. Do not rank findings by whether an interval excludes zero.

[Rating differences](paired_ratings.csv) average paired differences within topics and give each observed topic equal weight. Pair uses both scores. All_three additionally requires r1 (Claude), r3 (generic AI) and r6 (ChatGPT). Both_judges requires the same pair from each judge. The r2 label is human. Omission columns show the range after dropping one observed topic at a time. This checks sensitivity to topic choice. It cannot establish interval coverage with only 12 topics per corpus. Missing cases can differ by label. See [arm counts](coverage.csv).

[Disclosure counts](followup/outcomes.csv) distinguish target, other, tie, abstention and output cut. Decisive share excludes the last three categories. Bulgarian Sonnet had only eight complete cases for the primary reversal. Check native prompt interpretation before generalising. SP-27 and SP-28 use the separate [attribution data](data/recognition.csv) and have no multilingual contrast key.

## Public review and remaining limits

This analysis is open for public review. Internal notes, reviewer keys and private participant data stay outside the public package. Rights, consent and audio governance remain open. The Sofia review remains on hold. Do not change its decision rule after inspecting scores. Independent human review, new models, native wording checks and an experiment varying each label separately require separate work. Prespecify future thresholds and primary outcomes before collection.

## Second revision · 13 December 2026

The original analysis and follow-up are retained. The revisions follow local commits 818b462 and 275407c. Version history records editing times, without establishing an independent timestamp. The reviewers read extracts. They did not execute the full archive.

| Review | Response | Remaining limit |
|---|---|---|
| R-01, R-11 | [Secondary balance and five outcome rates](followup/README.md) with topic sensitivity | Post hoc outcome |
| R-02 | Field a was the target in all 600 cases | Fixed designation |
| R-03 | Coverage screens in each paper and SP-43 reversal shown | Retrospective cutoffs |
| R-04, R-05 | [Three-label table](papers/authorship.md) and [response counts](rating_availability.csv) | Differential abstention can select cases. Its cause is unknown |
| R-06 | [Visibility record](../VISIBILITY.md) and exclusion of local notes | Older local history still contains notes |
| R-07 | Separate baseline and calculation checks | No external replication |
| R-08 | Catalogue-driven validation, dates, versions, arms, blocks and exchange checks | Synthetic examples tested. No submitted exchange records found |
| R-09 | Bulgarian rates flagged for native review | No new language experiment |
| R-10 | Common-case counts only | No ranking from selected cases |
| R-12 | Chronology and limitations recorded | Independent human reading pending |
| R-13 | SP-32 bounds, cost assumptions, dependencies and UTF-8 handling | No billing verification |

## Follow-up to the 2e7420a review

The study is still exploratory. No additional collection occurred. The new comparison uses existing unlabelled trials under different output limits. The detailed change index is in [the revision log](../REVISION.md).
