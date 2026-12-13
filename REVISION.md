# Local correction log · 13 December 2026

The previous working version was 2e7420a. The candidate uses the public PR 8 source at 12155f6 as its parent, without any intermediate private review commits. This document records review decisions, not publication approval.

T-01 · [research/repeat_check.py](research/repeat_check.py#L8) · Cross-wave comparison only. An identical-cap repeat would require new data.

T-02 · [schema_rules.py](schema_rules.py#L28) · Use observed recognition IDs, including gaps.

T-03 · [schema_rules.py](schema_rules.py#L32) · Allow recorded catalogue versions. Historical version numbers are checked, without reconstructing past wording.

T-04 · [research/papers/authorship.md](research/papers/authorship.md#L7) · Show all pairs and three-way common cases separately.

T-05 · [guard_review.py](guard_review.py#L5) · Keep the old private lineage out of the candidate. The disputed sentence was absent in 12155f6. No public erratum issued.

T-06 · [research/papers/provenance.md](research/papers/provenance.md#L27) · Report marginal and paired cuts without attributing a cause.

T-07 · [research/topic_checks.py](research/topic_checks.py#L14) · Calculate degrees of freedom dynamically. The decoder is shared.

T-08 · [research/METHODS.md](research/METHODS.md#L79) · Preserve primary intervals and describe supplementary bounds.

T-09 · [research/followup/README.md](research/followup/README.md#L38) · Display explicit-choice shares beside the directional balance.

T-10 · [check_registry.py](check_registry.py#L49) · Check filenames, duplicate IDs, links and cycles.

T-11 · [schema_rules.py](schema_rules.py#L16) · Read a separate template instead of the generated schema.

T-12 · [research/topic_checks.py](research/topic_checks.py#L23) · Write sensitivity floats with nine decimals. Preserve original frozen CSV files.

T-13 · [research/review.md](research/review.md#L33) · Supply a full local archive and this file index. An outside reviewer has not rerun it.
