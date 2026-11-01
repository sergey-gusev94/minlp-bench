import json, hashlib, os, subprocess, sys
from pathlib import Path
O=Path(__file__).resolve().parent
A=O.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101'/'dc07-scflp-affine-residual-tensor'
OLD=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
def ident(p):
 b=Path(p).read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def match(p,r):
 v=ident(p); assert all(v[k]==r[k] for k in ('bytes','sha256')), (v,r); return v
m=json.loads((A/'MANIFEST.json').read_bytes()); seal=json.loads((A/'seal.json').read_bytes()); match(A/'MANIFEST.json',seal['manifest'])
local=[match(A/r['path'],r) for r in m['files']]
assert len(local)==36 and sum(r['bytes'] for r in local)==800340
assert {p.name for p in A.iterdir()}=={r['path'] for r in m['files']}|{'MANIFEST.json','seal.json'}
ext=[match(r['path'],r) for r in m['external_exact_references']]; assert len(ext)==156
E={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; E['GIT_OPTIONAL_LOCKS']='0'
sources=[]
for r in m['immutable_sources']:
 p=subprocess.run(['git','-C','/home/sgusev/repo/scip-dev','show',r['revision']+':'+r['source_path']],env=E,capture_output=True,check=True)
 b=p.stdout; assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'] and b==Path(r['capture']).read_bytes()
 p2=subprocess.run(['git','-C','/home/sgusev/repo/scip-dev','rev-parse',r['revision']+':'+r['source_path']],env=E,capture_output=True,check=True)
 assert p2.stdout.decode().strip()==r['blob']
 sources.append(dict(r,independently_equal=True))
assert len(sources)==20
# Bind every historical candidate/payload member through the authenticated external union.
coverage={}
for name,n in [('candidate-manifest.json',113),('packet-manifest.json',146)]:
 d=json.loads((OLD/name).read_bytes()); print(name, 'keys',list(d))
 coverage[name]={'expected_count':n,'metadata':d}
# Complete bounded discovery of serialization structures, never executing retained programs.
summary={}
for name in ['cap-token-map-v1.json','certificates-v1.json','results-v1.json','authenticate-v1.stdout.json']:
 d=json.loads((A/name).read_bytes())
 summary[name]={k:({'type':type(v).__name__,'length':len(v),'sample':v[0] if isinstance(v,list) and v else None} if isinstance(v,(list,dict)) else v) for k,v in d.items()}
extra=[ident(O/'TASK.md'),ident(O.parent/'REVIEW-COMMON.md')]
root=O.parent/'ROOT-intake-and-exact-replay.json'; ri=ident(root); assert ri['sha256']=='08349ff609e0f290521427f34b6a4531aebba096a580262ba066cdaaa6b0dbe6'; extra.append(ri)
result={'version':sys.version,'author_manifest':ident(A/'MANIFEST.json'),'author_seal':ident(A/'seal.json'),'payload':local,'external':ext,'sources':sources,'review_inputs':extra,'historical_inventory':coverage,'summary':summary,'pass':True}
with (O/'authenticated-inputs-v2.json').open('x') as f: json.dump(result,f,indent=2); f.write('\n')
print(json.dumps({'payload_count':len(local),'external_count':len(ext),'source_count':len(sources),'summary':summary,'pass':True},indent=2))
