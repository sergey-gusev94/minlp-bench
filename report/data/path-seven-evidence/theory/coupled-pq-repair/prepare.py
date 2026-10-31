from pathlib import Path
import hashlib,json,subprocess,shutil
O=Path(__file__).resolve().parent; N=Path('/home/sgusev/repo/minlp-notes'); S=O/'antecedents/notes'; S.mkdir(parents=True,exist_ok=True)
rels={'AGENTS.md','research-20261026-bound-tightening/AGENTS.md','research-20261026-bound-tightening/PROGRAM.md','research-20261026-bound-tightening/reviews/ACCEPTED.md'}
for name in ['pq-repair-bridge','pq-native-repair','economic-repair','shared-affine-repair','retained-certificate-acquisition']:
 d=N/'research-20261026-bound-tightening/directions'/name
 for p in d.iterdir():
  if p.is_file():rels.add(str(p.relative_to(N)))
 if (d/'sources.sha256').exists():
  for ln in (d/'sources.sha256').read_text().splitlines():
   if ln.strip():rels.add(ln.split(maxsplit=1)[1])
 else:
  rels.update(x['path'] for x in json.loads((d/'source-state.json').read_text()))
for name in ['pq-repair-bridge-a-r1','pq-repair-bridge-b-r1','pq-native-repair-a-r1','pq-native-repair-b-r1','pq-native-repair-a-r2','pq-native-repair-b-r2','economic-repair-a-r1','economic-repair-b-r1','shared-affine-repair-a-r1','shared-affine-repair-b-r1','retained-certificate-acquisition-a-r1','retained-certificate-acquisition-b-r1']:
 rels.add('research-20261026-bound-tightening/reviews/'+name+'.md')
records=[]
for rel in sorted(rels):
 src=N/rel
 if not src.is_file(): raise RuntimeError(rel)
 dst=S/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
 records.append(dict(source=str(src),copy=str(dst.relative_to(O)),sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),bytes=dst.stat().st_size))
for solver,sha,paths in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/_relax/obbt.py','python/discopt/_relax/uniform_relax.py','python/discopt/_relax/milp_relaxation.py','python/discopt/solver.py','python/discopt/modeling/core.py','crates/discopt-core/src/nl_parser.rs','crates/discopt-core/src/bnb/obbt_sweep.rs','crates/discopt-core/src/presolve/obbt.rs']),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/prop_obbt.c','src/scip/prop_genvbounds.c','src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/nlhdlr_bilinear.c','src/scip/nlhdlr_quadratic.c'])]:
 for rel in paths:
  r=subprocess.run(['git','-C','/home/sgusev/repo/'+solver+'-dev','show',sha+':'+rel],capture_output=True)
  if r.returncode: print('missing git path',solver,rel);continue
  dst=O/'source-gate/frozen'/solver/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(r.stdout)
  records.append(dict(source='git:'+solver+':'+sha+':'+rel,copy=str(dst.relative_to(O)),sha256=hashlib.sha256(r.stdout).hexdigest(),bytes=len(r.stdout)))
for p in [Path('/home/sgusev/work/minlp-theory-speed-20261030')/x for x in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','handoffs/expanded-topic-common.md','handoffs/expanded-topic-specs.json']]+[Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),Path('/tmp/minlp-audit-bound.md')]:
 dst=O/'authority'/p.name;shutil.copyfile(p,dst);records.append(dict(source=str(p),copy=str(dst.relative_to(O)),sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),bytes=dst.stat().st_size))
bt=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/bt03-objective-stopping')
for rel in ['README.md','source-gate/source-cost-gate.md','source-gate/runtime-provenance.json','source-gate/immutable-source-manifest.json','source-gate/header-census.json','implementation-contract.md','improvements.md','theory.md']:
 dst=O/'antecedents/bt03'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(bt/rel,dst);records.append(dict(source=str(bt/rel),copy=str(dst.relative_to(O)),sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),bytes=dst.stat().st_size))
(O/'source-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print('captured',len(records),'files',sum(x['bytes'] for x in records),'bytes')
