"""Independent bounded lexical-rational replay. No retained program is imported."""
import sys, json, hashlib, re
from pathlib import Path
from fractions import Fraction as F
O=Path(__file__).resolve().parent
A=O.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101'/'dc07-scflp-affine-residual-tensor'
D=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
def read(p): return json.loads(Path(p).read_bytes())
def ident(p):
 b=Path(p).read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(name,d):
 with (O/name).open('x') as f: json.dump(d,f,indent=2); f.write('\n')
def matrix(a): return [[str(v) for v in r] for r in a]
auth=read(O/'authenticated-inputs-v2.json'); refs={r['path']:r for r in auth['external']}
old_counts={}
for name,count in [('candidate-manifest.json',113),('packet-manifest.json',146)]:
 d=read(D/name); assert len(d['files'])==count
 for r in d['files']:
  p=D/r['path']; got=ident(p); assert got['bytes']==r['bytes'] and got['sha256']==r['sha256']; assert refs[str(p)]==got
 old_counts[name]=count
cap=D/'inputs/scip/files/examples/SCFLP/data/cap41.cap'
text=cap.read_text(); assert ident(cap)['sha256']=='1edeee6a8fb3919bb9d09495db02f9758bbab835285290e4d4f70c337eeeed49'
cm=read(A/'cap-token-map-v1.json'); cert=read(A/'certificates-v1.json'); expected=read(A/'results-v1.json'); oldmap=read(D/'scip-base-input-map.json')
assert cert['state_order']==['x00','x10','x01','x11'] and cert['scenario_order']==['LL','HL','LH','HH']
assert cert['distinct_fixed_Q_cases']==16 and len(cert['certificates'])==16
lines=text.splitlines(); assert len(lines)==217
roles=['nfacilities','ncustomers']
for j in range(16): roles += [f'capacity[{j}]',f'fixedcost[{j}]']
for i in range(50): roles += [f'deterministic_demand[{i}]']+[f'raw_transport[{i},{j}]' for j in range(16)]
# Derive each token's position without assuming the saved normalized table.
tokens=[]; values=[]
for line_no,line in enumerate(lines,1):
 for m in re.finditer(r'\S+',line):
  k=len(tokens); value=F(m.group()); values.append(value)
  tokens.append({'index':k,'line':line_no,'column':m.start()+1,'lexeme':m.group(),'rational':str(value),'role':roles[k]})
assert len(tokens)==884 and tokens==cm['tokens']
assert [len(l.split()) for l in lines]==[2]+[2]*16+[v for i in range(50) for v in (1,7,7,2)]
assert values[:2]==[16,50]
K=values[2:34:2]; setup=values[3:34:2]; demand=[]; raw=[]; c=[]
for i in range(50):
 base=34+17*i; m=values[base]; assert m>0
 demand.append(m); r=values[base+1:base+17]; raw.append(r); c.append([v/m for v in r])
assert K==[F(5000)]*16 and setup==[F(0) if j==10 else F(7500) for j in range(16)]
assert list(map(F,cm['capacity']))==K and list(map(F,cm['fixedcost']))==setup
assert list(map(F,cm['deterministic_demands']))==demand
assert [list(map(F,r)) for r in cm['normalized_costs']]==c
assert all(v>=0 for row in c for v in row)
zeros=[(i,j) for i in range(50) for j in range(16) if c[i][j]==0]; assert zeros==[(22,10)]
assert cm['disconnected_zero_coordinates']==[[22,10]]
assert oldmap['nfacilities']==16 and oldmap['ncustomers']==50 and oldmap['tokens_consumed']==oldmap['tokens_total']==884
for j,r in enumerate(oldmap['facilities']): assert r['j']==j and F(r['capacity'])==K[j] and F(r['fixedcost'])==setup[j]
assert len(oldmap['facilities'])==16 and len(oldmap['customers'])==50
for i,r in enumerate(oldmap['customers']):
 assert r['i']==i and F(r['deterministic_demand'])==demand[i]
 assert list(map(F,r['raw_transport']))==raw[i] and list(map(F,r['normalized_transport']))==c[i]
