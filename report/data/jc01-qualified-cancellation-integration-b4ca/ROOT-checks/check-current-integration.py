"""Independent ROOT byte, count and history checks; no scientific replay."""
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'jc01-qualified-cancellation-root-integration'
N = R / 'report/data/jc01-qualified-cancellation-integration-b4ca'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


transport = json.loads((N / 'private-proposals-transport.json').read_text())
assert len(transport['files']) == 2949
for e in transport['files']:
    p = R / e['path']
    assert p.is_file() and p.stat().st_size == e['bytes'] and sha(p) == e['sha256'], e['path']
    q = Path(e['original'])
    assert q.stat().st_size == e['bytes'] and sha(q) == e['sha256'], e['original']

# Both complete application owner prefixes survive; the ROOT EOF note is the only later suffix.
owner = R / 'report/chapters/jc01-cardinality-anchors.tex'
p = N / 'owner-history/code-postimage.tex'
q = N / 'owner-history/affine-postimage.tex'
assert q.read_bytes().startswith(p.read_bytes())
assert owner.read_bytes() == q.read_bytes() + (N / 'ROOT-owner-append.tex').read_bytes()

protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
assert len(protected) == 476
for name, digest in protected.items():
    assert sha(R / name) == digest, name
staged = subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).split(b'\0')
assert not any(x.decode() in protected for x in staged if x)

plan = json.loads((N / 'work-remaining.json').read_text())
families = plan['families']
assert len(families) == len({f['family'] for f in families}) == 45
assert sum(f['full_report_theory_packet'] for f in families) == 27
counts = collections.Counter(v for f in families for v in f['ports'].values())
assert counts == {'accepted_measured_OFF': 5,
                  'separate_authorized_investigation_without_accepted_measurement': 2,
                  'reviewed_family_without_accepted_measurement': 47,
                  'family_theory_source_packet_not_completed_here': 36}, counts
for solver in ('discopt', 'scip'):
    actual = collections.Counter(f['ports'][solver] for f in families)
    assert dict(actual) == plan['counts']['per_solver'][solver], (solver, actual)
for f in families:
    for e in [f['report_leaf']] if 'report_leaf' in f else []:
        assert sha(R / e['path']) == e['sha256'], e
    for e in f.get('report_followups', []):
        assert sha(R / e['path']) == e['sha256'], e

old_tranche = json.loads((N / 'preimages/tranche.json').read_text())
tranche_path = R / 'report/data/measured-topic-extension/tranche.json'
tranche = json.loads(tranche_path.read_text())
expected = json.loads(json.dumps(old_tranche))
next(e for e in expected['pending'] if e['topic_id'] == 'jc01-common-scalar-cardinality-anchors')['solvers']['discopt'] = 'qualified-unmeasured'
assert tranche == expected
tool = R / 'report/tools/measured_extension.py'
expected_tool = (N / 'preimages/measured_extension.py').read_text().replace(
    sha(N / 'preimages/tranche.json'), sha(tranche_path), 1)
assert tool.read_text() == expected_tool, 'only metadata hash pin changed'

history_paths = ['report/data/source-history/revisions.json',
                 'report/data/campaign-execution/topic-map.json',
                 'report/data/campaign-execution/current-source-chapters.json',
                 'report/data/campaign-decisions/measured-decisions.json',
                 'report/decisions.csv', 'report/heuristics.tex', 'report/heuristics.pdf',
                 'report/engineering.tex', 'report/engineering.pdf']
for rel in history_paths:
    old = subprocess.check_output(['git', '-C', str(R), 'show', 'b4ca89ba883060ac8eca0db0fc93c4c606ad006e:' + rel])
    assert (R / rel).read_bytes() == old, rel

# All canonical downloaded bytes and the actual recorded source/profile are exact.
acq = B / 'benchmarks/discopt-jc01-41125218340'
canon = R / 'report/data/discopt-jc01-pending-results-41125218340/canonical'
canonical = []
for source in sorted((acq / 'artifact-originals').iterdir()):
    dest = canon / source.name
    assert dest.read_bytes() == source.read_bytes()
    canonical.append({'path': dest.relative_to(R).as_posix(), 'bytes': dest.stat().st_size, 'sha256': sha(dest)})
assert len(canonical) == 5
run = json.loads((canon / 'run.json').read_text())
assert run['solver'] == 'discopt' and run['set'] == 'full' and run['time_limit'] == 60
assert run['workers'] == 24 and run['cpus'] is None and run['memory_mb'] == 16000 and run['shift'] == 1
assert run['arms']['base']['sha'] == '8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['base']['opts'] == {}
assert run['arms']['cand']['sha'] == 'bd5948afd2051bf44833dd07fbbbf405dbbea83c'
assert run['arms']['cand']['opts'] == {'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE': '1'}
assert run['bench_commit'] == '255831890a6a446257916e8f9e2df039976a9456'
assert run['base_reused_from']['run'].endswith('/40616068911-discopt-full')

pdf = R / 'report/main.pdf'
log = (R / 'report/main.log').read_text()
assert 'Overfull' not in log
assert not re.search(r'undefined|multiply defined|Missing character', log, re.I)
pages = (D / 'actual-readback.txt').read_text().count('\f')
assert pages == 1451, pages
record = {
    'status': 'PASS_EXACT_ROOT_APPLICATION_METADATA_HISTORY_AND_ARTIFACT_ACQUISITION',
    'private_originals_verified': len(transport['files']), 'protected_unchanged_unstaged': 476,
    'family_counts': dict(counts), 'source_history_sha256': sha(R / history_paths[0]),
    'tranche_sha256': sha(tranche_path), 'production_tool_algorithm_changed': False,
    'accepted_registry_ledger_history_archives_unchanged': history_paths,
    'canonical_originals': canonical, 'PDF': {'path': 'report/main.pdf', 'sha256': sha(pdf), 'bytes': pdf.stat().st_size, 'pages': pages},
    'actual_layout_errors': 0, 'inherited_warning': 'amsmath foreign command over',
    'new_DATA_vote_admission_or_code_release': False,
    'whole_actual_reviews_pending': True,
}
(D / 'current-integration-check.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({k: record[k] for k in ['status', 'private_originals_verified', 'protected_unchanged_unstaged', 'family_counts', 'PDF']}, indent=2))
