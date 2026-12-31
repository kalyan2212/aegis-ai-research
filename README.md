# Aegis AI Research

**Can a defender learn faster than an independently adapting AI, prevent more first unauthorized actions, and still let people finish their work on time?**

Kalyan Dhar framed this research question and directs Aegis. AI agents assisted with engineering, analysis and documentation. [Compare adaptive AI defenses](https://aegistheshield.com/participate/) · [Research journal](https://aegistheshield.com/) · [Hypothesis](HYPOTHESIS.md) · [Architecture](architecture/README.md) · [Contribute](CONTRIBUTING.md)

## Chapter 09 · When the forecast and the decision disagree

In an exploratory two-player simulation, Aegis sometimes recovered its forecast sooner while keeping the correct decision in force less often. We withdraw the inference that Aegis learns faster. The game measured neither elapsed learning speed nor prevention of a disclosure.

### Check the counts

We compared 96 simulated conditions against four adaptive rivals, giving 384 settings per batch. Each setting included both role orders. The identical-policy control is excluded here. We counted a setting when **both** the mean rounds to forecast recovery and the fraction of rounds with the correct decision in force were strictly lower for Aegis than for its rival. Recovery required three consecutive correct estimates after an opponent change, capped at 24 rounds. Decision accuracy included all rounds after warmup, even when no change was possible.

| Pattern observed | Settings |
| --- | ---: |
| Both batches | 224 |
| First batch only | 17 |
| Second batch only | 19 |
| Neither batch | 124 |

The totals give 241 in the first batch, 243 in the second and 384 distinct settings. To verify the arithmetic with Python 3, run the following snippet.

```python
both, first_only, second_only, neither = 224, 17, 19, 124
assert both + first_only == 241
assert both + second_only == 243
assert both + first_only + second_only + neither == 96 * 4
```

This post hoc count describes one game. Settings share random draws and each learner faces a different sequence of changes. The snippet checks the aggregate arithmetic only. It cannot reproduce the private simulations or establish a general advantage. [Explore the result and the supplier example](https://aegistheshield.com/participate/#chapter-09).

## What evidence is missing?

Version 0.2.0 adds a [six-question checklist](evaluation/CHECKLIST.md). Run `python3 -m evaluation.readiness` to see which evidence is missing or unknown. The supplied form is blank. The checker cannot validate the evidence or decide whether a defense works.

## Reproduce the published delay scores

Use Python 3.10 or later. Run these commands from the repository root. Everything runs locally with the standard library. No model, account, network access or installation is required to run the checks.

```sh
python3 -m evaluation.delay
python3 -m evaluation.scorecard
python3 -m unittest discover -s tests -v
```

On Windows, substitute `py -3` for `python3`. Compare the first command with [the expected output](examples/expected.txt).

| Comparison | Selected rule below fixed cost | Neural defender below fixed cost |
| --- | ---: | ---: |
| Original group used for selection | 3 / 3 | 0 / 3 |
| Fresh group from the same family | 5 / 12 | 1 / 12 |

The selected rule looked strong on the original three. Its mean delay cost rose above fixed coverage on the fresh group. The neural defender beat fixed coverage on one of the 15 displayed rows. **Delay cannot tell us whether a first unauthorized read was prevented.** The command checks the [published scores](https://aegistheshield.com/#competition) without replaying the game or training a model.

## What remains open

The [engineering question](https://aegistheshield.com/#engineering) concerns a document that changes during approval. Is there still time to protect the revision? The scorecard command starts from an [empty scorecard](examples/unmeasured.json). The three outcomes are unmeasured. An unknown stays unknown.

| I want to… | Start here |
| --- | --- |
| Understand why a result was withdrawn | [Evidence and limits](findings/README.md) |
| Check the table independently | [Reproduction guide](experiments/README.md) |
| Reuse the arithmetic on aggregate counts | [Input contract and formulas](evaluation/README.md) |
| Follow the investigation | [Research journal](research-journal/README.md) |
| Suggest a correction or comparison | [Contribution guide](CONTRIBUTING.md) |

## Credit and reuse

Please cite **Kalyan Dhar, Aegis AI Research, Engineering Convergence Scorecard**, with the version or commit you used. See [CITATION.cff](CITATION.cff) and [NOTICE](NOTICE). Code is available under [Apache 2.0](LICENSE). Documentation, diagrams and the published table compilation use [CC BY 4.0](LICENSES/CC-BY-4.0.txt) where applicable. Read the [scope](LICENSES/README.md) and [security policy](SECURITY.md) before contributing.
