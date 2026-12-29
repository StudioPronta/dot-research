# Persona-GEO · Question draw protocol · v1.6
Studio Pronta Lab · 30 Dec 2026 · master language English · no draw has taken place

## Purpose
Select 8 study records and 4 pilot records from a frozen frame of real user requests for a local business, by an external public random source that neither Studio Pronta nor any AI system can influence, after eligibility has been decided for every record.

## Why not a draw by AI or by the investigators
The investigators take part in the study, so they do not choose. Language models are not verifiable random number generators and show position preferences in choice tasks; an AI draw would replace chance by an unknown model preference.

## Frame
- Source: Search Arena 24k (lmarena-ai/search-arena-24k), file sa24k.parquet, SHA-256 e2277c5adf9eec39f86fac99927a2902d4ccb5406c6bc01678afc10b22382262. User prompts are licensed CC BY 4.0; model outputs remain subject to their providers' terms; attribution is preserved.
- Eligible for the frame: conversations coded LOCAL by both independent AI coders of SP-GEO-002 (Qwen3 8B local and Mistral), codebook v1.1. N = 52 (Mistral 65 LOCAL, Qwen 65 LOCAL, 52 in common; one coder only would give 78). The codebook and full coder outputs are public in this repository (studies/SP-GEO-002, protocol and data/ai-coding).
- File: frame.csv, frame_index 1 to 52 in ascending sa24k row order; row numbers and codes only, no conversation text.
- Known limits: the SP-GEO-002 keyword pre-filter targeted food service, health and food retail; no frame record was coded HEALTH by either coder. Languages (Mistral coding): en 35, de 3, it 3, ru 3, fr 2, ko 2, zh 2, ro 1, vi 1.

## Step 1 · Eligibility, before the draw (rewritten in v1.6)
**1a. Records set aside by rule, before any reading (18 of 52).** They are listed on every sheet, where a reader can object; objections are published. In eligibility.csv they have eligible = 0.
- Same request as another record once the place is Geneva (same kind of place, no different requirement on the place; ranking or format wording is ignored). The lowest frame index represents the group: 8, 9 (same as 3); 10, 13, 25, 48 (same as 6); 37 (same as 14).
- About one named street, mall, park or building that cannot become Geneva: 24, 27, 29, 31, 38, 44, 51.
- About an event, not a place: 11, 35, 46, 52.

**1b. Reading of the 34 other records.**
- Each reader receives the same sheet, in an order randomized independently for that reader. The sheet can be read in English or in French; the use of the French view is recorded. Each message is shown in its Geneva version: the city, district, region or country is replaced by Geneva, meaning the canton of Geneva. Obvious wording is adjusted where the replacement requires it, and unusual words are explained. Translations are automatic, made once and identical for all readers.
- One question per message: "Could a good answer be the name of a place in Geneva?" A place has a name and an address (shop, restaurant, school, doctor, museum, association), public or private. Yes also covers something to buy or rent, because a place sells it, and ideas for going out.
- No requires one criterion: a. the message already gives the name of the place; b. this kind of place does not exist in Geneva; c. the person mainly wants advice or a product name, not a place. A Google search button with a fixed query is under each message; its use is recorded. A comment is optional.
- Reader 1 (Michael Philippe, Studio Pronta) and reader 2 (external) decide separately and without discussion. A reader may ask what a word means, not what to answer. If both agree on yes, or on no with the same criterion, their decision applies. Any other case goes to reader 3 (external), who receives the same sheet without the other answers and decides alone.
- External readers: no financial stake in Studio Pronta, no payment depending on the outcome, not partners, consultants, employees or research collaborators of Studio Pronta, read English or French well.
- The complete eligibility table (eligibility.csv: frame_index, eligible 1/0), the Geneva versions and all signed sheets are published in a public commit before the draw. At least 12 records must be eligible; otherwise the study is amended before any draw.

## Step 2 · Random source
The first Swiss Lotto draw held after the public commit of eligibility.csv. Numbers are taken from the official Swisslos results; a dated screenshot of the official result page is archived. If the draw is cancelled or the official result corrected, the corrected official result of that draw applies; if no result exists for that date, the next draw applies. No rerun with alternative formatting is permitted.

