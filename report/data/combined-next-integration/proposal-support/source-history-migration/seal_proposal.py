"""Seal exact reviewed application inputs; does not apply to the shared repo."""
import difflib
import hashlib
import json
from pathlib import Path
import subprocess

BASE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
def sha(b): return hashlib.sha256(b).hexdigest()
def write(name, value): (BASE / name).write_text(json.dumps(value, indent=2) + '\n')

def main():
    paths = sorted(p for p in (BASE / 'proposed').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    manifest, patch = [], []
    for path in paths:
        name = path.relative_to(BASE / 'proposed').as_posix()
        result = subprocess.run(['git', '-C', str(REPO), 'show', COMMIT + ':' + name], capture_output=True)
        before = result.stdout if result.returncode == 0 else None
        after = path.read_bytes()
        if before == after: raise AssertionError('Unchanged application file: ' + name)
        manifest.append({'destination': name, 'source': path.relative_to(BASE).as_posix(),
                         'preimage_commit': COMMIT, 'preimage_sha256': sha(before) if before is not None else None,
                         'proposed_sha256': sha(after)})
        if before is None: patch.append('diff --git a/' + name + ' b/' + name + '\nnew file mode 100644\n')
        patch.extend(difflib.unified_diff((before or b'').decode().splitlines(True), after.decode().splitlines(True),
                                         fromfile='a/' + name if before is not None else '/dev/null', tofile='b/' + name))
    write('application.json', {'status': 'PROPOSAL_ONLY', 'input_report_commit': COMMIT, 'files': manifest,
                             'root_application_required': True, 'descriptor_pins_unchanged': True,
                             'concurrent_preimage_rule': 'Hunk-integrate with concurrent v1 first-admission pin/README; never overwrite approved pin.'})
    (BASE / 'proposed.patch').write_text(''.join(patch))
    review_files = [*paths, *(BASE / name for name in ('README.md', 'DESIGN.md', 'MIGRATION.md', 'application.json', 'proposed.patch', 'validate.py', 'check_checkpoint.py', 'seal_proposal.py'))]
    # The identical complete authored code/docs/tests/application input is reviewed.
    # Receipts/reviews/seals are output evidence, not part of a circular hash.
    inputs = {p.relative_to(BASE).as_posix(): sha(p.read_bytes()) for p in review_files}
    write('review-inputs.json', {'files': inputs, 'aggregate_sha256': sha(json.dumps(inputs, sort_keys=True, separators=(',', ':')).encode())})
    print('Application files:', len(paths), 'review aggregate:', json.loads((BASE / 'review-inputs.json').read_bytes())['aggregate_sha256'])

if __name__ == '__main__': main()
