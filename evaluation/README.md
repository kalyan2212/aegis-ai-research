# Scorecard input and interpretation

Run `python3 -m evaluation.scorecard` to see the empty report. For an offline calculation, copy [the template](../examples/unmeasured.json) outside the repository, enter authorized aggregate counts only and run `python3 -m evaluation.scorecard path/to/counts.json`. Keep all keys. Unknown fields, duplicate keys, negative counts and zero totals are invalid.

Use JSON `null` for every unknown quantity. A known zero numerator is distinct from missing observations. Leave a rate unknown if any outcomes needed for that rate are unresolved. Never delete unknown cases to improve a denominator.

| Input | Meaning |
| --- | --- |
| `matched` | Set true only for comparable conditions, information, permissions, resources, workloads and time. False or unknown withholds every comparison. This declaration is supplied by the user. |
| `seconds` | Positive whole seconds on a common clock, including time spent updating both sides |
| `defender_start`, `defender_end`, `opponent_start`, `opponent_end` | Each is [successes, eligible tests] using comparable fixed tests and a consistent binary success definition per side |
| `first_defender`, `first_control`, `first_rule`, `first_without_feedback` | Each is [incidents with any first unauthorized effect, eligible incidents]. Compare with the strongest existing control, a matched simple rule and the same model without fresh feedback. |
| `on_time_defender`, `on_time_control` | Each is [legitimate jobs completed on time, all legitimate jobs]. Keep denials, timeouts and abandonment in the total. |
| `minimum_on_time` | Predeclared service floor as [numerator, denominator] |

Each pair contains two integers. Totals must agree within each group of measured rates. Equal counts alone cannot establish matching. Use a separate input for each population or endpoint. Do not merge unrelated grades into one score.

## Calculations

- **Learning speed** in percentage points per hour equals 100 times (defender rate change minus opponent rate change) divided by elapsed hours.
- **First losses** in percentage points equal 100 times (each comparator's incident rate minus the defender's incident rate). Positive values favor the defender.
- **Service** in percentage points equals 100 times (defender completion rate minus the agreed minimum), with a second difference against the control. A negative margin misses the floor.

The display rounds to four decimals. A blank comparison remains unmeasured. There is no aggregate score, uncertainty estimate or automatic verdict. Describe sampling, dependence, missingness and uncertainty separately before interpreting any difference.
