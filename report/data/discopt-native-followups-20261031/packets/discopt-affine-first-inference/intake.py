"""Fresh stdlib custody check; no saved diagnostic is executed or imported."""
from pathlib import Path
import hashlib,json,subprocess
D=Path(__file__).resolve().parent;B=D.parent.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');G=Path('/home/sgusev/repo/discopt-dev');SHA='8740242d1688072bd9b444cc106a5b2370ccad86'
def h(b):return hashlib.sha256(b).hexdigest()
def rec(p):b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=h(b))
def save(n,v):(D/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
controls=[B/'discopt-affine-first-inference-preparation'/n for n in ['TASK.md','ROOT-release.json']]+[B/'combined-report-publication-20261031/remote-publication.json',R/'PROTOCOL.md',R/'report/data/jc01-ot02-actual-integration-20261031/root-integration.json',R/'report/data/jc01-ot02-actual-integration-20261031/ROOT-review-policy.json']
release=json.loads(controls[1].read_text());assert h(controls[0].read_bytes())==release['task_sha256']
for row in release['antecedents']+[release['current_report_gate']]:assert h(Path(row['path']).read_bytes())==row['sha256']
auth=[]
for name in ['discopt-affine-cancellation','discopt-affine-native-acquisition']:
 p=B/'diagnostics'/name;seal=json.loads((p/'SEAL.json').read_text());man=json.loads((p/'MANIFEST.json').read_text());count=0;total=0
 for r in [seal['manifest'],seal['subject']]+man['files']:
  b=(p/r['path']).read_bytes();assert len(b)==r['bytes'] and h(b)==r['sha256'],r['path'];count+=1;total+=len(b)
 auth.append(dict(root=str(p),ready=rec(p/'ready.json'),seal=rec(p/'SEAL.json'),manifest=rec(p/'MANIFEST.json'),authenticated_entries=count,bytes_read=total))
# Authenticate baseline installation and all frozen source snapshots without native import.
prior=json.loads((B/'diagnostics/discopt-affine-native-acquisition/entry-authentication.json').read_text())
package=[]
for r in prior['baseline_package']:
 b=Path(r['installed']).read_bytes();git=subprocess.check_output(['git','-C',str(G),'show',SHA+':'+r['path']]);assert h(b)==r['sha256'] and b==git;package.append(rec(Path(r['installed'])))
src=D/'source';src.mkdir();sources=[]
paths=['crates/discopt-core/src/'+x for x in ['expr.rs','expand.rs','presolve/directed.rs','presolve/fbbt.rs','presolve/polynomial.rs','presolve/implied_bounds.rs','nl_parser.rs','presolve/passes.rs']]+['crates/discopt-python/src/expr_bindings.rs']
for path in paths:
 b=subprocess.check_output(['git','-C',str(G),'show',SHA+':'+path]);p=src/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);sources.append(dict(source=path,commit=SHA,**rec(p)))
protected=json.loads((B/'preserved-worktree.json').read_text());bad=[p for p,s in protected['files'].items() if h((R/p).read_bytes())!=s];staged=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0');assert not bad and not set(staged)&set(protected['files'])
save('entry.json',dict(controls=[rec(p) for p in controls],antecedents=auth,package=package,sources=sources,protected_count=len(protected['files']),protected_exact_unstaged=True,discopt_head=subprocess.check_output(['git','-C',str(G),'rev-parse','HEAD']).decode().strip(),discopt_status=subprocess.check_output(['git','-C',str(G),'status','--porcelain']).decode(),discopt_refs_sha256=h(subprocess.check_output(['git','-C',str(G),'show-ref'])),old_totals=dict(processes=8,ordinary_solves=4,extra_explicit_calls=30),new_limits=dict(processes=6,ordinary_solves=2,extra_explicit_calls=16)))
print('authenticated sealed antecedents, controls, baseline Python and protected files')
