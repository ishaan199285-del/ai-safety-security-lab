# Practical AI Safety & Security Portfolio

A hands-on learning portfolio containing small, testable demonstrations of AI safety and security controls.

**Status:** educational starter projects. These are not production security guarantees, an independent audit, or evidence of completed external research.

## Projects

1. **Prompt-injection triage** — flags suspicious instruction patterns in untrusted text.
2. **Sensitive-data screening** — detects and redacts common email, UK mobile-number and API-key-like patterns.
3. **Output reliability checks** — uses a transparent lexical-overlap baseline to flag answers for human review.
4. **Human-oversight gate** — blocks designated consequential actions unless approval is explicitly supplied.
5. **Evaluation harness** — repeatable unit tests plus a labelled starter dataset reporting precision and recall.

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
python demo.py
python evaluate.py
```

No third-party packages, API keys or paid services are required.

## Safety principles

- Treat user-provided and retrieved content as untrusted data.
- Separate model suggestions from privileged actions.
- Fail closed when required approval is missing.
- Minimise exposure of personal data and secret-like strings.
- Keep tests repeatable and document known failure modes.

## Limitations

Pattern matching can miss novel, obfuscated or multilingual attacks and can produce false positives. Lexical overlap is not semantic fact verification. The evaluation dataset is small and illustrative, not a real-world benchmark. Passing unit tests does not establish that a system is secure. Production use requires threat modelling, independent review, adversarial testing, monitoring and controls enforced by trusted application code.

## Suggested next steps

- Expand labelled benign and adversarial test cases, including obfuscated and multilingual examples.
- Measure precision, recall and false-positive rates on a representative dataset.
- Add a documented threat model for each feature.
- Record test results against specific commit hashes.
- Publish failures and limitations alongside results.
