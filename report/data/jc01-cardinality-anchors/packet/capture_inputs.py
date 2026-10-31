from pathlib import Path
import hashlib,json,subprocess
P=Path('.').resolve(); out=P/'inputs'; entries=[]
def add(label,data,authority,scope='whole'):
 p=out/label;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 entries.append(dict(file=str(p.relative_to(P)),authority=authority,read_scope=scope,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
N=Path('/home/sgusev/repo/minlp-notes'); B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
files={'notes-agents.md':N/'AGENTS.md','task.txt':B/'jc01-next-theory-release/task.txt','ROOT-release.json':B/'jc01-next-theory-release/ROOT-release.json','stockcycle.gms':N/'research-20260929/publication/minlplib-status/pages/sources/gamsworld/MINLPLib/Scalar_models/stockcycle.gms','stockcycle.nl':Path('/home/sgusev/minlp-bench-data/minlplib/nl/stockcycle.nl')}
for name in ['report.md','input-identities.json','saved-BASE-context.json','manifest.json']:files['triage/'+name]=B/'next-topics-triage-3db'/name
for name in ['nearlinear-cardinality-pricing','three-role-cuts','three-role-cover-pricing','general-cardinality-anchor','three-role-packing-transfer']:files['notes/'+name+'.md']=N/f'research-20261026-joint-convexification/directions/{name}/note.md'
for name in ['report.md','input-manifest.json']:files['notes/audit-'+name]=N/'research-20261026-joint-convexification/audits/cardinality-native-applications'/name
for label,path in files.items():
 scope='whole bytes copied and hashed; not substantively read or relied upon; standalone proofs rederived' if label=='notes/three-role-packing-transfer.md' else 'whole'
 add(label,path.read_bytes(),str(path),scope)
D='8740242d1688072bd9b444cc106a5b2370ccad86'; S='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'; R='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
# Explicit bounded dependency snapshot. Whole bytes hashed; actual read scopes recorded separately.
pathsD=['python/discopt/_relax/'+x for x in ['uniform_relax.py','spatial_producer.py','objective_epigraph.py','simplex_lowering.py','presolve_pipeline.py','rlt.py','rlt_cuts.py','operator_relaxations.py','outward_rounding.py','_directed.py','obbt.py','primal_heuristics.py','integer_ratio.py','factorable_reform.py']]
pathsS=['src/scip/'+x for x in ['expr_pow.c','nlhdlr_perspective.c','nlhdlr_bilinear.c','nlhdlr_quadratic.c','sepa_rlt.c','presol_implics.c','reader_nl.c']]
for solver,repo,commit,paths in [('discopt','/home/sgusev/repo/discopt-dev',D,pathsD),('scip','/home/sgusev/repo/scip-dev',S,pathsS),('report','/home/sgusev/worktrees/minlp-campaign-report',R,['PROTOCOL.md','report/data/theory-roadmap/joint-audit.md','report/data/theory-roadmap/solvers-audit.md'])]:
 for path in paths:
  run=subprocess.run(['git','-C',repo,'show',commit+':'+path],capture_output=True)
  if run.returncode: entries.append(dict(authority=f'{repo}@{commit}:{path}',unavailable=run.stderr.decode()));continue
  add(solver+'/'+Path(path).name,run.stdout,f'{repo}@{commit}:{path}','whole hash; read scope specified in source-audit.md')
(P/'input-manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
print('captured',len(entries),'bounded inputs')
