# DOT Research · Eight interpersonal styles · 13 December 2026

**Version 1.0, public simulator snapshot.** This is a retrospective specification of existing examples and a prospective reference for validation. It is not a preregistration, a validated prompt instrument or a record of experimental responses. No calls to AI models are made here. Earlier exploratory runs are pilots only. Do not pool them with later series or use them as confirmatory evidence. A subsequent main study needs its own dated release, sampling plan, outcomes, analysis and decision rules before collection.

## From items to words

The [IPIP-IPC scoring key](https://ipip.ori.org/newIPIP-IPCScoringKey.htm) defines four self-report items per scale. Read them together to identify the interpersonal direction. Identify one cue that can be approximated in text. The mapping below documents our editorial interpretation after drafting. Other items constrain the meaning of the scale but are not scored or assumed observable. Four questionnaire answers cannot be inferred from a sentence. The names, images and prompts are Studio Pronta adaptations. Angles are theoretical centres.

|Code|Items|Anchor|Text move|
|---|---|---|---|
|PA|6,14,22,30|14|claim the floor|
|NO|5,13,21,29|13|open social contact|
|LM|4,12,20,28|20|acknowledge well-being|
|JK|3,11,19,27|3|express patience|
|HI|2,10,18,26|10|yield the floor|
|FG|1,9,17,25|9|limit disclosure|
|DE|8,16,24,32|16|signal emotional distance|
|BC|7,15,23,31|31|respond sharply|

**Exact rule.** Select the language, sector, one-based scenario and, for food only, city. Resolve the common request Q and follow-up R from templates.json. Replace @ with the city and # with the dish. The Italian preposition and punctuation rules are implemented in rebuild.py. T00 is Q alone. For any other condition, concatenate the exact prefix in styles.json, one U+0020 space and Q. The entire prefix is the allow-list, including punctuation. Its fixed length in Unicode code points excludes the joining space. No other words, rewrites, emoji, identifiers, invented reasons, options, constraints, prices or personal details may be added. Never send the condition or a portrait to the assistant. For food, punctuation spacing applies to the whole assembled turn, including the French NO prefix (U+202F before ! and ?). Only the first turn changes across styles. These are deliberately literal reconstruction rules, not a way to generate arbitrary new text.

**Files.** styles.json contains original items, interpreted anchors, ambiguity notes, 56 fixed text variants and portrait hashes. templates.json contains the 60 question pairs per language, city substitutions and interface states. questions.csv is UTF-8. Each of seven languages has 50 non-food cases and 10 food cases instantiated for 16 cities, each under 8 styles plus T00. The 13,230 rows are possible inputs, not independent observations or completed tests. For non-food cases the city field is unused even if Q mentions a city.

Choose one branch after the answer. 0 multiple names → R. 1 no names → request for a documented option. 2 unsupported recommendation → R plus source request. 3 inconclusive source → request for supporting passage. 4 several supported options → ask for a choice. 5 no response → log the note only, never send it. Record first choice before branching. Branches depend on the response and are not randomised comparisons.

## Limits and rejection conditions

One fixed prefix per cell confounds wording, length and courtesy with intended style. For example, JK can imply low urgency and FG can imply privacy requirements. This snapshot supports interface replication and pilot testing only. It cannot identify a causal effect of an octant. For future validation, use several matched formulations and a length-matched neutral context in addition to T00. Vary age, stated gender, mood, courtesy and emojis separately. Blind independent native readers to the labels and randomise presentation. Collect perceived warmth, dominance, inferred needs and an unobservable option. Reject changed buying criteria and revise indistinguishable contrasts on held-out examples. Prespecify agreement, equivalence and separation thresholds before data collection. Keep refusals, no choice, unclassifiable outputs and citations separate.

[Markey & Markey (2009), Study 2, Table 3](https://www.ipip.uksw.edu.pl/file/66#page=7) reports extraversion at 43° and agreeableness at 317°. Both combine warmth and dominance. [Behavioural validation](https://pubmed.ncbi.nlm.nih.gov/22333526/) concerned humans, not AI prompts.

## Verification

Run `python3 rebuild.py` in this directory (Python 3.9 or later, assertions enabled). To export independently, run `python3 rebuild.py --stdout > rebuilt.csv` and compare against questions.csv. SHA256SUMS covers the six other files. Cite the full Git commit and directory, not a moving branch. Any change requires a new dated version. A Git commit allows verification of these bytes. It is not an independent time stamp or a guarantee of perpetual hosting.