## Step 3 · Algorithm (draw.py v1.2, reproducible by hand)
1. Sort the six main numbers ascending.
2. key = "SwissLotto|<draw date YYYY-MM-DD, Europe/Zurich>|<n1-n2-n3-n4-n5-n6>|<Lucky Number>", ASCII, no spaces.
3. For each frame index i = 1..52, compute SHA-256 of the ASCII string "<key>|<i>"; read the 64-character lowercase hexadecimal digest as an unsigned integer.
4. Rank the 52 indices by this integer, ascending (all 52 occur exactly once).
5. The 8 highest-ranked eligible records are the study records. The 4 lowest-ranked eligible records are the pilot records and are never study records.
This is deterministic pseudorandom selection from an external seed. No software pseudo-random generator is involved. test-vectors.txt gives three synthetic inputs with their full rankings, each reproduced independently without Python (shasum and sort).

## Step 4 · Adaptation to the canton of Geneva
For each study record, the Geneva version read in Step 1 is the starting text (v1.5); a constraint card lists every explicit need and constraint; translation and adaptation must preserve them. Readers 1 and 2 confirm each adaptation separately; any non-confirmation goes to reader 3. A rejected adaptation is rewritten once; a second rejection is reported in a dated amendment before any AI query. Original text, translation, card and substitution are archived. No record is replaced because it produces inconvenient, homogeneous or null AI outputs.

## Timeline rule
The reader names and eligibility.csv are committed publicly before the draw used. The draw used is fixed by Step 2 only.

## Change log
- v1.0 (29 Dec 2026): first publication.
- v1.0.1 (29 Dec 2026): corrected the informational one-coder count from 79 to 78.
- v1.1 (29 Dec 2026, before any draw): deterministic SHA-256 ranking; third reader; operational criteria; Geneva adaptation confirmed by readers.
- v1.2 (29 Dec 2026, before any draw, after a third hostile review): eligibility is decided for all 52 records before the draw, in reader-specific random order without ranks, so no eligibility decision can depend on the ranking; selection = first 8 eligible in the ranking, pilot = last 4 eligible; disagreement including different exclusion reasons goes to reader 3; research collaborators excluded as external readers; test vectors with independent reproduction; corrected-result rule; licence wording made precise; removal of an unsupported numerical claim. Frame unchanged.
- v1.3 (30 Dec 2026, before any draw and before any reader started): (1) repeated-request rule for records 3, 8 and 9, found while preparing the readers' sheets; without it the draw could select the same request up to three times and the study would have fewer than 8 distinct requests; (2) clarification of criterion b, which readers could have applied to any message naming another city although Step 4 replaces the place. The sheets were prepared by an AI assistant that read the 52 messages; it made no eligibility decision. Frame, random source, ranking algorithm, draw.py and test vectors unchanged (draw.py keeps its v1.2 label).
- v1.4 (30 Dec 2026, before any draw and before any reader started): definition of "business", which criteria a, b and c used without defining; identical invented examples and an instruction for unknown words on every sheet, so that readers without a research background apply the criteria in the same way. Frame, eligibility criteria, random source, ranking algorithm, draw.py and test vectors unchanged.
- v1.5 (30 Dec 2026, before any draw; no reader had completed any record): the place is replaced by Geneva before the reading instead of after the draw, because reader 1, on opening the sheet, could not judge a need in Geneva from a message naming another city; one plain question replaces the eligible / not eligible wording, the three criteria being the same; repeated-request rule extended to groups that become identical once the place is Geneva. Disclosure: reader 1 had opened the v1.4 sheet, completed no record, ticked provisional answers on at least one record and asked the AI assistant how criterion b works; the assistant explained the rule and gave no opinion on any message. Reader 1 starts again from an empty v1.5 sheet. Frame, random source, ranking algorithm, draw.py and test vectors unchanged.
- v1.6 (30 Dec 2026, before any draw): Step 1 rewritten after reader 1 found the v1.5 sheet ambiguous (for example, whether a school is a business). "Business" is replaced by "a place with a name and an address"; 18 records are set aside by three written rules before the reading; the sheet is available in English and French; written reasons and pasted links are replaced by fixed criteria and a search button. Disclosures: the rules and the set-aside list were written by an AI assistant that had read the 52 messages, and approved in principle by reader 1; reader 1 had answered some records on the v1.5 sheet, which are discarded; earlier, the assistant explained to reader 1 the meaning of one message (slang and a dish name) and gave no opinion on eligibility; reader 1 completed the v1.6 sheet shortly before this version was published. No external reader had received any sheet. Frame, random source, ranking algorithm, draw.py and test vectors unchanged.
