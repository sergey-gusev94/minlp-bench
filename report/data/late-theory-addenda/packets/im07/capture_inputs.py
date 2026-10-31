"""Capture exact IM07 antecedents and frozen native source; no solver changes."""
from pathlib import Path
import hashlib,json,subprocess
OUT=Path(__file__).resolve().parent
NOTES=Path('/home/sgusev/repo/minlp-notes')
C=NOTES/'solver_improvements/consolidated'
R=NOTES/'solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243'
paths=[C/'report/chapters/32-product-category-extensions.tex', C/'work/oct25-consolidation/chain-certificates-handoff.md', C/'work/oct25-consolidation/chain-certificates-coverage.json', C/'work/oct25-consolidation/chain-certificates-ec-r3-02-delta.md', C/'work/oct25-consolidation/chain-certificates-ec-r3-02-delta.json',C/'work/oct25-consolidation/report-product-extensions-coverage.json',NOTES/'AGENTS.md']
paths+=list((C/'features/chain_certificates').glob('*.py'))
paths+=list((C/'features/chain_certificates/tests').glob('test_products.py'))
paths += [R/'research/concave_resource'/p for p in ['balanced_product1833.py','full_model_guard2047.py','bound_native2106.py','bound_data_core2102.py']]
paths += [R/'theory'/p for p in ['theory1815.md','theory1844.md','theory1929.md','theory1942.md','theory1956.md','theory1972.md','theory2004.md','theory2042.md','release176-status.md','release182-status.md','release183-status.md','release184-status.md','release185-status.md','release186-status.md','release187-status.md','release188-status.md']]
paths += [C/'work/oct25-consolidation'/p for p in ['independent-math-product-local-r1.md','independent-math-product-local-r2.md','energy-chain-independent-review-r3.md']]
paths += [Path('/home/sgusev/work/minlp-theory-speed-20261030')/p for p in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','handoffs/next-topic-common-a023455.md','handoffs/next-topic-specs-a023455.json']]
paths += [Path('/home/sgusev/worktrees/minlp-campaign-report')/p for p in ['PROTOCOL.md','report/chapters/theory-roadmap.tex','report/topics/theory/assignment-flow.tex','report/topics/theory/constrained-counts.tex','report/topics/theory/grid-counts.tex','report/topics/theory/resource-band.tex']]
records=[]
def save(original,dest,data,**extra):
 dest=OUT/'inputs'/dest;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 records.append(dict(original=str(original),snapshot=str(dest.relative_to(OUT)),sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),**extra))
for p in paths:
 if p.exists():save(p,Path('notes')/p.relative_to(NOTES) if p.is_relative_to(NOTES) else Path('context')/p.name,p.read_bytes())
 else:records.append(dict(original=str(p),missing=True))
for repo,sha,files in [('/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/modeling/core.py','python/discopt/solver.py','python/discopt/_relax/spatial_producer.py','crates/discopt-core/src/nl_parser.rs']),('/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/expr_pow.c'])]:
 for file in files:
  data=subprocess.check_output(['git','-C',repo,'show',sha+':'+file]);save(repo+':'+file,Path('native')/Path(repo).name/file,data,commit=sha)
for p in ['bench.py','solvers/discopt_worker.py','sets/full.txt','data/minlplib.sha256']:
 path=Path('/home/sgusev/repo/minlp-bench')/p;save(path,Path('harness')/p,path.read_bytes())
(OUT/'source-manifest.json').write_text(json.dumps(dict(notes_head=subprocess.check_output(['git','-C',str(NOTES),'rev-parse','HEAD'],text=True).strip(),records=records),indent=2)+'\n')
print('captured',len(records),'missing',[r['original'] for r in records if r.get('missing')])
