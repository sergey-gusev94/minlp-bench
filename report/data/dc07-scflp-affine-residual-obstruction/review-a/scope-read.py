"""Read only the named indices and old packet bindings as data, never code."""
import hashlib
import json
from pathlib import Path
import sys
OUT = Path(__file__).resolve().parent
OLD = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
TRIAGE = OUT.parent.parent / 'ROOT-next-native-owner-and-completed-data-20261101/scip-next-independent-topic-triage'
custody = json.loads((OUT / 'custody-before.stdout.json').read_bytes())
refs = {r['path']: r for r in custody['external']}
inputs = []
def load(p):
    b = p.read_bytes()
    r = refs[str(p)]
    assert len(b) == r['bytes'] and hashlib.sha256(b).hexdigest() == r['sha256']
    inputs.append(r)
    return json.loads(b)
indices = {n: load(TRIAGE / n) for n in ['evidence-index.json','source-bindings.json','packet-bindings.json','dependencies-failures-limits.json','seal.json']}
members = {}
for n, count in [('candidate-manifest.json',113),('packet-manifest.json',146)]:
    m = load(OLD / n)
    assert len(m['files']) == count
    paths = set()
    for r in m['files']:
        p = OLD / r['path']
        ref = refs[str(p)]
        assert r['bytes'] == ref['bytes'] and r['sha256'] == ref['sha256']
        paths.add(str(p))
    assert len(paths) == count
    members[n] = dict(count=count, all_members_independently_rehashed_in_custody_before=True)
selected = {'E08','E09','E10','E11','E12','E14','E15','E16','E17','E18'}
entries = [e for e in indices['evidence-index.json']['entries'] if e['id'] in selected]
assert {e['id'] for e in entries} == selected
print(json.dumps(dict(passed=True, python=sys.version, executable=sys.executable,
    program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), inputs=inputs,
    old_members=members, material_evidence_entries=entries,
    dc07_source_bindings=[r for r in indices['source-bindings.json']['files'] if r['family']=='DC07'],
    packet_bindings=indices['packet-bindings.json'], retained_limits=indices['dependencies-failures-limits.json'],
    triage_scope=indices['evidence-index.json']['local_authority']), indent=2))
