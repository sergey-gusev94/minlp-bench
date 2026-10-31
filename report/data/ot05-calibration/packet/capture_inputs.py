from pathlib import Path
import hashlib,json,subprocess,shutil
P=Path.cwd(); notes=Path('/home/sgusev/repo/minlp-notes')
items=[]
def save(src,dst,kind,**extra):
 b=Path(src).read_bytes(); out=P/'inputs'/dst; out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(b)
 items.append(dict(source=str(src),retained=str(out.relative_to(P)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),kind=kind,**extra))
files=['AGENTS.md','paper-control-certificates/README.md','paper-control-certificates/evidence/COVERAGE.md','paper-control-certificates/sections/02-foundations.tex','research-20260929/theory-calibration/scouting.md','research-20260929/theory-bangbang/report.md']
base='research-20260929/reviews/bangbang-verification/'
files += [base+x for x in ['verification-report.md','v_model.py','v_states.py','v_qcal_exact.py','v_primal.py','logs/model_check.json','logs/qcal_exact.json','logs/primal_check.json','logs/states_check.json']]
files += ['research-20260929/theory-bangbang/'+x for x in ['optcdeg2_qcal_certify.py','optcdeg2_refine_primal.py','optcdeg2_explore.py','logs/optcdeg2_qcal_certify.json','logs/optcdeg2_qcal_data.npz']]
for f in files: save(notes/f,Path('notes')/f,'notes exact bytes; no saved code executed')
save('/home/sgusev/.cache/minlplib/minlplib/osil/optcdeg2.osil',Path('original/optcdeg2.osil'),'candidate original 1 of at most 3')
for src in ['/home/sgusev/work/minlp-theory-speed-20261030/next-distinct-topic-triage-after3db/TASK-OT05.txt','/home/sgusev/work/minlp-theory-speed-20261030/next-launch-after-followup/ot05-root-release.json','/home/sgusev/work/minlp-theory-speed-20261030/next-distinct-topic-triage-after3db/source-identities.json','/home/sgusev/work/minlp-theory-speed-20261030/next-distinct-topic-triage/README.md']:
 save(src,Path('authority')/Path(src).parent.name/Path(src).name,'authority/context')
gits=[('report','/home/sgusev/worktrees/minlp-campaign-report','3dbdf186668e3c7b9817c269116f9a3c5b1e0b79',['report/data/next-theory-im02-integration/work-remaining.json','report/data/theory-roadmap/candidates.json','report/data/theory-roadmap/older-audit.md','report/chapters/theory-roadmap.tex']),('discopt','/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/_relax/presolve_pipeline.py','python/discopt/solver.py','crates/discopt-core/src/nl_parser.rs','python/discopt/__init__.py','python/discopt/_relax/term_classifier.py','docs/dev/data/1978-1982-panels/scan1982_free_sign.txt','docs/dev/data/serialize-full-corpus-2026-10-19.jsonl']),('scip','/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/type_relax.h','src/scip/reader_osil.c','src/scip/nlhdlr_quadratic.c','src/scip/scip_prob.c','src/scip/prob.c'])]
for name,repo,commit,paths in gits:
 for f in paths:
  b=subprocess.check_output(['git','-C',repo,'show',commit+':'+f]); out=P/'inputs'/name/f;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
  oid=subprocess.check_output(['git','-C',repo,'rev-parse',commit+':'+f],text=True).strip()
  items.append(dict(repository=repo,commit=commit,path=f,retained=str(out.relative_to(P)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),blob_oid=oid,kind='immutable git blob'))
(P/'source-identities.json').write_text(json.dumps(dict(schema=1,files=items,limits=['Hashing does not imply whole semantic reading. See read-scopes.json.','Only one original candidate inspected. No binary arrays decoded. No native/source programs executed.']),indent=2)+'\n')
print('Captured',len(items),'inputs')
