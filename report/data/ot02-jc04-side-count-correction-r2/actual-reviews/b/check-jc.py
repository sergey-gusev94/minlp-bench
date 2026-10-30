from pathlib import Path
from fractions import Fraction as F
import json,collections,itertools,re,math
B=Path(__file__).parent;load=lambda p:json.loads(p.read_bytes());hx=lambda x:F.from_float(float.fromhex(x));threshold=F.from_float(0.0001)
counts={};vertices={};fixed={};allout=[]
for post in [False,True]:
 root=B/'recovered'/('post/P' if post else 'JC04');data=load(root/'results.json');sm=load(root/'source-map.json')
 maps={(0,int(k)):v for k,v in sm['triples'].items()} if post else {(x['checkpoint'],x['root']):x for x in sm['maps']}
 stats=collections.Counter();vtotal=0;neg=collections.Counter();significant=collections.Counter();own=collections.Counter();negroots=collections.defaultdict(list)
 for rec in data:
  cp=0 if post else rec['checkpoint'];m=maps[cp,rec['root']];cols=list(map(str,m['columns']));vals=list(map(F,m['query'] if post else m['stored_values']));boxes={k:list(map(F,v)) for k,v in m['boxes'].items()} if post else {k:list(map(F,v)) for k,v in zip(cols,m['physical_boxes'])}
  a,b=map(F,m['scalar_box']) if post else boxes[cols[0]];mean,v,t=vals
  lower=t-a*v;upper=b*v-t;side=rec['side'];h,k,l=(mean-a,v-a*mean,t-a*v) if side=='A' else (b-mean,b*mean-v,b*v-t)
  assert list(map(F,rec['matrix']))==[h,k,l]
  assert rec['same_triple_fixed_satisfied' if post else 'same_triple_both_fixed_satisfied']==(lower>=0 and upper>=0)
  key=(cp,rec['method'],rec['status']);stats[key]+=1
  final=rec.get('C' if post else 'final_coefficients_hex')
  if not final:
   if 'PSD' in rec['status']:assert h>=0 and l>=0 and h*l>=k*k
   else:assert 'pivot' in rec['status'].lower()
   continue
  if rec['method']=='old':u,w=map(F,rec['direction'])
  else:u,w=-F(rec['center']),F(1)
  sq=[u*u,2*u*w,w*w];fac=[-a,F(1)] if side=='A' else [b,F(-1)];poly=[F(0)]*4
  for i,x in enumerate(sq):
   for j,y in enumerate(fac):poly[i+j]+=x*y
  assert list(map(F,rec['polynomial']))==poly
  accum=collections.defaultdict(F)
  for col,x in zip(cols,poly[1:]):accum[col]-=x
  accum={k:v for k,v in accum.items() if v};scale=max(map(abs,accum.values()));exact={k:v/scale for k,v in accum.items()};rhs=poly[0]/scale
  assert {k:F(v) for k,v in rec['exact' if post else 'exact_scaled_coefficients'].items()}==exact
  assert F(rec['exact_rhs' if post else 'exact_scaled_rhs'])==rhs
  C={k:hx(v) for k,v in final.items()};rhsout=hx(rec['B' if post else 'final_rhs_hex']);err={k:C[k]-exact[k] for k in exact};E=sum(max(err[k]*boxes[k][0],err[k]*boxes[k][1]) for k in exact)
  assert E==F(rec['E' if post else 'compensation']);assert rhsout>=rhs+E
  for x in itertools.product(*[boxes[k] for k in exact]):assert sum(err[k]*z for k,z in zip(exact,x))<=E;vtotal+=1
  valmap=dict(zip(cols,vals));violation=sum(C[k]*valmap[k] for k in C)-rhsout;n2=sum(x*x for x in C.values());assert violation==F(rec['violation']) and n2==F(rec['norm2'])
  lo,hi=map(F,rec['efficacy' if post else 'efficacy_enclosure']);assert lo<=hi
  # Rational squaring compares every signed enclosure with the exact radical quotient.
  if violation>=0:assert lo<=0 or lo*lo*n2<=violation*violation;assert hi>=0 and hi*hi*n2>=violation*violation
  else:assert lo<0 and lo*lo*n2>=violation*violation;assert hi>=0 or hi*hi*n2<=violation*violation
  sig=lo>threshold;assert sig==('SIGNIFICANT'==rec['status'] if post else rec['significant'])
  if sig:significant[cp,rec['method']]+=1
  if sig and lower>=0 and upper>=0:own[cp,rec['method']]+=1
  if rec['method']=='fixed' and (lower if side=='A' else upper)<0:neg[cp,side]+=1;negroots[str(cp)+side].append(rec['root'])
  allout.append({'post':post,'checkpoint':cp,'root':rec['root'],'side':side,'method':rec['method'],'significant':sig,'violation':str(violation),'support_error':str(E)})
 counts[str(post)]={'cases':len(data),'exports':sum(1 for x in allout if x['post']==post),'statuses':{str(k):v for k,v in stats.items()},'significant':{str(k):v for k,v in significant.items()},'same_triple_significant':{str(k):v for k,v in own.items()},'negative_fixed':{str(k):v for k,v in neg.items()},'negative_fixed_roots':negroots};vertices[str(post)]=vtotal
 assert len(data)==(780 if post else 1560)
# Independent fixed-slack recount using direct current LP column primals from both raw observer streams.
recounts=[]
for run in ['observer1','observer2']:
 text=(B/'recovered/post/P/native'/run/'observer.txt').read_text();active={int(k):hx(v) for k,v in re.findall(r'^ACTIVE id=(\d+) value=(\S+)',text,re.M)};rs=[]
 for rid,m in sm['triples'].items():
  mean,v,t=[active[c] for c in m['columns']];a,b=map(F,m['scalar_box']);rs += [{'root':int(rid),'side':'A','slack':str(t-a*v)},{'root':int(rid),'side':'B','slack':str(b*v-t)}]
 neg=[r for r in rs if F(r['slack'])<0];assert collections.Counter(r['side'] for r in neg)=={'A':12,'B':29};recounts.append({'run':run,'all156':rs})
(B/'jc-results.json').write_text(json.dumps({'populations':counts,'vertices':vertices,'recounts':recounts,'exports':allout},indent=2)+'\n');print('PASS',counts.keys(),vertices)
