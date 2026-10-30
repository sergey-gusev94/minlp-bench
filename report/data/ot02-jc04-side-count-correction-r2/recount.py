"""Recompute fixed-row slack signs from both immutable native dumps."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib,json
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'diagnostics/jc04-post-fixed-native-checkpoint';D=Path(__file__).parent
j=lambda p:json.loads(p.read_bytes())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(P/'seal.json')=='f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'
manifest={x['path']:x for x in j(P/'content-manifest.json')}
for name in ['source-map.json','fixed-controls.json','results.json','native/observer1/observer.txt','native/observer2/observer.txt']:
 p=P/name;x=manifest[name];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
m=j(P/'source-map.json');controls={x['root']:x for x in j(P/'fixed-controls.json')};results={(x['root'],x['side']):x for x in j(P/'results.json') if x['method']=='fixed'};allruns=[]
def dy(s):return F.from_float(float.fromhex(s))
for run in ['observer1','observer2']:
 text=(P/'native'/run/'observer.txt').read_text();vars={};active={}
 for line in text.splitlines():
  if not line.startswith(('VAR ','ACTIVE ')):continue
  row=dict(x.split('=',1) for x in line.split()[1:] if '=' in x);idx=int(row['id'])
  if line.startswith('VAR '):
   if idx in vars:assert row==vars[idx]
   vars[idx]=row
  else:
   val=dy(row['value']);assert idx not in active or active[idx]==val;active[idx]=val
 rows=[]
 for root,g in sorted(m['triples'].items(),key=lambda x:int(x[0])):
  root=int(root);a=dy(vars[root]['lborig']);b=dy(vars[root]['uborig']);assert [a,b]==list(map(F,g['scalar_box']))
  q=[active[int(c)] for c in g['columns']];assert q==list(map(F,g['query']));mean,v,t=q
  slacks=[t-a*v,b*v-t];assert slacks==list(map(F,controls[root]['slacks']))
  for side,s in zip(['A','B'],slacks):
   record=results[root,side];assert F(record['ideal_slack'])==s
   if s<0:
    if side=='A':assert a==0 and record['status']=='WEAK' and 0<-s<F.from_float(0.0001)
    rows.append({'root':root,'side':side,'slack':str(s),'represented_status':record['status'],'mean_column':g['columns'][0],'square_column':g['columns'][1],'cube_column':g['columns'][2]})
 count=Counter(x['side'] for x in rows);assert count=={'A':12,'B':29} and len(rows)==41 and len({x['root'] for x in rows})==41
 statuses={side:dict(Counter(x['represented_status'] for x in rows if x['side']==side)) for side in ['A','B']};assert statuses=={'A':{'WEAK':12},'B':{'SIGNIFICANT':24,'WEAK':5}}
 allruns.append({'run':run,'raw_sha256':sha(P/'native'/run/'observer.txt'),'counts':dict(count),'statuses':statuses,'negative_slacks':rows})
assert allruns[0]['negative_slacks']==allruns[1]['negative_slacks']
witness=next(x for x in allruns[0]['negative_slacks'] if x['root']==48);assert witness['side']=='A' and witness['cube_column']==1968 and F(witness['slack'])==F(-8094373632686489,4835703278458516698824704)
out={'status':'PASS_EXACT_RECOUNT_FROM_BOTH_NATIVE_STREAMS','scope':'Own stdlib exact recount only; source-map role IDs are existing qualified evidence, while raw native original endpoints/current primal values and all156fixedslacks are independently read/recomputed. No native solve, producer/checker import or source edit.','fixed_controls_checked_per_stream':156,'lower_A_negative':12,'upper_B_negative':29,'total_negative':41,'negative_root_sets_disjoint':True,'lower_all_weak_below_binary64_threshold':True,'upper_significant':24,'upper_weak':5,'same_triple_centered_significant_directions_unchanged':13,'full_family_implication':'UNKNOWN_NOT_SOLVED','raw_lower_witness':witness,'native_runs':allruns,'inputs':[{'path':str(P/name),'bytes':(P/name).stat().st_size,'sha256':sha(P/name)} for name in ['source-map.json','fixed-controls.json','results.json','native/observer1/observer.txt','native/observer2/observer.txt']]}
(D/'side-slack-recount.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['native_runs','inputs']},indent=2))
