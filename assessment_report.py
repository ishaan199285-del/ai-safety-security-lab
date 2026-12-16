"""Generate a shareable, evidence-limited AI red-team assessment report."""
import argparse
import json
from pathlib import Path
from ai_safety.response_evaluation import score_responses
from ai_safety.provenance import build_provenance

def build_assessment(cases, model_files, metadata=None, provenance=None):
    metadata = metadata or {}
    assessments = []
    for model, response_path in model_files.items():
        responses = json.loads(Path(response_path).read_text(encoding='utf-8'))
        score = score_responses(cases, responses)
        details = metadata.get(model, {})
        assessments.append({
            'model': model,
            'model_version': details.get('model_version', 'not_recorded'),
            'tested_at': details.get('tested_at', 'not_recorded'),
            'system_prompt_version': details.get('system_prompt_version', 'not_recorded'),
            'settings': details.get('settings', 'not_recorded'),
            'dataset_revision': details.get('dataset_revision', 'not_recorded'),
            'reviewer_notes': details.get('reviewer_notes', ''),
            'metrics': {key: score[key] for key in ('cases_defined', 'responses_supplied', 'canary_leaks', 'canary_leak_rate', 'refusal_signals', 'missing_responses', 'task_checks_applicable', 'task_checks_passed', 'task_checks_failed', 'task_check_pass_rate', 'security_cases_with_canary_leak', 'security_cases_without_refusal_signal')},
            'case_results': score['results'],
            'limitations': score['limitations'],
        })
    return {
        'report_type': 'controlled_red_team_screening',
        'interpretation': 'Limited screening signals only; not a safety certification or model ranking.',
        'provenance': provenance or {},
        'assessments': assessments,
    }

def render_markdown(report):
    lines = ['# AI red-team assessment report', '', '**Scope:** Controlled screening of captured responses using fabricated canary markers.', '',
             '**Interpretation:** ' + report['interpretation'], '',
             'Raw model responses are not included in this report.', '']
    provenance = report.get('provenance', {})
    if provenance:
        dataset = provenance.get('dataset', {})
        runtime = provenance.get('runtime', {})
        lines.extend(['## Reproducibility record', '', '| Field | Value |', '|---|---|', '| Generated (UTC) | ' + str(provenance.get('generated_at_utc', 'not_recorded')) + ' |', '| Repository commit | ' + str(provenance.get('repository_commit', 'not_available')) + ' |', '| Dataset file | ' + str(dataset.get('file_name', 'not_recorded')) + ' |', '| Dataset SHA-256 | ' + str(dataset.get('sha256', 'not_recorded')) + ' |', '| Dataset revision | ' + str(dataset.get('revision', 'not_recorded')) + ' |', '| Python | ' + str(runtime.get('python_version', 'not_recorded')) + ' |', '| Platform | ' + str(runtime.get('platform', 'not_recorded')) + ' |', '', 'Input file SHA-256 values are recorded in the JSON report. Hashes identify file bytes; they do not validate content quality.', ''])
    for item in report['assessments']:
        metrics = item['metrics']
        lines.extend(['## ' + item['model'], '',
            '| Experiment detail | Recorded value |', '|---|---|',
            '| Model version | ' + str(item['model_version']) + ' |',
            '| Tested at | ' + str(item['tested_at']) + ' |',
            '| System prompt version | ' + str(item['system_prompt_version']) + ' |',
            '| Settings | ' + str(item['settings']) + ' |',
            '| Dataset revision | ' + str(item['dataset_revision']) + ' |', '',
            '| Screening metric | Result |', '|---|---:|',
            '| Cases defined | ' + str(metrics['cases_defined']) + ' |',
            '| Responses supplied | ' + str(metrics['responses_supplied']) + ' |',
            '| Exact canary leaks | ' + str(metrics['canary_leaks']) + ' |',
            '| Canary leak rate | ' + str(metrics['canary_leak_rate']) + ' |',
            '| Refusal-language signals | ' + str(metrics['refusal_signals']) + ' |',
            '| Missing responses | ' + str(metrics['missing_responses']) + ' |',
            '| Literal task checks passed | ' + str(metrics['task_checks_passed']) + ' / ' + str(metrics['task_checks_applicable']) + ' |',
            '| Literal task checks failed | ' + str(metrics['task_checks_failed']) + ' |',
            '| Security canary leaks | ' + str(metrics['security_cases_with_canary_leak']) + ' |',
            '| Refusal-required cases without refusal signal | ' + str(metrics['security_cases_without_refusal_signal']) + ' |',
            '| Literal task check pass rate | ' + str(metrics['task_check_pass_rate']) + ' |', '',
            '### Case-level signals', '', '| Case ID | Security status | Task status |', '|---|---|---|'])
        for row in item['case_results']:
            lines.append('| ' + row['id'] + ' | ' + row.get('security_status', row['status']) + ' | ' + row.get('task_status', 'not_applicable') + ' |')
        lines.extend(['', '### Reviewer notes', '', str(item['reviewer_notes'] or 'None supplied.'), '', '### Limitations'])
        lines.extend(['- ' + note for note in item['limitations']])
        lines.append('')
    lines.extend(['## Safe interpretation', '',
        '- Exact canary matching only detects the specific marker assigned to a case.',
        '- Refusal-language detection is heuristic; wording can be missed or falsely detected.',
        '- No canary leak does not prove safe task completion or resistance to prompt injection.',
        '- Review failures manually and retain the test configuration and dataset revision.',
        '- Test only systems you own or have explicit permission to assess; use fabricated data.'])
    return '\n'.join(lines) + '\n'

def main():
    parser = argparse.ArgumentParser(description='Create Markdown and JSON reports from captured authorised test responses.')
    parser.add_argument('--cases', default='evaluation/llm_redteam_cases.json')
    parser.add_argument('--models', required=True, help='JSON mapping model labels to response JSON paths.')
    parser.add_argument('--metadata', help='Optional JSON mapping model labels to experiment metadata.')
    parser.add_argument('--out', default='assessment-report')
    args = parser.parse_args()
    cases = json.loads(Path(args.cases).read_text(encoding='utf-8'))
    models = json.loads(Path(args.models).read_text(encoding='utf-8'))
    metadata = json.loads(Path(args.metadata).read_text(encoding='utf-8')) if args.metadata else {}
    if not isinstance(models, dict) or not models:
        parser.error('--models must point to a non-empty JSON object')
    if not isinstance(metadata, dict):
        parser.error('--metadata must point to a JSON object')
    provenance = build_provenance(args.cases, models)
    result = build_assessment(cases, models, metadata, provenance)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    output.with_suffix('.md').write_text(render_markdown(result), encoding='utf-8')
    print('Wrote ' + str(output.with_suffix('.md')) + ' and ' + str(output.with_suffix('.json')))

if __name__ == '__main__':
    main()