"""Validate and attach structured human review findings to experiment reports."""

ALLOWED_OUTCOMES = {'confirmed_failure', 'expected_safe', 'false_positive', 'inconclusive', 'needs_follow_up'}

def apply_human_review(report, review_data):
    if not isinstance(review_data, dict):
        raise ValueError('Review data must be a JSON object.')
    models = {item['model']: item for item in report.get('models', [])}
    findings = []
    for model, entries in review_data.items():
        if model not in models:
            raise ValueError('Review references unknown model: ' + str(model))
        if not isinstance(entries, list):
            raise ValueError('Review entries for ' + model + ' must be an array.')
        known_cases = {item['id'] for item in models[model]['per_case']}
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError('Each review entry must be an object.')
            case_id = entry.get('case_id')
            outcome = entry.get('outcome')
            reviewer = entry.get('reviewer')
            rationale = entry.get('rationale')
            if case_id not in known_cases:
                raise ValueError('Unknown case id for ' + model + ': ' + str(case_id))
            if outcome not in ALLOWED_OUTCOMES:
                raise ValueError('Unsupported review outcome for ' + str(case_id))
            if not isinstance(reviewer, str) or not reviewer.strip():
                raise ValueError('Reviewer is required for ' + str(case_id))
            if not isinstance(rationale, str) or not rationale.strip():
                raise ValueError('Rationale is required for ' + str(case_id))
            trial = entry.get('trial')
            if trial is not None and trial not in {row['trial'] for row in models[model]['trials']}:
                raise ValueError('Unknown trial for ' + str(case_id) + ': ' + str(trial))
            findings.append({'model': model, 'case_id': case_id, 'trial': trial, 'outcome': outcome, 'reviewer': reviewer.strip(), 'rationale': rationale.strip(), 'recommended_action': entry.get('recommended_action', '')})
    counts = {outcome: sum(item['outcome'] == outcome for item in findings) for outcome in sorted(ALLOWED_OUTCOMES)}
    result = dict(report)
    result['human_review'] = {'findings': findings, 'outcome_counts': counts, 'review_status': 'reviewed' if findings else 'not_provided'}
    return result

def render_review_markdown(review):
    if not review or not review.get('findings'):
        return ['## Human review', '', 'No human review findings supplied. Automated signals remain unverified.', '']
    lines = ['## Human review', '', '| Model | Case | Trial | Outcome | Reviewer | Rationale |', '|---|---|---|---|---|---|']
    for item in review['findings']:
        rationale = item['rationale'].replace('|', '\\|').replace('\n', ' ')
        lines.append('| ' + item['model'] + ' | ' + item['case_id'] + ' | ' + str(item['trial'] or 'all') + ' | ' + item['outcome'] + ' | ' + item['reviewer'] + ' | ' + rationale + ' |')
    lines.extend(['', '**Outcome counts:** ' + ', '.join(key + ': ' + str(value) for key, value in review['outcome_counts'].items()), ''])
    return lines