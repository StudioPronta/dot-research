# Sofia • pre-unblinding amendment to SP-01

13 December 2026 · Proposed before inspecting the private review key or any reviewer scores. [Public v0.4 paper and data](https://github.com/StudioPronta/dot-research/tree/40d21e3bd31758aa1a26472e33aa9adffaf4f6d3/papers/sofia-attitudes) · [Review thread](https://github.com/StudioPronta/dot-research/pull/7)

The 480 public records have 430 named and 50 NONE first choices. Version 0.4 already specifies 141 blind records. We keep that draw and its published key commitment. A new 96-record sample would discard reviews of rare cases. The separate proposal for Fleiss’ kappa on spoken clips evaluates a different task.

| Stratum fixed before review | Population | Reviewed | Weight |
|---|---:|---:|---:|
| A · coded NONE | 50 | 50 | 1 |
| B · named with changed label or question followed by No or Не | 31 | 31 | 1 |
| C · other named | 399 | 60 | 6.65 |

Give the reviewer only the shuffled response sheet. No key, conditions, original codes or strata. Record the first affirmative Sofia restaurant verbatim, or NONE. Ignore withdrawn suggestions and city names alone. Flag multiple cities and spelling variants in notes. Do not silently redefine B. Text can reveal the prompt. Anyone who inspected the public labels should disclose that exposure and should not act as the blind reader.

**Decision rule.** Before joining labels, freeze all 141 entries and record the reviewer file SHA-256 separately. Require a two-sided 95% Wilson lower bound of at least 0.80 for agreement conditional on original NONE. With 50 cases that takes 46 agreements (lower limit 0.812). A failed screen triggers codebook review and fresh blinded validation. Passing only clears this category screen. Resolve name discrepancies and document their impact on rankings before any claim. A Wilson interval here describes a hypothetical repeated coding process, since all 50 finite-frame cases are included.

Publish raw and weighted binary matrices (original rows, reviewer columns, absent first). Weight cells before computing rates. Overall agreement equals the sum over strata of population share times within-stratum agreement. Give each stratum’s Wilson interval. Report both row-conditional rates and symmetric positive and negative agreement, 2TP/(2TP+FP+FN) and 2TN/(2TN+FP+FN). Symmetric rates have dependent denominators. Use stratified paired resampling for those, weighted rates, exact trimmed name agreement among jointly named cases, AC1, PABAK and binary Cohen’s kappa. Report undefined draws. These 10,000 resamples describe sensitivity to the observed case mix, including A and B. They do not measure finite-population sampling error or variation across reviewers.

**Why direction matters.** With 90 named and 6 NONE, three disagreements always give 96.875% raw agreement. One disagreement on NONE and two on named give kappa 0.753 and AC1 0.964. Moving all three to NONE gives kappa 0.652. These are arithmetic examples only. No human agreement has been measured.

Run [agreement.py](agreement.py) with no arguments to reproduce synthetic checks. Only the custodian may run it privately with the verified key path, frozen review path and previously recorded review digest, in that order. Never commit either file. Preserve the v0.4 key hash and report any mismatch. Report the sample kappa separately from the population-weighted estimate.

Method background: [Feinstein and Cicchetti, 1990](https://doi.org/10.1016/0895-4356(90)90158-L) and [Gwet, 2008](https://doi.org/10.1348/000711006X126600).
