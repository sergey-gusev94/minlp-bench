from pathlib import Path
from fractions import Fraction as F
import json,re,collections,math
B=Path(__file__).parent;P=B/'recovered/post/P';hx=lambda x:F.from_float(float.fromhex(x));load=lambda p:json.loads(p.read_bytes());out=[]
for run in ['observer1','observer2']:
 t=(P/'native'/run/'observer.txt').read_text();var={};active={}
 for s in t.splitlines():
  if s.startswith('VAR '):
   z=dict(re.findall(r'(\w+)=(\S+)',s));z['terms']=[(int(i),hx(c)) for i,c in re.findall(r'(\d+):([^\s]+)',s)];var[int(z['id'])]=z
  if s.startswith('ACTIVE '):
   z=dict(re.findall(r'(\w+)=(\S+)',s));active[int(z['id'])]=hx(z['value'])
 cache={}
 def value(i,trail=()):
  if i in cache:return cache[i]
  assert i not in trail;z=var[i];st=z['status'];trail=trail+(i,)
  if st=='0':v=value(int(z['trans']),trail)
  elif st=='2':v=active[i]
  elif st=='3':assert hx(z['lbglobal'])==hx(z['ubglobal']);v=hx(z['lbglobal'])
  elif st=='4':v=hx(z['constant'])+hx(z['scalar'])*value(int(z['target']),trail)
  elif st=='5':v=hx(z['constant'])+sum(c*value(j,trail) for j,c in z['terms'])
  else:raise AssertionError(st)
  cache[i]=v;return v
 sm=load(P/'source-map.json')
 for i in range(996):assert value(i)==F(sm['original_maps'][str(i)]['raw_history_evaluation'])
 rows=[re.sub(r' name=\S*','',s) for s in t.splitlines() if not s.startswith('OBSERVER_END')]
 if out:assert rows==prior
 prior=rows;out.append({'run':run,'raw_histories':996,'multiaggregates':sum(z['status']=='5' for z in var.values()),'full_numeric_stream_equal_except_labels_footer':True})
# Re-derive each old negative-direction choice and each bounded center from its matrix/query.
checked=0
for post in [False,True]:
 root=P if post else B/'recovered/JC04';data=load(root/'results.json');sm=load(root/'source-map.json');maps={(0,int(k)):v for k,v in sm['triples'].items()} if post else {(m['checkpoint'],m['root']):m for m in sm['maps']}
 for r in data:
  cp=0 if post else r['checkpoint'];m=maps[cp,r['root']];h,k,l=map(F,r['matrix']);method=r['method']
  if method=='old':
   if h<0:direction=[F(1),F(0)]
   elif l<0:direction=[F(0),F(1)]
   elif h*l>=k*k:assert 'PSD'in r['status'];checked+=1;continue
   elif h>0:direction=[-k/h,F(1)]
   else:direction=[-(l+1)/(2*k),F(1)]
   assert list(map(F,r['direction']))==direction
  elif method=='fixed':assert F(r['center'])==0
  else:
   values=list(map(F,m['query'] if post else m['stored_values']));a,b=map(F,m['scalar_box']) if post else map(F,m['physical_boxes'][0]);mean,v,t=values
   if method=='midpoint':center=(a+b)/2
   elif method=='mean':center=mean
   else:
    endpoint=a if r['side']=='A' else b;hf=float(mean)-float(a) if r['side']=='A' else float(b)-float(mean);kf=float(v)-float(a)*float(mean) if r['side']=='A' else float(b)*float(mean)-float(v)
    if hf<=2**-40*max(1,abs(float(mean)),abs(float(endpoint))):assert 'pivot'in r['status'].lower();checked+=1;continue
    center=F.from_float(kf/hf)
   assert F(r['center'])==center
  checked+=1
(B/'history-policies-results.json').write_text(json.dumps({'streams':out,'method_cases_checked':checked},indent=2)+'\n');print('PASS',checked)
