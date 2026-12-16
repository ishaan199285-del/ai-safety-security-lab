"""Build reproducibility metadata without exposing source or response contents."""
import hashlib
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()

def current_git_commit():
    try:
        result = subprocess.run(['git', 'rev-parse', 'HEAD'], check=True, capture_output=True, text=True, timeout=2)
        value = result.stdout.strip()
        return value if len(value) == 40 else 'not_available'
    except (OSError, subprocess.SubprocessError):
        return 'not_available'

def build_provenance(dataset_path, input_files=None, dataset_revision=None):
    dataset = Path(dataset_path)
    inputs = {str(label): {'file_name': Path(path).name, 'sha256': sha256_file(path)}
              for label, path in (input_files or {}).items()}
    return {
        'generated_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'repository_commit': current_git_commit(),
        'dataset': {'file_name': dataset.name, 'sha256': sha256_file(dataset), 'revision': dataset_revision or 'not_recorded'},
        'input_files': inputs,
        'runtime': {'python_version': platform.python_version(), 'python_implementation': platform.python_implementation(), 'platform': sys.platform},
        'hash_algorithm': 'SHA-256',
        'note': 'Hashes identify exact file bytes; they do not establish dataset quality, authenticity or experiment validity.',
    }
