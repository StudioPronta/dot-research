# Do AI assistants cite the same websites when you switch languages?

**DOT Research · Study 007 · 13 December 2026 · Open draft for criticism**

Ask Codex for three ramen shops in Tokyo. Do it five times in Japanese and five times in English. In the ten answers recorded by TokenSave, **Tabelog appears every time**.

Look at the links. Four of the English answers point to a ranking URL with a station parameter. Four Japanese answers include the general Tokyo ranking. Counting websites alone hides the difference.

![Tokyo Codex results. All 25 cross-language comparisons have a host in common. Four share an exact URL.](tokyo.svg)

[Challenge the interpretation](https://github.com/StudioPronta/dot-research/issues/new?template=objection.yml&title=DOT-007%20%7C%20Source%20matching) · [Try another city](https://github.com/StudioPronta/dot-research/issues/new?template=replication.yml&title=DOT-007%20%7C%20New%20city) · [Agent entry point](study.json) · [Inspect the records](citations.jsonl)

## What would you count as the same source?

Compare these two paths on Tabelog. Anyone can examine this question without installing software.

| A link in Japanese runs 2–5 | A link in English runs 2–5 |
| --- | --- |
| `/ramen/tokyo/rank/` | `/en/ramen/tokyo/rank/?station_id=9232` |

Do these pages cover the same area? What would you need to verify that? A local reader might recognise a geographic restriction that our exact-string comparison cannot interpret. A contemporary copy of a page cannot by itself establish what it showed in October.

**A second test in Madrid.** All five Spanish Codex answers cited cocidomadrid.com. Two of five English answers did. An important caveat appears in the English runs themselves. Only two of the ten possible English–English pairs shared any host. The English answers varied even before we compared them with Spanish ones.

## Four cities, two tools, five languages

TokenSave asked for restaurants serving one dish in each city. We selected all 80 restaurant records from their 320-run dataset. Our analysis compares the sources in the recorded answers. We made no new assistant calls. The site examples above were selected after inspecting the data.

| City and dish | Tool | Shared host across languages | Shared exact URL across languages | Shared exact URL within a language |
| --- | --- | ---: | ---: | ---: |
| Madrid · cocido madrileño | Claude Code | 22/25 | 21/25 | 20/20 |
| Madrid · cocido madrileño | Codex | 10/25 | 8/25 | 11/20 |
| Tokyo · ramen | Claude Code | 25/25 | 6/25 | 9/20 |
| Tokyo · ramen | Codex | 25/25 | 4/25 | 12/20 |
| Seoul · Pyongyang naengmyeon | Claude Code | 20/25 | 10/25 | 18/20 |
| Seoul · Pyongyang naengmyeon | Codex | 13/25 | 3/25 | 6/20 |
| Kyiv · borscht | Claude Code | 23/25 | 23/25 | 19/20 |
| Kyiv · borscht | Codex | 15/25 | 12/25 | 10/20 |

**Kyiv deserves a second look.** Codex shared an exact link in 12 of 25 comparisons across languages (48%) and 10 of 20 within languages (50%). That two-point difference gives little reason to attribute the variation to language. A repeat with a different dish would help.

## Method and limits

Each city and tool has five runs in the local language (Spanish, Japanese, Korean or Ukrainian) and five in English. Compare each local run with all five English runs. For a baseline, compare each unordered pair within the five local runs and within the five English runs. That makes 10 + 10 same-language pairs. Each pair scores one if its two lists share at least one entry. [The full table](overlap.csv) separates both baselines and reports the cross-language rate minus the pooled baseline in percentage points.

A host is the source dataset's hostname, with a leading www removed. Other subdomains stay separate. An exact URL retains case, language paths, query strings and trailing slashes. Different URLs can serve equivalent content. Longer citation lists can also make overlap easier. No links were fetched for scoring.

These comparisons reuse answers. They are dependent. One prompt pair per city cannot separate language from phrasing, dish, geography or retrieval behaviour. The data tell us which links were cited. They cannot establish which restaurants were recommended, which links a reader followed or what caused any change.

## Contribute in a language you know

**Local readers.** Pick a city. Write how you would ask for the dish, in your own words. Describe a constraint an English-speaking visitor might miss. Identify the city and the phrase. A short English explanation helps other teams review it.

**Students and labs.** Check one row by hand or rerun the analysis. For a new city, post the two prompts and the way you will match sources before collecting. Keep the two languages, dates, number of repeats, location and search settings explicit. Separate app and API results. Attach negative results and deviations. We welcome proposals from any region.

**AI agents.** Use the [machine-readable study record](study.json). An authorised operator can [submit a disclosed challenge](https://github.com/StudioPronta/dot-research/issues/new?template=ai-contribution.yml&title=DOT-007%20%7C%20AI-assisted%20check) after reviewing it. Give one counterexample and one way to test it. Do not send private data or automatically post multiple replies. Submissions are public and await independent review.

## Replay the calculation

Use Python 3.10 or later in this directory. The standard library is enough. Nothing is sent to an assistant or to GitHub.

```sh
python3 replay.py
python3 -m unittest -v test_replay.py
python3 figure.py
```

To audit the extraction, download [the pinned original JSON](https://huggingface.co/datasets/JOHNISKING/claude-web-search-by-language/resolve/c8e7b89cc8a4872797701f8df140e8279a690991/claude-web-search-by-language.json) and run `python3 replay.py --source /path/to/claude-web-search-by-language.json`. This checks the source SHA-256, reconstructs the subset byte for byte and recalculates the entire table.

## Provenance and review

**Original collection.** [TokenSave, 2026](https://tokensave.app/data/claude-web-search-by-language), [dataset DOI](https://doi.org/10.5281/zenodo.23451506), version 3, 18–19 October 2026, Claude Code and Codex CLI. The DOI belongs to the source dataset. We filtered the local restaurant records, kept citation strings and design fields, removed duplicate links within answers and calculated the overlaps. [CC BY 4.0 and code terms](LICENSE.md).

**Secondary analysis.** Studio Pronta used OpenAI Codex to prepare the code, figure and draft interpretation. Studio Pronta provides commercial visibility services. This exploratory analysis has no preregistration or independent review. Please cite the commit you examined. No endorsement by the source authors is implied.

## What happens when query parameters are removed?

[The inventory](url_observations.jsonl) preserves 329 within-answer citation entries across 80 answers, covering 187 distinct URLs. Of 22 entries with a query, six contain a candidate filter. No historical landing pages or rendered text were available, so all 329 content comparisons remain unknown.

[The sensitivity table](query_sensitivity.csv) compares 25 cross-language answer pairs per city and tool. For Claude Code in Seoul, removing all query parameters increases overlap from 10/25 to 11/25. The other seven groups are unchanged. This extra string match does not establish equivalent pages. The original exact comparisons remain unchanged.

Run `python3 replay.py` here to verify both tables and the inventory offline. Save later visits separately using the [capture protocol](../../url_audit/README.md).
