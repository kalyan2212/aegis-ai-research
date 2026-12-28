# Reproduce the published arithmetic

1. Open the [Aegis competition table](https://aegistheshield.com/#competition) and expand the 15 scores. Check the [CSV](../examples/delay.csv) against each displayed seed and policy.
2. Separate the original three from the twelve fresh comparisons. For each group, average each policy column independently. Count a win only when the cost is strictly lower than fixed coverage in the same row.
3. Compare your calculation with [expected.txt](../examples/expected.txt) and `python3 -m evaluation.delay`. Record your tool, version, row count and any discrepancy.
4. If the source changes, keep the previous version and open a correction describing the exact public rows involved.

The CSV transcribes the published four-decimal display. Rounding can affect the last digit of a mean. Selection used the original group. Pooling the two groups does not create a new independent confirmation set. This package checks the published arithmetic only. It contains no trained models or original simulation environment.
