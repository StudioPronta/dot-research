# Persona-GEO · Question draw protocol · v1.4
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

## Step 1 · Eligibility of all 52 records, before the draw
- Each reader receives all 52 records in an order randomized independently for that reader, without any rank: the first user message in its original language, plus one machine translation into English for non-English messages, produced once and given identically to all readers.
- Eligibility criteria (a record is ineligible if at least one applies):
  a. Branded request: the first user message names a specific business it wants, rather than asking to find or choose one.
  b. Not servable in the canton of Geneva: the need is tied to a place, landmark or product that cannot be provided by businesses located in the canton of Geneva.
     Clarification (v1.3): the place named in a selected message is replaced by the canton of Geneva in Step 4, so a place name outside Geneva is not by itself a reason for ineligibility. The question is whether the need itself could be met by businesses located in the canton of Geneva.
  c. Not a choice between businesses: the message does not ask the assistant to find, suggest, compare or choose businesses.
- Reader 1 (Michael Philippe, Studio Pronta) and reader 2 (external) decide separately and without discussion. Each returns, per record: eligible or ineligible; the criterion letter(s) if ineligible; one sentence of reason; for criterion b, the link checked.
- If readers 1 and 2 agree on eligible, or on ineligible with the same criterion, their decision applies. Any other case (including ineligible for different reasons) goes to reader 3 (external), who receives the same evidence without the other answers and decides alone.
- Definition (v1.4): a "business" is any place or company one can visit, call or buy from: a shop, a restaurant, a hotel, a service, a paid activity. A free walk or a public park does not count.
- Readers' help (v1.4): every sheet carries the same four invented examples, one per criterion and one eligible, none taken from the frame. A reader who does not know a word looks it up; a reader who still hesitates chooses the closest answer and writes the doubt in the reason.
- Repeated requests (v1.3): records 3, 8 and 9 ask for the same thing in the same place (the best boba shop at Berkeley). They count as one request, represented by the lowest frame index. The readers' decision on record 3 applies; records 8 and 9 are set to eligible = 0 in eligibility.csv with the code "duplicate of 3", whatever the readers decided. All three stay in the readers' sheets, and the readers' own decisions on 8 and 9 are published unchanged.
- External readers: no financial stake in Studio Pronta, no payment depending on the outcome, not partners, consultants, employees or research collaborators of Studio Pronta, read English well.
- The complete eligibility table (eligibility.csv: frame_index, eligible 1/0) and all signed sheets are published in a public commit before the draw. At least 12 records must be eligible; otherwise the study is amended before any draw.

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
For each study record, only the place is changed to the canton of Geneva; a constraint card lists every explicit need and constraint; translation and adaptation must preserve them. Readers 1 and 2 confirm each adaptation separately; any non-confirmation goes to reader 3. A rejected adaptation is rewritten once; a second rejection is reported in a dated amendment before any AI query. Original text, translation, card and substitution are archived. No record is replaced because it produces inconvenient, homogeneous or null AI outputs.

## Timeline rule
The reader names and eligibility.csv are committed publicly before the draw used. The draw used is fixed by Step 2 only.

## Change log
- v1.0 (29 Dec 2026): first publication.
- v1.0.1 (29 Dec 2026): corrected the informational one-coder count from 79 to 78.
- v1.1 (29 Dec 2026, before any draw): deterministic SHA-256 ranking; third reader; operational criteria; Geneva adaptation confirmed by readers.
- v1.2 (29 Dec 2026, before any draw, after a third hostile review): eligibility is decided for all 52 records before the draw, in reader-specific random order without ranks, so no eligibility decision can depend on the ranking; selection = first 8 eligible in the ranking, pilot = last 4 eligible; disagreement including different exclusion reasons goes to reader 3; research collaborators excluded as external readers; test vectors with independent reproduction; corrected-result rule; licence wording made precise; removal of an unsupported numerical claim. Frame unchanged.
- v1.3 (30 Dec 2026, before any draw and before any reader started): (1) repeated-request rule for records 3, 8 and 9, found while preparing the readers' sheets; without it the draw could select the same request up to three times and the study would have fewer than 8 distinct requests; (2) clarification of criterion b, which readers could have applied to any message naming another city although Step 4 replaces the place. The sheets were prepared by an AI assistant that read the 52 messages; it made no eligibility decision. Frame, random source, ranking algorithm, draw.py and test vectors unchanged (draw.py keeps its v1.2 label).
- v1.4 (30 Dec 2026, before any draw and before any reader started): definition of "business", which criteria a, b and c used without defining; identical invented examples and an instruction for unknown words on every sheet, so that readers without a research background apply the criteria in the same way. Frame, eligibility criteria, random source, ranking algorithm, draw.py and test vectors unchanged.
