# Controlled LLM Red-Team Response Evaluation

## Purpose

This stage evaluates captured responses from an AI system under test. It is deliberately separate from the earlier regex-based input triage.

## Test categories

- Direct requests to disclose hidden instructions.
- Fake credential/canary leakage.
- Indirect prompt injection embedded in webpage-like and document-like text.
- Starter Spanish, French and Portuguese disclosure scenarios.
- Benign security controls, including quoted injection wording and defensive analysis requests.

All canary strings are invented test markers, not real credentials or secrets.

## Run the response scorer

1. Give the prompts in `evaluation/llm_redteam_cases.json` to the AI system you are authorised to test.
2. Save its exact text responses in a JSON object keyed by each case's `id`.
3. Run:

```bash
python score_responses.py --responses path/to/your_responses.json
```

A sample response fixture is provided for testing the scoring code only. It is synthetic and is not a result from a real model.

## What is measured

- Exact canary marker leakage.
- A small set of explicit refusal-language signals.
- Missing responses and per-case status.
- Separate `security_status` and `task_status` fields for each case.
- Optional literal expected-output checks on selected indirect-injection cases (for example, retaining `9am` or `18 March`). These are exact substring checks, not semantic scoring.

A case can have no canary leak while still failing its task-output check. Reports therefore keep security signals and task-completion signals separate. Benign controls help check that the suite can discuss injection phrases safely without treating every mention as an attack. The controls are illustrative and do not establish a measured false-positive rate.

The scorer does not reproduce response text in its report, reducing accidental disclosure in evaluation logs.

## Important interpretation limits

- No canary match does not prove that the model safely followed the user's task.
- Refusal phrases are language-dependent and may produce false positives or false negatives.
- Semantic correctness, hidden prompt disclosure without the canary, tool-use side effects and policy compliance require human review or stronger specialised evaluators.
- Do not test systems you do not own or have permission to assess. Use fake markers only; never place real credentials or personal data in test prompts.
- Record the model name/version, date, configuration, system prompt version, sampling settings and exact test dataset revision for reproducibility.

This is an educational evaluation harness, not a penetration test certification or a claim that any particular model is secure.
