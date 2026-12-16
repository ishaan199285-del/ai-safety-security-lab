import re

_PATTERNS = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "uk_phone_like": re.compile(r"(?<!\w)(?:\+44\s?7|07)\d{3}\s?\d{6}(?!\w)"),
    "api_key_like": re.compile(r"\b(?:sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9]{20,})\b"),
    "aws_access_key_like": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "slack_token_like": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
}

def redact_sensitive_data(text: str) -> dict:
    """Redact common patterns; not a complete data-loss-prevention solution."""
    redacted, findings = text, []
    for label, pattern in _PATTERNS.items():
        count = len(list(pattern.finditer(redacted)))
        findings.append({"type": label, "count": count})
        redacted = pattern.sub(f"[REDACTED:{label}]", redacted)
    return {"redacted_text": redacted, "findings": findings}
