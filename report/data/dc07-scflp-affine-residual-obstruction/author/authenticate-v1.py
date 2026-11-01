import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

out = Path(__file__).resolve().parent
common = out.parent / 'RESEARCH-COMMON.md'
triage = out.parents[1] / 'ROOT-next-native-owner-and-completed-data-20261101/scip-next-independent-topic-triage'
old = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
rev = 'b4a481d944097755c652877421d4d40ba043f3fa'
ab5 = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS'] = '0'
bindings = []
def bind(path, expected=None, size=None, role=''):
    b = Path(path).read_bytes()
    h = hashlib.sha256(b).hexdigest()
    assert expected is None or expected == h, (str(path), expected, h)
    assert size is None or size == len(b), (str(path), size, len(b))
    bindings.append(dict(path=str(path), bytes=len(b), sha256=h, role=role))
    return b
pins = [
    (out/'TASK.md', '9a3ff0d9fda224b47aadcbcb246cb66c3ed10ce5d5a24f90546133f4e10b4c92'),
    (common, '759e7fc9e72bcd89fa35a6f838457a5094f6b0ea36ef43bca0b161f02c6981cc'),
    (triage/'suggested-task-2-dc07-scflp-affine-residual.md', '45565e86ae042712135d5d55f00e937453cd96e6a106e2f98eaa6de5ab3be89d'),
    (triage/'seal.json', '4b4f927197f0b16d3913c878f27555f352cbc49d52b0a4c76ac73a267568fd47'),
    (triage/'evidence-index.json', '86cda69918709c086e117e82d0dd8542d7a4cd5127572ca08c9bcafb63a4f1ac'),
    (triage/'source-bindings.json', 'f9b5818b5690c63281daca024a23620f11ead6d8d5aaffdfa0d7c2707259f595'),
    (triage/'packet-bindings.json', '9dca665f3c353b9755673256029246d35c775c81a7da6a41647e8c01fd92de43'),
    (triage/'dependencies-failures-limits.json', '35333fd43a2a3292b3020d99c0a90e6bb1a98719f8d0e5d141b98cde0c68af59')]
for p,h in pins:
    bind(p,h,role='assignment or authenticated shared index; complete data read')
indices = {p.name:json.loads(p.read_bytes()) for p,h in pins if p.suffix=='.json'}
selected = {'E08','E09','E10','E11','E12','E14','E15','E16','E17','E18'}
sources = []
for e in indices['evidence-index.json']['entries']:
    if e['id'] not in selected:
        continue
    for f in e['files']:
        bind(f['path'], f['sha256'], f['bytes'], e['id']+': '+e['scope'])
        if '/inputs/scip/files/' in f['path']:
            sources.append(f)
packet = next(x for x in indices['packet-bindings.json']['packets'] if x['family']=='DC07')
packet_data=json.loads(bind(old/'packet-manifest.json',packet['manifest_sha256'],role='complete historical payload index; DATA ONLY'))
for name, expected in [('packet-manifest.json', packet['manifest_sha256']), ('candidate-manifest.json', packet['reviewed_content_sha256'])]:
    m = json.loads((old/name).read_bytes())
    for f in m['files']:
        bind(old/f['path'], f['sha256'], f['bytes'], name+' member; authentication only, never executed')
def git(*args):
    r=subprocess.run(['git','--no-optional-locks','-C','/home/sgusev/repo/scip-dev',*args],env=env,capture_output=True)
    assert r.returncode==0, r.stderr.decode()
    return r.stdout
commit=git('cat-file','commit',rev)
assert hashlib.sha256(commit).hexdigest()==indices['source-bindings.json']['commit_object_sha256']
assert git('rev-parse',rev+'^{tree}').decode().strip()==indices['source-bindings.json']['tree']
source_records=[]
for f in sources:
    p=f['path'].split('/inputs/scip/files/',1)[1]
    captured=Path(f['path']).read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(captured)).encode()+b'\0'+captured).hexdigest()
    for revision in [ab5,rev]:
        actual=git('show', revision+':'+p)
        actual_blob=git('rev-parse',revision+':'+p).decode().strip()
        assert actual==captured and blob==actual_blob
        source_records.append(dict(revision=revision,source_path=p,blob=blob,sha256=f['sha256'],bytes=len(captured),capture=f['path'],complete_bytes_equal=True))
report=dict(passed=True, python=sys.version, indices_read=list(indices), exact_revision=rev,
            commit_sha256=hashlib.sha256(commit).hexdigest(), tree=indices['source-bindings.json']['tree'],
            named_evidence_ids=sorted(selected), bindings=bindings, immutable_source_bindings=source_records,
            packet_members=len(packet_data['files']),candidate_members=len(json.loads((old/'candidate-manifest.json').read_bytes())['files']),
            base_map_shape={k:(len(v) if isinstance(v,list) else type(v).__name__) for k,v in json.loads((old/'scip-base-input-map.json').read_bytes()).items()})
print(json.dumps(report,indent=2))
