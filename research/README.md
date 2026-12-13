# Exploratory studies of attribution, ratings and simulated choices

Studio Pronta · 13 December 2026 · Exploratory working papers, version 0.2

[Open for public review](../VISIBILITY.md) · 47,187 calls across two waves. The initial 30,000 calls and the 17,187 follow-up calls share scenarios. The earlier Haiku pilots are separate.

| Start with a question | What we measured |
|---|---|
| [Who wrote this passage?](papers/recognition.md) | Five possible sources, with and without abstention |
| [Would a human byline help?](papers/authorship.md) | Paired scores on identical passages |
| [Does a signature matter?](papers/provenance.md) | A reported verification status |
| [Whose recommendation carries more weight?](papers/influence.md) | A person and an AI expressing the same preference |
| [Which excerpt gets selected?](papers/position.md) | Physical order, letter labels and disclosure |

[All 44 questions](catalogue.md) · [Methods and codebook](METHODS.md) · [90 contrasts including diagnostics](results.csv) · [Checksums](SHA256SUMS)

The [coverage screen](robustness.csv) retains 65 exploratory comparisons and places 25 in the diagnostic appendix. The 60-complete-case threshold was selected after inspecting the original data. It does not establish statistical power. A floor flag means both observed means were zero.

Studio Pronta sells AI visibility services and has a commercial interest in this topic. The team used OpenAI Codex to prepare protocols, scripts, checks and draft text. Claude generated fictional materials and supplied judgments. No independent review, endorsement or replication is claimed. These records were assembled after data collection. The internal plans were not publicly preregistered.

To challenge a number, open a [method objection](https://github.com/StudioPronta/dot-research/issues/new?template=objection.yml) with the SP number, model, language, case and arm. To reproduce a finding on new material, [propose a replication](https://github.com/StudioPronta/dot-research/issues/new?template=replication.yml). Please report null results too.

## Sofia coding review

[Read the pre-unblinding amendment](sofia/README.md) for the 141-record blind review, including the category threshold, weighting and a synthetic check of prevalence sensitivity.

[Audit tables](sensitivity.md) · [Coverage by arm](coverage.csv) · [Stop reasons and tokens](data/stop_counts.csv) · [Catalogue history](catalogue-history.json)

The study register is versioned independently from community protocols. For SP objections, target_version refers to the register revision. Use the tested prompt language in the form. Keep the note language in the exchange record and use prompt_language for the tested language.

[SP-42 follow-up · 17,187 additional requests](followup/README.md) · [Sensitivity checks](review.md)

[Supplementary disclosure analysis](followup/README.md) · [Topic checks](topic_intervals.csv) · [Distribution status](../VISIBILITY.md)
