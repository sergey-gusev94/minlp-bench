from pathlib import Path
from fractions import Fraction as Q
import collections,gzip,hashlib,json
R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/cheap-quadratic-followup'
def sha(b):return hashlib.sha256(b).hexdigest()
inv=json.loads((P/'copy-omission-manifest.json').read_bytes()); rows=inv['files']; actions=collections.Counter(); original={}
for r in rows:
 b=Path(r['source']).read_bytes();assert sha(b)==r['source_sha256'] and len(b)==r['source_bytes'];original[r['original_relative_path']]=r
 actions[r['action']]+=1
 if r['action']=='omit':continue
 z=(R/r['destination']).read_bytes();assert sha(z)==r['destination_sha256'] and len(z)==r['destination_bytes']
 d=gzip.decompress(z) if r.get('encoding')=='gzip' else z;assert d==b
T=json.loads((P/'review-target.json').read_bytes());assert len(T['files'])==621
for k,v in T['files'].items():
 r=original[k];assert v['sha256']==r['source_sha256'] and v['bytes']==r['source_bytes']
C=json.loads((P/'completion.json').read_bytes());assert sha((P/'review-target.json').read_bytes())==C['review_target_sha256']
for v in C['reviews']:
 b=(P/v['receipt']).read_bytes();assert sha(b)==v['receipt_sha256'];a=json.loads(b);assert a['verdict']=='PASS';assert C['review_target_sha256'] in b.decode()
results=json.loads((P/'results.json').read_bytes()); counts=collections.Counter(); saved=[]
for state in results['states']:
 name=state['label'].split('-')[0]
 source=Path(inv['source_root'])/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/improvement-investigation/native'/f'{name}-default.json'
 cap=json.loads(source.read_bytes());sp=cap['calls'][0]['spec_and_options'];x=list(map(Q,cap['calls'][0]['observations'][0]['x']));sq={int(i):w for i,w in state['squares'].items()};ed={(i,j):w for i,j,w in state['edges']};bounds={int(i):tuple(map(Q,z)) for i,z in state['bounds'].items()};ranges=dict(bounds)
 for i,w in sq.items():
  l,h=bounds[i];ranges[w]=(0 if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
 for (i,j),w in ed.items():
  v=[a*b for a in bounds[i] for b in bounds[j]];ranges[w]=(min(v),max(v))
 for cut in state['attempts']:
  ids=cut['ids'];v=list(map(Q,cut['v']));c=Q(cut['center']);sc=Q(cut['scale']);assert c==-sum(vv*x[i] for i,vv in zip(ids,v));co=collections.defaultdict(Q)
  for i,vv in zip(ids,v):co[i]+=2*c*vv/sc;co[sq[i]]+=vv*vv/sc
  if len(ids)==2:co[ed[tuple(sorted(ids))]]+=2*v[0]*v[1]/sc
  co={k:a for k,a in co.items() if a};assert co=={int(k):Q(z) for k,z in cut['exact_coeff'].items()};rhs=-c*c/sc
  cf={int(k):Q(z) for k,z in cut['coeff'].items()};rh=Q(cut['rhs']);assert set(co)==set(cf)
  err=sum(min((cf[k]-a)*ranges[k][0],(cf[k]-a)*ranges[k][1]) for k,a in co.items());assert rh<=rhs+err and err==Q(cut['reserve'])
  assert all(cf.get(sq[i],0)>=0 for i in ids)
  gap=rh-sum(a*x[k] for k,a in cf.items());assert gap==Q(cut['gap']);assert ((gap>Q(1,10**9)*(1+abs(rh)))==(cut['status']=='exported'))
  # Expansion at the source point equals the centered covariance quadratic.
  exact_gap=rhs-sum(a*x[k] for k,a in co.items());cov=sum(vv*vv*(x[sq[i]]-x[i]*x[i]) for i,vv in zip(ids,v))
  if len(ids)==2:cov+=2*v[0]*v[1]*(x[ed[tuple(sorted(ids))]]-x[ids[0]]*x[ids[1]])
  assert -exact_gap==cov/sc;counts[cut['status']]+=1
 saved.append({'label':state['label'],'attempts':len(state['attempts'])})
assert sum(counts.values())==322 and counts['exported']==264
out={'verdict':'PASS independent exact saved-row and publication binding checks','inventory':dict(actions),'review_target_files':len(T['files']),'review_target_sha256':C['review_target_sha256'],'certificates':sum(counts.values()),'row_status':dict(counts),'records':saved,'limits':'No solver/program/checker imports or runs; no source or shared changes; not an actual final report verdict or implementation release.'}
Path('/tmp/combined-actual-b-cheap-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
