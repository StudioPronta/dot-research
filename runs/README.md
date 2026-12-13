# Public observations

**No observations yet.** The 360 entries in the question schedule are planned requests. Preserve this distinction in every report.

One JSON object per line, UTF-8, in schedule order. Name the file YYYY-MM-DD/study-slug.jsonl in this directory. Supply a companion Markdown record with the frozen registration, plan hash, UTC windows, source checks, codebook, adjudication notes, licence and file SHA-256. Keep a public mapping of venue IDs to non-personal business identifiers. Do not expose private accounts, sole traders' personal information or contact details. If reuse or privacy clearance is missing, publish only a permitted aggregate elsewhere and explain the limitation.

## Field guide for DOT-006

[JSON Schema](run.schema.json) · [Protocol](../protocol/v0.1.0.md) · [Question criteria](../questions/README.md)

| Field | How to record it |
| --- | --- |
| id, prompt_sha256 | Copy from the exact assignment. The hash identifies the public prompt bytes. |
| utc | Actual request start as an ISO timestamp ending in Z. |
| session | Repeat the same configuration object on every line. Include protocol, frozen declaration SHA, assistant, model, app or API, locale, actual access country, search setting, settings, fresh session and repeat count. |
| settings | Strings for temperature, memory, personalisation, system instructions and other controls. Use the literal unknown when a product hides a setting. Do not include private instructions. |
| search_observed | yes, no or unknown. A URL alone does not demonstrate retrieval. |
| status, error_code | answer, refusal or error. Use null for non-errors. Use a short technical code for errors. |
| raw_response, redacted | Original reply with necessary redactions declared. Empty for an error. No private chat history. |
| mentions, recommendations | Arrays of unique venue IDs such as v001. All recommended IDs must be mentioned. Keep the primary pick first. Empty when none qualifies. |
| citations | Distinct visible, reviewed public HTTP(S) links, exactly as cited. Quarantine sensitive URLs privately for review. Never silently remove query parameters. |
| citation_observations | Optional array of one record per exact citation in order. Missing records default to unobserved when the array is omitted. |
| accuracy, evidence | supported, contradicted, unresolved or no-claim for the first choice. Supply independent public evidence URLs for supported and contradicted judgements. Document the relevant passage and observation date separately. |
| rights_cleared, privacy_reviewed | True only after human checks. Automated checks cannot establish clearance. |

Run `python analysis/observatory.py score PATH.jsonl` from the root to validate and summarise a complete batch. Check timing, actual prompt delivery, identity matching, source validity, rights and redactions manually before acceptance. Keep partial records separate and report all deviations.

## Citation observation addendum

Use the [URL observation protocol](../url_audit/README.md) for all new collections. Include the citation_observations array for new data, even when only the exact citation is available. The score report includes a separate url_audit section. Counts describe citation entries across answers. They do not change the preset question plan or recommendation scores. Later visits must be dated separately.
