from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[2]
seal=ROOT/'seals/payload-r2.json'
expected='c2a644527d643e5e18aa106d138ace1b91d7c49bc15262422a2c642fb5a26ee9'
if hashlib.sha256(seal.read_bytes()).hexdigest()!=expected:raise ValueError('seal')
manifest=json.loads(seal.read_text())
for item in manifest['files']:
 data=(ROOT/item['path']).read_bytes()
 if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError(item['path'])
source_manifest=json.loads((ROOT/'inputs-manifest.json').read_text())
verified_blobs=[]
for item in source_manifest:
 if 'git_commit' not in item:continue
 repo,commit,path=item['origin'].split(':',2)
 data=subprocess.check_output(['git','-C',repo,'show',commit+':'+path])
 if data!=(ROOT/item['path']).read_bytes():raise ValueError('Git bytes '+item['path'])
 blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 if blob!=item['git_blob']:raise ValueError('Git blob '+item['path'])
 verified_blobs.append(item['path'])
for name in ['chakra','ramsey']:
 if (ROOT/'inputs/nl'/f'{name}.nl').read_bytes() != (Path('/home/sgusev/minlp-bench-data/minlplib/nl')/f'{name}.nl').read_bytes():raise ValueError('official NL bytes')
run=ROOT/'reviews/a/rerun-01'
for name in ['decoded-nl.json','hulls.json','exact-checks.json','baseline-observations.json']:
 if (run/name).read_bytes()!=(ROOT/'checks/run-05'/name).read_bytes():raise ValueError('rerun mismatch '+name)
h=json.loads((run/'hulls.json').read_text())
for rec in h['root_receipts']:
 coeff=list(map(Q,rec['coeff']));target=Q(rec['target']);lo,hi=Q(rec['lo']),Q(rec['hi'])
 if not (coeff[0]==0 and any(x>0 for x in coeff[1:]) and all(x>=0 for x in coeff) and 0<=lo<=hi and target>=0):raise ValueError('monotone polynomial preconditions')
 p=lambda z:sum(c*z**j for j,c in enumerate(coeff))
 if not p(lo)<=target<=p(hi):raise ValueError('root sign')
w=h['constructive_witness']
if min(Q(x[0]) for x in w['capitals'])<=1:raise ValueError('capital domain')
if min(Q(x[0]) for x in w['controls'])<=1:raise ValueError('control domain')
if min(Q(x[0]) for x in w['production'])<=1:raise ValueError('production domain')
summary=dict(payload_manifest_sha256=expected,manifest_files=len(manifest['files']),immutable_git_blobs_verified=len(verified_blobs),official_nl_bytes_equal=True,rerun_scientific_outputs_byte_identical=True,independently_replayed_polynomial_brackets=len(h['root_receipts']),all_witness_capital_control_production_lowers_strict=True,no_native_execution=True)
(ROOT/'reviews/a/independent-check.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
