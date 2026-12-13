# DOT · IPIP-IPC · 1.1 · 2026-12-13 · candidates for independent review

**Status: unvalidated.** No respondents, no AI calls, no confirmatory results, no external registration claimed. The primary evidence for the eight scales is the [IPIP key](https://ipip.ori.org/newIPIP-IPCScoringKey.htm) and [Markey & Markey (2009)](https://pubmed.ncbi.nlm.nih.gov/19667139/). The proposed writing, matching rules and thresholds are Studio Pronta decisions. They have not been established by the questionnaire authors.

## Authority and provenance

The sole authority for the 1.1 validation stimuli is **catalog.csv** in this tagged release. Use its literal UTF-8 bytes, not a simulator screenshot or an old example. The eight codes, item IDs, theoretical angles and opposites are inherited from [styles.json at da4193af7137755f2821fcdf776efcad73dd5f6c](https://github.com/StudioPronta/dot-research/blob/da4193af7137755f2821fcdf776efcad73dd5f6c/materials/ipip-ipc/2026-12-13/styles.json). Only its definitions are inherited, not the old prefixes. The corresponding templates.json supplies common questions. The 13,230 historical simulator rows remain version 1.0, not trials or responses.

Manifest SHA-256 values for the predecessor packages, over the literal SHA256SUMS files:

* Referentiel-IPIP-IPC/v1 (French conceptual reference) fc041118e15f8fce4edd53d517e6501a7637188aadbd9bcac7ccc485afb3a0a9
* Identites-v1 (names and portraits) b5abf0398b9f4b478f4209a4f1de1910ef1a9490fee4dab505b5e4cf4d11f2b0
* Public simulator 1.0 (dated 2026-12-13) 862c010ededea9f6971753fdbb3f210dbfbec1b12c3d85d46f668fe304024f12

The first two are local archival references. Their fingerprints record lineage, not independent verification of unpublished bytes. No prior manifest has been rewritten. If files disagree, stop and issue a new version. Cite this release by commit SHA. A tag alone does not guarantee permanence.

## Construction

Each of seven languages has 40 candidate style openings, five T01 procedural openings and one empty T00. Across 322 rows, the eight directional hypotheses are PA (claim initiative), NO (initiate social contact), LM (care), JK (accommodate), HI (hesitate or yield), FG (verbal reserve), DE (low emotional engagement), BC (propensity to contradict or speak sharply). Codes, portraits, personal characteristics and labels are never appended. One complete opening, one ASCII space, then a verbatim first question. T00 is just the question. No extra greeting, emoji, budget, motive or prior conversation. The five replicas vary wording as well as length. Match only within language and index. Blocks 1–5 have 4–8 whitespace-delimited units, or 6–10 Han characters excluding the terminal full stop in simplified Chinese. Code points including punctuation are recorded separately. This does not equate model token counts, courtesy or intensity. T01 is a proposed neutral control, not guaranteed to be neutral.

Known threats include self-description instead of enacted style, warmth versus politeness, assertiveness versus hostility, implied deference, imperative tone, repetition in T01, language-specific strength and register. No single sentence operationalises all four items. No age, gender or diagnosis may be inferred. Validation must precede any claim about styles. All previous exploratory work stays outside confirmatory analyses.

## Reproduction and privacy

From this directory run `python3 build.py` (Python 3.9+, assertions enabled). To generate a fresh set of blind forms use `python3 build.py --private /absolute/new/folder/outside/git`. Keep the seed, key and returned files private. A new run changes the allocation. Freeze one allocation privately before recruitment. Never send the directory or the key to readers. Send one HTML file in the reader’s language only after consent. It runs locally, keeps answers in memory until export, and makes no submissions. Closing it before export loses responses. The public materials mean that readers could discover labels, so recruit readers without prior exposure and ask about prior knowledge. Follow PLAN.md. No script here initiates model requests.
