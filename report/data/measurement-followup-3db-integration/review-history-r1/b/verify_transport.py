from pathlib import Path
import json,gzip,hashlib,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent
H=lambda x:hashlib.sha256(x).hexdigest()
out={}; errors=[]
def check(name,actual,h,n=None):
 if H(actual)!=h or (n is not None and len(actual)!=n):errors.append([name,H(actual),h,len(actual),n])
def git(repo,commit,path):
 return subprocess.check_output(['git','-C',repo,'show',commit+':'+path])
paths=['im08-bt02-bt10-theory/transport-inventory.json','ot05-calibration/transport-inventory.json','im02-compact-threshold-followup/transport.json','im02-first-admission-evidence/copy-omission-manifest.json','discopt-absolute-deadlines-followup/copy-omission-manifest.json','ot02-dyadic-native-deferral/copy-omission-manifest.json','scip-shared-scalar-graphs/41048856763/provenance/evidence-coverage.json']
for name in paths:
 d=json.loads((R/'report/data'/name).read_bytes()); rows=d.get('records',d.get('files',d.get('entries')));counts=collections.Counter()
 for e in rows:
  action=e.get('disposition',e.get('action',e.get('method',e.get('encoding'))));counts[action]+=1
  dst=e.get('destination',e.get('transport_path'))
  if dst:
   raw=(R/dst).read_bytes()
   h=e.get('encoded_sha256',e.get('stored_sha256',e.get('transport_sha256',e.get('destination_sha256',e.get('payload_sha256')))))
   if h:check(dst,raw,h)
   enc=e.get('encoding','')+' '+str(action)
   decoded=gzip.decompress(raw) if 'gzip' in enc else raw
   original=e.get('sha256',e.get('source_sha256',e.get('original',{}).get('sha256')))
   if original:check(dst+' decoded',decoded,original,e.get('source_bytes',e.get('bytes',e.get('original',{}).get('bytes'))))
  elif e.get('reference'):
   ref=e['reference'];raw=git(ref['repository'],ref['commit'],ref['path']);decoded=gzip.decompress(raw) if 'gzip' in ref['encoding'] else raw
   check(ref['path'],decoded,e['sha256'],e['bytes'])
  elif 'Git-reference' in str(action):
   raw=git(e['repository'],e['commit'],e['path']);check(e['path'],raw,e['payload_sha256'],e['payload_bytes'])
   dec=gzip.decompress(raw) if 'gzip' in e['encoding'] else raw;check(e['path']+' decoded',dec,e['source_sha256'],e['source_bytes'])
  elif action not in ['external-identity-omission','external-runtime-identity']:
   errors.append(['unhandled',name,e])
 out[name]={'records':len(rows),'dispositions':dict(counts)}
out['errors']=errors;(B/'transport-checks.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
