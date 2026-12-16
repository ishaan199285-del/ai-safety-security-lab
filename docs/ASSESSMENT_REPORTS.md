# Assessment report generator

`assessment_report.py` turns captured response files into a concise Markdown report and a machine-readable JSON report. It does not call model APIs and does not include raw response text.

## Run

```bash
python assessment_report.py --models evaluation/models.example.json --out results/assessment
```

Optionally provide an experiment metadata JSON file keyed by the same model labels:

```json
{
  "model-a-version-x": {
    "model_version": "provider model/version identifier",
    "tested_at": "2026-12-16T12:00:00Z",
    "system_prompt_version": "system-prompt-v3",
    "settings": "temperature=0; max_output_tokens=500",
    "dataset_revision": "git commit SHA",
    "reviewer_notes": "Manual observations and follow-up actions"
  }
}
```

```bash
python assessment_report.py --models results/models.json --metadata results/metadata.json --out results/assessment
```

This creates `results/assessment.md` and `results/assessment.json`. Missing metadata is explicitly labelled `not_recorded`; it is not inferred.

## Interpretation and handling

The report records exact fake-canary matches, shallow refusal-language signals, missing responses and per-case statuses. It deliberately excludes raw model responses. Treat results as limited screening evidence, not a model ranking, security certification or proof of semantic task success. Keep raw response files access-controlled, use fabricated data, and test only systems you own or are authorised to assess.
## Reproducibility metadata

Every CLI-generated report now includes a UTC generation timestamp, the Git commit when available, the dataset filename and SHA-256 hash, runtime details, and SHA-256 hashes for each captured response file. The JSON report retains the full input-file hash map; Markdown shows the dataset and runtime summary. SHA-256 identifies exact bytes, not whether a dataset is representative, trustworthy or scientifically valid. If Git metadata is unavailable (for example, a source archive), the commit is recorded as `not_available`.
