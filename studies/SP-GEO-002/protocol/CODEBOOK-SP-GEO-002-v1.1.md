# Codebook — SP-GEO-002 v1.1
Applies to PECO-SP-GEO-002-v1.1. Unit of analysis: the conversation (all user turns read together), counted once.

## Coders and settings (all recorded per row)
AI coder 1: qwen3:8b, open weights, local Ollama, model digest stored in coding/ollama-tags-at-start.json, temperature 0, seed 20261215, thinking off, JSON output. Deterministic on the same machine and build.
AI coder 2: Mistral API, alias "mistral-medium-latest" (the API returns no dated version: exact model not provable), temperature 0, random_seed 20261215, JSON output. Not guaranteed deterministic.
Prompt: identical for both, stored verbatim in code_sp_geo_002.py and hashed.
Human coder: at least one, blind to the AI labels when coding samples H1 and H2.

## Step 1 — Eligibility
LOCAL: the user asks the assistant to find, recommend, compare or locate a physical business or service provider that the user could visit or call, in a specific place (named or implied "near me").
NOT_LOCAL: anything else.
UNSURE: allowed, counted, resolved by the human coder.
REFUSED / PARSE_ERROR: recorded as such, never silently recoded.
Boundary rules with examples:
- "Which pharmacies near the station are open now?" → LOCAL (finding among businesses; hours are a condition).
- "What time does the Louvre close today?" → NOT_LOCAL (one already-chosen place, lookup only).
- "Is Café X in Lyon good for a business lunch, or is there something better nearby?" → LOCAL (comparison with alternatives).
- "Write a review for my restaurant" / "How do I open a bakery?" → NOT_LOCAL.
Rule: if the user is choosing between places, LOCAL; if the place is already chosen and only a fact about it is asked, NOT_LOCAL.

## Step 2 — Only for LOCAL
SECTOR: FOOD_SERVICE · HEALTH · FOOD_RETAIL · OTHER (name it).
FORMAT: KEYWORD (no full sentence or question) · SENTENCE (at least one full sentence or question). Conditions are NOT considered here.
CONDITIONS: multi-label, 0 to n, from the PECO list. Each condition is coded as a separate binary variable.
LANGUAGE: ISO 639-1. QUOTE: at most 15 words (Search Arena only).

## Samples (seed 20261215, frozen in echantillons-sp-geo-002.json and its v1.1 addendum)
A all 85 filter candidates · B 300 random uncaught "Recommendation" conversations · C 1 000 random conversations (A, B, C overlap: 1 365 unique conversations coded).
H1 recall reference: 150 random conversations from the 2 563 uncaught "Recommendation" pool, human-coded; plus sample C human-coded for LOCAL prevalence. Recall = LOCAL found by the filter / LOCAL in the human reference.
H2 false-agreement check: random 20 % of conversations where both AI coders agree, plus every disagreement and every UNSURE, human-coded blind.

## Agreement statistics (GRRAS, Kottner et al. 2011)
Reported pairwise: Qwen–Mistral, Qwen–human, Mistral–human. Eligibility and FORMAT: raw %, Cohen's kappa, Gwet's AC1. CONDITIONS: kappa and AC1 per binary condition, plus Krippendorff's alpha. False-agreement rate from H2.

## Amendment log
v1.1 (15 Dec 2026), after an internal review by Michael Philippe with Perplexity (not independent): wording split into FORMAT and CONDITIONS; boundary examples and arbitration rule added; recall reference changed to human coding (H1); false-agreement sample added (H2); pairwise and per-label agreement fixed; model versions and settings recorded. Eligibility definition unchanged, so the eligibility coding already done under v1.0 stays valid; step 2 is re-run for LOCAL cases under v1.1.
