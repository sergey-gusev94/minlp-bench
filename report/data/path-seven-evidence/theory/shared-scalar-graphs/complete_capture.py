from pathlib import Path
import hashlib,json,subprocess,ast
R=Path(__file__).resolve().parent;records=json.loads((R/'source-manifest.json').read_text())
def save(p,dest):
 data=p.read_bytes();q=R/'inputs'/dest;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data);records.append(dict(path=str(q.relative_to(R)),origin=str(p),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
repo=Path('/home/sgusev/worktrees/minlp-campaign-report');mp=repo/'report/data/campaign-execution/topic-map.json'
save(mp,Path('report/topic-map.json'))
d=json.loads(mp.read_text())
for t in d['topics']:
 if t.get('document')=='main':save(repo/t['theory'],Path('report')/Path(t['theory']).name)
for rel in ['solvers/discopt_worker.py','bench.py','sets/full.txt','data/minlplib.sha256']:
 p=Path('/home/sgusev/repo/minlp-bench')/rel
 if p.exists():save(p,Path('harness')/rel)
for f in ['src/scip/sepa_minor.c','src/scip/sepa_interminor.c']:
 data=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','show',f'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf:{f}']);q=R/'inputs/scip'/f;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data);records.append(dict(path=str(q.relative_to(R)),origin='SCIP AB5:'+f,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
D=Path('/home/sgusev/minlp-bench-data/minlplib/nl');files=sorted(D.glob('*.nl'))
(R/'evidence/corpus-manifest.json').write_text(json.dumps([{'name':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files],indent=2)+'\n')
obs=json.loads((R/'evidence/discopt-observation.json').read_text());mapping=[]
for c in obs['cases']:
 data=json.loads((R/'evidence'/(c['name']+'-source.json')).read_text());pairs={}
 for row in data['rows']:
  key=ast.literal_eval(row['body'])
  if row['sense']!='==' or key[0]!='sum' or len(key[1])!=2 or key[2]!=0:continue
  terms=key[1]
  for coef,node in terms:
   if node[0]=='pow' and node[1][0]=='var' and node[2] in [2.,3.]:
    other=[(cc,nn) for cc,nn in terms if nn!=node][0]
    if other[1][0]=='var' and other[0]==-coef:
     pairs.setdefault(node[1][1],{})[int(node[2])]={'row':row['source'],'carrier':other[1][1]}
 complete={i:v for i,v in pairs.items() if 2 in v and 3 in v}
 mapping.append({'name':c['name'],'explicit_equality_pairs':complete})
(R/'evidence/original-carriers.json').write_text(json.dumps(mapping,indent=2)+'\n')
(R/'source-manifest.json').write_text(json.dumps(records,indent=2)+'\n');print('sources',len(records),'corpus',len(files),'explicit graph pairs',[(r['name'],len(r['explicit_equality_pairs'])) for r in mapping])
