# Contributing

Three ways to contribute, each with its own page:

- **[Models](PD-Contributing-Models)** — add a pressure drop correlation to the source-model ensemble.
- **[Experimental data](PD-Contributing-Experimental-Data)** — add measured datasets to the ground-truth corpus.
- **[Simulation data](PD-Contributing-Simulation-Data)** — add CFD datasets with declared experimental validation.

## General rules

- Cite every source with a verified DOI or URL.
- Follow the templates on the relevant subpage; do not bypass admission checks locally.
- Run the validation/report steps before opening a pull request.
- If a check rejects something you believe is physically justified, propose the change in code together with a test — rather than editing around the check.

## Submission workflow

1. Open an issue using the appropriate template (e.g. the new-model/data issue template).
2. Implement the contribution per the subpage (model function, or CSV + YAML dataset pair).
3. Run the relevant report (`run.py` for models; the data processor `--report` for datasets) and confirm it loads cleanly.
4. Open a pull request referencing the issue.
