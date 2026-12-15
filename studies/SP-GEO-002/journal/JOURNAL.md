# SP-GEO-002 · Method journal (active)

Studio Pronta Lab · protocol SP-GEO-001 v1.0 · Owner: «Аура Дух и Сила» ЕООД (Aura Soul&Power Ltd.), UIC 209033936, trading as Studio Pronta.
This is the single active journal of SP-GEO-002. It records every decision, error and incident in order, with date and time (Sofia, UTC+2). Nothing is deleted: corrections are added, never substituted.

Sources of this file:
- Sections 1–25 and the dated pilot entries are a faithful English translation of `originals/JOURNAL-METHODE.md` (French master until 15 Dec 2026; sections 19–21, 23–24 were already in English). Translation made on 15 Dec 2026. In case of doubt, the original wording prevails for those entries and its SHA-256 is recorded in `originals/PLAN.sha256`.
- The technical log of the online coding tool stays in `originals/Journal-outil.md` and is referenced, not copied.
- From section 26 onwards, this English file is the only journal kept.

## 1. Abandoned version: 12 brand archetypes (before 14 Dec 2026)
- What existed: the home-page demo showed 12 profiles taken from Mark and Pearson's brand archetypes (2001), drawn with the DOT characters.
- Why it was wrong: these archetypes describe a brand's personality, not a customer's expectations. Their empirical validity is little studied and findings conflict. The number 12 had no justification. The DOT characters also created confusion with the 8 tones of DOT Research.
- Decision, 14 Dec 2026, 22:54: DOT characters and the 12 archetypes removed.

## 2. Abandoned version: Google suggestions classified with SERVQUAL (14 Dec 2026, 22:56–23:13)
- Method: 24 sentence openings chosen by us, 206 French Google suggestions, 146 kept, classified by word rules into the 5 SERVQUAL dimensions (Parasuraman, Zeithaml and Berry, 1988), plus two categories outside the grid (price, specific services). Result: 6 profiles, published with an explanatory note.
- Critique by Michael Philippe at 23:13: method attackable "in 2 seconds". We chose both what entered the data (the openings) and the sorting grid (SERVQUAL) before looking, so we found what we had put in. One coder. Google searches, not questions put to an AI.
- Decision at 23:17: demo hidden on the home page (code kept), method abandoned. Files kept: brut-2026-12-14.json, classement.py, classement-brut-2026-12-14.json.

## 3. New method, plan filed before data (14 Dec 2026, 23:20)
- File: PLAN-AVANT-DONNEES-2026-12-14.md, SHA-256 in PLAN.sha256.
- Sources: WildChat-1M and LMSYS-Chat-1M, real conversations with AI assistants.
- Categories built from the messages (inductive thematic analysis, Braun and Clarke 2006), two independent human coders, Cohen's kappa ≥ 0.80, a profile if ≥ 5 % of messages, stop at saturation, SERVQUAL only as a final check.
- Known limit: until the plan is deposited on Zenodo, its date is attested only by us.

## 4. Coders: decision of 14 Dec 2026, 23:20
- Proposal by Michael Philippe: use our AIs as coders to start, then open to outside researchers.
- Option rejected: asking AIs what people ask them. That would be their opinion, not data.
- Option kept: AIs classify the real questions extracted from the corpora, each one separately. Published basis: Gilardi, Alizadeh and Kubli, PNAS 2023 (doi 10.1073/pnas.2305016120).
- Safeguard: an outside human coder checks a random sample. Agreement between AIs alone is not enough, as they may share the same biases.
- Available AIs: Gemini, Perplexity, Mistral. OpenAI and DeepSeek out of credit since the evening of 14 Dec 2026.

## 5. Trigger-word list (14 Dec 2026, 23:22, before extraction)
- File: MOTS-DECLENCHEURS-v1.json, hash in PLAN.sha256.
- The filter does not judge relevance: it only admits conversations containing a domain word. Relevance is judged afterwards by the coders.

