from pathlib import Path
import hashlib,json,shutil,subprocess
O=Path(__file__).resolve().parent; N=Path('/home/sgusev/repo/minlp-notes'); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
notes=['AGENTS.md','research-20261026-bound-tightening/AGENTS.md','research-20261026-bound-tightening/directions/integer-events/README.md','research-20261026-bound-tightening/directions/integer-events/check_events.py','research-20261026-bound-tightening/reviews/ACCEPTED.md','research-20261026-bound-tightening/reviews/integer-events-a-r1.md','research-20261026-bound-tightening/reviews/integer-events-b-r1.md','paper-adaptive-obbt/sections/cutoff.tex','paper-adaptive-obbt/sections/constraints.tex','paper-adaptive-obbt/sections/foundations.tex','paper-adaptive-obbt/sections/certificates.tex','paper-adaptive-obbt/sections/discussion.tex','paper-adaptive-obbt/appendices/parametric-proofs.tex','paper-adaptive-obbt/evidence/literature-audit.md','research-20261003-adaptive-obbt/theory/remaining-benefit.md','research-20261003-adaptive-obbt/theory/constrained-obbt.md','research-20261003-adaptive-obbt/theory/effort-allocation.md','research-20261003-adaptive-obbt/CLOSEOUT.md','research-20260922/iterated-obbt/theory.md','research-20260922/iterated-obbt/proofs-12-11.md','research-20260922/iterated-obbt/literature.md','research-20260922/iterated-obbt/experiment-report.md','research-20261008-discopt/rank-one/lagrangian-sublevel-cap-policy.md','research-20261026-bound-tightening/audit/existing-results.md','research-20261026-bound-tightening/literature/local-source-map.md']
notes += [str(p.relative_to(N)) for p in (N/'research-20261026-bound-tightening/reviews/inputs/integer-events-r1').iterdir() if p.is_file()]
for paper in ['gleixner2017-three-enhancements-for-optimization-based','belotti2012-on-feasibility-based-bounds-tightening','caprara2010-global-optimization-problems-and-domain']:
 notes.append('literature/papers/'+paper+'/fulltext.md')
manifest=[]
for root,tag,files in [(N,'notes',notes),(R,'protocol',['PROTOCOL.md','report/README.md','report/tools/README.md','report/data/campaign-execution/README.md'])]:
 for name in files:
  src=root/name; data=src.read_bytes();dst=O/'inputs'/tag/name;dst.parent.mkdir(parents=True,exist_ok=True)
  assert not dst.exists();dst.write_bytes(data);manifest.append({'original':str(src),'stored':str(dst.relative_to(O)),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
(O/'inputs/document-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Hash every complete official NL file, retaining its exact header and raw bound records.
# Bounds here are archival evidence only: no inference about integrality ordering is made.
rows=[]
for p in sorted(Path('/home/sgusev/minlp-bench-data/minlplib/nl').glob('*.nl')):
 data=p.read_bytes();lines=data.decode('ascii').splitlines();head=lines[:10]; nv=int(head[1].split()[0]); idx=next(i for i,line in enumerate(lines[10:],10) if line.split('#')[0].strip()=='b');bounds=lines[idx+1:idx+1+nv];assert len(bounds)==nv
 rows.append({'name':p.name,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'header':head,'bounds':bounds})
(O/'inputs/nl-complete-inventory.json').write_text(json.dumps(rows,indent=2)+'\n')
print('documents',len(manifest),'complete NL files',len(rows),'bytes',sum(r['bytes'] for r in rows))
