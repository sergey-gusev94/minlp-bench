"""Fresh strict serialization readback for embedded raw tuples and frozen inputs."""
import hashlib,json,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=R/'report/data/scip-baseline-corrected-b4a481d9'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
records=[json.loads(l) for l in (D/'41243606306/results.jsonl').read_text().splitlines()]
raw={(r['name'],r['arm']):r for r in records}
pairs=[json.loads(l) for l in (D/'tables/all-pairs.jsonl').read_text().splitlines()]
checks=[]
for p in pairs:
    for a in ['base','cand']:
        assert canonical(p[a])==canonical(raw[p['name'],a]),(p['name'],a)
        checks.append({'name':p['name'],'arm':a,'canonical_raw_object_sha256':sha(canonical(raw[p['name'],a])),'author_embedded_object_exact':True})
(H/'strict-raw-object-readback.jsonl').write_bytes(b''.join(canonical(x)+b'\n' for x in checks))
frame=json.loads((D/'review-input-manifest.json').read_text())
for p,m in frame['files'].items():assert sha((R/p).read_bytes())==m['sha256'],p
protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())
for p,s in protected['files'].items():assert sha((R/p).read_bytes())==s,p
staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0'))
assert not staged.intersection(protected['files'])
(H/'final-input-readback.json').write_text(json.dumps({'strict_raw_objects':len(checks),'original_raw_embedding_every_type_and_value_exact':True,'frozen_manifest_files_unchanged':len(frame['files']),'protected_exact_unstaged':len(protected['files']),'report_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),'shared_writes':False,'all_passed':True},indent=2)+'\n')
print(json.dumps({'status':'PASS','strict_raw_objects':len(checks),'protected_exact_unstaged':len(protected['files'])}))
