from pathlib import Path
import subprocess,json,hashlib,datetime
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-correction-dispatch-20261031/independent-harness');B=O.parents[1];S=Path('/home/sgusev/repo/discopt-dev');P=B/'upstream-fixes/discopt-certified-affine-r2'; rev='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
files=[]
def save(b,dest,extra):
 q=O/dest;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(b);files.append({'local':str(q.relative_to(O)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),**extra})
for name in ['python/discopt/_relax/nl_reconstruction.py','python/discopt/solvers/lp_milp_highs.py','crates/discopt-python/src/expr_bindings.rs','crates/discopt-python/src/nl_bindings.rs','crates/discopt-core/src/nl_parser.rs','crates/discopt-python/Cargo.toml','crates/discopt-core/Cargo.toml']:
 b=subprocess.check_output(['git','-C',str(S),'show',rev+':'+name]);oid=subprocess.check_output(['git','-C',str(S),'rev-parse',rev+':'+name]).decode().strip();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid;save(b,'inputs/candidate/'+name,{'revision':rev,'path':name,'Git_blob':oid})
for name in ['integration-contract.md','qualification-report.md','ready.json','source-review-25/files.json','reviews/source25-a/review.md','reviews/source25-a/receipt.json','reviews/source25-b/review.md','reviews/source25-b/receipt.json']:
 save((P/name).read_bytes(),'inputs/authority/'+name,{'source':str(P/name)})
save((B/'preserved-worktree.json').read_bytes(),'inputs/preserved-worktree.json',{'source':str(B/'preserved-worktree.json')})
save((O.parent/'HARNESS-PREFLIGHT-TASK.md').read_bytes(),'inputs/HARNESS-PREFLIGHT-TASK.md',{'source':str(O.parent/'HARNESS-PREFLIGHT-TASK.md')})
(O/'route-input-bindings.json').write_text(json.dumps({'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files},indent=2)+'\n');print(json.dumps({'captured':len(files)}))
