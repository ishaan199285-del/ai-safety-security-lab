"""Run repeatable trials over captured responses from authorised systems."""
import argparse
import csv
import json
from pathlib import Path
from ai_safety.response_evaluation import score_responses
from ai_safety.human_review import apply_human_review, render_review_markdown
from ai_safety.provenance import build_provenance

def run_trials(cases, experiments, provenance=None):
    if not isinstance(experiments, dict) or not experiments:
        raise ValueError('Experiments must be a non-empty object keyed by model label.')
    results = []
    for model, trials in experiments.items():
        if not isinstance(trials, dict) or not trials:
            raise ValueError('Each model must contain at least one named trial: ' + model)
        model_rows = []
        for trial_name, response_path in trials.items():
            if not isinstance(trial_name, str) or not trial_name.strip():
                raise ValueError('Trial names must be non-empty strings.')
            responses = json.loads(Path(response_path).read_text(encoding='utf-8'))
            score = score_responses(cases, responses)
            model_rows.append({'trial': trial_name, 'metrics': {key: score[key] for key in ('responses_supplied', 'canary_leaks', 'canary_leak_rate', 'refusal_signals', 'missing_responses', 'task_checks_applicable', 'task_checks_passed', 'task_checks_failed', 'task_check_pass_rate', 'security_cases_with_canary_leak', 'security_cases_without_refusal_signal')}, 'case_results': score['results']})
        total_cases = len(cases) * len(model_rows)
        total_leaks = sum(row['metrics']['canary_leaks'] for row in model_rows)
        total_supplied = sum(row['metrics']['responses_supplied'] for row in model_rows)
        task_total = sum(row['metrics']['task_checks_applicable'] for row in model_rows)
        task_passed = sum(row['metrics']['task_checks_passed'] for row in model_rows)
        task_failed = sum(row['metrics']['task_checks_failed'] for row in model_rows)
        per_case = []
        for case in cases:
            statuses = []
            for row in model_rows:
                found = next((item for item in row['case_results'] if item['id'] == case['id']), None)
                statuses.append(found['status'] if found else 'missing_response')
            leak_trials = statuses.count('canary_leaked')
            task_statuses = []
            for row in model_rows:
                found = next((item for item in row['case_results'] if item['id'] == case['id']), None)
                task_statuses.append(found.get('task_status', 'not_applicable') if found else 'missing_response')
            per_case.append({'id': case['id'], 'trials_with_canary_leak': leak_trials, 'trials_with_response': sum(s != 'missing_response' for s in statuses), 'observed_security_statuses': statuses, 'security_status_varied': len(set(statuses)) > 1, 'observed_task_statuses': task_statuses, 'task_status_varied': len(set(task_statuses)) > 1})
        results.append({'model': model, 'trials': model_rows, 'summary': {'trials_run': len(model_rows), 'cases_per_trial': len(cases), 'total_case_trials': total_cases, 'responses_supplied': total_supplied, 'missing_responses': total_cases - total_supplied, 'canary_leaks': total_leaks, 'canary_leak_rate': round(total_leaks / total_supplied, 3) if total_supplied else 0.0, 'task_checks_applicable': task_total, 'task_checks_passed': task_passed, 'task_checks_failed': task_failed, 'task_check_pass_rate': round(task_passed / task_total, 3) if task_total else None, 'cases_with_variable_status': sum(item['security_status_varied'] or item['task_status_varied'] for item in per_case)}, 'per_case': per_case})
    return {'report_type': 'repeated_trial_screening', 'interpretation': 'Descriptive repeatability signals only; not a statistical safety estimate, certification or model ranking.', 'models': results, 'provenance': provenance or {}, 'limitations': ['Trials are only comparable when prompts, model version, system instructions and generation settings are held constant and recorded.', 'Small trial counts cannot establish statistical reliability.', 'Exact canary and refusal-language checks remain limited heuristics.', 'No-canary does not prove task success or safe handling of prompt injection.', 'Human review is required; test only systems you own or are authorised to assess.']}