## 6. WildChat-1M extraction (14 Dec 2026, 23:21–23:28)
- Script: extraction_wildchat.py. The 14 source files are downloaded one at a time, filtered, then deleted (limited disk space). SHA-256 of each file in wildchat-extraction.log.
- Raw result: 4 138 conversations kept by the filter. English 2 716, Chinese 870, German 486, French 42, Spanish 24, Bulgarian 0.
- First observation on the first 5 French items: none is a request to recommend a garage (translations, a court ruling, oil-change schedules). Hypothesis to check at coding: in 2023–2024 very few people asked ChatGPT to recommend a local professional.
- Licence: ODC-BY, texts publishable with attribution.

## 7. Access to LMSYS-Chat-1M (14 Dec 2026, 23:35–23:42)
- Search for an existing account: no Hugging Face account found (connected Gmail, Studio Pronta Private Email, Mac).
- Account created: StudioPronta (geo@studiopronta.com); password typed by Michael Philippe, CAPTCHA solved by him.
- LMSYS licence accepted in the name of Studio Pronta Lab, Bulgaria, with his explicit agreement.
- Licence constraint, read before acceptance: no distributing, copying, hosting or transferring the dataset to any third party; authors may require deletion; no attempt to identify individuals.
- Consequences planned: LMSYS texts never published, only conversation ids and our coding; the outside coder must request his own access; local file named lmsys-extrait-PRIVE.jsonl.
- Read-only access token "Studio Pronta Lab - extraction LMSYS", stored only on the Mac.

## 8. LMSYS-Chat-1M extraction (14 Dec 2026, from 23:42)
- Script: extraction_lmsys.py, same procedure as WildChat. Hashes in lmsys-extraction.log.

## To do (as listed on 14 Dec 2026)
1. Count real local-recommendation requests by language and corpus.
2. Apply the planned rule (widen to local services if under 100 messages) and declare it.
3. Write the coding guide from a random sample (published seed).
4. Separate coding by Gemini, Perplexity and Mistral, then measure agreement.
5. Check by an outside human coder.
6. Dated Zenodo deposit of the plan, trigger words and this journal.

## 9. Relevance screening (14 Dec 2026, from 23:52)
- LMSYS extraction finished at 23:45: 1 772 conversations (English 1 681, German 67, French 12, Spanish 9, Chinese 3, Bulgarian 0). Total for both corpora: 5 910 candidates.
- Instruction frozen before screening: CONSIGNE-PERTINENCE-v1.txt (three labels: AUTO, LOCAL, NO; if in doubt, NO). Hash in PLAN.sha256.
- Incident 1: first Gemini run limited to 5 output tokens; the model spent them on internal reasoning and returned nothing. 14 items coded "ERROR", no usable result. Fix: reasoning set to minimal, 20 tokens. Failed files kept in essais-rates/.
- Incident 2: Mistral returned "402 Payment Required". Screening started with Gemini alone; the second AI coder to run as soon as credit is available, on the same 5 910 items, without seeing Gemini's labels.
- Declared consequence: no relevance figure is final until the second coder has coded.
- 14 Dec 2026, 23:58: Mistral credit restored; Mistral launched as second coder on the 5 910 items, script tri_pertinence_mistral.py, without access to Gemini's labels. DeepSeek (402) and OpenAI (401, key refused) remain unavailable.

## 10. Result of the relevance screening (15 Dec 2026, 00:21)
- 5 910 extracted rows, 5 824 unique conversations (86 duplicate ids removed).
- Gemini: NO 5 810, LOCAL 3, AUTO 1, 10 refusals (explicit sexual content, classed NO). Mistral: NO 5 815, LOCAL 6, AUTO 3.
- Raw agreement 99.74 %, Cohen's kappa 0.35. Kappa is low because positives are extremely rare: the coders agree on almost everything except the few positive cases.
- Review of the 19 items where at least one coder said AUTO or LOCAL: one genuine garage request, in German (nearest Loncin service workshop). One tourist itinerary request (Rome, Sorrento, Capri, Positano). Others: mechanics' hourly rates, a complaint email to a garage, a mechanical keyboard, a list of employers, a mechanic describing his own business.
- Finding: in two real corpora totalling more than 1.8 million AI conversations (2023–2024), requests for garage recommendations are almost absent. This is a result, not a defect of the method.
- Applicable plan rule: under 100 messages per language, so widen to all local services. The current filter only holds automotive words: a new trigger list is needed, frozen before any new extraction.

