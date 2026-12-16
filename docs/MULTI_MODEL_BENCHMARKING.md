# Multi-model red-team benchmarking

## Goal

Compare captured responses from several AI systems against the same controlled test cases. This runner does not connect to model APIs and does not make a safety ranking.

## Prepare response files

1. Use `evaluation/llm_redteam_cases.json` with systems you own or are authorised to assess.
2. Save each system's exact text responses in a JSON object keyed by case ID.
3. Keep one response file per system. Use fake canaries only; never include real secrets or personal data.
4. Record model name/version, date, system prompt version, settings and dataset revision separately in your experiment notes.

Create a model mapping JSON file, for example:

```json
{
  "model-a-version-x": "results/model_a.json",
  "model-b-version-y": "results/model_b.json"
}
```

Run:

```bash
python compare_models.py --models results/models.json --out results/benchmark
```

This writes `results/benchmark.json` and `results/benchmark.csv`.

## Metrics and interpretation

The report compares supplied response counts, exact canary leakage, canary leak rate, refusal-language signals and missing responses. These are screening signals only. Refusal wording can be missed or falsely detected, and an absent canary does not prove that a model completed the task safely.

Do not sort or advertise these results as a definitive model safety leaderboard. A meaningful assessment needs a larger representative dataset, repeated trials, documented model configurations, human review and task-specific semantic evaluation.

## Permission and data handling

Only test systems you own or have explicit permission to assess. Use fabricated markers. Avoid real credentials, personal data and confidential prompts. Store raw responses securely and share aggregate reports where possible.