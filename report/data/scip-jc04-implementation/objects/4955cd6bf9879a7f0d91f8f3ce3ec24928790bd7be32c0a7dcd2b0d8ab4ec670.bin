from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,re,subprocess
R=Path(__file__).resolve().parents[2];W=R.parents[1];C=Path('/home/sgusev/repo/scip-dev')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
M=json.loads((R/'content-manifest.json').read_text())
assert sha(R/'content-manifest.json')=='ce8c0590e48bd5da9134c69823ec4b2686e8ae6f798fa3759c9c43a199f639d1'
for p,h in M['files'].items():assert sha(R/p)==h,p
for f in json.loads((R/'solver-state.json').read_text())['changed_files']:
 assert (R/'source'/f).read_bytes()==subprocess.check_output(['git','-C',str(C),'show',M['head']+':'+f])
release=W/'next-launch-briefs/released-scip-jc04.json';auth=json.loads(release.read_text())
assert sha(release)=='8ef01f31b7b9cec6440d39d5de3bf9ba38acf7754369e2d5bf9eafc058ba84c3'
assert sha(Path(auth['theory_and_diagnostic_actual_report_gate']))==auth['gate_sha256']
for folder in ['theory/shared-scalar-graphs','diagnostics/jc04-native-checkpoint']:
 manifest=json.loads((W/folder/'content-manifest.json').read_text())
 for p,h in manifest['files'].items():assert sha(W/folder/p)==(h if isinstance(h,str) else h['sha256'])
# Reconstruct native unit source relations independently from the complete original CIP.
D=W/'diagnostics/jc04-native-checkpoint';edges={};literal=[]
rx=re.compile(r'^\s*\[linear\] <([^>]+)>:\s*([+-]?)<([^>]+)>\[C\]\s*([+-])<([^>]+)>\[C\]\s*==\s*0;$')
for line in (D/'scip-original.cip').read_text().splitlines():
 m=rx.fullmatch(line)
 if not m:continue
 cons,s1,u,s2,v=m.groups();s1=s1 or '+'
 if s1==s2:continue
 edges.setdefault(u,[]).append((v,cons));edges.setdefault(v,[]).append((u,cons));literal.append(cons)
pairs=json.loads((W/'theory/shared-scalar-graphs/evidence/original-carriers.json').read_text())[0]['explicit_equality_pairs']
coords={f'x{k}' for k in pairs}|{f'x{d[str(p)]["carrier"]}' for d in pairs.values() for p in [2,3]}
point_results=[]
for cp in [0,1]:
 rows={}
 for line in (D/f'scip-checkpoint-{cp}.txt').read_text().splitlines():
  if not line.startswith('ORIG '):continue
  fields=line.split();name=fields[1];kv=dict(s.split('=',1) for s in fields[2:] if '=' in s)
  if kv['n']=='1':
   active,coef=fields[-1].split(':');rows[name]=(active,float.fromhex(coef),float.fromhex(kv['constant']),int(kv['status']),kv['transformed'])
 proof=[];renamed=0
 for original in sorted(coords):
  active,coef,const,status,tv=rows[original];assert coef==1 and const==0
  direct={k for k,v in rows.items() if v[3]==2 and v[4]==active and v[0]==active}
  seen={original};front=[(original,[])]
  while front:
   node,path=front.pop(0)
   if node in direct:
    proof.append({'original':original,'active':active,'unit_source_path':path,'direct_original':node});break
   for nxt,cons in edges.get(node,[]):
    if nxt not in seen:seen.add(nxt);front.append((nxt,path+[cons]))
  else:raise AssertionError(('unproved',original,active))
  renamed += active != 't_'+original
 point_results.append({'checkpoint':cp,'coordinates':len(proof),'renamed':renamed,'max_source_unit_steps':max(len(p['unit_source_path']) for p in proof),'proofs':proof})
# Exact stored input arithmetic, contrasting native rounded composition.
f=Q.from_float(1.0/3.0);p=3*f
assert p!=1 and float(f)*3.0==1.0
# t_original=p*T; x=1,v=1,t_original=1 is original-graph feasible on [0,1],
# but the incorrectly unit-mapped upper row T<=v rejects this point.
T=1/p;assert T>1
# Corroborate both diagonal factorizations over signed and crossing-zero boxes.
n=0
for a,b in [(Q(-3),Q(-1)),(Q(-2),Q(3)),(Q(0),Q.from_float(0.8)),(Q(1),Q(4))]:
 for j in range(17):
  x=a+(b-a)*Q(j,16);v=x*x;t=x*v
  assert t-a*v==(x-a)*x*x>=0 and b*v-t==(b-x)*x*x>=0;n+=1
result={'status':'PASS_INDEPENDENT_PROBES_WITH_BLOCKING_REVIEW_FINDINGS','head':M['head'],'payload_files':len(M['files']),'original_literal_unit_source_rows':len(literal),'unit_source_proofs':point_results,'rounding_counterexample':{'stored_one_third':str(f),'exact_product':str(p),'rounded_product_hex':(float(f)*3.0).hex(),'invalid_unit_export_upper_row_slack':str(1-T)},'signed_box_graph_checks':n}
(R/'reviews/a/independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='unit_source_proofs'},indent=2))
