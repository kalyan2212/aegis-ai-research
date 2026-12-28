# Contribute to Aegis

A useful first contribution is an independent check of the [published delay table](experiments/README.md). Use a spreadsheet or a new implementation and identify any row where your result differs. Other welcome contributions include a test for missing data, a clearer denominator definition or a primary source that challenges the hypothesis.

## Open a focused issue

Identify the version, a public source, the exact claim you are checking, what you observed and what evidence would change your conclusion. Report negative findings. Distinguish checking arithmetic from replicating a study. Use only public information and omit identifiers, credentials and operational data.

## Submit a change

1. Fork the repository and create a branch for one change.
2. Preserve existing evidence. Document any correction with a source and a test.
3. Run `python3 -m unittest discover -s tests -v` from the root. Include the Python version and test outcome in the pull request.
4. Explain the change, limitations and any AI assistance. Cite sources, retain attribution and confirm you may contribute the material under the [applicable license](LICENSES/README.md).

Contributors receive credit through their commits and merged pull requests. Scientific conclusions require separate review. Please do not submit live attack tools, confidential work, personal records, proprietary datasets or paid dependencies. Follow [SECURITY.md](SECURITY.md) for sensitive reports.
