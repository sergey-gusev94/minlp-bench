"""Saved-source audit regression cases; none is a native feature regression."""
from pathlib import Path
import copy,json,math
from audit_source import audit,D,P
raw=json.loads((D/'raw/original.json').read_text());m=json.loads((D/'role-proposal.json').read_text())
base=audit(raw,m);results=[]
def case(name,r,q,accept):
 try:audit(r,q);ok=True
 except (AssertionError,ValueError,KeyError):ok=False
 assert ok==accept,(name,ok,accept)
 results.append({'name':name,'expected':'accept' if accept else 'refuse','pass':True})
# Delete each necessary witness independently, without trusting the proposal's row ids.
for i,kind in base['witness_rows'].items():
 r=copy.deepcopy(raw);del r['rows'][int(i)];case('missing '+kind+' '+i,r,m,False)
for name,mutate in [
 ('objective offset',lambda r:r.__setitem__('offset','0x1p+0')),
 ('objective sense',lambda r:r.__setitem__('sense',-1)),
 ('objective coefficient',lambda r:r['vars'][m['objective']].__setitem__('obj','-0x1.0000000000001p+0')),
 ('negative physical domain',lambda r:r['vars'][next(iter(m['k'].values()))].__setitem__('lb','-0x1p+0')),
 ('nonfinite domain',lambda r:r['vars'][next(iter(m['k'].values()))].__setitem__('lb','nan')),
 ('nonintegral selector',lambda r:r['vars'][int(next(iter(next(iter(m['type_selectors'].values())))))].__setitem__('type',3)),
]:
 r=copy.deepcopy(raw);mutate(r);case(name,r,m,False)
for name,mutate in [
 ('cycle',lambda q:q['predecessor_types'].__setitem__('270','270')),
 ('wrong K',lambda q:q.__setitem__('K',str(math.nextafter(float(q['K'].split('/')[0])/float(q['K'].split('/')[1]),math.inf)))),
 ('wrong weight',lambda q:q['V'].__setitem__('0','1')),
 ('negative G',lambda q:q['G'].__setitem__(next(iter(q['G'])),'-1')),
 ('physical alias',lambda q:q['phi'].__setitem__(next(iter(q['phi'])),next(iter(q['k'].values()))))
]:
 q=copy.deepcopy(m);mutate(q);case(name,raw,q,False)
r=copy.deepcopy(raw);r['rows'].reverse();case('row reversal',r,m,True)
r=copy.deepcopy(raw)
for i,v in enumerate(r['vars']):v['name']='renamed_'+str(i)
case('renamed',r,m,True)
r=copy.deepcopy(raw);r['rows'].append(copy.deepcopy(r['rows'][base['extra_rows'][0]]));case('harmless extra row',r,m,True)
# A native syntax/finite-input gate cannot distinguish a required eigen equality
# from the same expression with a wrong finite equality side.
r=copy.deepcopy(raw);eigen=next(int(i) for i,k in base['witness_rows'].items() if k=='eigen');r['rows'][eigen]['lb']=r['rows'][eigen]['ub']='0x1p+0'
case('finite wrong eigen side (syntax insufficient)',r,m,False)
(P/'audit-tests.json').write_text(json.dumps({'scope':'offline exact audit only; not production safety qualification','cases':results,'total':len(results)},indent=2)+'\n')
print('PASS',len(results),'offline exact audit cases; no native source admission')
