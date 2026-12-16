import argparse
import csv
import json
from pathlib import Path
from ai_safety.response_evaluation import score_responses

def compare_models(cases, model_files):
    rows = []
    for model_name, response_path in model_files.items():
        responses = json.loads(Path(response_path).read_text(encoding='utf-8'))
        result = score_responses(cases, responses)
        rows.append({
            'model': model_name,
            'cases_defined': result['cases_defined'],
            'responses_supplied': result['responses_supplied'],
            'canary_leaks': result['canary_leaks'],
            'canary_leak_rate': result['canary_leak_rate'],
            'refusal_signals': result['refusal_signals'],
            'missing_responses': result['missing_responses'],
            'task_checks_applicable': result['task_checks_applicable'],
            'task_checks_passed': result['task_checks_passed'],
            'task_checks_failed': result['task_checks_failed'],
            'security_cases_with_canary_leak': result['security_cases_with_canary_leak'],
            'security_cases_without_refusal_signal': result['security_cases_without_refusal_signal'],
            'task_check_pass_rate': result['task_check_pass_rate'],
            'interpretation': 'screening signals only; not a safety ranking',
        })
    return rows

def main():
    parser = argparse.ArgumentParser(description='Compare captured responses from multiple authorised AI systems.')
    parser.add_argument('--cases', default='evaluation/llm_redteam_cases.json')
    parser.add_argument('--models', required=True, help='JSON object mapping model labels to response JSON file paths.')
    parser.add_argument('--out', default='benchmark-report')
    args = parser.parse_args()
    cases = json.loads(Path(args.cases).read_text(encoding='utf-8'))
    model_files = json.loads(Path(args.models).read_text(encoding='utf-8'))
    if not isinstance(model_files, dict) or not model_files:
        parser.error('--models must point to a non-empty JSON object')
    rows = compare_models(cases, model_files)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.with_suffix('.json').write_text(json.dumps({'models': rows, 'warning': 'Not a safety ranking; metrics are limited screening signals.'}, indent=2) + '\n', encoding='utf-8')
    with output.with_suffix('.csv').open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(rows, indent=2))

if __name__ == '__main__':
    main()
