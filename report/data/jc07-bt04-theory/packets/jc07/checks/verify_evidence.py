"""Verify the exact source/LP/complete-objective contracts from saved bytes."""
from fractions import Fraction as F
from pathlib import Path
import ast,hashlib,json
R=Path(__file__).resolve().parents[1]
def read(p):return json.loads((R/p).read_text())
models=read('source/default-read-models.json');src=next(e for e in models if e['name']=='ex2_1_8');obs=read('source/discopt-observation.json');cert=read('source/lp-certificate.json');block=read('checks/source-bounds.json')
# Complete original source contract, all domains/rows and every objective term.
assert len(src['variables'])==24 and len(src['rows'])==10 and src['original_sense']=='minimize'
assert all(v['bounds']==['0','100'] and v['type']=='continuous' for v in src['variables'])
a=[300,270,460,800,740,600,540,380,300,490,380,760,430,250,390,600,210,830,470,680,360,290,400,310]
b=[7,4,6,8,12,9,14,7,13,12,8,4,7,9,16,8,4,10,21,13,17,9,8,4]
q={tuple(k):F(v) for k,v in src['objective_min']};assert q=={**{(i,):F(v) for i,v in enumerate(a)},**{(i,i):F(-v) for i,v in enumerate(b)}}
totals=[8,24,20,24,16,12,29,41,13,21]
for j,row in enumerate(src['rows']):
 ids=list(range(j*4,j*4+4)) if j<6 else list(range(j-6,24,4));want={():F(-totals[j]),**{(i,):F(1) for i in ids}}
 assert row['sense']=='==' and {tuple(k):F(v) for k,v in row['polynomial']}==want
assert obs['box']['lb']==[0.]*24 and obs['box']['ub']==[min(totals[i//4],totals[6+i%4]) for i in range(24)]
# Validate the recovered primal and dual against every ACTUAL saved binary64 LP coefficient.
lp=obs['lp_matrix'];A=[[F(v) for v in row] for row in lp['A']];rhs=list(map(F,lp['b']));c=list(map(F,lp['c']));x=list(map(F,cert['primal']));y=list(map(F,cert['inequality_dual']));zl=list(map(F,cert['lower_dual']));zu=list(map(F,cert['upper_dual']));bounds=[[F(z) for z in pair] for pair in lp['bounds']]
assert len(A)==116 and len(c)==len(x)==48 and F(lp['offset'])==0
assert all(sum(u*v for u,v in zip(row,x))<=side for row,side in zip(A,rhs))
assert all(l<=v<=u for (l,u),v in zip(bounds,x))
assert all(v<=0 for v in y+zu) and all(v>=0 for v in zl)
assert all(sum(A[i][j]*y[i] for i in range(len(y)))+zl[j]+zu[j]==c[j] for j in range(len(c)))
lower=sum(v*w for v,w in zip(y,rhs))+sum(l*v+u*w for (l,u),v,w in zip(bounds,zl,zu));upper=sum(v*w for v,w in zip(c,x))
assert str(lower)==cert['exact_lower'] and upper==F(cert['exact_upper'])==14439
assert upper-lower==F(70947,175921860444160)
# Objective embedding really is the actual native LP c and recorded output columns.
mp={ast.literal_eval(k):v for k,v in obs['monomial_map'].items()}
expected=[F(0)]*48
for i in range(24):expected[i]=q[i,];expected[mp[i,2]]=q[i,i]
assert expected==c
slacks=[]
for row in block['rows']:
 ids=row['ids'];v=sum(q[i,]*x[i]+q[i,i]*x[mp[i,2]] for i in ids)
 assert v>=F(row['raw_support']) # all supplied raw one-type rows are unviolated
 if min(row['types_after_default_fbbt_by_center'].values())==1:assert v>=F(row['tight_support'])
 pt={int(k):F(v) for k,v in row['attainer'].items()}
 assert sum(pt.values())==F(row['total']) and set(pt)==set(ids)
 assert all(0<=pt[i]<=F(obs['box']['ub'][i]) for i in ids)
 assert sum(q[i,]*pt[i]+q[i,i]*pt[i]**2 for i in ids)==F(row['tight_support'])
 slacks.append({'row':row['row'],'exact_lifted_value':str(v),'tight_support':row['tight_support'],'slack':str(v-F(row['tight_support']))})
assert slacks[1]['exact_lifted_value']=='5967' and slacks[1]['slack']=='-420'
assert slacks[6]['exact_lifted_value']=='2144' and slacks[6]['slack']=='-222'
assert F(block['complete_objective_raw_row_partition_lower'])==sum(F(v['raw_support']) for v in block['rows'][:6])==11760
assert F(block['complete_objective_fbbt_row_partition_lower'])==sum(F(v['tight_support']) for v in block['rows'][:6])==14115
assert F(block['complete_objective_fbbt_column_partition_lower'])==sum(F(v['tight_support']) for v in block['rows'][6:])==13875
assert read('source/discopt-python-authentication.json')['all_match']
assert read('source/discopt-rust-authentication.json')['all_build_inputs_match']
co=read('source/corpus-authentication.json');assert co['official_count']==1609 and co['all_archive_members_match_local']
cen=read('source/census.json');assert len(cen)==1609 and sum(e['selected'] for e in cen)==164
summary=read('source/summary.json');assert summary['parsed']==155 and len(summary['failures'])==9
assert summary['candidate_count']==88 and summary['one_type_finite']==64
assert len(read('source/candidates.json'))==88
assert len([e for e in models if any(h['block_objective'] for h in e.get('hits',[]))])==1
for name in summary['candidate_names']:
 p=R/'source'/f'{name}.nl';assert hashlib.sha256(p.read_bytes()).hexdigest()==next(e['sha256'] for e in cen if e['name']==name)
(R/'checks/exact-row-slacks.json').write_text(json.dumps(slacks,indent=2)+'\n')
print('PASS: complete 24-variable original objective and all ten original rows/domains; FBBT box identities.')
print('PASS: exact primal feasibility and dual sign/stationarity for native-equivalent 116-row LP; bracket [14439-70947/175921860444160,14439].')
print('PASS: all ten source-row attainers; complete objective partitions 11760,14115,13875; row-1 slack -420 and row-6 slack -222.')
print('PASS: raw one-type rows and tightened one-type center choices unviolated at this exact LP point; no claim about other directions/states.')
print('PASS: source authentication and bounded 164-model selection/failures/counts.')
