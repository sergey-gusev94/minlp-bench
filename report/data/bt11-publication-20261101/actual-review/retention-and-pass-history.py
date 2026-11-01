from reader import *
import re
hits=[]
for p in sorted(P.glob('*.json')):
 d=read(p,'parent root receipts/incident discovery only');s=d.decode()
 if 'yield' in s.lower() or 'PR36' in s or 'pull/36' in s:hits.append({'path':str(p),'text':s})
put('PR36-and-yield-history-discovery.json',hits)
print('HITS',[(x['path'],x['text'][:1800]) for x in hits])
# Authenticate original full05 streams and after-pass labels by retained input states.
states=[]
for i in [1,2,3]:
 d=P/f'final-main-build-05/pass-{i:02d}';v=js(d/'retained-input-state.json');checks=[]
 if i>1:
  prev=P/f'final-main-build-05/pass-{i-1:02d}'
  for rel,h in v.items():
   raw=read(prev/rel,'actual prior pass output bound to next pass initial input');checks.append({'path':rel,'expected':h,'actual':hashlib.sha256(raw).hexdigest(),'match':hashlib.sha256(raw).hexdigest()==h})
 states.append({'pass':i,'retained_input_count':len(v),'exact_prior_aux_bindings':checks,'all_match':all(x['match'] for x in checks)})
put('three-pass-aux-input-chain.json',states)
print('AUXCHAIN',[(x['pass'],x['retained_input_count'],x['all_match']) for x in states])
