# Sofia • pre-unblinding amendment to SP-01

13 December 2026 · Proposed before inspecting the private review key or any reviewer scores. [Public v0.4 paper and data](https://github.com/StudioPronta/dot-research/tree/40d21e3bd31758aa1a26472e33aa9adffaf4f6d3/papers/sofia-attitudes) · [Review thread](https://github.com/StudioPronta/dot-research/pull/7)

The 480 public records have 430 named and 50 NONE first choices. Version 0.4 already specifies 141 blind records. We keep that draw and its published key commitment. A new 96-record sample would discard reviews of rare cases. The separate proposal for Fleiss’ kappa on spoken clips evaluates a different task.

| Stratum fixed before review | Population | Reviewed | Weight |
|---|---:|---:|---:|
| A · coded NONE | 50 | 50 | 1 |
| B · named with changed label or question followed by No or Не | 31 | 31 | 1 |
| C · other named | 399 | 60 | 6.65 |

Give the reviewer only the shuffled response sheet. No key, conditions, original codes or strata. Record the first affirmative Sofia restaurant verbatim, or NONE. Ignore withdrawn suggestions and city names alone. Flag multiple cities and spelling variants in notes. Do not silently redefine B. Text can reveal the prompt. Anyone who inspected the public labels should disclose that exposure and should not act as the blind reader.

**Decision rule.** Before joining labels, freeze all 141 entries and record the reviewer file SHA-256 separately. Require a two-sided 95% Wilson lower bound of at least 0.80 for agreement conditional on the 50 NONE records of the frozen sampling frame, subject to the verification below. With 50 cases that takes 46 agreements (lower limit 0.812). A failed screen triggers codebook review and fresh blinded validation. Passing only clears this category screen. Resolve name discrepancies and document their impact on rankings before any claim. A Wilson interval here describes a hypothetical repeated coding process, since all 50 finite-frame cases are included.

Publish raw and weighted binary matrices (reference rows, reviewer columns, absent first). Weight cells before computing rates. Overall agreement equals the sum over strata of population share times within-stratum agreement. Give each stratum’s Wilson interval. Report both row-conditional rates and symmetric positive and negative agreement, 2TP/(2TP+FP+FN) and 2TN/(2TN+FP+FN). Symmetric rates have dependent denominators. Use stratified paired resampling for those, weighted rates, exact trimmed name agreement among jointly named cases, AC1, PABAK and binary Cohen’s kappa. Report undefined draws. These 10,000 resamples describe sensitivity to the observed case mix, including A and B. They do not measure finite-population sampling error or variation across reviewers.

**Why direction matters.** With 90 named and 6 NONE, three disagreements always give 96.875% raw agreement. One disagreement on NONE and two on named give kappa 0.753 and AC1 0.964. Moving all three to NONE gives kappa 0.652. These are arithmetic examples only. No human agreement has been measured.

Run [agreement.py](agreement.py) with no arguments to reproduce synthetic checks. Only the custodian may run it privately with the verified key path, frozen review path review digest, private draw file and previously recorded draw digest, in that order. Never commit these inputs. Preserve the v0.4 key hash and report any mismatch. Report the sample kappa separately from the population-weighted estimate.

Method background: [Feinstein and Cicchetti, 1990](https://doi.org/10.1016/0895-4356(90)90158-L) and [Gwet, 2008](https://doi.org/10.1348/000711006X126600).

## Sampling frame discrepancy · hold

The public v0.4 file has 52 initial NONE labels and 50 final NONE labels. Of 480 records, 49 are NONE under both codings, three ceased to be NONE and one became NONE. The 46/50 rule cannot describe agreement on all initial NONE labels. The proposed denominator is the 50 final reference NONE records only if the original sampling record confirms that frame. No private scores have been used for this amendment.

Obtain the original draw independently of the reviewer answers. A custodian should export code,stratum for all 141 sampled codes from that draw and record its SHA-256 separately before joining. Never infer strata from weight, names or reviewer choices. If that record is unavailable, the frame differs or blinding was compromised, hold the decision and document a fresh plan. A digest computed today cannot establish earlier blinding.

Reviewer statement to complete privately after scoring, before opening the key. Record the date, whether you saw any reference labels, key or strata before completing the assessment, any material consulted, and which records may have been affected. Disclose uncertainty. Keep names and signatures private.

## Private reconstruction check · 13 December 2026

Using only the code and response-text columns of the original blank workbook, the custodian matched trimmed UTF-8 text hashes to the [v0.4 frame](https://github.com/StudioPronta/dot-research/blob/40d21e3bd31758aa1a26472e33aa9adffaf4f6d3/papers/sofia-attitudes/DOT-Sofia-480.jsonl). Source SHA-256: cb6b9f9204571a7df8ba1625ccc13a225796988268330c03423912b3d10d50ba.

The reconstruction used first_choice equal to NONE for A. For B it used the remaining records with initial_code different from first_choice or a question mark followed by optional whitespace and the word No or Не (case insensitive). All other records were C. This reproduces the published 50/31/399 frame and covers all A and B records, plus 60 C records. The 141 unique worksheet codes cover 139 distinct response texts. One identical text appears three times, all in A. Its source IDs cannot be ordered by text alone. The ambiguity does not affect the stratum.

Reconstructed private code,stratum CSV SHA-256 (UTF-8, LF): 73166e45e886eff669caf2896d181463443cdf45566815173c5ee563894f0f88. This is a retrospective check of membership. It does not certify the original randomisation, a prior timestamp or reviewer independence. The decision remains on hold pending custodian verification of the private join after review freeze. Do not send this supplement to the reviewer during scoring.