# All four demands coexist; the master uses HH total in every case.
state_opens={'x00':{0,1},'x10':{0,1,7},'x01':{0,1,11},'x11':{0,1,7,11}}
columns=[[F(d0),F(d1)]+[F(0)]*48 for d0,d1 in [(2000,2000),(3000,2000),(2000,3000),(3000,3000)]]
master=max(F(0),*(sum(d) for d in columns)); assert master==6000
save('replay-inputs-v3.json',{'python':sys.version,'program':ident(__file__),'original_cap':ident(cap),'original_cap_complete_text':text,'author_inputs':[ident(A/n) for n in ['cap-token-map-v1.json','certificates-v1.json','results-v1.json']],'certificate_input_complete':cert,'token_map_input_complete':cm,'claimed_results_input_complete':expected,'prescribed_states':{k:sorted(v) for k,v in state_opens.items()},'prescribed_columns':matrix(columns),'probabilities':['1/4']*4,'arithmetic':'stdlib Fraction from original decimal lexemes; no float parse/division emulation'})
expanded=[]; lookup={}; Q={k:[None]*4 for k in state_opens}; counts={k:0 for k in ['transport_bounds','facility_bounds_integrality','demand_rows','capacity_rows','master_rows','dual_inequalities','dual_signs','disconnected_inequalities']}
for b in cert['certificates']:
 st=b['state']; s=b['scenario']; assert st in state_opens and isinstance(s,int) and 0<=s<4 and (st,s) not in lookup
 assert b['demand_column']==cert['scenario_order'][s]
 x=list(map(F,b['facility_values'])); assert len(x)==16 and x==[F(j in state_opens[st]) for j in range(16)]
 assert all(v in (0,1) for v in x); counts['facility_bounds_integrality']+=16
 d=[F(0)]*50
 for key,value in b['demand_nonzeros'].items():
  i=int(key); assert 0<=i<50; d[i]=F(value)
 assert d==columns[s]
 z=[[F(0)]*16 for i in range(50)]; used=set()
 for v in b['primal_nonzeros']:
  i,j=v['i'],v['j']; assert 0<=i<50 and 0<=j<16 and (i,j) not in used
  assert v['name']==f'customer({i},{j},{s})'; used.add((i,j)); z[i][j]=F(v['value']); assert z[i][j]>0
 alpha=[F(0)]*50
 for key,value in b['alpha_nonzeros'].items():
  i=int(key); assert 0<=i<50; alpha[i]=F(value)
 beta=list(map(F,b['capacity_prices'])); assert len(beta)==16
 assert all(v>=0 for v in alpha+beta); counts['dual_signs']+=66
 lhs=sum(K[j]*x[j] for j in range(16)); assert lhs>=master and F(b['sufficient_capacity_lhs'])==lhs and F(b['sufficient_capacity_rhs'])==master; counts['master_rows']+=1
 ds=[sum(z[i][j] for j in range(16) if c[i][j]>0)-d[i] for i in range(50)]
 ks=[K[j]*x[j]-sum(z[i][j] for i in range(50) if c[i][j]>0) for j in range(16)]
 assert all(v>=0 for v in ds+ks)
 assert list(map(F,b['demand_slacks']))==ds and list(map(F,b['capacity_slacks']))==ks
 counts['demand_rows']+=50; counts['capacity_rows']+=16
 reduced=[]
 for i in range(50):
  row=[]
  for j in range(16):
   assert z[i][j]>=0; counts['transport_bounds']+=1
   # The zero coordinate has no row coefficients, hence no alpha-beta term.
   dualcoef=alpha[i]-beta[j] if c[i][j]>0 else F(0)
   slack=c[i][j]-dualcoef; assert slack>=0; row.append(slack); counts['dual_inequalities']+=1
   if c[i][j]==0: assert dualcoef==0 and slack==0; counts['disconnected_inequalities']+=1
   assert slack*z[i][j]==0
  reduced.append(row)
 assert z[22][10]==0 and b['disconnected_zero_values']==[{'i':22,'j':10,'name':f'customer(22,10,{s})','value':'0'}]
 assert all(alpha[i]*ds[i]==0 for i in range(50)) and all(beta[j]*ks[j]==0 for j in range(16))
 assert beta==[max(F(0),*(alpha[i]-c[i][j] for i in range(50) if c[i][j]>0)) for j in range(16)]
 P=sum(c[i][j]*z[i][j] for i in range(50) for j in range(16))
 B=sum(alpha[i]*d[i] for i in range(50))-sum(beta[j]*K[j]*x[j] for j in range(16))
 assert P==B==F(b['primal_value'])==F(b['dual_value']) and P/4==F(b['weighted_recourse'])
 assert min(reduced[i][j] for i in range(50) for j in range(16) if c[i][j]>0)==F(b['min_positive_arc_reduced_cost'])
 # Scaled dual correspondence is checked directly in source subproblem units.
 assert all((alpha[i]-beta[j])/4<=c[i][j]/4 for i in range(50) for j in range(16) if c[i][j]>0)
 assert P/4==sum(alpha[i]/4*d[i] for i in range(50))-sum(beta[j]/4*K[j]*x[j] for j in range(16))
 record={'state':st,'scenario':s,'facility_values':list(map(str,x)),'demand_values':list(map(str,d)),'transport_values_customer_by_facility':matrix(z),'alpha':list(map(str,alpha)),'beta':list(map(str,beta)),'dual_coefficient_slacks':matrix(reduced),'demand_slacks':{f'demand_{i}_{s}':str(ds[i]) for i in range(50)},'capacity_slacks':{f'capacity_{j}_{s}':str(ks[j]) for j in range(16)},'sufficientcapacity_lhs':str(lhs),'sufficientcapacity_rhs':str(master),'primal_objective':str(P),'dual_objective':str(B),'weighted_objective':str(P/4),'passed':True}
 expanded.append(record); lookup[st,s]=(x,z); Q[st][s]=P
