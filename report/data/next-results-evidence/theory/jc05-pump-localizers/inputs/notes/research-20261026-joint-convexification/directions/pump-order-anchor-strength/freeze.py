"""Freeze or verify this handoff, hashing only explicitly named files."""
from hashlib import sha256
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
INPUTS = [
    'AGENTS.md',
    'research-20261026-joint-convexification/audits/cardinality-native-applications/report.md',
    'research-20261026-joint-convexification/directions/pump-cardinality-transfer/note.md',
    'results/shared-variable-term-links.md',
    'research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms',
    'research-20261026-joint-convexification/directions/pump-moment-hull/note.md',
    'research-20261026-joint-convexification/directions/pump-head-band-cuts/note.md',
    'literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md',
    'literature/papers/huang2019-optimal-operation-of-water-supply/fulltext.md',
]
ARTIFACTS = ['note.md', 'check.py', 'checks.json', 'commands.md',
             'discover.py', 'grid_witness.py', 'freeze.py']


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--verify', action='store_true')
    args = p.parse_args()
    manifest = {
        'status': 'provisional author result; two OTHER whole-claim reviews required',
        'inputs': {path: digest(ROOT/path) for path in INPUTS},
        'artifacts': {path: digest(HERE/path) for path in ARTIFACTS},
    }
    path = HERE/'manifest.json'
    if args.verify:
        assert json.loads(path.read_text()) == manifest
        print('Freeze verification passed: explicit inputs and seven author artifacts.')
    else:
        path.write_text(json.dumps(manifest, indent=2)+'\n')
        print('Wrote manifest.json for explicit inputs and seven author artifacts.')


if __name__ == '__main__':
    main()
