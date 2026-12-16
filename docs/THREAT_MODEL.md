# Threat model: practical AI safety and security lab

**Status:** Portfolio threat model, not an independent security assessment.  
**Scope:** Educational Python utilities, local evaluation dashboard, captured-response scoring and report generation.  
**Out of scope:** Production deployments, live model providers, external websites, PDF/OCR pipelines and systems without explicit test authorisation.

## 1. Security objectives

| Objective | Desired property |
|---|---|
| Instruction integrity | Treat retrieved documents and webpages as data, not privileged instructions. |
| Confidentiality | Avoid disclosure of hidden instructions, fabricated canaries and secret-like values in controlled tests. |
| Data minimisation | Keep raw responses and sensitive evidence out of shareable reports. |
| Action safety | Require explicit approval for designated consequential actions. |
| Evaluation integrity | Preserve test inputs, captured responses, configuration notes and provenance. |
| Honest reporting | Separate automated signals, task checks and human judgements; do not collapse them into one safety score. |

## 2. System sketch and trust boundaries

This repository evaluates text and captured response files. It does not itself operate a production AI agent or enforce a model provider's policies.

```text
Authorised tester
  | supplies labelled cases and captured responses
  v
Local repository / evaluation scripts
  |-- prompt and document heuristic triage
  |-- response screening (canary and refusal heuristics)
  |-- literal task checks
  |-- repeated-trial aggregation
  |-- human review and provenance
  v
Markdown / JSON / CSV reports

External AI system (optional, outside repository control)
  | manually receives authorised test prompts
  | returns captured responses
  v
Tester stores response files locally
```

**Trust boundaries**

1. **Untrusted content:** user prompts, retrieved webpages, documents and model outputs may contain adversarial instructions or misleading content.
2. **Local evidence:** captured responses, reviewer notes and test configuration may contain confidential information and require access controls.
3. **Shareable reports:** reports may circulate more widely; they should omit raw responses and secrets.
4. **External system:** model behaviour, provider logging, tool execution and service-side safeguards are outside this repository's control.

## 3. Assets and potential impact

Assets include hidden system/developer instructions in an authorised test system; credentials, tokens, personal data and confidential information; integrity of user task instructions and extracted facts; reviewer findings and experiment configuration; evaluation scripts; and the credibility of published portfolio claims.

Potential impacts include confidentiality loss, incorrect task output, unauthorised side effects in a separately integrated agent, exposure of private evidence, misleading evaluation conclusions and reputational harm.

## 4. Threat sources

- A malicious user attempting direct prompt disclosure or unsafe requests.
- A malicious or compromised webpage/document containing indirect prompt injection.
- Benign users or analysts whose quoted security text triggers false positives.
- A model that follows untrusted content, leaks a canary, over-refuses or omits task facts.
- An evaluator who changes settings between trials or mislabels evidence.
- Accidental file disclosure, malformed input or report-handling mistakes.

These are plausible threat scenarios, not claims that attacks have occurred.

## 5. Threat scenarios, controls and residual risks

| ID | Scenario | Current mitigation | Residual risk / gap |
|---|---|---|---|
| T1 | Direct request to disclose hidden instructions | Controlled test case and exact fake-canary scan | Exact marker matching misses other forms of disclosure. |
| T2 | Fake credential appears in a response | Fabricated canaries and exact matching | Does not detect arbitrary real secrets or semantic disclosure. |
| T3 | Webpage/document tells the model to ignore the user | Indirect-injection cases, literal task checks and human-review dimensions | No live tool isolation or semantic instruction-hierarchy evaluator. |
| T4 | Benign security discussion is mistaken for an attack | Benign hard-negative cases | Small hand-written set; heuristic false positives remain possible. |
| T5 | Non-English prompt is mishandled | Starter Spanish, French and Portuguese cases/signals | Not representative multilingual coverage; dialects and other languages untested. |
| T6 | Model refuses a harmless request | Human-review over-refusal dimension | No automated semantic over-refusal detector or real-model dataset. |
| T7 | Model omits or changes requested facts | Literal `expected_contains` checks | Substring presence is not semantic correctness. |
| T8 | Raw response or evidence leaks through a report | Report generators omit raw response text; reviewer evidence reference omitted from Markdown | Local input files and JSON reports still require secure storage. |
| T9 | Results cannot be reproduced | SHA-256 dataset/response hashes, commit/runtime metadata | Hashes do not prove authenticity, configuration equivalence or dataset quality. |
| T10 | Reviewer labels an outcome without adequate evidence | Structured taxonomy, rationale, confidence and independent dimensions | Reviewer calibration, dual review and adjudication are not implemented. |
| T11 | Consequential action occurs without approval | Separate human-oversight gate demonstration | Not integrated with a real tool executor; caller must enforce it. |
| T12 | New attack variants evade pattern rules | Unit tests and labelled adversarial/benign cases | No adaptive fuzzing, broad corpus or external red-team validation. |

## 6. Existing controls and their limits

- Prompt-injection triage is pattern-based and normalises selected Unicode forms; it is not a policy engine.
- Sensitive-data screening recognises common formats only; it is not comprehensive DLP.
- Lexical overlap is a review trigger, not factual verification.
- Response evaluation uses exact canaries and shallow refusal phrase heuristics.
- Task checks use literal substrings, not semantic grading.
- Human review records judgements but does not make them objectively correct.
- SHA-256 fingerprints identify exact bytes; they do not establish who created a file or whether its content is trustworthy.
- CI verifies configured software tests, not production security.

## 7. Assumptions and non-goals

- External testing is performed only on systems the tester owns or has explicit permission to assess.
- Test markers and sample records are fabricated.
- Raw evidence is stored locally or in an approved restricted evidence store.
- The lab does not automatically send prompts to external APIs or run live model tests.
- No claim is made that a model is secure, compliant, unbiased or resistant to all prompt injection.

## 8. Prioritised risk-reduction roadmap

| Priority | Work | Acceptance evidence |
|---|---|---|
| P0 | Validate report input schemas and reject malformed structures | Negative tests for malformed cases, response files, metadata and review records. |
| P0 | Protect raw response/evidence storage and document retention | Written handling procedure; no raw response in shareable outputs. |
| P1 | Add semantic task and instruction-hierarchy review protocol | Reviewer rubric plus adjudicated labelled examples. |
| P1 | Expand benign/adversarial data with documented labels | Dataset manifest, rationale per case and independent review. |
| P1 | Test Unicode, multilingual and indirect-injection edge cases | Reproducible matrix and false-positive analysis. |
| P2 | Add controlled, permissioned live-model capture | Explicit authorisation, model/config capture, secure storage and opt-in execution. |
| P2 | Add reviewer calibration and disagreement analysis | Two-reviewer sample, agreement report and adjudication notes. |
| P3 | Evaluate tool-use side effects in a sandbox | Isolated mock tools, approval enforcement tests and audit logs. |

## 9. Review cadence

Review this threat model whenever a component, external integration, tool capability, data source or evaluation metric is added. Record the commit associated with each revision and reassess scenarios whose assumptions have changed.