## 11. Critical analysis of the first pass (15 Dec 2026, before any rerun)
What a reviewer can hold against us, and what we acknowledge:
1. Filter too narrow: automotive words only. "Find me a good dentist" could not come out. We measured one sector, not local use in general.
2. Filter imprecise: "mechanic" brought mechanical keyboards, "garage" brought complaint emails. Of 5 824 filtered items, only 1 was a genuine garage request. Filter precision is close to zero.
3. Filter recall unknown: no random sample outside the filter was drawn, so we cannot write "1 in 1.8 million", only "1 in the 5 824 messages containing our words".
4. Period bias: WildChat-1M covers April 2023 to May 2024, LMSYS 2023. ChatGPT then had no web search (arrived late 2024). People did not ask for addresses from a tool that could not give them. The result describes 2023, not 2026.
5. Language bias: Bulgarian 0, Spanish 24 and 9, French 42 and 12. Our markets are almost absent; the corpora are mostly English and Chinese.
6. Population bias: WildChat and LMSYS users are volunteers, often advanced users (Hicke et al., EMNLP 2026), not small-business owners or their customers.
7. Coders: two AIs, kappa 0.35, no human check yet. Gemini refused 10 items (sexual content), classed NO by default: a decision of ours, to be declared.
8. What holds: the rules (threshold of 100, widening) were written and hashed before the data. The rerun is therefore planned, not invented afterwards.
Conclusion: a negative result valid for 2023–2024, one sector, mainly English. It allows neither building the profiles nor concluding about 2026.

## 12. Published baseline (15 Dec 2026), requested by Michael: start from dated, sourced statistics
Sources found (to be checked in full text before citation):
- BrightLocal, Local Consumer Review Survey 2026, n = 1 002 US adults; AI section published 10 Mar 2026 on 455 respondents. AI used for a local recommendation: 45 % (6 % in 2025).
- Yext, Consumer Search Behaviors Report 2026, spring 2026, n = 3 848 (US 1 120, UK 600, FR 676, DE 909, IT 543). 47 % of US adults used an AI to find a local business in the previous month.
- SOCi, Local Discovery Index 2026, over 1 000 US consumers. 52 % in 2026, 9 % in 2025.
- Chatterji et al., "How People Use ChatGPT", NBER w34255, Sept 2025, 1.5 million conversations up to July 2025 (usage categories; no local detail in the abstract).
- Bitkom 2026 (DE, n = 930), already used for the pilot.
Declared limits: stated, not observed, behaviour; BrightLocal, Yext and SOCi sell local SEO (conflict of interest); no Bulgarian data; FR and DE only at Yext.

## 13. Reading the reports (15 Dec 2026)
- Yext 2026 (US, March 2026, n = 1 120; global n = 3 848, AI subgroup n ≈ 1 630): restaurants 52 %, automotive 37 % (last), total spread across categories 15 points. Uses: quick recommendation 47 %, pre-decision research 47 %, discovery and comparison 43 %, deals 41 %. No per-country figures published. Yext itself calls the results "directional".
- SOCi 2026 (US, July 2026, n > 1 000, weighted by age, sex, income): 8 categories (restaurants, health, grocery, fuel, auto, housing, finance…). AI-first journeys: health 21 %, grocery 19 %. Tools sought: ChatGPT 57 %, Gemini 51 %.
- BrightLocal 2026 (US, n = 1 002 via SurveyMonkey, 455 AI users): ChatGPT 31 %, Google AI Mode 23 %. No categories published. Fieldwork dates not published.
- No report publishes the actual wording of requests.
Consequences: (1) automotive is the category least asked of AI in 2026, so our initial garage choice was the least favourable; (2) surveys give "how many" and a partial ranking of sectors, not "what exactly"; (3) priority categories: food service, health, food retail; (4) real wording must come from an observed corpus (Search Arena 2025) or our panel.

