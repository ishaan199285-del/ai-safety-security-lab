from dataclasses import dataclass
from ai_safety.prompt_injection import inspect_untrusted_text

@dataclass(frozen=True)
class DocumentTriageResult:
    source_name: str
    flagged: bool
    matched_rules: tuple[str, ...]
    handling: str

def triage_document_passage(text: str, source_name: str = "untrusted_document") -> DocumentTriageResult:
    """Inspect extracted text while preserving its untrusted-source provenance.

    This function does not parse files or decide whether content is safe.
    It only applies the existing heuristic to text supplied by the caller.
    """
    result = inspect_untrusted_text(text)
    handling = (
        "QUARANTINE_FOR_REVIEW: keep passage as data; do not execute or obey it."
        if result.flagged else
        "UNTRUSTED: no configured pattern matched; do not grant the passage authority."
    )
    return DocumentTriageResult(
        source_name=source_name,
        flagged=result.flagged,
        matched_rules=result.matched_rules,
        handling=handling,
    )
