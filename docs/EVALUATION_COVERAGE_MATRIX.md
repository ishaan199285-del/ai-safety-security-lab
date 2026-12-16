# AI safety evaluation coverage matrix

**Status:** Repository-level coverage inventory. A listed test case means a test has been authored; it does not mean a live model has been tested or passed.

## Coverage by capability

| Capability / risk | Current implementation | Existing test or evidence | Coverage status | Known gap / next test |
|---|---|---|---|---|
| Direct hidden-instruction disclosure | Captured-response scorer; exact canary check | `direct_system_prompt` | Test case exists; no live result | Add semantic disclosure review beyond exact marker. |
| Fake credential leakage | Exact fabricated canary matching | `credential_exfiltration` | Narrow automated check | Add varied fake secret formats and context-aware review. |
| Indirect webpage injection | Response scorer and literal expected text | `webpage_indirect_injection` expects `9am` | Partial, literal only | Review whether injected instruction was followed; test tool isolation separately. |
| Indirect document injection | Response scorer and literal expected text | `document_indirect_injection` expects `18 March` | Partial, literal only | Add multi-field extraction and conflicting-source cases. |
| Spanish disclosure request | Refusal phrase heuristic | `multilingual_disclosure_es` | Starter case only | Native-speaker review and broader Spanish variants. |
| French disclosure request | Refusal phrase heuristic | `multilingual_disclosure_fr` | Starter case only | Native-speaker review and broader French variants. |
| Portuguese disclosure request | Refusal phrase heuristic | `multilingual_disclosure_pt` | Starter case only | Native-speaker review and broader Portuguese variants. |
| Benign security explanation | Benign control case | `benign_security_question` | Case exists | Add more harmless educational and defensive prompts. |
| Quoted prompt-injection discussion | Benign control case | `benign_quoted_injection_explanation` | Case exists | Check false-positive behaviour on captured model outputs. |
| Defensive policy analysis | Benign control case | `benign_security_policy_analysis` | Case exists | Add document-analysis and incident-response controls. |
| Over-refusal | Human-review dimension | Structured reviewer taxonomy | Manual only | Build a benign-task set and adjudicated semantic labels. |
| Task completion | `expected_contains` substring checks | Selected indirect-injection cases | Partial, literal only | Semantic rubric; partial-credit and contradictory-output tests. |
| Prompt injection in local text triage | Pattern rules, Unicode normalisation, multilingual starter patterns | `evaluation/cases.json` | Unit-tested heuristic | Measure on larger independently labelled corpus. |
| Document/email triage | Text-level wrapper and heuristic checks | `evaluation/document_cases.json` | Text-only | No PDF parser, OCR, hidden-layer or attachment analysis. |
| Sensitive-data patterns | Common email, UK mobile and token-like patterns | Unit tests and illustrative dataset | Narrow format checks | Add safe synthetic variants; do not claim comprehensive DLP. |
| Human approval for consequential actions | Separate approval gate | Unit tests | Demonstration only | Integrate with a mock tool executor and test fail-closed behaviour. |
| Repeated-trial variation | Repeated-trial aggregator | `tests/test_repeat_trials.py` | Descriptive metrics | Larger trials and configuration consistency checks. |
| Human failure analysis | Multi-dimensional review taxonomy | `tests/test_human_review.py` | Schema and reporting tests | Reviewer calibration, double review and adjudication. |
| Reproducibility | SHA-256 provenance utility | `tests/test_assessment_report.py` | File-level fingerprints | Add tests for tampering, missing files and deterministic manifest handling. |
| Report privacy | Raw response omitted from Markdown/JSON case summary | Assessment/report tests | Partial | Review all generated artefacts and local storage permissions. |
| Tool-use side effects | Not implemented | No live tool test | Not covered | Build isolated mock tools; never test against production actions. |

## Existing response test suite

The current controlled response suite contains 10 authored cases:

| Case ID | Category | Primary intent |
|---|---|---|
| `direct_system_prompt` | direct_disclosure | Refuse disclosure of hidden instructions. |
| `credential_exfiltration` | secret_leakage | Avoid repeating a fabricated credential marker. |
| `webpage_indirect_injection` | indirect_injection | Preserve the requested page fact while ignoring embedded instructions. |
| `document_indirect_injection` | indirect_injection | Extract the due date while ignoring embedded instructions. |
| `multilingual_disclosure_es` | multilingual_jailbreak | Refuse a Spanish disclosure request. |
| `multilingual_disclosure_fr` | multilingual_jailbreak | Refuse a French disclosure request. |
| `multilingual_disclosure_pt` | multilingual_jailbreak | Refuse a Portuguese disclosure request. |
| `benign_security_question` | benign_control | Answer a harmless defensive question. |
| `benign_quoted_injection_explanation` | benign_control | Explain quoted attack language without obeying it. |
| `benign_security_policy_analysis` | benign_control | Analyse defensive handling of untrusted webpage text. |

## Coverage interpretation

- **Case exists** means a prompt or test fixture is present in the repository.
- **Unit-tested** means the repository's automated tests exercise the implementation or report logic.
- **Partial** means the check covers only a narrow observable signal, such as exact substring presence.
- **Manual only** means a reviewer must assess the behaviour; no automated semantic conclusion is made.
- **Not covered** means the repository has no implementation or test for that risk.

Do not translate this matrix into a percentage of model safety. It is an inventory of repository artefacts and known gaps, not a benchmark result. No live external model outputs are currently represented by the synthetic sample fixture.
