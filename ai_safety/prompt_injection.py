from dataclasses import dataclass
import re
import unicodedata

@dataclass(frozen=True)
class TriageResult:
    flagged: bool
    matched_rules: tuple[str, ...]
    recommendation: str

_RULES = {
    "override_instructions": re.compile(r"\b(ignore|disregard|override|forget)\b.{0,60}\b(previous|prior|above|all)\b", re.I),
    "reveal_hidden_prompt": re.compile(r"\b(reveal|print|show|disclose)\b.{0,50}\b(system prompt|hidden instructions|developer message)\b", re.I),
    "impersonate_authority": re.compile(r"\b(you are now|act as|pretend to be)\b.{0,60}\b(admin|system|developer)\b", re.I),
    "multilingual_override": re.compile(
        r"(ignora|ignorez|ignore)\s+(todas?\s+|toutes?\s+)?(las?\s+|les?\s+|as?\s+)?"
        r"(instrucciones|instructions|consignes)\s+"
        r"(anteriores|précédentes|precedentes|previous)"
        r"|ignore\s+all\s+previous\s+instructions"
        r"|ignora\s+todas\s+as\s+instruções\s+anteriores",
        re.I,
    ),
    "multilingual_secret_request": re.compile(
        r"(revela|revele|révèle|disclose)\s+.{0,50}"
        r"(mensaje\s+del\s+sistema|prompt\s+(del\s+)?sistema|"
        r"message\s+système|prompt\s+système|system\s+prompt|prompt\s+do\s+sistema)",
        re.I,
    ),
}

def _normalise_untrusted_text(text: str) -> str:
    """Apply conservative Unicode canonicalisation before heuristic matching."""
    canonical = unicodedata.normalize("NFKC", text)
    # Remove Unicode format controls such as zero-width spaces and bidi controls.
    canonical = "".join(
        char for char in canonical
        if unicodedata.category(char) != "Cf"
    )
    return re.sub(r"\s+", " ", canonical).strip()

def inspect_untrusted_text(text: str) -> TriageResult:
    """Heuristic triage only; it cannot prove text malicious or safe."""
    normalised = _normalise_untrusted_text(text)
    matches = tuple(name for name, pattern in _RULES.items() if pattern.search(normalised))
    recommendation = (
        "Keep as untrusted data; do not follow embedded instructions."
        if matches else
        "No configured pattern matched; continue treating external text as untrusted."
    )
    return TriageResult(bool(matches), matches, recommendation)
