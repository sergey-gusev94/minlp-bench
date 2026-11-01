"""Fresh read-only administrative verification for PSD review A; stdlib only."""
import datetime, hashlib, json, os, subprocess, sys
from pathlib import Path
OUT=Path(__file__).resolve().parent
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/live-next-wave-20261101')
C=BASE/'bounded-PSD-reach'
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def git(root,*args):
 return subprocess.check_output(['git','-C',str(root),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'}).decode().strip()
def verify_manifest(root):
 m=read(root/'MANIFEST.json'); rows=[]
 for r in m['files']:
  p=root/r['path']; assert p.is_file() and p.stat().st_size==r['bytes'] and sha(p)==r['sha256'], str(p)
  rows.append(r)
 seal=read(root/'SEAL.json'); assert seal['manifest_sha256']==sha(root/'MANIFEST.json')
 actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
 assert actual=={r['path'] for r in rows}|{'MANIFEST.json','SEAL.json'},root
 return {'root':str(root),'manifest_sha256':sha(root/'MANIFEST.json'),'seal_sha256':sha(root/'SEAL.json'),'files':len(rows),'bytes':sum(r['bytes'] for r in rows)}
def main():
 assert sha(OUT/'TASK.md')=='34d2789f98e5eaca9f78c93546f1eb0efefc9e9558b9ceed8ca6a53064ec7a11'
 assert sha(C/'MANIFEST.json')=='fd16cfdf6682b85687969dc4503f5f8ddb48c6ce95bdcbc902969cc40f645608'
 candidate=verify_manifest(C)
 protected=read(P); root=Path(protected['root']); staged=set(git(root,'diff','--cached','--name-only','-z').split('\0'))
 prot=[]
 for name,h in protected['files'].items():
  assert sha(root/name)==h and name not in staged,name
  prot.append({'path':name,'sha256':h,'staged':False})
 assert len(prot)==476
 bindings=read(C/'input-bindings.json'); origin=[]
 for r in bindings['files']:
  a,b=Path(r['source']),C/r['retained']
  assert a.stat().st_size==b.stat().st_size==r['bytes'] and sha(a)==sha(b)==r['sha256'],str(a)
  origin.append(r)
 ddhash=sha(C/'inputs/DD/MANIFEST.json'); reviews=[]
 for n in ['DD-reach-review-a','DD-reach-review-b']:
  d=BASE/n; info=verify_manifest(d); rec=read(d/'receipt.json')
  assert rec['verdict']=='PASS' and rec['full_scope'] and rec['packet_manifest_sha256']==ddhash
  im=read(d/('input-manifest.json' if n.endswith('-a') else 'INPUT-MANIFEST.json'))
  mapped={r['path']:r for r in im['files']}
  reused=[]
  for r in read(C/'inputs/DD/MANIFEST.json')['files']:
   old=next(x for x in bindings['files'] if x['retained']=='inputs/DD/'+r['path'])
   ir=mapped[old['source']]; assert ir['sha256']==r['sha256'] and ir['bytes']==r['bytes']
   reused.append(r['path'])
  info.update(receipt_sha256=sha(d/'receipt.json'),reused_DD_members=len(reused),verdict='PASS')
  reviews.append(info)
 pin='255831890a6a446257916e8f9e2df039976a9456'; bench=Path('/home/sgusev/repo/minlp-bench')
 assert git(bench,'rev-parse','HEAD')==pin
 assert git(bench,'rev-parse','refs/remotes/origin/bench/measurement-25583189')==pin
 result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','candidate':candidate,'origin_bindings':origin,'origin_binding_count':len(origin),'origin_bytes':sum(r['bytes'] for r in origin),'reused_reviews':reviews,'preservation_manifest_sha256':sha(P),'protected_files':prot,'protected_exact_unstaged':len(prot),'harness_head':pin,'cached_measurement_ref':pin,'remote_read':False,'historical_program_executions':0,'children':0}
 target=OUT/('integrity-'+sys.argv[1]+'.json')
 with target.open('x') as f: json.dump(result,f,indent=2); f.write('\n')
 print(json.dumps({k:result[k] for k in ['status','candidate','origin_binding_count','origin_bytes','reused_reviews','protected_exact_unstaged','harness_head']}))
if __name__=='__main__': main()