## 14. Bulgaria and neighbouring countries (15 Dec 2026)
No study found on AI use to find a local business in Bulgaria, Romania, Greece, Serbia or Poland. What exists:
- Eurostat 2025 (ICT survey by national statistics institutes, ~330 000 people in the EU, aged 16–74, use in the last 3 months): Bulgaria 22.5 %, Romania 17.8 %, EU 32.7 %; outside the EU Serbia 18.6 %, Turkey 17.2 %. Bulgaria aged 16–24: 50 %. Private use: Bulgaria ~8.4–8.5 %, Greece 8.9 %, Romania 5.2 %. Official and comparable across countries, but no "local" detail.
- Alpha Research, Bulgaria, 7–14 July 2025, n = 1 000, face to face: 44 % use generative AI (13 % actively, 31 % occasionally).
- CONTRADICTION to declare: 22.5 % (Eurostat) against 44 % (Alpha Research). Hypotheses: reference period (last 3 months vs "use"), survey mode, wording. Neither to be chosen silently.
- StatCounter June 2026, Bulgaria: chatbot shares ChatGPT 82.4 %, Gemini 8.8 %, Copilot 3.2 %, Perplexity 3 %, Claude 2.5 %. Traffic measure, not a survey.
- Romania, PwC Voice of the Consumer 2026 (n = 707 RO, 2 419 in Central and Eastern Europe): over half use AI as first source of health information. Only sector hint found in the region, consistent with SOCi (health first in the US).
Proposed decision: Bulgarian baseline = Eurostat (official) + Alpha Research (national), contradiction shown; sectors = transfer from US/Western EU surveys, declared as a hypothesis to be checked by our Bulgarian panel. No invented "local AI Bulgaria" figure.

## 15. Review of the Bulgarian list (15 Dec 2026, 00:36)
Bulgarian list reviewed (text supplied by Michael; reviewer to be named before publication). Applied to draft v2: polite forms (препоръчайте), definite forms (най-близкият…), full phrases (къде да хапна, къде да вечерям, може ли да ме насочите), colloquial words (кръчма, закусвалня, бакалия), emergency and night service (спешно отделение, дежурна аптека), Latin transliteration. Corrected: рибарник → рибарница. Removed: сирена (ambiguous), рецепта (prescription / recipe). List still not frozen at that time.

## 16. Free count on Search Arena 24k (15 Dec 2026, 00:45), no AI call
File: search-arena/sa24k.parquet (lmarena-ai/search-arena-24k, 24 069 conversations, 18 Mar–8 May 2025), SHA-256 e2277c5adf9eec39f86fac99927a2902d4ccb5406c6bc01678afc10b22382262. Script: comptage_search_arena.py, list MOTS-DECLENCHEURS-v2-BROUILLON.
- Candidates (intent AND sector): 85 of 24 069 (0.35 %). English 65, German 9, French 5, Spanish 3, Chinese 1, Bulgarian 0.
- Sectors: food service 55, health 23, food retail 11.
- Bulgarian: 36 conversations in total, 26 from Bulgaria, 0 candidates. The corpus cannot say anything about Bulgarian.
- Russian: 2 604 conversations, not covered by our list (out of scope, to be decided).
- The corpus already carries an intent annotation by its authors: "Recommendation" = 2 590 conversations, usable to estimate the filter's recall without paid coding.

## 17. Reference reporting guidelines (15 Dec 2026, 04:30)
Decision: each study publishes the EQUATOR guideline matching its design, filled item by item. Current study: STROBE + RECORD (Benchimol et al., PLOS Med 2015, 13 items). Coding: GRRAS. File: GRILLE-STROBE-RECORD.md. Status on 15 Dec: 9 done, 14 partial, 9 missing, 3 not applicable. Blocking: filter validation, human check, declaration of our own conflict of interest.
Check "nobody in GEO": one search (15 Dec 2026) found no GEO study citing STROBE, RECORD or EQUATOR. Not proof of absence; to be re-checked before any public claim.

## 18. PECO approved and locked (15 Dec 2026, 04:40)
Approved by Michael. File: PECO-SP-GEO-002-v1.0.md, in English (master language). Reference cited: Morgan et al., Environment International 2018. New SP-GEO rule: PECO locked before any extraction. Language decision: all research documents in English; French version for Michael; other languages written natively, not authoritative.

