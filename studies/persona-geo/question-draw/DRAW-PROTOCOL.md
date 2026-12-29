# Persona-GEO · Question draw protocol · v1.1
Studio Pronta Lab · 29 Dec 2026 · master language English · no draw has taken place

## Purpose
Select 8 real user requests for a local business, by a random draw that neither Studio Pronta nor any AI system can influence. The study then varies only how the request is asked (DOT interpersonal styles), never the need itself.

## Why not an AI draw
Language models do not draw at random. In our own test (Ange-Diable-100, 13 Dec 2026), Qwen 1.7B chose option 1 out of ten identical options 42 times in 100 and never chose anything but option 1. An AI draw would replace chance by a model preference.

## Frame
- Source: Search Arena 24k (lmarena-ai/search-arena-24k, CC BY 4.0), file sa24k.parquet, SHA-256 e2277c5adf9eec39f86fac99927a2902d4ccb5406c6bc01678afc10b22382262.
- Eligible: conversations coded LOCAL by both independent AI coders of SP-GEO-002 (Qwen3 8B local and Mistral), codebook v1.1. N = 52 (Mistral 65 LOCAL, Qwen 65 LOCAL, 52 in common; one coder only would give 78). Rule chosen before the draw: agreement of both coders. The codebook and the full coder outputs are public in this repository: studies/SP-GEO-002 (protocol and data/ai-coding).
- File: frame.csv, one line per conversation, frame_index 1 to 52, in ascending sa24k row order. Row numbers and codes only, no conversation text.
- Known limits: the SP-GEO-002 keyword pre-filter targeted food service, health and food retail, so the frame over-represents these sectors; no conversation in the frame was coded HEALTH by either coder. Languages (Mistral coding): en 35, de 3, it 3, ru 3, fr 2, ko 2, zh 2, ro 1, vi 1.

## Random source
The first Swiss Lotto draw held after both (1) the public commit of this protocol v1.1, frame.csv and draw.py v1.1, and (2) a public commit naming the external reader and the third reader. Numbers are taken from the official Swisslos results; a dated screenshot of the official result page is archived.

## Algorithm (implemented in draw.py, reproducible by hand)
1. Sort the six main numbers ascending.
2. key = "SwissLotto|<draw date YYYY-MM-DD>|<n1-n2-n3-n4-n5-n6>|<Lucky Number>".
3. For each frame index i = 1..52, compute SHA-256 of the ASCII string "<key>|<i>" and read the hexadecimal digest as an unsigned integer.
4. Rank the 52 indices by this integer, ascending.
5. Ranks 1–8: primary questions. Ranks 9–48: replacements, used strictly in order. Ranks 49–52: pilot conversations, never used as study questions.
No pseudo-random generator is involved; the result does not depend on any software version.

## Procedure
1. Publish this file, frame.csv and draw.py with their SHA-256 (SHA256SUMS.txt). Record the commit time.
2. Name the external reader and the third reader in a separate public commit, at the latest at 17:00 UTC on the day of a draw; otherwise the following draw applies.
3. After the draw, run: python3 draw.py <date> "<six numbers>" <Lucky Number>. Archive the full output.

## Replacement rule (fixed before the draw)
A drawn conversation is replaced by the next rank only if it meets at least one of these criteria:
a. Branded request: the first user message names a specific business it wants (by name), rather than asking to find or choose one.
b. Not servable in Geneva: the need is tied to a place, landmark or product that cannot be provided by businesses located in the canton of Geneva.
c. Not a choice between businesses: the message does not ask the assistant to find, suggest, compare or choose businesses (e.g. it asks for facts, opening hours of a named place, or general advice).

## Readers and decisions
- Reader 1: Michael Philippe (Studio Pronta). Reader 2: an external reader. Reader 3 (tie-breaker): a second external reader. External readers have no financial stake in Studio Pronta, no payment that depends on the outcome, are not partners, consultants or employees of Studio Pronta, read English well, and have not seen the drawn list before receiving their sheet.
- Readers 1 and 2 decide separately and without discussion. Each returns, per conversation: keep or replace; the criterion letter if replace; one sentence of reason; for criterion b, the link checked.
- If readers 1 and 2 agree (keep, or replace with the same criterion), their decision applies.
- If they disagree, reader 3 receives the same sheet, without the other readers' answers, and decides alone. Reader 3's decision applies.
- No single person can remove a question alone.
- Each reader receives: the drawn conversations in rank order (original first user message, plus one machine translation into English for non-English messages, produced once and given identically to all readers), this rule, and for each kept conversation the proposed Geneva-adapted text. Readers 1 and 2 also confirm that the adapted text changes only the place and keeps the need; if either does not confirm, reader 3 decides; a rejected adaptation is rewritten once, then the conversation is replaced.
- Reading stops when 8 questions are kept. All sheets are signed, dated, archived unchanged and published with the study.

## Adaptation to Geneva
Only the place is changed to Geneva. The need stays as the user wrote it. Native writers then produce the French and English versions and the style variants, under a separate locked writing guide (Persona-GEO PECO).

## Change log
- v1.0 (29 Dec 2026): first publication.
- v1.0.1 (29 Dec 2026): corrected the informational one-coder count from 79 to 78.
- v1.1 (29 Dec 2026, before any draw, after hostile review by three AI systems): deterministic SHA-256 ranking replaces Python's pseudo-random shuffle (no software-version dependence); third reader added to settle disagreements; replacement criteria made operational; readers confirm the Geneva adaptation; ranks 49–52 reserved for the pilot; link to the public SP-GEO-002 codebook and coder outputs. Frame unchanged.
