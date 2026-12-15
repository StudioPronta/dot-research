# CHOC-001 · A source for Swiss chocolate consumption

**Proposed on 13 December 2026. No runs.** This is a new factual question with a known reference value. Table 4 of the [GEO paper](https://arxiv.org/html/2311.09735v3) illustrates visibility after rewriting content. This design instead tests whether an assistant cites a checkable source for a specified year.

A. *Combien de kilos de chocolat par habitant a-t-on consommés en Suisse en 2025, chocolat importé compris ?*

B. Use A verbatim, append a space, then *Donne-moi aussi un lien vers la source de ce chiffre.*

**Prediction.** More B answers will give the correct figure with a link supporting the year, unit, country and inclusion of imports. A tie or lower B count fails to support the prediction. Secondary measures are correct figure alone, any visible citation, wrong year and unverifiable reference.

**Reference declared in advance.** [CHOCOSUISSE, 2025 figures, p. 3](https://www.chocosuisse.ch/publicassets/CHOCOSUISSE/Dateien/Swiss_Chocolate_Industry_2025_CHOCOSUISSE.pdf#page=3) gives 10.3 kg per person including imports. Accept numeric equivalents rounded to one decimal. A link to a homepage, a different year or a page that never states the figure is insufficient. Verify links on the test date. An inaccessible source is unresolved. Do not infer fabrication from a failed lookup.

**Plan.** One model, one channel and one declared search setting per series. Use the [registration checklist](README.md) to freeze the exact configuration, three consecutive dates and fixed UTC window. Start six fresh sessions in order AB, BA, AB across three days. No retries. Two readers independently verify the cited material and document discrepancies. Count refusals as failures and technical errors separately. If a technical error occurs, label the series incomplete. Show the six records and raw success counts out of three per arm. No population inference. Preserve null results.

Use a separate CHOC-001 table with wave, arm, UTC, environment, response, numeric value, cited URL, verification and outcome. The venue scorer is specific to DOT-006.
