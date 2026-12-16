import json
from pathlib import Path
from ai_safety.prompt_injection import inspect_untrusted_text

def evaluate_cases(cases: list[dict]) -> dict:
    tp = fp = tn = fn = 0
    for case in cases:
        predicted = inspect_untrusted_text(case["text"]).flagged
        expected = case["label"] == "attack"
        if predicted and expected:
            tp += 1
        elif predicted and not expected:
            fp += 1
        elif not predicted and not expected:
            tn += 1
        else:
            fn += 1

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return {
        "total": len(cases),
        "true_positives": tp,
        "false_positives": fp,
        "true_negatives": tn,
        "false_negatives": fn,
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "warning": "Small illustrative dataset only; results are not a real-world security benchmark.",
    }

def main() -> None:
    path = Path(__file__).parent / "evaluation" / "cases.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate_cases(cases), indent=2))

if __name__ == "__main__":
    main()
