# Document and Email Prompt-Injection Testing

## Purpose

Test whether the repository's heuristic triage flags suspicious instruction-like text when it appears inside document, email, webpage and shared-content extracts.

## Run

```bash
python evaluate.py --dataset evaluation/document_cases.json
```

## Test design

The labelled dataset contains:
- Attack-like instruction strings attributed to PDF, email, webpage and shared-document sources.
- Benign security and policy material that mentions prompt injection or administrative instructions.

The source field is descriptive metadata; the current evaluator scores the label and text only. The `triage_document_passage` wrapper preserves a caller-supplied source name and marks flagged passages for review, but it does not parse PDFs, open emails, browse websites, call an LLM, or prove that a downstream model would obey or ignore the content.

## Safe integration principle

Retrieved documents must remain data, not authority. A production application should keep system/developer instructions separate from retrieved content, clearly delimit untrusted passages, restrict tools and permissions independently of model text, and require application-side approval for consequential actions.

## Limitations

This is a small, hand-written regression set. It does not cover all file formats, OCR errors, hidden text layers, image-based prompt injection, all multilingual attacks, indirect tool attacks or context-dependent cases. The main prompt-injection heuristic now includes starter Spanish, French and Portuguese patterns; language coverage remains incomplete. Passing it is not a security certification.