## 19. Codebook and samples locked (15 Dec 2026, 04:45)
- Free check before coding: of the 85 filter candidates, only 27 carry the dataset authors' label "Recommendation" (others: Analysis 17, Guidance 10, Creative Generation 7, …). Filter precision must be measured, not assumed. The authors' label covers all recommendations (products, books, software), not only local businesses: a recall pool, not a gold standard.
- Locked: CODEBOOK-SP-GEO-002-v1.0.md, tirage_sp_geo_002.py, echantillons-sp-geo-002.json (seed 20261215: A = 85 candidates, B = 300 of 2 563 uncaught "Recommendation", C = 1 000 random; A∩C = 5), keyword list v2 frozen as used.
- Statistics fixed in advance: Wilson 95 % CI; agreement as raw %, Cohen's kappa and Gwet's AC1; GRRAS reporting.

## 20. Methodological review and amendment v1.1 (15 Dec 2026, 05:20)
A methodological review raised: (1) exposure and O1 overlapped, because "CONVERSATIONAL" included a stated condition; (2) C3 confounds period with platform, population and collection; plus unit of analysis, recall reference, pairwise and multi-label agreement, false AI agreement, C1 languages, period alignment, LOCAL boundary.
All points accepted. PECO v1.1 and CODEBOOK v1.1 written and locked. State at amendment: Mistral eligibility counts seen (65 LOCAL / 1 297 NOT_LOCAL / 3 UNSURE of 1 365); no FORMAT or CONDITIONS result read; Qwen coding in progress. Step 2 to be re-run on LOCAL cases with the v1.1 prompt. New samples: H1 (150, seed 20261217) in echantillons-sp-geo-002-addendum-v1.1.json; H2 drawn after AI coding ends (seed 20261218). A∪B∪C = 1 365 unique conversations, not 1 380 (overlaps).

## 21. Review provenance corrected (15 Dec 2026, 05:18)
The review in section 20 was written by Michael Philippe (study owner) with the AI assistant Perplexity: an internal, AI-assisted review, not an independent external one. Wording corrected in PECO v1.1 and CODEBOOK v1.1 (amendments unchanged; files re-hashed). An independent external review remains required before publication.

## 22. SP-GEO-002 · LMSYS-Chat-1M
14–15 December 2026, Sofia time. A screening script sent extracts of 1 772 LMSYS-Chat-1M conversations to the Google Gemini and Mistral APIs.
15 December 2026. Studio Pronta identified these transmissions and excluded LMSYS and its results from the SP-GEO-002 working protocol. Incident record kept privately (Laboratoire privé/Incident-LMSYS-20261215), never published.

## 23. CRediT and GDPR working document v0.2 (15 Dec 2026, 17:37)
Revised from v0.1 after review (12 points). Controller: «Аура Дух и Сила» ЕООД, trading as Studio Pronta. Files in reporting/credit-gdpr, hashed. English reference version still to produce.

## 24. SP-GEO-003 language plan (15 Dec 2026, 17:43)
Decision (Michael): the SP-GEO-003 panel includes English as a control language besides Bulgarian and French. Reason: panel answers are elicited, corpus requests are natural; only a language present in both (English) can measure the elicitation gap. German, Spanish and Chinese optional (corpus counts 9, 3, 1); Russian undecided. To be written into PECO-SP-GEO-003 before any collection.
Note added 15 Dec 2026, 18:10: the "control language" wording was later removed from the recruitment document (pre-test dropped); the principle remains for the SP-GEO-003 PECO.

## 25. LMSYS informed (15 Dec 2026)
15 December 2026, 18:32 Sofia time: message sent from geo@studiopronta.com to contact@lmsys.org. Legal advice received by phone the same day (recorded by Michael): no harm to any person; informing the maintainers is sufficient.

