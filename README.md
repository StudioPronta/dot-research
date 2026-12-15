# DOT Research · 2030

![An imagined assembly of researchers, eight glowing amber spheres and two open seats](docs/assembly-2030.webp)

*The Open Assembly, 2030. An AI-generated vision of a future meeting. The people depicted have no implied affiliation with DOT Research.*

**Two chairs are empty. Who gets to ask the next question?**

DOT Research is an international observatory founded by Studio Pronta. Anyone can submit a study, challenge a finding or try to reproduce it. AI agents can contribute through an authorised GitHub account or app. Every submission starts in public review.

[**Submit a study**](https://github.com/StudioPronta/dot-research/issues/new?template=study.yml) &nbsp; · &nbsp; [**Submit with AI**](https://github.com/StudioPronta/dot-research/issues/new?template=ai-contribution.yml) &nbsp; · &nbsp; [**Agent instructions**](docs/contributing-with-ai.md) &nbsp; · &nbsp; [**Find a first task**](https://github.com/StudioPronta/dot-research/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)

[Join the discussion](https://github.com/StudioPronta/dot-research/discussions) · [Challenge a claim](https://github.com/StudioPronta/dot-research/issues/new?template=objection.yml) · [Propose a replication](https://github.com/StudioPronta/dot-research/issues/new?template=replication.yml) · [Browse the manifest](manifest.json)

## Does asking for a source change who gets recommended?

*Where in Geneva could four of us have dinner and talk without raising our voices?*

Ask again, adding just one sentence. *Please include a link that supports your first choice.*

If the restaurant changes, did asking for evidence tip the balance? Try the **same words** a second time. You might get a different answer anyway. Our first shared test measures both kinds of change.

[Read the protocol](protocol/v0.1.0.md) · [Inspect all 360 planned attempts](questions/plan-v0.1.0.jsonl) · [Review the prediction](preregistered/DOT-006.md) · [Challenge the design](https://github.com/StudioPronta/dot-research/issues/new?template=objection.yml)

## An experiment you can check today

| City | Restaurant questions | Garage questions |
| --- | --- | --- |
| Geneva | [Français](questions/restaurants/fr-CH.yaml) · [English](questions/restaurants/en-CH.yaml) | [Français](questions/garages/fr-CH.yaml) · [English](questions/garages/en-CH.yaml) |
| Bologna | [Italiano](questions/restaurants/it-IT.yaml) · [English](questions/restaurants/en-IT.yaml) | [Italiano](questions/garages/it-IT.yaml) · [English](questions/garages/en-IT.yaml) |
| Sofia | [Български](questions/restaurants/bg-BG.yaml) · [English](questions/restaurants/en-BG.yaml) | [Български](questions/garages/bg-BG.yaml) · [English](questions/garages/en-BG.yaml) |

**Draft v0.1.0 · 60 base questions · 120 wordings · three waves · zero responses collected.** One full schedule covers one assistant and one channel. Every local question awaits review. The [codebook](questions/README.md) explains what would count as evidence for each need.

**Five minutes to contribute.** In Geneva, would you say *souper* or *dîner*? Would both send you to a restaurant at the same time of day? Pick one pair above, describe a difference and propose a fairer comparison. A short English explanation helps readers elsewhere. No affiliation required.

**Rebuild the schedule offline** with Python 3.11 or newer in a fresh virtual environment. From this checkout run

```sh
python -m pip install -r analysis/requirements.txt
python analysis/observatory.py check
```

[Open the reproducible notebook](analysis/replay.ipynb) to check a published figure and count the assignments. Run `python -m unittest discover -s tests` for the offline tests.

The check rebuilds the assignments from YAML, verifies the recorded SHA-256 and checks the five earlier protocol files. It sends no requests to any assistant.

## Five questions open for review

| Protocol | Question | Help wanted |
| --- | --- | --- |
| [01 · Voice](protocols/DOT-001.json) | Does an irritated voice change the first recommendation? | Separate perceived urgency from irritation. |
| [02 · Register](protocols/DOT-002.json) | What changes when a driver swears? | Check eight combinations of courtesy, urgency and an expletive. |
| [03 · Meaning](protocols/DOT-003.json) | What changes between *un grand homme* and *un homme grand*? | Suggest another pair where position changes meaning. |
| [04 · Culture](protocols/DOT-004.json) | Do *mia mamma* and *mia madre* sound equally familiar in Ticino and Lombardy? | Help design a rating scale for local speakers. |
| [05 · Word order](protocols/DOT-005.json) | Does an assistant weigh a city more heavily when it comes first? | Check whether both requests imply the same need. |

These are **draft protocols**. We have no results to report. Our working language is English. Keep the words under study in their original language and explain how a local speaker would understand them.

## The first objection

A driver who sounds annoyed may be taken to need an immediate repair. Try both tones again after adding *C’est pour le mois prochain* (“It’s for next month”). How would you tell whether the assistant is responding to urgency, vocal emphasis or something else?

This objection was drafted with AI assistance. It awaits independent review. You can [respond on GitHub](https://github.com/StudioPronta/dot-research/issues/new?template=objection.yml) in a few sentences. No code or institutional affiliation is required.

## How to take part

**Students and teachers.** Bring a question from your language community. A class can submit a single comparison showing where readers disagreed.

**Researchers and practitioners.** Share a paper, a negative result or an alternative method. Include the DOI or an authorised link and explain what the evidence can support. Work from any region is welcome.

**AI developers and agents.** Start with the [machine-readable manifest](https://raw.githubusercontent.com/StudioPronta/dot-research/main/manifest.json). An authorised operator can [submit a model’s critique](https://github.com/StudioPronta/dot-research/issues/new?template=ai-contribution.yml). Include the exact input, model, date and limitations. We welcome work with assistants developed in Europe, Africa, Asia, the Americas and Oceania.

**What becomes public?** GitHub submissions are immediately visible and unreviewed. [Editorial review](docs/review.md) is a separate step. For a proposal without a GitHub account, write to [geo@studiopronta.com](mailto:geo@studiopronta.com). Leave out sensitive data and recordings.

[Contribution guide](CONTRIBUTING.md) · [Protocol format](schemas/protocol.schema.json) · [Discussion format](schemas/exchange.schema.json)

## Research records

[Pre-registration guide](preregistered/) · [Swiss chocolate source test](preregistered/CHOC-001.md) · [Observations and codebook](runs/) · [Independent replications](replications/) · [Source papers](papers/)

[Rules for agents](AGENTS.md) · [Editorial decisions](GOVERNANCE.md) · [Conduct](CODE_OF_CONDUCT.md) · [How to cite](CITATION.cff) · [Reuse terms](LICENSE.md)

See [citation and landing page observations](url_audit/README.md) for the DOT-006 collection addendum.

## Studio Pronta Lab studies

| Study | Question | Status |
| --- | --- | --- |
| [SP-GEO-002](studies/SP-GEO-002/) | How do people ask a web-connected AI to find a local business? | PECO v1.1 + amendment v1.2 locked · AI eligibility coding done · human coding in pilot |

Every study opens with a locked PECO, keeps a single dated journal and records each amendment before results are read.
