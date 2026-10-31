from pathlib import Path
import subprocess,json,hashlib,time,os
R=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/shared-scalar-graphs')
S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
D=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,x): (R/n).write_text(json.dumps(x,indent=2)+'\n')
def main():
 t=time.perf_counter();seal=json.loads((P/'seal.json').read_text());old=json.loads((R/'original-packet-hashes.json').read_text());assert all(sha(P/p)==h for p,h in old.items())
 assert all(sha(P/p)==h for p,h in seal['sealed_files_excluding_this_seal'].items())
 read=[]
 # Read all sealed packet bytes, without running its writers/checkers. Inventory includes historical variants/reviews/source.
 for p in sorted(P.rglob('*')):
  if p.is_file(): data=p.read_bytes();read.append({'path':str(p),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
 write('packet-read-inventory.json',read)
 sources=[]
 for repo,rev in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
  g=['git','-C','/home/sgusev/repo/'+repo+'-dev'];commit=subprocess.check_output(g+['rev-parse',rev+'^{commit}'],text=True).strip();assert commit==rev
  sources.append({'solver':repo,'commit':rev,'tree':subprocess.check_output(g+['rev-parse',rev+'^{tree}'],text=True).strip()})
 pyroot=next(D.glob('python*/site-packages/discopt'));drec=[]
 tree=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','ls-tree','-r','8740242d1688072bd9b444cc106a5b2370ccad86','python/discopt'],text=True)
 for line in tree.splitlines():
  meta,rel=line.split('\t');obj=meta.split()[2];p=pyroot/rel.removeprefix('python/discopt/')
  if rel.endswith('.py'):
   data=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==obj,rel
   drec.append({'path':str(p),'git_blob':obj,'sha256':hashlib.sha256(data).hexdigest()})
 extensions=[{'path':str(p),'sha256':sha(p)} for p in pyroot.glob('*.so')]
 assert any(e['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224' for e in extensions)
 receipt=json.loads((S/'snapshot-receipt.json').read_text());srec=[]
 for e in receipt['files']:
  if e.get('mode')=='release':
   p=Path(e['snapshot']);assert sha(p)==e['sha256'],str(p);srec.append({'path':str(p),'sha256':e['sha256'],'role':e['role']})
 stree=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','ls-tree','-r','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'],text=True);scount=0
 for line in stree.splitlines():
  meta,rel=line.split('\t');mode,typ,obj=meta.split()
  if typ!='blob':continue
  p=S/'source'/rel
  data=os.readlink(p).encode() if mode=='120000' else p.read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==obj,rel
  scount+=1
 libs=[]
 import shlex
 for a in shlex.split((S/'release/src/CMakeFiles/scip.dir/link.txt').read_text()):
  if a.endswith(('.so','.a')):libs.append({'path':a,'sha256':sha(Path(a))})
 nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl/waterno2_06.nl');assert nl.read_bytes()==(P/'inputs/nl/waterno2_06.nl').read_bytes()
 write('authentication.json',{'sources':sources,'packet_seal_sha256':sha(P/'seal.json'),'packet_unchanged':True,'discopt_python_files':drec,'discopt_extensions':extensions,'discopt_binary_limit':'Installed extension matches frozen packet/facility hash; no fresh Rust rebuild attestation.','scip_snapshot_receipt':{'path':str(S/'snapshot-receipt.json'),'sha256':sha(S/'snapshot-receipt.json')},'scip_snapshot_git_verified_blobs':scount,'scip_release_inputs':srec,'external_libraries':libs,'nl':{'path':str(nl),'sha256':sha(nl)},'seconds':time.perf_counter()-t})
 print('authenticated',len(drec),'Discopt Python files;',scount,'SCIP source blobs;',len(srec),'release inputs')
if __name__=='__main__':main()
