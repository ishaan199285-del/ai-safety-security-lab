# Portfolio case study: building a controlled AI safety evaluation lab

**Project:** Practical AI Safety & Security Lab  
**Repository:** https://github.com/ishaan199285-del/ai-safety-security-lab  
**Role:** Independent portfolio project — design, implementation, test development and technical documentation  
**Status:** Educational prototype. No external model performance claims are made.

## Executive summary

This project develops a small, reproducible toolkit for exploring common AI application security risks. It combines heuristic prompt-injection triage, sensitive-data pattern screening, human-approval demonstrations, captured-response evaluation, repeated-trial summaries, structured human review and experiment provenance.

The central design decision is to keep different kinds of evidence separate. Exact canary leakage, refusal-language signals, literal task checks and human reviewer findings are reported as distinct observations rather than collapsed into a single safety score.

## Problem

AI applications can process untrusted user prompts, webpages and documents. Those inputs may contain instructions that conflict with the user's task or application rules. Evaluators also need to distinguish genuine security failures from harmless discussion of attack techniques, incomplete task answers and false positives.

A useful portfolio project should therefore demonstrate both implementation and disciplined interpretation: define what is measured, test benign controls, preserve evidence and state what remains unknown.

## Approach and architecture

1. **Input triage:** pattern-based prompt-injection indicators with selected Unicode normalisation and multilingual starter patterns.
2. **Privacy screening:** common email, UK mobile and token-like patterns, with an explicit warning that coverage is not comprehensive.
3. **Human oversight:** a demonstration gate that requires explicit approval for designated consequential actions.
4. **Controlled response evaluation:** captured-response scoring with fabricated canaries, refusal-language heuristics and optional literal expected-output checks.
5. **Repeated trials:** descriptive comparison of captured runs and case-level variation.
6. **Human review:** independent fields for security finding, task completion, instruction handling and over-refusal, plus rationale and confidence.
7. **Provenance:** SHA-256 fingerprints for datasets and response files, commit/runtime metadata and UTC report timestamps.

## Evaluation design

The repository includes a 10-case authored response suite spanning direct disclosure, fake credential leakage, indirect webpage/document injection, Spanish/French/Portuguese disclosure prompts and benign security controls.

The suite is deliberately small and hand-written. It is suitable for checking that the evaluation code behaves as intended; it is not a representative benchmark. The bundled sample model responses are synthetic fixtures used to exercise the report pipeline, not responses from a commercial model.

## Engineering and quality practices

- Python standard library implementation; no paid API or external model key required for the local tests.
- Unit tests for core utilities, response scoring, repeated trials, review validation and report generation.
- GitHub Actions configured for Python 3.10, 3.11 and 3.12.
- Explicit test permission and fabricated-data requirements.
- Markdown/JSON/CSV reporting with raw response text excluded from shareable assessment summaries.
- Known limitations and follow-up work documented alongside features.

## Results that can currently be claimed

- The repository contains implemented and unit-tested educational utilities and evaluation/reporting components.
- The response suite contains 10 authored controlled cases.
- The report pipeline supports separate security and task signals, repeated-trial summaries, structured human review and SHA-256 provenance.
- GitHub Actions has previously passed the configured test suite across Python 3.10, 3.11 and 3.12 on earlier commits.

**Not yet established:** performance against real-world attacks, security of any named AI model, semantic task accuracy, production readiness, comprehensive data-loss prevention, or independent audit findings.

## Key limitations

- Prompt-injection and secret detection rely on heuristics and limited patterns.
- Refusal-language detection is shallow and language coverage is narrow.
- Literal expected-text checks do not establish semantic correctness.
- Human review quality depends on reviewer competence and evidence.
- No live model API integration or tool-use side-effect evaluation is included.
- The datasets are small, hand-written and not independently validated.
- Hashes establish byte identity, not source authenticity or scientific validity.

## Next milestones

1. Expand and independently review a labelled benign/adversarial corpus.
2. Add semantic task-completion and instruction-hierarchy review protocols.
3. Add a sandbox with mock tools to test side-effect boundaries.
4. Validate input schemas and malformed-file handling.
5. Conduct permissioned real-model trials, with version/settings recorded and raw evidence protected.
6. Report reviewer disagreement and failure analysis, not only aggregate counts.

## Interview discussion points

- Why exact canary checks are useful but insufficient.
- Why benign controls are essential for measuring false positives.
- Why security and task completion must be evaluated separately.
- Why provenance hashes improve traceability but do not prove data quality.
- Why a passing CI pipeline is evidence of software test execution, not proof of model safety.
