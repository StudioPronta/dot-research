# Persona-GEO · Question draw protocol · v1.0.1
Studio Pronta Lab · 29 Dec 2026 · master language English

## Purpose
Select 8 real user requests for a local business, by a random draw that neither Studio Pronta nor any AI system can influence. The study then varies only who asks (DOT styles), never the need itself.

## Why not an AI draw
Language models do not draw at random. In our own test (Ange-Diable-100, 13 Dec 2026), Qwen 1.7B chose option 1 out of ten identical options 42 times in 100 and never chose anything but option 1. An AI draw would replace chance by a model preference.

## Frame
- Source: Search Arena 24k (lmarena-ai/search-arena-24k, CC BY 4.0), file sa24k.parquet, SHA-256 e2277c5adf9eec39f86fac99927a2902d4ccb5406c6bc01678afc10b22382262.
- Eligible: conversations coded LOCAL by both independent AI coders of SP-GEO-002 (Qwen3 8B local and Mistral), codebook v1.1. N = 52. Rule chosen before the draw: agreement of both coders, the conservative option (one coder only: 78; Mistral 65 LOCAL, Qwen 65 LOCAL, 52 in common).
- File: frame.csv, one line per conversation, frame_index 1 to 52, in ascending sa24k row order. It holds row numbers and codes only, no conversation text.
- Known limits: the SP-GEO-002 keyword pre-filter targeted food service, health and food retail, so the frame over-represents these sectors; no conversation in the frame was coded HEALTH by either coder. Languages (Mistral coding): en 35, de 3, it 3, ru 3, fr 2, ko 2, zh 2, ro 1, vi 1.

## Random source
The first Swiss Lotto draw held after both (1) the public commit of this protocol, frame.csv and draw.py and (2) the public commit naming the external reader (see below). Numbers are taken from the official Swisslos results. A dated screenshot of the official result page is archived.

## Procedure
1. Publish this file, frame.csv and draw.py with their SHA-256. Record the commit time.
2. Name the external reader in a separate public commit before 17:00 UTC on a draw day. If the reader is named later, the next draw applies.
3. After the draw, run: python3 draw.py <date> "<six numbers>" <Lucky Number>. Archive the full output.
4. Ranks 1 to 8 are the primary questions. Later ranks are replacements, used strictly in order.

## Replacement rule (fixed before the draw)
A drawn conversation is replaced by the next rank only if at least one of these holds:
a. it names the business it wants (branded request) rather than asking to choose one;
b. the need cannot be served by businesses located in the canton of Geneva (for example it is tied to a foreign landmark or a product with no seller in Geneva);
c. it is not a request to choose between businesses.
When no criterion clearly applies, the question is kept.

## Readers
Two readers decide separately: Michael Philippe (Studio Pronta) and one external reader. A conversation is replaced only if both readers, independently, say it meets the same criterion. Any disagreement keeps the question. Neither reader can therefore remove a question alone.

External reader requirements:
- no financial stake in Studio Pronta and no payment that depends on the outcome;
- not a partner, consultant or employee of Studio Pronta;
- reads English well;
- has not seen the drawn list before receiving the reading sheet.

What each reader receives: the drawn conversations in rank order (original first user message, plus one machine translation into English for non-English messages, produced once and given identically to both readers), and this replacement rule. Nothing else: no AI answers, no study hypotheses.

What each reader returns, alone and without discussing: for each conversation, "keep" or "replace", the letter (a, b or c) when "replace", and one sentence of reason. For criterion b, the reader may search the web and gives the link checked. Sheets are signed with name and date and archived unchanged.

Reading stops when 8 questions are kept. Reader decisions are published with the study.

## Adaptation to Geneva
Only the place is changed to Geneva. The need stays as the user wrote it. Native writers then produce the French and English versions and the DOT style variants, under a separate, locked writing guide.

## Change log
- v1.0.1 (29 Dec 2026, before any draw): corrected the informational count for the one-coder rule from 79 to 78. The frame (52), the script and every rule are unchanged.
