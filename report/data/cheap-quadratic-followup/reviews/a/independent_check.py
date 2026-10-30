"""Reviewer A's standalone exact audit; imports no author or solver program."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import hashlib,json,subprocess,math,csv,io
O=Path(__file__).resolve().parents[2];W=Path(__file__).resolve().parent
H='2f1a222865e4a2e01a7e5ffcd5263ec1bd06d4c5864113129f20b4c06e173649'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text())
def original_copy(p):return O/'inputs'/str(p).lstrip('/')
def git(repo,*args):return subprocess.check_output(['git','-C',repo,*args])
def negative(a,b,d):return a<0 or d<0 or a*d<b*b
def oracle(a,b,d):
 if a<0:return (Q(1),Q(0))
 if d<0:return (Q(0),Q(1))
 if a*d>=b*b:return None
 if d>=a and d>0:v=(d,-b)
 elif a>0:v=(-b,a)
 else:v=(Q(1),Q(-1 if b>0 else 1))
 return tuple(t/max(map(abs,v)) for t in v)
def proposal(a,b,d,raw=False):
 if a*d<b*b and max(a,d)>0:v=(d,-b) if d>a else (-b,a)
 elif a+d<2*abs(b):v=(Q(1),Q(-1 if b>=0 else 1))
 else:return None
 return v if raw else tuple(t/max(map(abs,v)) for t in v)
def map_spec(s):
 sq={};ed={};outs=[]
 for k,w in enumerate(s['term_out']):
  outs.append(w)
  if s['term_kind'][k]==1 and s['term_p'][k]==2:sq[s['term_i'][k]]=w
  elif s['term_kind'][k]==0:ed[tuple(sorted([s['term_i'][k],s['term_j'][k]]))]=w
 for k,w in enumerate(s['blf_w']):
  outs.append(w);ids=[]
  for side in ['a','b']:
   ps=s['blf_'+side+'_ptr'];l,h=ps[k:k+2]
   assert h-l==1 and s['blf_'+side+'_coeffs'][l:h]==[1.0] and s['blf_'+side+'_const'][k]==0
   ids.append(s['blf_'+side+'_cols'][l])
  assert ids[0]!=ids[1];key=tuple(sorted(ids));assert key not in ed;ed[key]=w
 assert len(outs)==len(set(outs)) and all(s['n_orig']<=w<s['n_cols'] for w in outs)
 assert all(0<=i<s['n_orig'] for i in sq)
 bd={i:(Q(s['global_lo'][i]),Q(s['global_hi'][i])) for i in sq};assert all(l<h and max(abs(l),abs(h))<10**20 for l,h in bd.values())
 return sq,ed,bd

def main():
 target_manifest=read(O/'review-target.json');assert sha((O/'review-target.json').read_bytes())==H
 for p,h in target_manifest['files'].items():
  b=(O/p).read_bytes();assert sha(b)==h['sha256'] and len(b)==h['bytes'],p
 m=read(O/'input-manifest.json')
 for p,h in m['inputs'].items():
  b=(O/p).read_bytes();assert b==Path(h['origin']).read_bytes() and sha(b)==h['sha256'] and len(b)==h['bytes'],p
 for p,h in m['objects'].items():
  b=git(h['repo'],'show',h['commit']+':'+h['path']);assert b==(O/p).read_bytes() and sha(b)==h['sha256']
  assert git(h['repo'],'rev-parse',h['commit']+':'+h['path']).decode().strip()==h['blob']
 D=original_copy('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/improvement-investigation')
 old=read(D/'input-manifest.json')
 for p,h in old['inputs'].items():assert sha(original_copy(p).read_bytes())==h['sha256']
 old_target=read(D/'review-target.json')
 for p,h in old_target['files'].items():
  b=(D/p).read_bytes();assert sha(b)==h['sha256']
 assert sha((D/'review-target.json').read_bytes())==read(D/'completion.json')['review_target_sha256']
 for letter in ['a','b']:
  receipt=read(D/f'reviews/{letter}/receipt.json');assert receipt.get('target_manifest',receipt.get('review_target'))['sha256']==read(D/'completion.json')['review_target_sha256']
 r=read(O/'results.json');out=[];nrows=nexp=nno=0
 for state in r['states']:
  name=state['label'].split('-')[0];base=read(D/f'native/{name}-default.json');act=read(D/f'native/activation-{name}.json')
  assert len(base['calls'])==len(act['path'])==1 and len(act['path'][0]['calls'])==1
  spec=base['calls'][0]['spec_and_options'];sq,ed,bd=map_spec(spec);x=list(map(Q,base['calls'][0]['observations'][0]['x'][:spec['n_cols']]))
  assert x==list(map(Q,act['path'][0]['calls'][0]['query']))
  assert {str(i):w for i,w in sq.items()}==state['squares'];assert [[i,j,w] for (i,j),w in ed.items()]==state['edges']
  rang=dict(bd)
  for i,w in sq.items():
   l,h=bd[i];rang[w]=(Q(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
  for (i,j),w in ed.items():
   prods=[l*h for l in bd[i] for h in bd[j]];rang[w]=(min(prods),max(prods))
  means={i:x[sq[i]]-x[i]**2 for i in sq};assert {str(i):str(a) for i,a in means.items()}==state['variances']
  expected=[]
  for i in sorted(sq):expected.append(('physical_unit',[i],[Q(1)]))
  for (i,j),w in sorted(ed.items()):
   a,b,d=means[i],x[w]-x[i]*x[j],means[j];wi,wj=[bd[k][1]-bd[k][0] for k in [i,j]]
   for sign in [-1,1]:expected.append(('normalized_pm',[i,j],[1/wi,sign/wj]))
   for family,aa,bb,dd,units in [('physical_rational',a,b,d,[1,1]),('normalized_rational',a/wi**2,b/wi/wj,d/wj**2,[wi,wj])]:
    v=proposal(aa,bb,dd);expected.append((family,[i,j],None if v is None else [v[k]/units[k] for k in range(2)]))
   raw=proposal(a,b,d,raw=True);expected.append(('physical_unscaled_pivot',[i,j],None if raw is None else list(raw)))
   v=proposal(a,b,d);expected.append(('physical_dyadic16',[i,j],None if v is None else [Q(round(65536*q),65536) for q in v]))
  assert len(expected)==len(state['attempts']);best={};families=Counter();exps=Counter();bits={}
  for (family,ids,v),row in zip(expected,state['attempts']):
   assert row['family']==family and row['ids']==ids
   if v is None:assert row['status']=='no_negative_pair_proposal';continue
   assert v==list(map(Q,row['v']));c=-sum(t*x[i] for i,t in zip(ids,v));assert c==Q(row['center'])
   co={}
   def add(k,a):co[k]=co.get(k,Q(0))+a
   for i,t in zip(ids,v):add(i,2*c*t);add(sq[i],t*t)
   if len(ids)==2:add(ed[tuple(ids)],2*v[0]*v[1])
   co={k:a for k,a in co.items() if a};rh=-c*c;mag=max([Q(1),abs(rh)]+[abs(a) for a in co.values()]);sc=Q(1)
   while sc<mag:sc*=2
   assert sc==Q(row['scale']);co={k:a/sc for k,a in co.items()};rh/=sc
   assert co=={int(k):Q(a) for k,a in row['exact_coeff'].items()} and rh==Q(row['exact_rhs'])
   final={int(k):Q(a) for k,a in row['coeff'].items()};assert final=={k:Q(float(a)) for k,a in co.items()}
   reserve=sum(min((final[k]-a)*rang[k][0],(final[k]-a)*rang[k][1]) for k,a in co.items())
   assert reserve==Q(row['reserve']);target=rh+reserve;fr=float(target)
   if Q(fr)>target:fr=math.nextafter(fr,-math.inf)
   rhs=Q(fr);assert rhs==Q(row['rhs']);gap=rhs-sum(final[k]*x[k] for k in final)
   exact_gap=rh-sum(a*x[k] for k,a in co.items());assert gap==Q(row['gap']) and exact_gap==Q(row['exact_gap'])
   status='exported' if gap>Q(1,10**9)*(1+abs(rhs)) else 'nonviolated' if exact_gap<=0 else 'insufficient_margin'
   assert status==row['status'];assert all(final.get(w,0)>=0 for w in sq.values())
   efficacy=gap*gap/sum(a*a for a in final.values()) if gap>0 else Q(0);assert efficacy==Q(row['efficacy2'])
   families[family]+=1;nrows+=1
   if status=='exported':
    nexp+=1;exps[family]+=1;best[family]=max(best.get(family,Q(0)),efficacy)
   else:nno+=1
   bits[family]=max(bits.get(family,0),max(max(a.numerator.bit_length(),a.denominator.bit_length()) for a in list(co.values())+list(final.values())))
  for family,summary in state['summary'].items():
   assert summary['attempts']==families[family] and summary['exports']==exps[family]
   assert summary['best_efficacy']==math.sqrt(float(best.get(family,0)))
  assert len(state['classify'])==len(ed)
  for c in state['classify']:
   i,j=c['ids'];a,b,d=means[i],x[ed[i,j]]-x[i]*x[j],means[j]
   assert [Q(c[k]) for k in ['a','b','d']]==[a,b,d] and Q(c['det'])==a*d-b*b
   v=c['oracle'];assert (v is not None)==negative(a,b,d)
   if v is not None:
    u,v=map(Q,v);assert a*u*u+2*b*u*v+d*v*v<0
  out.append({'label':state['label'],'squares':len(sq),'pairs':len(ed),'negative_diagonals':sum(a<0 for a in means.values()),'family_exports':dict(exps),'coefficient_bits':bits,'best_efficacy':{f:math.sqrt(float(v)) for f,v in best.items()}})
 for i,j in [(0,1),(2,3)]:
  a=dict(r['states'][i]);b=dict(r['states'][j]);a.pop('label');b.pop('label');assert a==b
 prior=read(O/'superseded/r1/results.json')
 for old_state,new_state in zip(prior['states'],r['states']):
  assert old_state['attempts']==[a for a in new_state['attempts'] if a['family']!='physical_unscaled_pivot']
  assert old_state['summary']=={k:v for k,v in new_state['summary'].items() if k!='physical_unscaled_pivot'}
 integer=read(O/'fixture-results.json')['integer_chords'];assert len(integer)==11
 for row in integer:
  name=row['name'];i=row['original'];spec=read(D/f'native/{name}-default.json')['calls'][0];ss=spec['spec_and_options'];xx=Q(spec['observations'][0]['x'][i]);assert ss['integrality'][i]==1
  k=xx.numerator//xx.denominator;theta=xx-k;assert k==row['floor'];extra=(2*k+1)*xx-k*(k+1)-xx**2;assert extra==Q(row['extra_raw_query_violation'])==theta*(1-theta) and 0<=extra<=Q(1,4)
 grid=0
 for ai,bi,di in product(range(-6,7),range(-9,10),range(-6,7)):
  a,b,d=Q(ai,3),Q(bi,4),Q(di,3);v=oracle(a,b,d);assert (v is not None)==negative(a,b,d)
  if v is not None:assert a*v[0]**2+2*b*v[0]*v[1]+d*v[1]**2<0
  grid+=1
 a,b,d=Q(1),Q(1,3),Q(1,9)-Q(1,2**100);v=proposal(a,b,d);dy=[Q(round(z*65536),65536) for z in v]
 assert a*dy[0]**2+2*b*dy[0]*dy[1]+d*dy[1]**2>=0
 report={'status':'PASS','target_sha256':H,'target_files':len(target_manifest['files']),'new_immutable_objects':len(m['objects']),'copied_original_inputs':len(m['inputs']),'prior_external_inputs':len(old['inputs']),'row_certificates':nrows,'exports':nexp,'nonexports':nno,'rational_matrix_cases':grid,'integer_chord_cases':len(integer),'initial_rows_preserved':True,'states':out,'unresolved_findings':[]}
 (W/'independent-results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='states'}))
if __name__=='__main__':main()
