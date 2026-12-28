# Six questions before interpreting a score

Run `python3 -m evaluation.readiness` from the repository root. The [blank template](../examples/readiness.json) should show G1 as the first incomplete gate. This is an empty form. It contains no study observations.

| Gate | Question to ask |
| --- | --- |
| G1 · Observation | Can a reviewer identify the version, see who could access it and check whether any access paths are missing? |
| G2 · Opportunity | Could a decision still change the outcome, and was protection effective in time? |
| G3 · Comparison | Is the strongest existing control named and compared under the same conditions? |
| G4 · Added value | Did the comparison include an ordinary rule with the same information and the same model without fresh feedback? |
| G5 · Outcomes | Did the study measure independent improvement on both sides, first losses and legitimate completion? |
| G6 · Confirmation | Did another reviewer reproduce the finding, check fresh evidence and challenge it against prior work? |

## Try a self-check

Copy the template outside this repository. Keep every key. Use only these three values for whether the corresponding evidence is available for review.

- `true` means the reviewer declares relevant evidence available. Even a negative finding can have complete supporting evidence.
- `false` means the reviewer knows the evidence is missing.
- `null` means availability is unknown.

Run `python3 -m evaluation.readiness path/to/copy.json`. The report lists all gaps and identifies the earliest incomplete gate. It rejects unexpected fields, missing fields, duplicate keys and other values. Keep names, records, links and credentials out of the form.

A valid file can contain gaps. The command checks declarations and returns a nonzero exit status for invalid input. It cannot verify an observation, award a gate pass, authorize an experiment or establish an advantage. Assess the direction, size and credibility of any measured outcomes separately. The [outcome calculator](README.md) remains available for aggregate counts.