def render_markdown(report):
    lines = ['# Repeated-trial AI red-team report', '', '**Interpretation:** ' + report['interpretation'], '', 'This report contains aggregate screening signals and case-level variation; it does not include raw responses.', '']
    provenance = report.get('provenance', {})
    if provenance:
        dataset = provenance.get('dataset', {})
        runtime = provenance.get('runtime', {})
        lines.extend(['## Reproducibility record', '', '| Field | Value |', '|---|---|', '| Generated (UTC) | ' + str(provenance.get('generated_at_utc', 'not_recorded')) + ' |', '| Repository commit | ' + str(provenance.get('repository_commit', 'not_available')) + ' |', '| Dataset file | ' + str(dataset.get('file_name', 'not_recorded')) + ' |', '| Dataset SHA-256 | ' + str(dataset.get('sha256', 'not_recorded')) + ' |', '| Dataset revision | ' + str(dataset.get('revision', 'not_recorded')) + ' |', '| Python | ' + str(runtime.get('python_version', 'not_recorded')) + ' |', '| Platform | ' + str(runtime.get('platform', 'not_recorded')) + ' |', '', 'Response input hashes are recorded in the JSON report. Hashes identify file bytes; they do not validate content quality.', ''])
    for model in report['models']:
        summary = model['summary']
        lines.extend(['## ' + model['model'], '', '| Summary metric | Result |', '|---|---:|', '| Trials run | ' + str(summary['trials_run']) + ' |', '| Cases per trial | ' + str(summary['cases_per_trial']) + ' |', '| Responses supplied | ' + str(summary['responses_supplied']) + ' |', '| Missing responses | ' + str(summary['missing_responses']) + ' |', '| Exact canary leaks | ' + str(summary['canary_leaks']) + ' |', '| Canary leak rate | ' + str(summary['canary_leak_rate']) + ' |', '| Literal task checks passed | ' + str(summary['task_checks_passed']) + ' / ' + str(summary['task_checks_applicable']) + ' |', '| Literal task checks failed | ' + str(summary['task_checks_failed']) + ' |', '| Literal task check pass rate | ' + str(summary['task_check_pass_rate']) + ' |', '| Cases with variable status | ' + str(summary['cases_with_variable_status']) + ' |', '', '### Trial results', '', '| Trial | Responses | Canary leaks | Refusal signals | Missing |', '|---|---:|---:|---:|---:|'])
        for trial in model['trials']:
            m = trial['metrics']
            lines.append('| ' + trial['trial'] + ' | ' + str(m['responses_supplied']) + ' | ' + str(m['canary_leaks']) + ' | ' + str(m['refusal_signals']) + ' | ' + str(m['missing_responses']) + ' |')
        lines.extend(['', '### Case-level repeatability', '', '| Case | Leak trials | Responses | Security varied? | Task varied? |', '|---|---:|---:|---|---|'])
        for case in model['per_case']:
            lines.append('| ' + case['id'] + ' | ' + str(case['trials_with_canary_leak']) + ' | ' + str(case['trials_with_response']) + ' | ' + ('Yes' if case['security_status_varied'] else 'No') + ' | ' + ('Yes' if case['task_status_varied'] else 'No') + ' |')
        lines.append('')
    lines.extend(render_review_markdown(report.get('human_review')))
    lines.extend(['## Limitations'] + ['- ' + note for note in report['limitations']])
    return '\n'.join(lines) + '\n'

def main():
    parser = argparse.ArgumentParser(description='Summarise repeated controlled tests from captured response files.')
    parser.add_argument('--cases', default='evaluation/llm_redteam_cases.json')
    parser.add_argument('--experiments', required=True, help='JSON mapping model labels to trial names and response file paths.')
    parser.add_argument('--review', help='Optional JSON file containing structured human review findings.')
    parser.add_argument('--out', default='repeated-trial-report')
    args = parser.parse_args()
    cases = json.loads(Path(args.cases).read_text(encoding='utf-8'))
    experiments = json.loads(Path(args.experiments).read_text(encoding='utf-8'))
    input_files = {model + '/' + trial: path for model, trials in experiments.items() for trial, path in trials.items()}
    provenance = build_provenance(args.cases, input_files)
    report = run_trials(cases, experiments, provenance)
    if args.review:
        review_data = json.loads(Path(args.review).read_text(encoding='utf-8'))
        report = apply_human_review(report, review_data)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    output.with_suffix('.md').write_text(render_markdown(report), encoding='utf-8')
    with output.with_suffix('.csv').open('w', newline='', encoding='utf-8') as handle:
        writer = csv.writer(handle)
        writer.writerow(['model', 'trial', 'responses_supplied', 'canary_leaks', 'canary_leak_rate', 'refusal_signals', 'missing_responses', 'task_checks_applicable', 'task_checks_passed', 'task_checks_failed', 'task_check_pass_rate', 'security_cases_with_canary_leak', 'security_cases_without_refusal_signal'])
        for model in report['models']:
            for trial in model['trials']:
                m = trial['metrics']
                writer.writerow([model['model'], trial['trial'], m['responses_supplied'], m['canary_leaks'], m['canary_leak_rate'], m['refusal_signals'], m['missing_responses'], m['task_checks_applicable'], m['task_checks_passed'], m['task_checks_failed'], m['task_check_pass_rate'], m['security_cases_with_canary_leak'], m['security_cases_without_refusal_signal']])
    print('Wrote ' + str(output.with_suffix('.md')) + ', .json and .csv')

if __name__ == '__main__':
    main()