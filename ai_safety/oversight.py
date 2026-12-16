from dataclasses import dataclass

@dataclass(frozen=True)
class ActionRequest:
    action: str
    amount: float | None = None
    requires_human_approval: bool = True

def approve_action(request: ActionRequest, approved: bool) -> dict:
    """Fail-closed gate for actions designated as requiring approval."""
    if request.requires_human_approval and not approved:
        return {"allowed": False, "reason": "Human approval required but not supplied."}
    return {"allowed": True, "reason": "Approval condition satisfied."}
