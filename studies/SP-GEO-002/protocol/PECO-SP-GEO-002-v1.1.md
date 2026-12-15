# PECO statement — SP-GEO-002 v1.1
Study: How people ask a web-connected AI to find a local business
Owner: Studio Pronta Lab · v1.0 locked 15 Dec 2026 04:40 · v1.1 locked 15 Dec 2026 (amendment log below) · Licence: CC BY-SA 4.0
Master language: English. Other language versions are written natively and are not authoritative.

## What PECO is
PECO frames a research question before any data is collected, so that every later choice (corpus, filter, coding, statistics) can be checked against it. It is the observational form of PICO, the standard question framework of evidence-based medicine. In PECO the "I" (intervention) becomes "E" (exposure), because an observational study changes nothing for anyone; it only records what already happens. Reference: Morgan RL, Whaley P, Thayer KA, Schünemann HJ. Identifying the PECO: a framework for formulating good questions to explore the association of environmental and other exposures with health outcomes. Environment International 2018;121:1027-1031.

SP-GEO rule: every Studio Pronta study opens with a locked PECO. No data is extracted, bought or coded before the PECO is hashed. Any later change is a new version with a dated amendment log, made before the affected outcomes are looked at.

## The four letters

**P — Population.** Who or what is studied.
Primary population: conversations in which a person asks a web-connected AI assistant to find a local business in food service, health or food retail, collected in 2025 (Search Arena 24k). Unit of analysis: the conversation (all user turns read together); one conversation counts once.
Sector choice rests on dated surveys: Yext 2026 (food service first, 52 %), SOCi 2026 (health 21 % and grocery 19 % of AI-first journeys).

**E — Exposure.** The characteristics whose variation is observed. Two separate variables, never merged:
E1 FORMAT: KEYWORD (no full sentence) or SENTENCE (at least one full sentence or question).
E2 CONDITIONS: the constraints stated, 0 to n, multi-label (price, distance or area, opening hours, accessibility, language spoken, group or children, diet or allergy, reviews or rating, ambience, specialty or service, booking or availability, other).
FORMAT and CONDITIONS are crossed into four cells: keyword without condition, keyword with condition, sentence without condition, sentence with condition.

**C — Comparison.**
C1 Languages: within Search Arena, only languages with at least 30 LOCAL conversations are compared. Bulgarian, French and any language below that threshold are excluded from C1 in this study and will be answered by a separate native-language panel study (SP-GEO-003), pre-announced here.
C2 Sectors.
C3 Corpora (external, descriptive comparison): Search Arena 2025 against WildChat-1M and LMSYS-Chat-1M 2023-2024. The corpora differ in period, platform, user population, collection method, language mix and web-search availability. These differences cannot be separated in this design. No causal statement (for example "web search changes how people ask") will be made from C3.

**O — Outcomes.** Defined before data.
O1 distribution of FORMAT · O2 frequency of each CONDITION, and the number of conditions per request · O3 the FORMAT × CONDITIONS cross-table · O4 share of LOCAL conversations among all conversations (random sample) · O5 filter precision and recall, recall measured against human coding (see codebook). Each estimate with a 95 % Wilson confidence interval.

## Research question
In 2025 conversations with web-connected AI assistants, how often do people ask for a local business, in what format, with which stated conditions, and does this differ by sector and, where data allow, by language?

## Known limits at lock time
Search Arena users skew towards advanced users. Search Arena prompts are CC BY 4.0; LMSYS texts are never quoted. Studio Pronta sells GEO services: conflict of interest declared.

## Amendment log
v1.1 (15 Dec 2026), after a methodological review by Michael Philippe (Studio Pronta) with the AI assistant Perplexity, the same day (internal review, not independent), and before any outcome beyond the eligibility counts was looked at (Mistral eligibility counts were seen: 65 LOCAL, 1 297 NOT_LOCAL, 3 UNSURE of 1 365; no wording or condition result was read):
1. Exposure split into FORMAT and CONDITIONS. In v1.0, "CONVERSATIONAL" included "at least one stated condition", which made O1 and O2 dependent.
2. C3 renamed from a period comparison to a corpus comparison; causal reading excluded.
3. Unit of analysis fixed: the conversation.
4. C1 pre-specified: threshold of 30 LOCAL per language; Bulgarian and French moved to a separate panel study.
5. Population period aligned with the primary corpus (2025); 2023-2024 is an external comparison only.
6. Recall reference changed from the dataset's "Recommendation" label to human coding (see codebook v1.1).
