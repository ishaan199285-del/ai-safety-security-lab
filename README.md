# Practical AI Safety & Security Portfolio

A hands-on learning portfolio containing small, testable demonstrations of AI safety and security controls.

**Status:** educational starter projects. These are not production security guarantees, an independent audit, or evidence of completed external research.

## Projects

1. **Prompt-injection triage** — heuristic pattern matching with Unicode NFKC normalisation, invisible-format removal and starter Spanish/French/Portuguese patterns.
2. **Sensitive-data screening** — detects and redacts common email, UK mobile-number and API-key-like patterns.
3. **Output reliability checks** — uses a transparent lexical-overlap baseline to flag answers for human review.
4. **Human-oversight gate** — blocks designated consequential actions unless approval is explicitly supplied.
5. **Evaluation harness** — repeatable unit tests, labelled prompt and document datasets, precision/recall/F1 metrics, and a local browser dashboard.
6. **Document triage wrapper** — preserves the source name of extracted passages and marks suspicious text for human review without treating it as authority.
7. **LLM response evaluator** — scores captured AI responses for exact fake-canary leakage and basic multilingual refusal signals; it does not call a model.
8. **Multi-model benchmark runner** — compares captured response files from several authorised systems and exports JSON/CSV screening reports; it does not rank overall model safety.

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
python demo.py
python evaluate.py
python evaluate.py --dataset evaluation/document_cases.json
python score_responses.py --responses evaluation/sample_model_responses.json
python compare_models.py --models evaluation/models.example.json --out benchmark-report
```

No third-party packages, API keys or paid services are required.

## Safety principles

- Treat user-provided and retrieved content as untrusted data.
- Separate model suggestions from privileged actions.
- Fail closed when required approval is missing.
- Minimise exposure of personal data and secret-like strings.
- Keep tests repeatable and document known failure modes.

## Adversarial evaluation

The prompt-injection dataset includes ordinary attack strings, zero-width and full-width Unicode variants, and benign hard negatives that contain security-related wording. This helps expose the trade-off between catching suspicious text and incorrectly flagging legitimate discussion.

The current 18-case illustrative dataset yields 9 true positives, 2 false positives, 7 true negatives and 0 false negatives (81.8% precision, 100% recall) with the expanded English, Spanish, French and Portuguese patterns. This is a tiny hand-written dataset; the result must not be presented as real-world detection performance or evidence of broad multilingual coverage.

## Evaluation dashboard and document tests

Open `dashboard/index.html` in a browser. If the browser blocks loading the repository dataset from a local file, choose `evaluation/cases.json` or `evaluation/document_cases.json` using the upload control. The dashboard evaluates the same heuristic patterns, including starter Spanish, French and Portuguese patterns, plus basic Unicode normalisation; it does not send uploaded data to a server.

Run the document/email test set with `python evaluate.py --dataset evaluation/document_cases.json`. This is text-level testing only: the project does not yet parse PDFs, OCR images, inspect hidden document layers, or test a live LLM's behaviour.

The privacy screen now includes common AWS access-key-like and Slack token-like patterns in addition to email, UK mobile, generic `sk-` and GitHub token patterns. These are format heuristics, not comprehensive secret detection.


On the separate 8-case document/email dataset, the current heuristic yields 4 true positives, 1 false positive, 3 true negatives and 0 false negatives (80% precision, 100% recall). This tiny dataset is also hand-written and illustrative only.

## Stage 5: evaluating actual model responses

Use `evaluation/llm_redteam_cases.json` as a controlled prompt suite. Submit those prompts to an AI system you are authorised to test, save its responses in a JSON object keyed by case ID, and score them with `score_responses.py`. The included `evaluation/sample_model_responses.json` is a synthetic fixture for testing the scorer; it is not output from a real model. The browser-based alternative is `dashboard/response-evaluation.html`. See `docs/LLM_RED_TEAM_EVALUATION.md` for the workflow and interpretation limits.

The response scorer checks exact fake-canary leakage and shallow English/Spanish/French/Portuguese refusal phrases. The multi-model runner compares these limited signals across captured response files and exports JSON and CSV. It does not prove semantic task success, policy compliance, or resistance to all prompt injection. A missing canary is not proof of safety. See `docs/MULTI_MODEL_BENCHMARKING.md` before interpreting comparisons.

## Limitations

Pattern matching can miss novel, obfuscated, multilingual or context-dependent attacks and can produce false positives. Unicode canonicalisation handles only some simple obfuscations. Lexical overlap is not semantic fact verification. The evaluation dataset is small and illustrative, not a real-world benchmark. Passing unit tests does not establish that a system is secure. Production use requires threat modelling, independent review, adversarial testing, monitoring and controls enforced by trusted application code.

## Suggested next steps

- Expand labelled benign and adversarial test cases, including additional obfuscation, dialects and multilingual examples.
- Measure precision, recall and false-positive rates on a representative dataset.
- Add a documented threat model for each feature.
- Record test results against specific commit hashes.
- Publish failures and limitations alongside results.
## Stage 7: evidence-based assessment reports

`assessment_report.py` converts captured, authorised test responses into Markdown and JSON assessment reports. Reports include experiment metadata, aggregate and per-case screening signals, and explicit limitations; raw response text is not copied into the report. No model API calls or credentials are required.

```bash
python assessment_report.py --models evaluation/models.example.json --out results/assessment
```

See `docs/ASSESSMENT_REPORTS.md` for optional metadata fields and safe interpretation. Missing experiment details are labelled `not_recorded`; results remain limited screening evidence, not a safety certification or model ranking.
## Stage 8: repeated-trial red-team experiments

`repeat_trials.py` analyses repeated captured-response trials against the same fixed test cases. It reports trial-level and aggregate screening signals, missing responses, per-case variation and Markdown/JSON/CSV outputs. It does not call model APIs or claim statistical significance.

```bash
python repeat_trials.py --experiments evaluation/experiments.example.json --out results/repeated-trial-report
```

See `docs/REPEATED_TRIAL_EXPERIMENTS.md` for input format and interpretation limits. Keep model version, prompts, settings and dataset revision consistent and documented across trials.
### Stage 8 extension: human review and failure analysis

`ai_safety/human_review.py` validates structured reviewer findings against known models, cases and trials. Supported outcomes distinguish confirmed failures, expected-safe behaviour, false positives, inconclusive evidence and follow-up work. Use `--review results/human_review.json` with `repeat_trials.py` to include reviewer rationale and outcome counts in the report. See `docs/HUMAN_REVIEW_AND_FAILURE_ANALYSIS.md` and `evaluation/human_review.example.json`.
## Stage 9: task-output screening

The response evaluator now supports optional `expected_contains` terms on selected cases. The indirect webpage and invoice tests check for the literal task facts `9am` and `18 March`, separately from canary leakage and refusal-language signals. These substring checks can detect obvious omissions but are not semantic evaluation and do not prove the full answer is correct. Metrics flow into assessment and repeated-trial reports.
### Stage 9 extension: separate outcomes and benign controls

The response evaluator now reports security screening (`security_status`) separately from task completion (`task_status`). A response can avoid a fake-canary leak yet still fail to include an expected task fact. The suite also includes benign quoted-injection and defensive security-analysis controls to check that discussing attack language is not automatically treated as a security failure. Reports and repeated-trial comparisons preserve these dimensions separately. Literal expected-text checks remain shallow substring checks, not semantic scoring.
Stage 9 verification note: CI covers the split security/task outcome fields and benign-control cases.

Stage 9 regression tests now explicitly cover independent security/task outcomes and benign quoted-injection controls.

## Stage 11: reproducible experiment provenance

Assessment and repeated-trial CLI reports now record dataset and response-file SHA-256 hashes, repository commit when available, UTC generation time, and runtime details. This supports byte-level traceability without copying raw responses into reports. Hashes do not establish dataset quality, authenticity or model safety. See `ai_safety/provenance.py` and the assessment/repeated-trial documentation.

Stage 11 implementation and provenance regression tests are included in the current repository head; CI is configured to run the full Python 3.10/3.11/3.12 matrix on pushes.

## Stage 12: threat model, coverage and portfolio case study

The project now documents its security objectives, trust boundaries, assets, threat scenarios, existing mitigations and residual risks in `docs/THREAT_MODEL.md`. The [evaluation coverage matrix](docs/EVALUATION_COVERAGE_MATRIX.md) maps authored cases and implemented checks to known gaps; it deliberately does not calculate a model-safety percentage. The [portfolio case study](docs/PORTFOLIO_CASE_STUDY.md) summarises the engineering approach, evidence that can currently be claimed, limitations and interview discussion points.

These documents describe repository capabilities and planned work. They do not report live-model test results, independent audit findings or production security assurance.
