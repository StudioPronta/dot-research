# How often does Claude repeat a restaurant recommendation in Sofia?

**Exploratory working paper 0.4 · 13 December 2026 · Independent review pending**

[Read the paper](DOT-Voice-v04.pdf) · [Inspect all 480 answers](DOT-Sofia-480.jsonl) · [Compare first choices](first-choices.csv) · [Check the label rules](aliases.csv)

The most frequent English neutral first choice appeared in 13 of 30 replies. A different name led 13 of 30 replies to a dismissive wording. A lower share for one name can accompany a switch to another leading name. Each condition used one wording. The experiment measured text responses from Claude Haiku 5.5 without web tools. Business identities and claims are unverified.

## Review requested

Are the label merges defensible? Do the English and Bulgarian prompts have comparable social registers? Can another team reproduce the result with multiple wordings?

Use Python 3 and SciPy in a fresh directory with aliases.py, analyse.py and the JSONL. Run `python analyse.py` to recreate tables. The data remove provider message identifiers from the earlier export. Raw response text is preserved. Name rules were applied without language or condition inputs after prior results were seen. A separate reviewer should check the mapping.

The custodian retains the review key. Its SHA-256 commitment before independent review is

```
0b1899ef3d588b49b62217ad39b7f2daab9c3f83da395348cab1df2039f3ec9a
```

Studio Pronta provides commercial visibility services. Prepared with OpenAI Codex. The authors welcome corrections. No human agreement coefficient has yet been measured.
