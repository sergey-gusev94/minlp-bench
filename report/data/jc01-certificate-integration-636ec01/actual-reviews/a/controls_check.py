from pathlib import Path
import json,re,collections
P=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/source-packet');A=Path(__file__).resolve().parent;controls=json.loads((P/'controls.json').read_text());groups=collections.defaultdict(list)
for e in controls:
 candidates=[P/e['log'],P/'controls'/e['log']];p=next(p for p in candidates if p.is_file());text=p.read_text();assert e['returncode']==0 and e['wall_seconds']<180
 def field(label):
  matches=re.findall(r'^\s*'+label+r'\s*:\s*(.*?)\s*$',text,re.M);assert matches,label;return matches[-1]
 fields={k:field(label) for k,label in [('status','SCIP Status'),('nodes','Solving Nodes'),('primal','Primal Bound'),('dual','Dual Bound')]}
 # Native LP table exact relevant rows, without elapsed-time columns.
 lp=[]
 for line in text.splitlines():
  if re.match(r'\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching)\s*:',line):
   label,vals=line.split(':',1);v=vals.split();lp.append((label.strip(),tuple(v[1:3])))
 assert lp;fields['primal']=fields['primal'].split()[0];fields['dual']=fields['dual'].split()[0];fields['LP_calls_iterations']=lp;groups[e['model']].append(fields)
for model,records in groups.items():assert len(records)==6 and all(e==records[0] for e in records)
out={'status':'PASS','observations':len(controls),'models':{m:rs[0] for m,rs in groups.items()},'maximum_recorded_wall':max(e['wall_seconds'] for e in controls),'saved_native_execution':False};(A/'controls-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
