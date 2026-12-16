# Starter Threat Model

## Assets
System/developer instructions, personal information, API credentials, and integrity of AI-initiated actions.

## Trust boundaries
User input; retrieved pages and documents; model-generated text; application code with privileged capabilities.

## Threat scenarios and baseline controls
1. External content tries to override policy — heuristic triage; external content remains untrusted.
2. Personal data or secrets enter prompts/logs — common-format redaction.
3. Generated answers contain unsupported claims — lexical evidence-overlap check requests human review.
4. A model proposes a consequential action — application-side approval gate fails closed.

## Residual risks
Obfuscated, multilingual and novel attacks may evade rules. Benign text may be flagged. Redaction misses unconfigured formats. Lexical overlap can miss factual errors. Approval must be enforced by trusted application code, not merely requested in a prompt.
