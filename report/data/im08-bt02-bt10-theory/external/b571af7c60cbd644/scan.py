"""One deterministic symbolic partition and one fixed section-floor recipe.
No qbar reduction, multiplier/basis search, LP solver or alternate partition.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import hashlib,importlib.util,json,argparse
HERE=Path(__file__).resolve().parent;TOPIC=next(p for p in HERE.parents if (p/'PROGRAM.md').is_file());REPO=TOPIC.parent
def compute():
 P=TOPIC/'reviews/inputs/retained-coupled-economic-data-r1';mp=P/'model.py'
 def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
 assert sha(mp)=='2037a0bbd41370b57675b9d7fa3de258c8b29f7d34735d30ff1103c2a0d2ea49'
 spec=importlib.util.spec_from_file_location('component_full_rce_model',mp);model=importlib.util.module_from_spec(spec);spec.loader.exec_module(model);m=model.build();assert model.fingerprint(m)=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
 qs={q for p in m['pools'] for q in p['q']};ws=set(m['products']);flows=[j for j in range(1537) if j not in qs and j not in ws];assert (len(qs),len(ws),len(flows))==(174,1153,210)
 assert all(m['raw']['bounds'][q]==(0,1) for q in qs)
 assert all(m['raw']['bounds'][j][0]==0 and m['raw']['bounds'][j][1]>=0 for j in range(1537) if j not in qs)
 assert all(m['raw']['obj'].get(q,F(0))==0 for q in qs)
 parent={j:j for j in flows}
 def find(j):
  while parent[j]!=j:parent[j]=parent[parent[j]];j=parent[j]
  return j
 def union(a,b):
  a,b=find(a),find(b)
  if a!=b:parent[max(a,b)]=min(a,b)
 def owner(j):return m['products'][j]['y'] if j in ws else j
 def sides(raw):return (None if raw['lo']=='-INF' else F(raw['lo']),None if raw['hi']=='INF' else F(raw['hi']))
 homogeneous=[];qonly=[];obstacles=[]
 for rid,row in enumerate(m['raw']['rows']):
  if row['quad']:continue
  support=set(row['lin']);touchq=support&qs;touchz=support-qs
  if touchq:
   if touchz:obstacles.append({'row':rid,'kind':'raw_mixed_q_flow'})
   else:qonly.append(rid)
   continue
  lo,hi=sides(row);finite=[v for v in [lo,hi] if v is not None]
  if finite and all(v==0 for v in finite):
   sy=sorted({owner(j) for j in support});assert all(j in parent for j in sy)
   homogeneous.append(rid)
   for j in sy[1:]:union(sy[0],j)
 components=defaultdict(list)
 for j in flows:components[find(j)].append(j)
 components=dict(sorted(components.items()));block={j:root for root,C in components.items() for j in C}
 # Full symbolic remaining-row gate: no fixed-q evaluation or cancellation.
 roles={};counter=Counter()
 for rid,row in enumerate(m['raw']['rows']):
  if row['quad']:continue
  support=set(row['lin']);touchq=support&qs;touchz=support-qs;lo,hi=sides(row)
  if touchq:
   if touchz:continue
   role='q_only_unchanged'
  elif not support:
   assert (lo is None or lo<=0) and (hi is None or hi>=0);role='constant_zero_compatible'
  elif len({block[owner(j)] for j in support})==1 and (lo is None or lo<=0) and (hi is None or hi>=0):role='one_component_zero_compatible'
  else:
   hiok=hi is None or all(a>=0 for a in row['lin'].values())
   look=lo is None or all(a<=0 for a in row['lin'].values())
   if not(hiok and look):obstacles.append({'row':rid,'kind':'cross_component_nonmonotone_side','lo':str(lo),'hi':str(hi)});role='FAIL'
   else:role='cross_component_deletion_monotone'
  roles[str(rid)]=role;counter[role]+=1
 # Complete source-column and generated-row ownership/sign checks.
 by_y=defaultdict(dict)
 for w,p in m['products'].items():
  assert p['y'] in block and p['q'] in qs and p['q'] not in by_y[p['y']];by_y[p['y']][p['q']]=w
 for y,col in by_y.items():
  assert m['columns'][y]==col and len({i for i,p in enumerate(m['pools']) if set(p['q'])==set(col)})==1
 for row in m['rows']:
  if row['id'].startswith('column:'):
   y=int(row['id'].split(':')[1]);assert row['eq'] and row['b']==0 and row['a']=={**{w:F(1) for w in by_y[y].values()},y:F(-1)}
  if row['id'].startswith('rlt:'):
   assert not row['eq'] and row['b']==0
   a=row['a'];positive={j:v for j,v in a.items() if j not in qs};negative={j:v for j,v in a.items() if j in qs}
   assert all(j in ws and v==1 for j,v in positive.items()) and len(negative)==1 and next(iter(negative.values()))<=0
 low=json.loads((P/'artifacts/lower-certificate.json').read_text());L=F(low['Lcert']);T=L+F(81,20);U=F(-40835);assert T<=U<0
 result={'status':'Candidate0/2 first deterministic source/cost gate','model_sha256':model.fingerprint(m),'primitive_flows':flows,'components':{str(k):v for k,v in components.items()},'component_of':{str(k):v for k,v in block.items()},'homogeneous_raw_rows':homogeneous,'raw_row_roles':roles,'raw_role_counts':dict(counter),'source_gate_obstacles':obstacles,'T':str(T),'Lcert':str(L),'U':str(U),'cost_recipe':'lowest-ID complete symbolic unit cap if available; otherwise nominal primitive-upper sum of effective-star minima','new_numerical_LPs':0,'new_price_or_basis_searches':0,'new_partitions':1}
 if not obstacles:
  beta={y:m['raw']['obj'].get(y,F(0))+(min(m['raw']['obj'].get(w,F(0)) for w in by_y[y].values()) if y in by_y else F(0)) for y in flows}
  records=[]
  for root,C in components.items():
   caps=[]
   for rid,row in enumerate(m['raw']['rows']):
    if row['quad'] or set(row['lin'])&qs or row['hi']=='INF' or F(row['hi'])<0 or set(row['lin'].values())!={F(1)}:continue
    co=defaultdict(F);colcoeff={};valid=True
    for y,col in by_y.items():
     values={row['lin'].get(w,F(0)) for w in col.values()}
     if len(values)!=1:valid=False;break
     a=next(iter(values));co[y]+=a
     if a:colcoeff[y]=a
    if not valid:continue
    for j,a in row['lin'].items():
     if j not in ws:co[j]+=a
    co={j:a for j,a in co.items() if a}
    if co=={j:F(1) for j in C}:
     # Full 1,537-coefficient identity, not merely equal cardinalities.
     combined=defaultdict(F,row['lin'])
     for y,a in colcoeff.items():
      for w in by_y[y].values():combined[w]-=a
      combined[y]+=a
     assert {j:a for j,a in combined.items() if a}=={j:F(1) for j in C}
     caps.append({'raw_row':rid,'K':str(F(row['hi'])),'column_subtractions':{str(y):str(a) for y,a in colcoeff.items()}})
   unary=sum((min(F(0),beta[y])*m['raw']['bounds'][y][1] for y in C),F(0))
   independent=sum((min(F(0),a)*m['raw']['bounds'][j][1] for j,a in m['raw']['obj'].items() if j not in qs and block[owner(j)]==root),F(0))
   if caps:
    chosen=caps[0];floor=F(chosen['K'])*min([F(0)]+[beta[y] for y in C]);kind='complete_unit_cap'
   else:chosen=None;floor=unary;kind='primitive_upper_sum'
   records.append({'root':root,'members':C,'fields':[j for j in range(1537) if j not in qs and block[owner(j)]==root],'beta':{str(y):str(beta[y]) for y in C},'complete_cap_candidates':caps,'selected_cap':chosen,'recipe_kind':kind,'section_floor':str(floor),'primitive_unary_baseline':str(unary),'independent_box_baseline':str(independent),'floor_at_least_T':floor>=T})
  result['section_floors']=records;result['minimum_section_floor']=str(min(F(r['section_floor']) for r in records));result['all_component_floors_pass']=all(r['floor_at_least_T'] for r in records);result['failed_cost_components']=[r['root'] for r in records if not r['floor_at_least_T']]
 return result

def main():
 pa=argparse.ArgumentParser();pa.add_argument('--output-dir',type=Path);args=pa.parse_args()
 result=compute()
 if args.output_dir:
  args.output_dir.mkdir(parents=True,exist_ok=True)
  (args.output_dir/'scan.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({k:v for k,v in result.items() if k not in ['primitive_flows','components','component_of','homogeneous_raw_rows','raw_row_roles','section_floors']},indent=2))
 if 'section_floors' in result:
  for r in result['section_floors']:print('BLOCK',r['root'],'flows',len(r['members']),'fields',len(r['fields']),'cap',r['selected_cap'],'floor',str(r['section_floor']),'pass',r['floor_at_least_T'])
if __name__=='__main__':main()
