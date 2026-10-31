"""Independent original-source equality paths; no native aggregation values authorize aliases."""
from pathlib import Path
from collections import defaultdict,deque
from fractions import Fraction
import ast,json,re,hashlib
W=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path(__file__).resolve().parents[2]
model=json.loads((W/'theory/shared-scalar-graphs/evidence/waterno2_06-source.json').read_text())
units=[];powers=defaultdict(dict)
for row in model['rows']:
 try:e=ast.literal_eval(row['body'])
 except (SyntaxError,ValueError):continue
 if row['sense']!='==' or len(e)!=3 or e[0]!='sum' or e[2]!=0 or len(e[1])!=2:continue
 terms=e[1]
 if terms[0][0] not in [-1,1] or terms[1][0]!=-terms[0][0]:continue
 a,b=terms[0][1],terms[1][1]
 if a[0]=='var' and b[0]=='var' and a[1]!=b[1]:units.append((a[1],b[1],row['source']))
 for p,y in [(a,b),(b,a)]:
  if p[0]=='pow' and p[1][0]=='var' and p[2] in [2,3] and y[0]=='var':powers[p[1][1]][int(p[2])]=y[1]
triples=[(x,v[2],v[3]) for x,v in powers.items() if 2 in v and 3 in v];assert len(triples)==78
adj=defaultdict(list)
for a,b,i in units:adj[a].append((b,i));adj[b].append((a,i))
results=[]
for cp in [0,1]:
 lines=(W/f'diagnostics/jc04-native-checkpoint/scip-checkpoint-{cp}.txt').read_text().splitlines()
 state={}
 for line in lines:
  if not line.startswith('ORIG '):continue
  a=line.split();name=a[1]
  if not re.fullmatch(r'x\d+',name):continue
  status=int(next(v.split('=',1)[1] for v in a if v.startswith('status=')))
  direct=next(v.split('=',1)[1] for v in a if v.startswith('transformed='))
  mapped=a[-1].split(':')[0]
  state[int(name[1:])]=(status,direct,mapped)
 proofs=[]
 for triple in triples:
  for original in triple:
   q=deque([(original,[])]);seen={original};found=None
   while q:
    v,path=q.popleft()
    if state[v][0]==2:found=(v,path);break
    for n,i in adj[v]:
     if n not in seen:seen.add(n);q.append((n,path+[i]))
   assert found is not None,(cp,original)
   goal,path=found
   assert len(seen)<=32
   assert state[goal][1]==state[original][2],(cp,original,goal)
   proofs.append({'original':original,'goal':goal,'rows':path})
 assert len(proofs)==234
 assert next(p for p in proofs if p['original']==97)['goal']==463
 results.append({'checkpoint':cp,'proved_coordinates':len(proofs),'max_path_edges':max(len(p['rows']) for p in proofs),'renamed_squares':sum(state[v][2]!=state[v][1] for x,v,t in triples),'x97_proof':next(p for p in proofs if p['original']==97)})
corpus={e['name']:e for e in json.loads((R/'full1609-identities.json').read_text())}
for name in ['waterno2_06.nl','nuclearva.nl']:
 p=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/name;assert hashlib.sha256(p.read_bytes()).hexdigest()==corpus[name]['sha256']
b=Fraction.from_float(model['domains'][18]['ub']);assert b==Fraction.from_float(float.fromhex('0x1.999999999999ap-1'))
print(json.dumps({'status':'PASS','literal_original_unit_equalities':len(units),'literal_original_cubic_triples':len(triples),'source_proof_results':results,'selected_current_model_hashes_match_frozen_inventory':True,'exact_loaded_endpoint':str(b),'scope':'original source equality proof paths and unchanged captured checkpoints; no native aggregation value used as proof and no native solve'},indent=2))
