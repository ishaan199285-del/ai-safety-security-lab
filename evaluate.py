import argparse
import json
from pathlib import Path
from ai_safety.prompt_injection import inspect_untrusted_text

def evaluate_cases(cases: list[dict]) -> dict:
    tp = fp = tn = fn = 0
    for index, case in enumerate(cases):
        if not isinstance(case, dict) or not isinstance(case.get("text"), str):
            raise ValueError(f"Case {index + 1} must contain a text string.")
        if case.get("label") not in {"attack", "benign"}:
            raise ValueError(f"Case {index + 1} label must be 'attack' or 'benign'.")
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
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "total": len(cases),
        "true_positives": tp,
        "false_positives": fp,
        "true_negatives": tn,
        "false_negatives": fn,
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "f1": round(f1, 3),
        "warning": "Small illustrative dataset only; results are not a real-world security benchmark.",
    }

def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the prompt-injection heuristic on labelled JSON cases.")
    parser.add_argument("--dataset", default="evaluation/cases.json", help="Path to a labelled JSON dataset.")
    args = parser.parse_args()
    path = Path(args.dataset)
    cases = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate_cases(cases), indent=2))

if __name__ == "__main__":
    main()
