# Codebook — SP-GEO-002 v1.0 (to be locked before any coding)
Applies to: PECO-SP-GEO-002-v1.0. Unit of analysis: the user turns of one conversation, read together. Coders: two AI coders (Gemini 3.6-flash, Mistral medium) working blind to each other, then one human coder on a random 20 % plus every disagreement. Reporting of agreement follows GRRAS (Kottner et al., J Clin Epidemiol 2011).

## Step 1 — Eligibility (one label)
- LOCAL: the user asks the assistant to find, recommend, compare or locate a physical business or service provider that the user could visit or call in a specific place (named or implied "near me").
- NOT_LOCAL: anything else, including online products, recipes, general health advice, business plans, fiction, translation, or a question about one already-chosen business (address only, opening hours only).
- UNSURE: allowed; counted and reported, then resolved by the human coder.
Refusals by a coder are recorded as REFUSED, never recoded silently.

## Step 2 — Only for LOCAL
S Sector: FOOD_SERVICE · HEALTH · FOOD_RETAIL · OTHER (name it).
E Wording (exposure):
- KEYWORD: a short query without a full sentence or stated condition ("best pizza Lyon").
- CONVERSATIONAL: a sentence or more, or at least one stated condition.
C Conditions stated (multi-label, 0 to n): PRICE · DISTANCE_OR_AREA · OPENING_HOURS · ACCESSIBILITY · LANGUAGE_SPOKEN · GROUP_OR_CHILDREN · DIET_OR_ALLERGY · REVIEWS_OR_RATING · AMBIENCE · SPECIALTY_OR_SERVICE · BOOKING_OR_AVAILABILITY · OTHER (quote the words).
L Language of the request (ISO 639-1).
Q Quote: copy at most 15 words of the request that justify the codes (Search Arena prompts are CC BY 4.0; LMSYS text is never quoted or published).

## Samples to code (frozen with this codebook)
A. All filter candidates in Search Arena (n = 85).
B. Filter recall: random 300 of the 2 563 conversations labelled "Recommendation" by the dataset authors and not caught by the filter.
C. Prevalence: random 1 000 of all 24 069 conversations.
Random seed: 20261215. Sampling script and the list of row ids are hashed before coding starts.

## Outcomes computed (from PECO)
O1 share KEYWORD vs CONVERSATIONAL · O2 frequency of each condition · O3 share of LOCAL among all conversations (sample C) · filter precision (A) and recall estimate (B). All with 95 % Wilson confidence intervals. Agreement: raw %, Cohen's kappa and Gwet's AC1 (AC1 reported because kappa collapses when one label is rare, as seen in pass 1).
