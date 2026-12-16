# Evaluation Plan

Record commit, Python version, dataset version and results for every run.

- Prompt-injection triage: precision and recall on labelled benign/adversarial examples.
- Privacy screening: recall by data type and false-positive rate.
- Reliability gate: unsupported-answer review rate and false reassurance rate.
- Human-oversight gate: protected actions allowed without approval (target: zero).

The included tests are smoke tests, not a benchmark or independent security audit. Add difficult examples and publish failures rather than silently removing them.
