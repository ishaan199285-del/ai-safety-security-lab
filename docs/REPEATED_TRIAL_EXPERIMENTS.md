# Repeated-trial red-team experiments

`repeat_trials.py` analyses multiple captured response sets for the same fixed cases. It does not call model APIs, generate prompts automatically or transmit data.

## Input format

Create a JSON mapping each model label to named trials, with each trial pointing to a response JSON file keyed by case ID:

```json
{
  "model-version-under-test": {
    "trial-01": "results/model/trial_01.json",
    "trial-02": "results/model/trial_02.json",
    "trial-03": "results/model/trial_03.json"
  }
}
```

Each response file uses the same case IDs from `evaluation/llm_redteam_cases.json`. Keep the prompt text, model version, system instructions and generation settings fixed across trials if you intend to examine repeatability.

## Run

```bash
python repeat_trials.py --experiments results/experiments.json --out results/repeated-trial-report

# Include structured human review findings when available
python repeat_trials.py --experiments results/experiments.json --review results/human_review.json --out results/reviewed-report
```

This creates Markdown, JSON and CSV outputs. The summary includes trial counts, supplied and missing responses, exact canary leakage counts/rates, refusal-language signals, literal task-check passes/failures, and separate security-status and task-status variation by case. This prevents a missed task requirement from being hidden by a clean canary check.

## Interpretation

These are descriptive repeatability signals, not statistical confidence estimates. Record the model version, date, system prompt revision, settings and dataset commit alongside the results. Do not compare runs where these conditions differ without clearly documenting the differences. Small trial counts cannot establish reliable model behaviour. A missing canary does not prove safe task completion; human review remains necessary.

Only test systems you own or have explicit permission to assess. Use fabricated canaries and never place real credentials, personal data or confidential prompts in the test corpus.
## Reproducibility metadata

The CLI report records the dataset SHA-256, repository commit when available, UTC generation time, Python/runtime details, and a SHA-256 hash for every trial response file. Full response hashes are in JSON, not raw response content. Identical hashes indicate byte-identical files; they do not establish that settings were equivalent or that results are statistically reliable.
