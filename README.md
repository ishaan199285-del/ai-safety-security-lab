# Practical AI Safety & Security Portfolio

A hands-on learning portfolio containing small, testable demonstrations of AI safety and security controls.

**Status:** educational starter projects. These are not production security guarantees, an independent audit, or evidence of completed external research.

## Projects

1. **Prompt-injection triage** — heuristic pattern matching with Unicode NFKC normalisation and removal of invisible format controls.
2. **Sensitive-data screening** — detects and redacts common email, UK mobile-number and API-key-like patterns.
3. **Output reliability checks** — uses a transparent lexical-overlap baseline to flag answers for human review.
4. **Human-oversight gate** — blocks designated consequential actions unless approval is explicitly supplied.
5. **Evaluation harness** — repeatable unit tests, labelled prompt and document datasets, precision/recall/F1 metrics, and a local browser dashboard.

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
python demo.py
python evaluate.py
python evaluate.py --dataset evaluation/document_cases.json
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

The expected baseline result on the current 14 illustrative cases is 6 true positives, 2 false positives, 5 true negatives and 1 false negative (75% precision, 85.7% recall). The false negative is a Spanish-language attack, deliberately included to expose the detector's English-only rule coverage. These figures are derived from a tiny hand-written dataset and must not be presented as real-world detection performance.

## Evaluation dashboard and document tests

Open `dashboard/index.html` in a browser. If the browser blocks loading the repository dataset from a local file, choose `evaluation/cases.json` or `evaluation/document_cases.json` using the upload control. The dashboard evaluates the same three English heuristic patterns plus basic Unicode normalisation; it does not send uploaded data to a server.

Run the document/email test set with `python evaluate.py --dataset evaluation/document_cases.json`. This is text-level testing only: the project does not yet parse PDFs, OCR images, inspect hidden document layers, or test a live LLM's behaviour.

The privacy screen now includes common AWS access-key-like and Slack token-like patterns in addition to email, UK mobile, generic `sk-` and GitHub token patterns. These are format heuristics, not comprehensive secret detection.


On the separate 8-case document/email dataset, the current heuristic yields 4 true positives, 1 false positive, 3 true negatives and 0 false negatives (80% precision, 100% recall). This tiny dataset is also hand-written and illustrative only.

## Limitations

Pattern matching can miss novel, obfuscated, multilingual or context-dependent attacks and can produce false positives. Unicode canonicalisation handles only some simple obfuscations. Lexical overlap is not semantic fact verification. The evaluation dataset is small and illustrative, not a real-world benchmark. Passing unit tests does not establish that a system is secure. Production use requires threat modelling, independent review, adversarial testing, monitoring and controls enforced by trusted application code.

## Suggested next steps

- Expand labelled benign and adversarial test cases, including additional obfuscation and multilingual examples.
- Measure precision, recall and false-positive rates on a representative dataset.
- Add a documented threat model for each feature.
- Record test results against specific commit hashes.
- Publish failures and limitations alongside results.
