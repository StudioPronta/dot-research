# DOT Research · Why these questions · 14 December 2026

**Retrospective rationale for the v1.0 question bank.** The bank in `../2026-12-13/templates.json` (SHA-256 `5fdfd498f04e6929eb8dbdb21848dae665359899398e4807764dbada685aa7a5`, tag `ipip-ipc-v1.0`) is unchanged. No record states why these sectors, cities or scenarios were chosen when they were drafted. This note does not reconstruct those reasons. It states the design properties that the bank actually has, why each one matters for measurement, and the sources behind them. It was written after the bank was frozen and must be read as such.

## Rule for all Studio Pronta studies

Questions sent to an assistant in a recommendation study come from a frozen, versioned bank. A study that needs other questions documents why, freezes its own set with checksums before collection and states its construction rules. Questions are never written ad hoc for a single run.

## Six properties of the bank

1. **No superlative, no brand in the question.** The bank contains no "best", "top", "leading" or "cheapest" and names no supplier. Small rewordings shift LLM recommendations towards better-known, more generic items ([York University thesis on prompt sensitivity](https://yorkspace.library.yorku.ca/bitstreams/97a35c4e-abf9-428c-bc90-99bdf8ca27a8/download)). A superlative or a brand name would measure what the question suggested, not what the assistant selects.

2. **A concrete local need.** Each opening question names a place, a quantity or a constraint (six vans in Lyon, a seminar for 25 near Gare de Lyon). Questions written from local sources rather than translated from English behave differently across languages ([Huang et al., Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1217/)). A vague question lets the assistant invent the context.

3. **A verifiable follow-up.** Each follow-up asks for a published fact (a range figure, a cancellation term, a data sheet). It separates a recommendation grounded in a source from one that is not. The six answer states and their fixed branches (`README.md`, ../2026-12-13) record where the chain breaks: several names, no names, recommendation without evidence, source that does not support the claim, several documented options, no response.

4. **Several sectors, business and consumer.** Autos, hotels, CRM, refurbished phones, building panels and restaurants. The type of intent behind a prompt is associated with how consistent AI recommendations are ([Conductor, 2026](https://www.conductor.com/academy/ai-recommendation-consistency-analysis/)). One sector alone would not support a general statement.

5. **Same scenario index in every language, each written natively.** Scenario 11 describes the same situation in English, French, German, Italian, Spanish, Bulgarian and Chinese without word-for-word translation. Cross-language comparisons are made index by index.

6. **Frozen and reproducible.** Read-only files, SHA-256 sums and `rebuild.py` rebuild the 13,230 inputs byte for byte. Any change needs a new dated version.

Known limits, unchanged from the v1.0 README: no independent human validation yet, one formulation per scenario, and London appears only in the restaurant scenarios.

## Selection for the first joint scoring round

Rule fixed before drawing: two scenarios per non-food sector, `random.Random(20261214)`, same indices in every language. Restaurants are excluded because they are instantiated per city. Script: `draw.py`. Output: `selection.csv`. Drawn indices: 2, 5 (autos) · 12, 16 (hotels) · 21, 24 (CRM) · 32, 33 (refurbished phones) · 45, 49 (panels).

## Time of query (exploratory factor)

Time stated inside the question (study 05-Time) and the real time at which a question is sent are different variables. This section concerns the second.

There are reasons to expect an effect. GPT-4o performance on a fixed task showed daily and weekly periodicity under fixed conditions ([arXiv 2602.15889](https://arxiv.org/abs/2602.15889)). Hosted models receive the current date in their system prompt, which users cannot control ([AACL 2026](https://aclanthology.org/2026.aacl-short.39.pdf)). Load on hosted APIs follows daily cycles and differs between weekdays and weekends ([arXiv 2605.02821](https://arxiv.org/pdf/2605.02821)). Cited domains also rotate from week to week ([SISTRIX via CMSWire, 2026](https://www.cmswire.com/digital-experience/your-chatgpt-visibility-score-needs-a-margin-of-error/)).

Schedule for the first joint round (week of 14 December 2026): Monday 14 December evening, Wednesday 16 December morning and Saturday 19 December. Each slot sends the opening question and its fixed follow-up for the 10 selected scenarios. Each answer records UTC time, local time, weekday, model name and version string as returned. Later rounds can add slots so that weekday and weekend each have a morning and an evening. The factor is exploratory. No hypothesis about its direction is declared, and any effect found needs replication in a separate dated design.

## Scope check on 14 December 2026

Studies whose recommendation questions come from this bank: Prevalidation-IA v1.1 and v1.2, DOT-Pronta europe-v1 and engine-v1. Seoul DOT-008 uses the frozen TokenSave v3 question `local/l3_food` and a documented frame. Earlier pilots 01, 02, 04 to 07, 12, 13 and Run-Control asked recommendation questions written ad hoc. They stay exploratory pilots and are not pooled with bank-based series. Studies 03, 08 to 11, 14 to 47 and SP42 to SP52 test other tasks (fictional products, arithmetic, judgments) and are outside the scope of this rule.
