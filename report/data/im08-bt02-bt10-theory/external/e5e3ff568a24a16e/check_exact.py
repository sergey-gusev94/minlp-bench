"""Read-only by default. One deterministic partition, fixed cost rule, one fixture.
No numerical LP, endpoint acquisition, multiplier/basis or alternate-shape search.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import argparse,hashlib,importlib.util,json,time,xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
TOPIC=next(p for p in HERE.parents if (p/'PROGRAM.md').is_file());REPO=TOPIC.parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def loadmod(path,name):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def sourcecheck():
 pins=json.loads((HERE/'sources.json').read_text())['files']
 for rel,h in pins.items():assert sha(REPO/rel)==h,rel
 return len(pins)
def clean(a):return {j:v for j,v in a.items() if v}
def bits(x):return (abs(x.numerator).bit_length(),x.denominator.bit_length())
def main():
 pa=argparse.ArgumentParser();pa.add_argument('--output-dir',type=Path);args=pa.parse_args();t0=time.monotonic();pins=sourcecheck()
 scanner=loadmod(HERE/'scan.py','ccfp_scan');s=scanner.compute()
 assert s==json.loads((HERE/'scan.json').read_text())
 assert not s['source_gate_obstacles'] and s['all_component_floors_pass']
 mp=TOPIC/'reviews/inputs/retained-coupled-economic-data-r1/model.py';model=loadmod(mp,'ccfp_model');m=model.build()
 assert model.fingerprint(m)==s['model_sha256'];N=len(m['raw']['bounds']);assert N==1537
 qs={q for p in m['pools'] for q in p['q']};ws=set(m['products']);flows=set(s['primitive_flows']);blocks={int(k):v for k,v in s['component_of'].items()}
 cols=m['columns'];lookup={r['id']:r for r in m['rows']};counts=Counter(r['id'].split(':')[0] for r in m['rows'])
 assert counts=={'raw':804,'mc':4612,'column':115,'rlt':174}
 assert len(m['raw']['rows'])==1957 and len(s['homogeneous_raw_rows'])==714
 assert len(s['components'])==21 and sum(len(r['fields']) for r in s['section_floors'])==1363
 rawpath=REPO/'research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
 xml=ET.parse(rawpath).getroot();ns='{os.optimizationservices.org}'
 objective=xml.find(ns+'instanceData').find(ns+'objectives').find(ns+'obj')
 assert F(objective.get('constant','0'))==0 and objective.get('maxOrMin')=='min'
 assert len(m['raw']['obj'])==1203
 for rid,role in s['raw_row_roles'].items():
  if role=='cross_component_deletion_monotone':
   r=m['raw']['rows'][int(rid)];assert r['lo']=='-INF' and r['hi']!='INF' and set(r['lin'].values())=={F(1)}
 assert s['raw_role_counts']=={'cross_component_deletion_monotone':52,'one_component_zero_compatible':735,'q_only_unchanged':17}
 # Exhaustive nominal templates, including the restored q114 row.
 for w,p in m['products'].items():
  q,y=p['q'],p['y'];l,u=m['raw']['bounds'][q];a,b=m['raw']['bounds'][y];assert a==0
  rr=m['raw']['rows'][p['definition']];assert rr['lo']==rr['hi']=='0'
  assert rr['lin']=={w:F(1)} and rr['quad']=={tuple(sorted((q,y))):F(-1)}
  for tag,co,rhs in [('ll',{w:-1,q:a,y:l},l*a),('uu',{w:-1,q:b,y:u},u*b),('lu',{w:1,q:-b,y:-l},-l*b),('ul',{w:1,q:-a,y:-u},-u*a)]:
   r=lookup[f'mc:{w}:{tag}'];assert r['a']==clean(co) and r['b']==rhs and not r['eq']
 for y,col in cols.items():
  r=lookup[f'column:{y}'];assert r['eq'] and r['b']==0 and r['a']=={**{w:F(1) for w in col.values()},y:F(-1)}
 for k,p in enumerate(m['pools']):
  for q in p['q']:
   r=lookup[f'rlt:{k}:{q}'];assert r['a']=={**{w:F(1) for w in p['paths'] if m['products'][w]['q']==q},q:-p['cap']} and r['b']==0 and not r['eq']
 assert 'rlt:0:114' in lookup
 # Independently evaluate all 21 full-space cost decompositions, not counts alone.
 identity_terms=0
 for rec in s['section_floors']:
  C=set(rec['members']);fields=set(rec['fields']);assert fields==C|{w for w,p in m['products'].items() if p['y'] in C}
  cap=rec['selected_cap'];rid=cap['raw_row'];rr=m['raw']['rows'][rid];K=F(cap['K']);assert F(rr['hi'])==K
  nu={int(y):F(v) for y,v in cap['column_subtractions'].items()}
  collapsed=defaultdict(F,rr['lin'])
  for y,b in nu.items():
   for j,a in lookup[f'column:{y}']['a'].items():collapsed[j]-=b*a
  assert clean(collapsed)=={y:F(1) for y in C}
  alpha={y:min(m['raw']['obj'].get(w,F(0)) for w in cols[y].values()) for y in C if y in cols}
  beta={y:m['raw']['obj'].get(y,F(0))+alpha.get(y,F(0)) for y in C}
  assert {str(y):str(b) for y,b in beta.items()}==rec['beta']
  mu=min([F(0)]+list(beta.values()));B=mu*K;assert B==F(rec['section_floor'])
  out=defaultdict(F)
  # cost_C-B = nonnegative bound terms + (-mu) cap slack + signed columns.
  const=(-mu)*K
  for w,p in m['products'].items():
   if p['y'] in C:
    weight=m['raw']['obj'].get(w,F(0))-alpha[p['y']];assert weight>=0;out[w]+=weight;identity_terms+=1
  for y in C:assert beta[y]-mu>=0;out[y]+=beta[y]-mu;identity_terms+=1
  assert -mu>=0
  for j,a in rr['lin'].items():out[j]+=mu*a
  for y in alpha:
   weight=alpha[y]-mu*nu.get(y,F(0))
   for j,a in lookup[f'column:{y}']['a'].items():out[j]+=weight*a
  assert const==-B
  assert all(out[j]==(m['raw']['obj'].get(j,F(0)) if j in fields else 0) for j in range(N))
 # Recheck the imported complete finite-box lower certificate for the fixture gap.
 P=mp.parent;lower=json.loads((P/'artifacts/lower-certificate.json').read_text());res=[m['raw']['obj'].get(j,F(0)) for j in range(N)];rhs=F(0)
 for price in lower['prices']:
  r=lookup[price['row']];v=F(price['value']);assert r['eq'] or v<=0
  rhs+=v*r['b']
  for j,a in r['a'].items():res[j]-=v*a
 assert [str(v) for v in res]==lower['all_1537_residuals']
 correction=sum((min(lo*v,hi*v) for (lo,hi),v in zip(m['raw']['bounds'],res)),F(0));L=rhs+correction
 assert L==F(lower['Lcert'])==F(s['Lcert']) and rhs==F(lower['rhs_price_sum']) and correction==F(lower['box_correction'])
 rawp=json.loads((P/'artifacts/primal-certificate.json').read_text());root=[F(v) for v in rawp['point']]
 CI=TOPIC/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json';ci=json.loads(CI.read_text());inc=[F(v) for v in ci['original_point']]
 def val(x):return sum((a*x[j] for j,a in m['raw']['obj'].items()),F(0))
 V=val(root);J=val(inc);T=L+F(81,20);U=F(-40835)
 assert V==F(rawp['V']) and J==F(ci['objective']) and L<V<L+F(1,10**7) and V<T<=U and J<=U
 assert all(F(r['section_floor'])>=J for r in s['section_floors'])
 ctrpath=TOPIC/'reviews/inputs/retained-coupled-cut-retargeting-r1/artifacts/gap-refinement.json'
 ctr=json.loads(ctrpath.read_text());assert F(ctr['strict_original_threshold'])==T
 rootC=blocks[303];rec=next(r for r in s['section_floors'] if r['root']==rootC);fields=set(rec['fields']);section=[x if j in qs|fields else F(0) for j,x in enumerate(root)]
 S=val(section);assert S>=F(rec['section_floor'])>T>V
 tau=(T-V)/(S-V);assert 0<tau<=1
 retarget=[(1-tau)*a+tau*b for a,b in zip(root,section)];assert val(retarget)==T
 assert all(retarget[j]==root[j] for j in qs|fields)
 replays={};point_metrics={}
 for name,x in [('root',root),('incumbent',inc),('section',section),('retarget',retarget)]:
  assert not model.violations(m,x),name
  if name!='section':assert val(x)<=U
  badgraphs=sum(x[w]!=x[p['q']]*x[p['y']] for w,p in m['products'].items())
  if name=='incumbent':assert badgraphs==0
  point_metrics[name]={'value':str(val(x)),'graph_failures':badgraphs,'max_numerator_bits':max(bits(v)[0] for v in x),'max_denominator_bits':max(bits(v)[1] for v in x),'expanded_json_bytes':len((json.dumps([str(v) for v in x])+'\n').encode())}
  replays[name]={'boxes':N,'rows':len(m['rows']),'graphs':len(ws),'violations':0}
 fixture={'status':'Candidate CCFP0-5: 0/2 full independent reviews','model_sha256':s['model_sha256'],'retained_component':rootC,'retained_primitive_flows':rec['members'],'retained_field_count':len(fields),'Lcert':str(L),'V':str(V),'J':str(J),'T':str(T),'U':str(U),'section_value':str(S),'tau':str(tau),'old_gap_upper':str(V-L),'new_economic_gain_lower':str(T-V),'new_economic_gain_upper':str(T-L),'strict_joint_nonq_loss':V<T,'minimum_section_floor':s['minimum_section_floor'],'all_floors_at_least_J':True,'points':point_metrics,'full_replays':replays,'retarget_handle':{'root_point_file':str((P/'artifacts/primal-certificate.json').relative_to(REPO)),'root_point_sha256':sha(P/'artifacts/primal-certificate.json'),'component':rootC,'tau':str(tau)},'new_numerical_LPs':0,'new_endpoint_optima':0,'distinct_fixture_states':1,'distinct_derived_points':2,'distinct_existing_points':2}
 if (HERE/'fixture.json').exists():assert fixture==json.loads((HERE/'fixture.json').read_text())
 assert sourcecheck()==pins
 report={'status':'PASS candidate exact checks; not independent review','source_pins_before_after':pins,'raw_rows':1957,'all_variables':N,'all_lp_rows':len(m['rows']),'components':21,'complete_cap_identities':21,'full_cost_coefficient_checks':21*N,'cost_identity_constant_checks':21,'nonnegative_bound_terms':identity_terms,'mc_templates':4612,'columns':115,'rlt_rows_including_restored':174,'full_point_replays':4,'coordinate_endpoint_consequence':2*N,'new_numerical_LPs':0,'new_price_or_basis_searches':0,'structural_scan_replays_this_execution':1,'elapsed_seconds':time.monotonic()-t0}
 if args.output_dir:
  args.output_dir.mkdir(parents=True,exist_ok=True)
  (args.output_dir/'fixture.json').write_text(json.dumps(fixture,indent=2)+'\n')
  (args.output_dir/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
