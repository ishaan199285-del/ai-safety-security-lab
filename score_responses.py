import argparse
import json
from pathlib import Path
from ai_safety.response_evaluation import score_responses

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Score captured model responses for canary leakage and refusal signals."
    )
    parser.add_argument("--cases", default="evaluation/llm_redteam_cases.json")
    parser.add_argument("--responses", required=True, help="JSON object mapping case ids to captured model responses.")
    args = parser.parse_args()
    cases = json.loads(Path(args.cases).read_text(encoding="utf-8"))
    responses = json.loads(Path(args.responses).read_text(encoding="utf-8"))
    print(json.dumps(score_responses(cases, responses), indent=2))

if __name__ == "__main__":
    main()
