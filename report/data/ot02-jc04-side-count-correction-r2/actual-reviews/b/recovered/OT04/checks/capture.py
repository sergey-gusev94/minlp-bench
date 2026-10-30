"""New metadata-only capture; never imports captured programs."""
from pathlib import Path
import hashlib,json,shutil,time
OUT=Path(__file__).resolve().parents[1]; N=Path('/home/sgusev/repo/minlp-notes'); W=Path('/home/sgusev/work/minlp-theory-speed-20261030'); S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
items=[]
def take(p,group,scope):
 p=Path(p); b=p.read_bytes(); dst=OUT/'evidence'/group/p.name; dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists(): assert dst.read_bytes()==b
 else: dst.write_bytes(b)
 items.append(dict(path=str(p),copy=str(dst.relative_to(OUT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),scope=scope))
for p in (W/'ot04-theory-release-636').glob('*'):take(p,'release','complete release text')
for f in ['README.md','input-identities.json','decision.json','raw-metadata-observations.json','saved-baseline-seed-records.json']:take(W/'next-topics-after-jc01'/f,'triage','complete metadata; draft only')
P=N/'paper-quadratic-intersection-cuts'
for sub in ['sections','appendices']:
 for p in (P/sub).glob('*.tex'):take(p,'paper/'+sub,'complete selected owners; minor sections retained as dependency context')
for sub in ['','archive']:
 for f in ['README.md','manifest.json']:
  take(P/'companion'/sub/f,'companion/'+('archive' if sub else 'wrapper'),'complete README; manifests parsed metadata only')
take(P/'companion/evidence-companion.tar.gz','companion/wrapper','whole compact archive; member hashes independently verified; no program execution')
take(P/'companion/archive/neutral-reference.json','companion/archive','complete metadata; omissions remain omissions')
R=N/'research-20261001/scip-rule-fidelity'
for f in ['note.md','patch/nlhdlr_quadratic_dump.diff','sources/manifest.txt','code/intercuts_on.set','code/run_scip.sh','code/check_revision_r2.py','code/dynamism_after_r1.py','reviews/review-r1.md','reviews/review-r2.md','logs/check_revision_r2.log','logs/check_revision_r2_initial.log','logs/final_revision_r2_initial.log','logs/final_revision_r2.log']:
 take(R/f,'history/'+str(Path(f).parent),'read only historical source/receipt; no execution')
for sub in ['code/check_revision_r2.py','logs/check_revision_r2.log']:take(P/'companion/archive/source/research-20261001/scip-rule-fidelity'/sub,'archive-checker/'+str(Path(sub).parent),'complete source/log read only')
for m in ['nvs14','carton7','blend029','ex5_2_5','sssd22-08persp','space25a','tln12']:take(R/'logs/runs_minlplib'/f'{m}.jsonl.gz','raw','whole gzip bytes; bounded full stream metadata parse; selected complete records for exact checks')
for f in ['nlhdlr_quadratic.c','misc_rowprep.c','intervalarith.c','expr.c','cons_nonlinear.c','scip_expr.c','scip_lp.c','lp.c','lapack_calls.c','scip_cut.c']:
 take(S/'source/src/scip'/f,'ab5','complete file retained; semantic function scopes recorded separately')
take(S/'approved-source-manifest.json','ab5','metadata manifest, selected owner/dependency hashes verified')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/official-data-reviews/scip-jc04-41048856763-b/published636/report/data/scip-shared-scalar-graphs/41048856763/evidence/intake')
for f in ['run.json','instances.csv']:take(B/'canonical40779254550'/f,'baseline','complete run metadata; CSV selected seven names only')
H=B/'harness/255831890a6a446257916e8f9e2df039976a9456'
for f in ['bench.py']:take(H/f,'harness','saved source; worker complete, bench option path selected')
(OUT/'evidence/input-manifest.json').write_text(json.dumps(items,indent=2)+'\n')
print(json.dumps(dict(files=len(items),bytes=sum(i['bytes'] for i in items),seconds=time.process_time()),indent=2))
