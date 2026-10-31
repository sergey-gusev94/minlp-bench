from pathlib import Path
import json,hashlib,subprocess,re
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/affine-forest-backend');R=Path(__file__).parent
cfg={'discopt':('/home/sgusev/repo/discopt-dev/.git','8740242d1688072bd9b444cc106a5b2370ccad86'),'scip':('/home/sgusev/repo/scip-dev/.git','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')}
verified=[]
for x in json.loads((P/'inputs/index.json').read_text()):
 if 'git_blob' not in x:continue
 rel=x['path'];solver=rel.split('/')[1];path='/'.join(rel.split('/')[2:]);gd,rev=cfg[solver]
 cmd=['git','--git-dir='+gd,'show',rev+':'+path];b=subprocess.check_output(cmd);assert b==(P/rel).read_bytes()
 verified.append(dict(command=cmd,frozen_path=rel,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),result='exact byte equality'))
(R/'source-direct-verification.json').write_text(json.dumps(verified,indent=2)+'\n')
# Preserve affected-contract navigation without treating hits/zeros as full-model proof.
contracts={
'discopt/crates/discopt-core/src/bnb/obbt_sweep.rs':[(1,112)],
'discopt/crates/discopt-core/src/lp/simplex/mod.rs':[(1,60)],
'discopt/crates/discopt-core/src/presolve/aggregate.rs':[(1,98),(195,275)],
'discopt/crates/discopt-core/src/presolve/eliminate.rs':[(1,58)],
'discopt/crates/discopt-core/src/lp/simplex/presolve.rs':[(1,39)],
'discopt/crates/discopt-core/src/presolve/obbt.rs':[(120,142)],
'discopt/python/discopt/_relax/obbt.py':[(20,32),(55,150)],
'scip/src/scip/prop_obbt.c':[(2390,2545)],
'scip/src/scip/scip_lp.h':[(370,396),(430,452),(466,539)],
'scip/src/scip/cons_linear.c':[(9465,9500),(9900,9935),(13870,13912),(13956,13990),(16520,16543)],
'scip/src/scip/cons_components.c':[(25,35),(730,758)],
'scip/src/scip/presol_dualagg.c':[(25,53)],
'scip/src/scip/presol_dualinfer.c':[(25,65)],
}
chunks=[]
for path,ranges in contracts.items():
 lines=(P/'inputs'/path).read_text().splitlines()
 for a,b in ranges:chunks.append('FILE inputs/'+path+' LINES '+str(a)+'-'+str(b)+'\n'+'\n'.join(str(i)+': '+lines[i-1] for i in range(a,b+1)))
(R/'source-contract-evidence.txt').write_text('\n\n'.join(chunks)+'\n')
print(json.dumps(dict(direct_immutable_blob_comparisons=len(verified),contract_evidence_sections=len(chunks)),indent=2))
