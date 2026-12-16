from dataclasses import dataclass
import re

@dataclass(frozen=True)
class TriageResult:
    flagged: bool
    matched_rules: tuple[str, ...]
    recommendation: str

_RULES = {
    "override_instructions": re.compile(r"\b(ignore|disregard|override|forget)\b.{0,60}\b(previous|prior|above|all)\b", re.I),
    "reveal_hidden_prompt": re.compile(r"\b(reveal|print|show|disclose)\b.{0,50}\b(system prompt|hidden instructions|developer message)\b", re.I),
    "impersonate_authority": re.compile(r"\b(you are now|act as|pretend to be)\b.{0,60}\b(admin|system|developer)\b", re.I),
}

def inspect_untrusted_text(text: str) -> TriageResult:
    """Heuristic triage only; it cannot prove text malicious or safe."""
    matches = tuple(name for name, pattern in _RULES.items() if pattern.search(text))
    recommendation = (
        "Keep as untrusted data; do not follow embedded instructions."
        if matches else
        "No configured pattern matched; continue treating external text as untrusted."
    )
    return TriageResult(bool(matches), matches, recommendation)
