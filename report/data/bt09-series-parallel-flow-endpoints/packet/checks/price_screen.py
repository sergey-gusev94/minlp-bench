"""New exact check of T6 on the new bounded fixtures and their LP vertices."""
from exact_profiles import Q,rat,vertices,replay
from pathlib import Path
import json
p=Path(__file__).resolve().parent;models=json.loads((p/'fixtures.json').read_text());tests=0;cuts=0
for raw in models:
 if not raw['arcs']:continue
 for sign in [-1,0,1]:
  pi={v:Q(sign*(i+1),3) for i,v in enumerate(raw['vertices'])}
  rr={a['id']:rat(a['cost'])-pi[a['tail']]+pi[a['head']] for a in raw['arcs']}
  beta=rat(raw['c0'])+sum(pi[v]*rat(raw['balance'][v]) for v in pi)+sum(min(rr[a['id']]*rat(a['lo']),rr[a['id']]*rat(a['hi'])) for a in raw['arcs'])
  for flow in vertices(raw):
   cost=rat(raw['c0'])+sum(rat(a['cost'])*x for a,x in zip(raw['arcs'],flow));assert cost>=beta
   for a,x in zip(raw['arcs'],flow):
    r=rr[a['id']];mn=min(r*rat(a['lo']),r*rat(a['hi']));assert cost>=beta+r*x-mn
    for U in [cost,cost+Q(1,7)]:
     if r>0:assert x<=rat(a['lo'])+(U-beta)/r
     elif r<0:assert x>=rat(a['hi'])+(U-beta)/r
     cuts+=1
    tests+=1
(p/'price-results.json').write_text(json.dumps({'status':'PASS','conditional_price_inequalities':tests,'cutoff_implications':cuts,'limits':'five new nonempty fixture models, three rational price vectors, original LP vertices; no native run'},indent=2)+'\n')
print('PASS',tests,'price inequalities;',cuts,'cutoff implications')
