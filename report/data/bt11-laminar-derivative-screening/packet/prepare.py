"""Capture bytes only. Never import or execute a captured source."""
from pathlib import Path
import hashlib,json,subprocess
P=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
ledger=[]
def save(rel,data,origin,**kw):
 p=P/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 ledger.append(dict(copy=rel,original=origin,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),**kw))
def physical(src,rel):save(rel,Path(src).read_bytes(),str(src))
physical('/home/sgusev/work/minlp-theory-speed-20261030/parallel-theory-next-20261031/BT11-TASK.md','inputs/BT11-TASK.md')
base='research-20261026-bound-tightening/directions/laminar-derivative-screening/'
for f in ['CURRENT.md','RESULTS.md','LOCAL-AUDIT.md','VERIFICATION.md','sources.sha256']:physical(N/(base+f),'inputs/notes/'+base+f)
for line in (N/(base+'sources.sha256')).read_text().splitlines():
 h,rel=line.split(maxsplit=1);data=(N/rel).read_bytes()
 assert hashlib.sha256(data).hexdigest()==h,(rel,'PIN FAILURE')
 save('inputs/notes/'+rel,data,str(N/rel),expected_sha256=h)
for rel in ['research-20261026-bound-tightening/reviews/inputs/laminar-derivative-screening-r1/manifest.json','research-20261026-bound-tightening/reviews/laminar-derivative-screening-a-r1.md','research-20261026-bound-tightening/reviews/laminar-derivative-screening-b-r1.md']:physical(N/rel,'inputs/notes/'+rel)
C=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory')
for family,files in {'affine-forest-backend':['development.md','discopt-source-cost.md','scip-source-cost.md','disposition.json'],'series-parallel-flow-endpoints':['development.md','discopt-disposition.md','scip-disposition.md','README.md']}.items():
 for f in files:physical(C/family/f,'inputs/context/'+family+'/'+f)
solvers={
'discopt':('/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',['crates/discopt-core/src/bnb/obbt_sweep.rs','crates/discopt-core/src/presolve/obbt.rs','python/discopt/_relax/obbt.py','python/discopt/_relax/root_reduce.py','python/discopt/_relax/lp_spatial_bb.py','python/discopt/benchmarks/problems/gas_network_minlp.py']),
'scip':('/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/prop_obbt.c','src/scip/prop_redcost.c','src/scip/cons_linear.c','examples/CallableLibrary/src/gastrans.c']),
'report':('/home/sgusev/worktrees/minlp-campaign-report','31ac5a4d6a1e1a15b22e210476ae07dd898a74ca',['report/data/campaign-scope/discopt-inventory.md','report/data/campaign-scope/scip-inventory.md'])}
for name,(repo,rev,files) in solvers.items():
 def git(*args):return subprocess.check_output(['git','-C',repo,*args])
 assert git('rev-parse',rev+'^{commit}').decode().strip()==rev
 save('inputs/source/'+name+'/tree.txt',git('ls-tree','-r',rev),repo+'@'+rev+':recursive tree')
 save('inputs/source/'+name+'/commit.txt',git('show','-s','--format=raw',rev),repo+'@'+rev+':commit metadata')
 for f in files:
  blob=git('rev-parse',rev+':'+f).decode().strip();data=git('show',rev+':'+f)
  actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();assert actual==blob
  save('inputs/source/'+name+'/'+f,data,repo+'@'+rev+':'+f,commit=rev,git_blob=blob,git_blob_recomputed=actual)
(P/'inputs/origins.json').write_text(json.dumps(ledger,indent=2)+'\n')
print(json.dumps({'captured_files':len(ledger),'bytes':sum(x['bytes'] for x in ledger),'all_21_note_pins_pass':True,'immutable_git_blobs_pass':True},indent=2))
