from pathlib import Path
import json,gzip,hashlib,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).parent
H=lambda x:hashlib.sha256(x).hexdigest()
res={}
for name,key in [('ot05-calibration/transport-inventory.json','files'),('im02-compact-threshold-followup/transport.json','files'),('im08-bt02-bt10-theory/transport-inventory.json','records'),('im02-first-admission-evidence/copy-omission-manifest.json','entries'),('ot02-dyadic-native-deferral/copy-omission-manifest.json','files'),('discopt-absolute-deadlines-followup/copy-omission-manifest.json','files')]:
 j=json.loads((R/'report/data'/name).read_bytes());checked=0;other=collections.Counter();bad=[]
 for x in j.get(key,[]):
  dst=x.get('destination',x.get('transport_path'));srcsha=x.get('source_sha256',x.get('sha256'));srcbytes=x.get('source_bytes',x.get('bytes'))
  if not dst:other[x.get('action',x.get('disposition','other'))]+=1;continue
  if not (R/dst).is_file():bad.append({'missing':dst});continue
  stored=(R/dst).read_bytes();encodedsha=x.get('stored_sha256',x.get('transport_sha256',x.get('destination_sha256',x.get('encoded_sha256',x.get('payload_sha256')))))
  if encodedsha and H(stored)!=encodedsha:bad.append({'encoded':dst})
  enc=x.get('encoding',x.get('method',''))
  decoded=gzip.decompress(stored) if 'gzip' in enc or x.get('action')=='gzip' or x.get('method','').startswith('gzip') else stored
  if srcsha and H(decoded)!=srcsha:bad.append({'decoded':dst})
  if srcbytes is not None and len(decoded)!=srcbytes:bad.append({'length':dst})
  checked+=1
 res[name]={'checked':checked,'reference_or_external':dict(other),'failures':bad}
# Exact Git source identities, never mutable checkout contents.
gitchecks=[]
p=R/'report/data/ot05-calibration/packet/source-identities.json'
for e in json.loads(p.read_bytes())['files']:
 if 'repository' not in e:continue
 b=subprocess.check_output(['git','-C',e['repository'],'show',e['commit']+':'+e['path']]);gitchecks.append(H(b)==e['sha256'])
p=R/'report/data/im02-compact-threshold-followup/packet/source-manifest.json'
for e in json.loads(p.read_bytes()):
 if 'git_path' not in e:continue
 b=subprocess.check_output(['git','-C',e['origin'],'show',e['commit']+':'+e['git_path']]);gitchecks.append(H(b)==e['sha256'])
res['immutable_Git_source_checks']={'count':len(gitchecks),'passed':all(gitchecks)}
(A/'transport-check.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
