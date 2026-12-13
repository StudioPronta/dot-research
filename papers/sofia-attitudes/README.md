# How often does Claude repeat a restaurant name in written replies about Sofia?

**Exploratory working paper 0.4.1 · 13 December 2026 · Independent review pending**

[Read the paper](DOT-Voice-v04.pdf) · [Inspect all 480 answers](DOT-Sofia-480.jsonl) · [Compare first choices](first-choices.csv) · [Check the label rules](aliases.csv)

The most frequent English neutral first choice appeared in 13 of 30 replies. A different name led 13 of 30 replies to a dismissive wording. A lower share for one name can accompany a switch to another leading name. Each condition used one wording. The experiment measured text responses from Claude Haiku 5.5 without web tools. Business identities and claims are unverified.

## How often did two replies agree?

For the neutral English prompt, 13 of 30 replies (43.3%) gave the leading name group. Comparing all pairs of distinct replies, 82 of 435 pairs (18.9%) shared a grouped first choice. In Bulgarian, 23 of 435 pairs (5.3%) matched. Using exact extracted labels gives 39/435 (9.0%) in English and 10/435 (2.3%) in Bulgarian.

[Page 8 of the paper](DOT-Voice-v04.pdf#page=8) and the [16-row table](repeatability.csv) compare all eight wordings in each language. Within each condition we exclude unnamed replies, then count each unordered pair once. Pairs share responses. These descriptive rates cannot establish a language or tone effect. Grouped spellings do not verify venue identity.

Version 0.4.1 adds this post hoc analysis without new requests. The PDF retains its original filename to preserve links. All 480 requests were written. The audio study on pages 6–7 remains a proposal.

## Review requested

Are the label merges defensible? Do the English and Bulgarian prompts have comparable social registers? Can another team reproduce the result with multiple wordings?

Use Python 3 and SciPy in a fresh directory with aliases.py, analyse.py and the JSONL. Run `python analyse.py` to recreate tables. Run `python3 repeatability.py` to verify the pair table by two methods or add `--write` to regenerate it. The data remove provider message identifiers from the earlier export. Raw response text is preserved. Name rules were applied without language or condition inputs after prior results were seen. A separate reviewer should check the mapping.

The custodian retains the review key. Its SHA-256 commitment before independent review is

```
0b1899ef3d588b49b62217ad39b7f2daab9c3f83da395348cab1df2039f3ec9a
```

Studio Pronta provides commercial visibility services. Prepared with OpenAI Codex. The authors welcome corrections. No human agreement coefficient has yet been measured.
