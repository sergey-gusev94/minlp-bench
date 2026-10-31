"""Fresh read-only source/evidence binding; never executes retained programs."""
import hashlib,json,pathlib,subprocess,datetime
O=pathlib.Path(__file__).parent
B=O.parent.parent
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
S=pathlib.Path('/home/sgusev/repo/scip-dev')
REF='9b8ddca0453f1ffb5e454909dc5f2c68d9332986'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def dump(n,x):(O/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
m=json.loads((O.parent/'release-manifest.json').read_text())
a={n:{'sha256':sha((O.parent/n).read_bytes()),'expected':h} for n,h in m['tasks'].items()}
assert all(v['sha256']==v['expected'] for v in a.values())
p=json.loads((B/'preserved-worktree.json').read_text())
protected={n:sha((pathlib.Path(p['root'])/n).read_bytes())==h for n,h in p['files'].items()}
assert len(protected)==476 and all(protected.values())
index=git(R,'diff','--cached','--name-only').decode();assert not index
heads={str(r):git(r,'rev-parse','HEAD').decode().strip() for r in [R,pathlib.Path('/home/sgusev/repo/minlp-bench')]}
assert heads[str(R)]==m['report_head']
assert heads['/home/sgusev/repo/minlp-bench']=='255831890a6a446257916e8f9e2df039976a9456'
dump('authority.json',{'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'release_manifest_sha256':sha((O.parent/'release-manifest.json').read_bytes()),'tasks':a,'heads':heads,'protected_count':len(protected),'protected_all_exact':all(protected.values()),'index_empty':not index,'scip_refs_sha256':sha(git(S,'show-ref')),'report_refs_sha256':sha(git(R,'show-ref'))})
# Small immutable source excerpts, full-file digests and exact line map. No full tree copy.
ranges={
'src/scip/sepa_sharedscalar.c':[(1,25),(94,114),(292,524)],
'src/scip/lp.c':[(2057,2115),(6323,6395),(6447,6544),(7100,7154),(17752,17762)],
'src/scip/scip_cut.c':[(94,128),(200,215)],
'src/scip/sepastore.c':[(1160,1170)],
'src/scip/set.h':[(1751,1752)],
'src/scip/def.h':[(195,200)],
'src/scip/set.c':[(2618,2625),(2644,2651)]}
source=[]; text=[]
for f,rr in ranges.items():
 raw=git(S,'show',REF+':'+f); lines=raw.decode().splitlines()
 source.append({'path':f,'commit':REF,'sha256':sha(raw),'git_blob':git(S,'rev-parse',REF+':'+f).decode().strip(),'ranges':rr})
 for lo,hi in rr:
  text.append(f'\n{REF}:{f}:{lo}-{hi}\n'+'\n'.join(f'{i+1}: {lines[i]}' for i in range(lo-1,hi)))
(O/'source-excerpts.txt').write_text('\n'.join(text)+'\n')
dump('source-map.json',{'source':REF,'repository':str(S),'files':source,'excerpts_sha256':sha((O/'source-excerpts.txt').read_bytes())})
# Complete current packet narratives/reviews and structured scientific results are read,
# not executed or re-audited as whole historical report trees.
packets={
'native-pilots/scip-jc04-fixed-selection':['ready.json','report.md','implementation.tex','source-identity.json','cost-policy.json','controls-qualified.json','observations.json','source-and-gate-map.json','seal.json','reviews/a3/review.md','reviews/b3/review.md','reviews/a3/receipt.json','reviews/b3/receipt.json'],
'diagnostics/jc04-post-fixed-native-checkpoint':['report.md','report.tex','source-map.json','results.json','raw-audit.json','assessment.json','fixed-controls.json','offline-policies.json','decision.json','checks.json','seal.json','reviews/a/review.md','reviews/b/review.md','reviews/a/receipt.json','reviews/b/receipt.json'],
'diagnostics/jc04-centered-cost-strength':['README.md','report.md','report.tex','costs.md','read-scopes.md','history.md','source-map.json','results.json','summary.json','policy.json','raw-audit.json','legacy-comparison.json','implication-controls.json','incremental-positive-rows.json','improvements.json','decision.json','checks.json','seal.json','reviews/a/review.md','reviews/b/review.md','reviews/a/receipt.json','reviews/b/receipt.json']}
reads=[]
for p,files in packets.items():
 for f in files:
  path=B/p/f;raw=path.read_bytes()
  ent={'path':str(path),'sha256':sha(raw),'bytes':len(raw),'scope':'complete document read; prior unchanged review reused'}
  if path.suffix=='.json':
   x=json.loads(raw);ent.update(scope='complete structural data read; no historical program execution',type=type(x).__name__,records=len(x))
  reads.append(ent)
for rel in ['report/chapters/development-status.tex','report/chapters/shared-scalar-graphs.tex','report/chapters/evidence/root-adoption-context-20261031.tex','report/chapters/evidence/jc04-fixed-selection-qualified-source.tex','report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex']:
 raw=git(R,'show',m['report_head']+':'+rel);reads.append({'path':rel,'report_commit':m['report_head'],'sha256':sha(raw),'bytes':len(raw)})
dump('evidence-read.json',{'scope':'Accepted packets and current affected report evidence. No new whole-report audit, full-tree copies, retained program execution, or retrospective DATA rescore. Existing packet seals retain all nested history; unchanged theorem/export/full DATA coverage is reused.','files':reads})
print('PASS: release, report/harness heads, 476 originals, index, immutable source and scoped packet bindings')
