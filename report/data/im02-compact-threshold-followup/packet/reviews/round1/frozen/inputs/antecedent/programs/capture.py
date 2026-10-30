from pathlib import Path
import hashlib,json,subprocess,shutil
D=Path(__file__).resolve().parents[1]; N=Path('/home/sgusev/repo/minlp-notes'); R=Path('/home/sgusev/repo/minlp-bench')
manifest=[]
def save(data,rel,origin,**kw):
 p=D/'inputs'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 manifest.append(dict(path=str(p.relative_to(D)),origin=str(origin),sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),**kw))
base='solver_improvements/consolidated/'
files=['AGENTS.md']
files += [str(p.relative_to(N)) for p in (N/base/'features/transport').rglob('*') if p.is_file() and p.suffix in ('.py','.md')]
files += [base+'features/source_admission.py',base+'report/chapters/21-finite-domain-structure.tex']
files += [base+'work/oct25-consolidation/'+x for x in ['addenda-transport-audit.md','addenda-transport-audit.json','transport-api.md','transport-r5-manifest.json','transport-root-helper-review-r5.md','transport-root-helper-review-r5.json','transport-r1-repair-response.md','transport-r3-repair-response.md','transport-r4-repair-response.md','transport-r5-repair-response.md','transport-reader-independent-review-r3.md','transport-log-independent-review-r1.md','transport-log-independent-review-r2.md']]
for rel in files: save((N/rel).read_bytes(),'notes/'+rel,N/rel)
for rel in ['bench.py','solvers/discopt_worker.py','sets/full.txt','data/minlplib.sha256']:
 save((R/rel).read_bytes(),'harness/'+rel,R/rel)
for solver,sha,paths in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86',['crates/discopt-core/src/nl_parser.rs','python/discopt/modeling/core.py','python/discopt/_relax/rlt.py','python/discopt/_relax/rlt_cuts.py','python/discopt/solver.py','python/discopt/solver_tuning.py']),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/sepa_rlt.c','src/scip/cons_setppc.c'])]:
 repo=Path('/home/sgusev/repo')/(solver+'-dev')
 for rel in paths:
  data=subprocess.check_output(['git','-C',str(repo),'show',sha+':'+rel]);save(data,'frozen/'+solver+'/'+rel,repo,commit=sha,git_path=rel)
for rel in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','handoffs/expanded-topic-common.md','handoffs/expanded-topic-specs.json']:
 p=D.parents[1]/rel;save(p.read_bytes(),'context/'+rel,p)
for p in [Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),Path('/tmp/minlp-audit-imports.md')]:save(p.read_bytes(),'context/'+p.name,p)
for rel in ['scip-inventory.md','discopt-inventory.md','reflection-count-remaining-audit.md']:
 p=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/campaign-scope')/rel;save(p.read_bytes(),'context/'+rel,p)
(D/'source-manifest.json').write_text(json.dumps(dict(notes_head=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),files=manifest),indent=2)+'\n')
print(len(manifest),'captured files')
