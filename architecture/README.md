# Architecture of the offline evaluator

The package keeps historical delay arithmetic and the proposed evaluation separate. There is no path from the old delay table to the new outcomes.

```mermaid
flowchart TD
    A["Published score table"] --> B["examples/delay.csv"]
    B --> C["Validate cohorts and unique seeds"]
    C --> D["Mean costs and strict win counts"]
    E["Aggregate counts or unknowns"] --> F["Validate counts and matching declaration"]
    F --> G["Elapsed-time improvement gap"]
    F --> H["First-loss rate differences"]
    F --> I["On-time margin and control gap"]
```

| Component | Responsibility | Boundary |
| --- | --- | --- |
| [Delay reader](../evaluation/delay.py) | Validate the two cohorts and recompute summaries from rounded values | No model training, no inference about access |
| [Scorecard](../evaluation/scorecard.py) | Validate counts and compute differences as fractions before display | Cannot verify the caller's matching declaration |
| [Tests](../tests/test_evaluation.py) | Check arithmetic, missing values, duplicate rows, ties and invalid inputs | Test fixtures are software checks only |

Both commands read local files and write results to standard output. Neither contacts a service, requests credentials, collects telemetry or controls access. An evaluator still needs independent evidence of case selection, timing, fair controls and measurement quality.