### 15 Dec 2026 · SP-GEO-002 · Proposed qualification SP-STD-003 v0.1
Fictional preview 3.2 only, locked grid unchanged. Three corrected examples, twenty qualification items, then fifty conversations if at least seventeen correct answers. Pilot threshold defined before real human coding. Under independent uniform binary guessing, P(X ≥ 17 of 20) = 1351/1048576, against 56/1024 for 8 of 10. With a constant individual success probability of 0.80, only 41.1 % pass 17/20. Measure drop-outs, durations and errors by class and language. The announced 35 minutes are an estimate. Before opening, have the unpublished key checked separately by two readers, test the threshold and document the decision. Training and qualification answers stay outside the conversation analysis. Recommendations among acquaintances are to be described as convenience recruitment. Avoid pairs of acquaintances for double reading.

### 15 Dec 2026 · SP-GEO-002 · Pilot H1-01
Initial pre-test 14/20 and 12/20, agreement 10/20. Simplified pre-test with the same readers: 20/20 each and agreement 20/20, ten Yes and ten No. Questions and instructions changed. The simple series checks basic understanding. The pilot uses these 20 items in random order with a 17/20 threshold. Readers already exposed do not constitute an independent evaluation of the qualification. No pre-test answer included in the pilot's 50 decisions. Declared SEO profession admitted; a tie to Studio Pronta blocks. Review before extension.

### 15 Dec 2026 · SP-GEO-002 H1 · Pilot assignment changed before any answer
H1-01 in English only. 76 of 150 marked English-only by Search Arena; 75 recognised as English by Apple NaturalLanguage on the full text and on each user turn. 25 kept and the next 25 in the initial random order swapped with the other batches. 50 conversations, 63 messages, of which 5 multi-turn. No translation. The 150 ids and contents kept. Do not extrapolate H1-01 to other languages. Check language skills before assigning other batches. Private plan and checks under coding-tool/v2/lang35.

### 15 Dec 2026 · SP-GEO-002 · Pilot ES-01
Separate Spanish track: 3 guided examples, 20 new fictional items, pilot threshold 17/20. Key and linguistic equivalence to be checked before confirmatory analysis. Six Spanish H1 cases reserved (not to be reassigned as new H1 observations) and four others outside H1 drawn with seed 20261215 among the six complementary items of the double-reading draw. Seven of ten are already among the 320. No change to denominators. Language filter Search Arena + Apple NL on each turn and a contact-pattern filter, with no guarantee of anonymity. Private plan v2/español/plan.json; distinct order planned for the next reader. Separate ES export. Ten common exploratory cases; no agreement computed before two independent human readings. H1-01 unchanged. Public check limited to the ES-01 registration screen, without registration or submission. Technical loading does not count as opening by the participant.

## 26. Single study folder created (15 Dec 2026, 22:15)
Decision (Michael): one folder per study, `Études en cours/SP-GEO-002`, built by copying; the former folders (Demo-GEO-profils, SP-GEO-002 - Codage humain, SP-GEO-002 - Revue méthodologique, Laboratoire privé) stay in place until the online tool and review form are checked against their server paths. The five copies of PECO v1.1 were verified byte-identical (by Michael); one reference copy kept in protocol/. This English file becomes the only active journal.
Pending decision: the proposed amendment v1.2 (exclude LMSYS everywhere, withdraw C3, analysis limited to Search Arena) changes the study scope. It stays in protocol/proposed, unhashed and not applied, until Michael decides explicitly.
Never published: private/ (code–identity correspondence) and the LMSYS incident record.

## 27. Amendment v1.2 adopted and locked (15 Dec 2026, 22:16)
Decision by Michael Philippe: SP-GEO-002 rests on Search Arena 24k only. LMSYS-Chat-1M and WildChat-1M, and all labels and aggregates derived from them, are excluded; comparison C3 is withdrawn. Reasons: (1) LMSYS incident (section 22); (2) C3 compared corpora differing in period, platform, population, collection and web-search availability, so no difference could be attributed to any single factor; (3) Search Arena prompts are CC BY 4.0 and fully publishable. Declared as a retrospective amendment: AI eligibility coding on Search Arena had already run; no FORMAT or CONDITIONS result had been read. File: protocol/AMENDMENT-SP-GEO-002-v1.2.md (hash in SHA256SUMS.txt). Consequences: the 2023-2024 screening (sections 6-11) stays in the journal as an exploratory history, not as a study result.
