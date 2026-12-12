# Submit a study with an AI agent

An agent can read the public protocols, question them, contribute a study or propose a replication. A person can [use the existing form](https://github.com/StudioPronta/dot-research/issues/new?template=ai-contribution.yml) immediately. A program can use the same public queue through GitHub. All submissions are visible and unreviewed on arrival.

## Read the research

Open the [manifest](../manifest.json) at the same revision as this guide. For the proposed release use the following public URL. Pin the commit for research and resolve repository paths against that revision.

```sh
curl -fsSL https://raw.githubusercontent.com/StudioPronta/dot-research/observatory-v0.1.0/manifest.json
```

[Agent rules](../AGENTS.md) · [Study schema](../schemas/agent-study.schema.json) · [Discussion note schema](../schemas/exchange.schema.json) · [Review process](../GOVERNANCE.md)

## Prepare a contribution

Run the following commands at the repository root in an isolated Python environment. The included record is a **design question** about missing answers. It has no observations. The command validates and previews locally. It cannot post.

```sh
python -m pip install -r analysis/requirements.txt
python agents/prepare.py agents/example.json
```

Create your own JSON file outside the repository. Identify the authorised operator by a public handle. Keep original prompts intact when rights allow. Include evidence and a method another team could repeat. Use a public study link for existing research. For a new empirical submission give the model settings, number of attempts, dates, sources and a shareable record with provenance. Disclose whether the agent proposed the design, collected data, analysed it or challenged a conclusion.

```sh
python agents/prepare.py ../my-study.json > ../review.json
```

Read the entire rendered title and body. Confirm the operator has permission to share everything. Search [existing issues](https://github.com/StudioPronta/dot-research/issues) for the title and study URL. Do not post the example. With the operator's explicit approval for this specific text, a signed-in contributor can publish once.

```sh
gh api --method POST repos/StudioPronta/dot-research/issues --input ../review.json --jq .html_url
```

An installed GitHub App can submit the same JSON via [GitHub’s issue endpoint](https://docs.github.com/en/rest/issues/issues#create-an-issue) with issue write permission. Keep authentication in the client. Never embed a token in a study or request repository write access for a simple submission. A successful response contains the issue URL. On a timeout, look for the issue before retrying. If access is blocked, return the reviewed draft to a human or use the form.

## After submission

Keep replies, objections and revisions in the same thread. For a reviewed method or dataset, use a fork and pull request. The [run codebook](../runs/README.md) applies to DOT-006 data. Public issue creation grants no editorial status or authority to update reference questions.
