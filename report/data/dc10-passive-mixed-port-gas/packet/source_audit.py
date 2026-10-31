"""New static audit of frozen complete files, with exact Git blob authentication."""
import json,hashlib,re
from pathlib import Path
P=Path(__file__).resolve().parent
receipts=json.loads((P/'inputs/receipts.json').read_text());authenticated=[]
for r in receipts:
 b=(P/r['copy']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
 if 'blob' in r:
  oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert oid==r['blob']
  solver=r['copy'].split('/')[2]
  tree=(P/('inputs/context/'+solver+'-git-tree.txt')).read_text()
  path=r['copy'].split('/',3)[3]
  assert any(line.endswith('\t'+path) and oid in line for line in tree.splitlines())
  authenticated.append(dict(path=r['copy'],git_blob=oid,sha256=r['sha256'],lines=b.count(b'\n')))
regions={
 'discopt/crates/discopt-core/src/bnb/spatial_propagate.rs':[(1,90),(225,380),(381,475)],
 'discopt/crates/discopt-core/src/bnb/spatial_tree.rs':[(960,1000)],
 'scip/src/scip/cons_nonlinear.c':[(2100,2170),(11790,11810),(11935,11960),(15060,15160)],
 'scip/src/scip/expr_pow.c':[(2827,2850),(3035,3080)],
 'scip/src/scip/nlhdlr_soc.c':[(2340,2400),(2435,2470)],
 'scip/src/scip/nlhdlr_quadratic.c':[(3907,3935),(4501,4525)]}
with (P/'results/source-regions.txt').open('w') as f:
 for path,ranges in regions.items():
  lines=(P/'inputs/source'/path).read_text().splitlines()
  for l,u in ranges:
   f.write(f'\nFILE {path} LINES {l}..{u}\n')
   f.write('\n'.join(f'{i+1}: {lines[i]}' for i in range(l-1,min(u,len(lines))))+'\n')
# Bounded literal screen: covers all bytes of selected files, not every repository source.
patterns=['Dirichlet','Weymouth','mixed.port','passive.gas','propagate_spec_fixpoint','reversepropSignpower','consPropNonlinear','nlhdlrDetectSoc']
screens=[]
for r in authenticated:
 s=(P/r['path']).read_text()
 screens.append(dict(path=r['path'],patterns={pat:[i+1 for i,l in enumerate(s.splitlines()) if re.search(pat,l,re.I)] for pat in patterns}))
(P/'results/source-audit.json').write_text(json.dumps(dict(status='PASS',authenticated_complete_files=authenticated,selected_region_reads=regions,screen=screens,scope='complete bytes of selected files only; no repository-wide absence or current mutable-source claim'),indent=2)+'\n')
print(json.dumps(dict(status='PASS',authenticated_git_files=len(authenticated),input_files=len(receipts))))