assert len(lookup)==16
# Separate original simultaneous completion replay, all four scenarios at ONE x.
full=[]
for st in state_opens:
 x=lookup[st,0][0]; values={f'facility_{j}':x[j] for j in range(16)}; rows={}; total=sum(setup[j]*x[j] for j in range(16)); fixed=total
 for s in range(4):
  xs,z=lookup[st,s]; assert xs==x
  for i in range(50):
   for j in range(16):
    values[f'customer({i},{j},{s})']=z[i][j]; assert z[i][j]>=0
    total+=c[i][j]*z[i][j]/4
   val=sum(z[i][j] for j in range(16) if c[i][j]>0); assert val>=columns[s][i]
   rows[f'demand_{i}_{s}']={'lhs':str(val),'sense':'>=','rhs':str(columns[s][i])}
  for j in range(16):
   val=sum(z[i][j] for i in range(50) if c[i][j]>0)-K[j]*x[j]; assert val<=0
   rows[f'capacity_{j}_{s}']={'lhs':str(val),'sense':'<=','rhs':'0'}
 val=sum(K[j]*x[j] for j in range(16)); assert val>=master
 rows['sufficientcapacity']={'lhs':str(val),'sense':'>=','rhs':str(master)}
 assert len(values)==3216 and len(rows)==265
 claimed=next(v for v in cert['full_original_completions'] if v['state']==st)
 assert F(claimed['setup'])==fixed and F(claimed['expected_recourse'])==total-fixed and F(claimed['full_original_objective'])==total
 assert claimed['physical_variable_count']==3216 and claimed['original_row_count']==265 and claimed['all_scenarios_share_one_facility_state'] is True
 full.append({'state':st,'all_original_variables':{k:str(v) for k,v in values.items()},'all_original_rows':rows,'setup':str(fixed),'expected_recourse':str(total-fixed),'full_original_objective':str(total),'physical_variables':len(values),'rows':len(rows),'passed':True})
Delta={k:vs[3]-vs[1]-vs[2]+vs[0] for k,vs in Q.items()}
T=Delta['x11']-Delta['x10']-Delta['x01']+Delta['x00']
assert T==F(-4825,2) and T/4==F(-4825,8)
assert all(lookup['x11',0][0][j]-lookup['x10',0][0][j]-lookup['x01',0][0][j]+lookup['x00',0][0][j]==0 for j in range(16))
assert {k:{cert['scenario_order'][s]:str(v[s]) for s in range(4)} for k,v in Q.items()}==expected['values'] and {k:str(v) for k,v in Delta.items()}==expected['D'] and str(T)==expected['tensor'] and str(T/4)==expected['probability_scaled_tensor']
assert all(expected[k] is False for k in ['ready_for_code','actual_report_integration_reviewed','performance_qualified','native_numeric_transfer_qualified'])
save('replay-expanded-v3.json',{'source_tokens':tokens,'capacity':list(map(str,K)),'setup':list(map(str,setup)),'normalization_denominators':list(map(str,demand)),'raw_costs':matrix(raw),'normalized_costs':matrix(c),'transport_identity':'customer(i,j,s), dense matrices indexed i=0..49,j=0..15, s from case; all coordinates included','certificates':expanded,'simultaneous_original_completions':full})
result={'passed':True,'python':sys.version,'historical_inventory_checked':old_counts,'tokens':len(tokens),'physical_lines':len(lines),'normalized_coefficients':800,'positive_arcs':799,'disconnected_coordinates':zeros,'distinct_fixed_Q_cases':len(lookup),'checks':counts,'Q':{k:list(map(str,v)) for k,v in Q.items()},'D':{k:str(v) for k,v in Delta.items()},'tensor':str(T),'probability_scaled_tensor':str(T/4),'full_completions':[ {k:v for k,v in row.items() if k not in ('all_original_variables','all_original_rows')} for row in full],'native_numeric_transfer_qualified':False,'ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False}
print(json.dumps(result,indent=2))
