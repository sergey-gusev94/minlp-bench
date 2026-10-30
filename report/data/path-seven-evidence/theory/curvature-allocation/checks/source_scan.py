"""Bounded read-only source observer. No solving, presolve, bounds or feature rows."""
import hashlib,json,sys
from pathlib import Path
import discopt._rust as rust
OUT=Path(__file__).resolve().parents[1]
DATA=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
names=(OUT/'sources/27-full.txt').read_text().splitlines()
records=[]
for name in names:
 p=DATA/(name+'.nl');b=p.read_bytes();ls=b.split(b'\n',10)
 row=dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
 try:
  header=[[int(v) for v in line.split(b'#')[0].split()] for line in ls[1:10]]
  n,m=header[0][:2];row.update(n=n,m=m,header=header)
  if not (n<=64 and m<=16 and len(b)<=2000000):row['status']='outside_predeclared_size_scope';records.append(row);continue
  r=rust.parse_nl_file(str(p));nodes=[r.get_node(i) for i in range(r.n_nodes)]
  roots=[]
  for i,v in enumerate(nodes):
   if v.get('func')=='sqrt' or v.get('op')=='sqrt' or (v.get('op') in ['pow','**','^'] and nodes[v['right']].get('value')==0.5):roots.append(i)
  row.update(status='parsed',nodes=r.n_nodes,sqrt_nodes=roots,types=r.var_types(),bounds=[[r.var_lb(i),r.var_ub(i)] for i in range(n)],objective=r.objective_id(),sense=r.objective_sense,rows=[r.constraint_info(i) for i in range(r.n_constraints)])
  # Keep complete native parsed expressions for every sqrt-bearing selected input.
  if roots:
   dest=OUT/'evidence'/f'{name}-native.json';dest.write_text(json.dumps(dict(nodes=nodes,record=row),indent=2,allow_nan=True)+'\n')
 except BaseException as e:row.update(status='failed',error=repr(e))
 records.append(row)
res=dict(selection='All official full-set headers/hashes; parse iff n<=64, m<=16, bytes<=2000000, before any results. No transformed-block or general-power search.',python=sys.executable,extension=rust.__file__,extension_sha256=hashlib.sha256(Path(rust.__file__).read_bytes()).hexdigest(),records=records)
(OUT/'evidence/source-scan.json').write_text(json.dumps(res,indent=2,allow_nan=True)+'\n')
from collections import Counter
print(Counter(r['status'] for r in records))
print('sqrt-bearing:',[(r['name'],r['n'],r['m'],len(r.get('sqrt_nodes',[]))) for r in records if r.get('sqrt_nodes')])
