#!/usr/bin/env python3
"""Preserve bindings and immutable read-only analysis inputs; run no solves."""
import collections
import csv
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT.parent
INTAKE = ROOT / 'intake'
HARNESS_REPO = Path('/home/sgusev/repo/minlp-bench')
REPORT_REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
HARNESS = '255831890a6a446257916e8f9e2df039976a9456'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = '90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
ARTIFACT = ROOT / 'download/bench-41036228871'
ORIGIN = Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
CANONICAL = REPORT_REPO / 'report/data/discopt-count-frontier/40616068911'
SELF = REPORT_REPO / 'report/data/discopt-baseline/40441271447'
FILES = ('run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl')

def read_json(p):
    return json.loads(p.read_text())

def binding(p):
    b = p.read_bytes()
    return {'path': str(p), 'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b)}

def dump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])

def snapshot(src, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(src.read_bytes())
    return {'source': binding(src), 'snapshot': binding(dest)}

def main():
    run = read_json(ARTIFACT / 'run.json')
    rows = list(csv.DictReader((ARTIFACT / 'instances.csv').open(newline='')))
    raw = [json.loads(s) for s in (ARTIFACT / 'results.jsonl').read_text().splitlines()]
    full_bytes = git(HARNESS_REPO, 'show', HARNESS + ':sets/full.txt')
    full = [s.strip() for s in full_bytes.decode().splitlines() if s.strip() and not s.startswith('#')]
    csv_names = [r['instance'] for r in rows]
    keys = [(r['name'], r['arm']) for r in raw]
    checks = {
        'solver_discopt': run['solver'] == 'discopt',
        'bench_commit_exact': run['bench_commit'] == HARNESS,
        'base_exact': run['arms']['base']['sha'] == BASE,
        'cand_exact': run['arms']['cand']['sha'] == CAND,
        'base_options_empty': run['arms']['base']['opts'] == {},
        'candidate_options_exact': run['arms']['cand']['opts'] == {'DISCOPT_ONEHOT_TRANSPORT_FLOOR': '1'},
        'profile_full60_24auto_16000mb_shift1': (run['set'], run['time_limit'], run['workers'], run['cpus'], run['memory_mb'], run['shift']) == ('full', 60, 24, None, 16000, 1),
        'base_reuse_origin_40616068911': run['base_reused_from']['run'].endswith('/40616068911-discopt-full'),
        'no_fresh_base_inferred_from_actual_reuse': bool(run['base_reused_from']) and run['arms']['base']['build'] is None,
        'full_unique_1609': len(full) == len(set(full)) == 1609,
        'csv_unique_exact_full1609': len(csv_names) == len(set(csv_names)) == 1609 and set(csv_names) == set(full),
        'raw_exact_two_arms_full1609': len(raw) == len(set(keys)) == 3218 and set(keys) == {(n, a) for n in full for a in ('base', 'cand')},
        'all_raw_cpu_null': all(r.get('cpu') is None for r in raw),
        'all_observed_raw_milp_concurrent_cross_zero': all(r.get('milp_concurrent_cross') == '0' for r in raw if 'milp_concurrent_cross' in r),
    }
    intake = {
        'schema': 1, 'status': 'PRESERVED_NOT_DATA_ACCEPTED',
        'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'run_id': '41036228871', 'artifacts': {f: binding(ARTIFACT / f) for f in FILES},
        'actual_run': run, 'checks': checks,
        'census': {'raw_records': len(raw), 'raw_unique_name_arm': len(set(keys)),
                   'raw_arms': dict(collections.Counter(r['arm'] for r in raw)),
                   'raw_unique_names': len({r['name'] for r in raw}),
                   'csv_rows': len(rows), 'csv_unique_names': len(set(csv_names)),
                   'csv_class_counts': {a: dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ('base', 'cand')},
                   'raw_status_counts': {a: dict(collections.Counter(r.get('status') or '<null>' for r in raw if r['arm'] == a)) for a in ('base', 'cand')},
                   'raw_milp_concurrent_cross_counts': dict(collections.Counter(r.get('milp_concurrent_cross', '<absent>') for r in raw))},
        'pinned_full_set': {'commit': HARNESS, 'path': 'sets/full.txt', 'git_blob': git(HARNESS_REPO, 'rev-parse', HARNESS + ':sets/full.txt').decode().strip(),
                            'sha256': hashlib.sha256(full_bytes).hexdigest(), 'bytes': len(full_bytes), 'unique_names': len(set(full))},
        'workflow_completion': {'input': binding(PILOT / 'run-check-after-report-freeze.json'),
                                'observation': read_json(PILOT / 'run-check-after-report-freeze.json')},
        'time_interpretation': 'run.started, run.finished and base_reused_from.measured are naive host-local datetime.now values; they are not labeled UTC. Workflow completion 2026-10-30T10:36:47Z is explicit UTC.',
        'limitations': ['No DATA vote, root decision, admission, advice or causal activation conclusion.', 'No original artifact was edited. A reused BASE is not a fresh observation in this workflow.'],
    }
    # The first result written binds all five originals before any derived analysis.
    dump(INTAKE / 'artifact-intake.json', intake)
    assert all(checks.values()), checks
    inputs = {'harness_commit': HARNESS, 'git_objects': {}, 'snapshots': {}}
    files = ['bench.py', 'sets/full.txt', 'data/minlplib.sha256', 'solvers/discopt_worker.py',
             'solvers/build_discopt.sh', 'solvers/toolchain.env', 'solvers/discopt-constraints.txt', '.github/workflows/bench.yml', 'README.md']
    for f in files:
        out = INTAKE / 'harness' / HARNESS / f
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(git(HARNESS_REPO, 'show', HARNESS + ':' + f))
        inputs['git_objects'][f] = {'commit': HARNESS, 'git_blob': git(HARNESS_REPO, 'rev-parse', HARNESS+':'+f).decode().strip(), **binding(out)}
    ref = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
    inputs['snapshots']['reference'] = snapshot(ref, INTAKE / 'reference/instancedata.csv')
    pins = (INTAKE/'harness'/HARNESS/'data/minlplib.sha256').read_text()
    assert binding(ref)['sha256'] == next(l.split()[0] for l in pins.splitlines() if l.endswith('  instancedata.csv'))
    # The supported calculator is separate from the measured harness. Freeze its
    # existing reviewed Git blob, and verify it equals the report worktree file.
    report_head = git(REPORT_REPO, 'rev-parse', 'HEAD').decode().strip()
    inputs['calculator_report_head'] = report_head
    for f in ('report/tools/analyze_run.py', 'report/tools/README.md'):
        blob = git(REPORT_REPO, 'rev-parse', 'HEAD:'+f).decode().strip()
        content = git(REPORT_REPO, 'show', 'HEAD:'+f)
        if f.endswith('analyze_run.py'):
            assert content == (REPORT_REPO/f).read_bytes(), 'calculator changed from bound Git object'
        dest = INTAKE/'calculator'/Path(f).name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
        inputs['git_objects'][f] = {'commit': report_head, 'git_blob': blob, **binding(dest)}
    inputs['snapshots']['protocol'] = snapshot(REPORT_REPO/'PROTOCOL.md', INTAKE/'protocol/PROTOCOL.md')
    for label, src in [('origin40616068911', ORIGIN), ('canonical40616068911', CANONICAL), ('historical-self40441271447', SELF)]:
        inputs['snapshots'][label] = {}
        for f in FILES:
            if (src/f).exists():
                inputs['snapshots'][label][f] = snapshot(src/f, INTAKE/label/f)
    for f in ('ready.json', 'manifest.json', 'cohort.json', 'affected.txt', 'root-independent-preflight/receipt.json', 'root-independent-preflight/review.md', 'run-check-after-report-freeze.json'):
        inputs['snapshots'][f] = snapshot(PILOT/f, INTAKE/'source-packet'/f)
    expected = json.loads((PILOT/'manifest.json').read_text())['files']
    mismatches = [e['path'] for e in expected if binding(PILOT/e['path'])['sha256'] != e['sha256'] or binding(PILOT/e['path'])['bytes'] != e['bytes']]
    inputs['source_packet_payload_check'] = {'checked': len(expected), 'mismatches': mismatches, 'expected': 207}
    assert len(expected) == 207 and not mismatches
    (INTAKE/'target-crossdock_15x7.txt').write_text('crossdock_15x7\n')
    dump(INTAKE/'input-bindings.json', inputs)
    print(json.dumps({'intake': binding(INTAKE/'artifact-intake.json'), 'checks': checks, 'input_bindings': binding(INTAKE/'input-bindings.json')}, indent=2))

if __name__ == '__main__':
    main()
