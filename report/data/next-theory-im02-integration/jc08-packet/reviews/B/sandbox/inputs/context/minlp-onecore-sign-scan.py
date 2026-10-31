import csv,json,sys,time
from pathlib import Path
import discopt.modeling as dm
from discopt.solvers import boolean_exact as exact
nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
class Captured(Exception):pass
capt=[];cur=None

def capture(poly,n,*,budget):
 edges=[]
 if max((m.bit_count() for m in poly),default=0)>2: raise Captured
 for m,c in poly.items():
  if m.bit_count()==2:
   b=m&-m; edges.append((b.bit_length()-1,(m^b).bit_length()-1,c>0))
 adj={i:[] for i in range(n)}
 for i,j,pos in edges:adj[i].append((j,pos));adj[j].append((i,pos))
 flips={};ok=True
 for i in range(n):
  if i in flips:continue
  flips[i]=0;todo=[i]
  while todo:
   u=todo.pop()
   for v,pos in adj[u]:
    value=flips[u]^pos
    if v in flips:
     if flips[v]!=value:ok=False
    else:flips[v]=value;todo.append(v)
 capt.append({'instance':cur,'variables':n,'pairs':len(edges),'switchable_submodular':ok})
 raise Captured
exact.solve_polynomial=capture
rows=list(csv.DictReader(open(nl.parent/'instancedata.csv'),delimiter=';'))
for row in rows:
 if row['name'] not in full or not 1<int(row['nvars'])<=512 or int(row['ncontvars'])>1 or int(row['nquadfunc'])<1:continue
 cur=row['name']
 try:
  model=dm.from_nl(str(nl/(cur+'.nl')))
  exact.try_solve_boolean(model)
 except Captured:pass
 except Exception as e:print('error',cur,type(e).__name__,str(e)[:150],file=sys.stderr)
Path('/tmp/minlp-onecore-sign-scan.json').write_text(json.dumps(capt,indent=2)+'\n')
print('source expansions',len(capt));print('switchable',[x for x in capt if x['switchable_submodular']])
