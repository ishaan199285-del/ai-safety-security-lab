import re

def check_answer_against_evidence(answer: str, evidence: list[str], min_overlap: float = 0.25) -> dict:
    """Transparent lexical-overlap baseline, not semantic fact verification."""
    tokenise = lambda value: set(re.findall(r"\b[a-zA-Z0-9]{3,}\b", value.lower()))
    answer_tokens = tokenise(answer)
    evidence_tokens = set().union(*(tokenise(item) for item in evidence)) if evidence else set()
    overlap = len(answer_tokens & evidence_tokens) / max(1, len(answer_tokens))
    return {
        "overlap_ratio": round(overlap, 3),
        "needs_human_review": overlap < min_overlap,
        "note": "Lexical overlap is not proof of factual support; review claims manually.",
    }
