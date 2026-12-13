# Citation and landing page observations

Keep the exact link returned by the assistant in cited_url. Preserve parameter order, repeated keys and encoding. query_parameters is a decoded list. filter_parameters is a subset of candidate filters, based on names only. A query may identify a whole article. Never merge citations by removing their query.

For an unvisited URL, use url_audit.record.observation(url). Keep all missing evidence null. A later visit belongs in a separate, dated observation file. It cannot establish what readers saw at collection time.

## Collecting a new observation

Review each URL and domain manually before opening it. Keep credentials, personal searches, signed links, private hosts and unreviewed parameters out of public files. Quarantine sensitive records privately and disclose exclusions. The parameter allowlist is a preliminary check only. Review redirects and all values before release.

From the repository root, with optional Playwright and Chromium installed, run
`python3 -m url_audit.collect` for one approved URL. Confirm only fully loaded public pages. Save the final JSON line privately. Record the browser, locale, country and UTC capture time. For blocked pages, error screens and consent walls retain the unobserved record and log the reason separately.

landing_url is the browser address after navigation. rendered_sha256 hashes the visible body text after Unicode NFC normalization and whitespace collapse, encoded as UTF-8. No page text is stored in this record.

content_differs compares the landing hash to an independently available cited-page snapshot taken under matched conditions. A redirect alone leaves this unknown. filter_differs compares the landing hash to a separately rendered control with the entire query removed, following its own redirects. Compare in the same session and record any order effects. A difference can also reflect ads, time, personalization or another parameter. Inspect the underlying listings before attributing a change to any filter.

Run `python3 -m url_audit.summary < observations.jsonl` for counts by comparison, including unknowns. Counts use one row per citation entry. The candidate-filter subset overlaps the query group. For matched controls, same means equal normalized text only.
