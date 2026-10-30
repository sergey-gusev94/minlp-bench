"""Administrative closeout; scientific content must already have two bound PASS reviews."""
from pathlib import Path
import hashlib,json,datetime,subprocess,sys
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
h=sha(R/'content-manifest.json');subprocess.run([sys.executable,'-B',str(R/'verify_manifest.py'),h],check=True)
reviews=[]
for name in ['final-a','final-b']:
 p=R/'reviews'/name/'receipt.json';d=json.loads(p.read_text());assert d['verdict']=='PASS' and d['content_manifest_sha256']==h
 assert not d['blocking_findings'];rp=R/'reviews'/name/'review.md';assert sha(rp)==d['review_sha256']
 reviews.append({'identity':d['reviewer_identity'],'verdict':'PASS','content_manifest_sha256':h,'report':{'path':str(rp.relative_to(R)),'sha256':sha(rp)},'receipt':{'path':str(p.relative_to(R)),'sha256':sha(p)}})
assert reviews[0]['identity']!=reviews[1]['identity']
files=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name not in ['FINAL-SEAL.json','final-artifacts-manifest.json']:
  files.append({'path':str(p.relative_to(R)),'sha256':sha(p),'bytes':p.stat().st_size})
f=R/'final-artifacts-manifest.json';f.write_text(json.dumps({'files':files},indent=2)+'\n')
d={'topic':'JC07 bounded row1 diagonal diagnostic','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'ACQUISITION_DEFERRED','scientific_manifest':{'path':'content-manifest.json','sha256':h},'final_artifacts_manifest':{'path':f.name,'sha256':sha(f)},'fresh_independent_entire_final_reviews':reviews,'two_reviews_pass_identical_final_hashes':True,'ready_for_code':False,'ready_for_implementation':False,'native_solves_started':0,'current_native_primal_acquired':False,'post_default_violation':None,'valid_support':'6387 retained','speed_claim':False,'qualified_native_consumer_cost_pilot':False,'production_gates':'CLOSED both solvers','shared_report_or_solver_modified':False,'source_prs':[],'dispatches':[],'failures_preserved':['original sealed failures and reviews unchanged in inputs/budget-star-support','failed nonexistent result.py Git path in source/git-capture.json','wrong discovery glob recorded in commands.md','initial standalone overfull line log evidence/latex-initial.log','SCIP installed binding refused before model construction; metadata evidence retained','native primal/ownership acquisition limits are not redundancy observations']}
(R/'FINAL-SEAL.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
