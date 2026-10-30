"""Supplemental independent arithmetic over the accepted frozen observation."""
from pathlib import Path
import csv, hashlib, json, math
P=Path(__file__).resolve().parents[3]
def check(v,msg):
    if not v: raise ValueError(msg)
root=P/'inputs/official-data/a/frozen'
rows=list(csv.DictReader((root/'instances.csv').open()))
raw=[json.loads(line) for line in (root/'results.jsonl').read_text().splitlines()]
check(len(rows)==1609 and len({r['instance'] for r in rows})==1609,'CSV universe')
by={(r['name'],r['arm']):r for r in raw}
check(len(by)==len(raw)==3218,'raw unique pairs')
finishes={arm:set() for arm in ('base','cand')}; times={arm:[] for arm in finishes}
for r in rows:
    for arm in finishes:
        rr=by[r['instance'],arm]
        check(r[arm+'_status']==(rr['status'] or ''),'raw status')
        for field in ('objective','bound','nodes'):
            actual=rr[field]; stored=r[arm+'_'+field]
            check((actual is None and stored=='') or (actual is not None and float(stored)==actual),'raw numeric join')
        if r[arm+'_class'] in ('solved','unverified'): finishes[arm].add(r['instance'])
        times[arm].append(float(r[arm+'_time']) if r['instance'] in finishes[arm] else 60.)
sgm={a:math.expm1(sum(math.log1p(v) for v in ts)/len(ts)) for a,ts in times.items()}
check([len(finishes[a]) for a in finishes]==[609,607],'finish counts')
check(not finishes['cand']-finishes['base'] and finishes['base']-finishes['cand']=={'cvxnonsep_psig20','squfl020-150'},'gain/loss identity')
check(abs(sgm['cand']/sgm['base']-1.0202233204092568)<1e-14,'full CSV ratio')
check(all(r['cpu'] is None for r in raw),'CPU observation absent')
check([sum(r['killed'] for r in raw if r['arm']==arm) for arm in finishes]==[4,4],'kills')
check((root/'results.jsonl').read_bytes()==(P/'inputs/official-data/b/frozen/results.jsonl').read_bytes(),'two frozen original identities')
target=[r for r in raw if r['name']=='crossdock_15x7']
check([r['objective'] for r in target]==[14861.,14861.],'target incumbent')
check([r['bound'] for r in target]==[13019.91907183856,13091.999999986907],'target bounds')
print(json.dumps({'status':'PASS','records':3218,'CSV_names':1609,'finished':[609,607],'gains':0,'losses':sorted(finishes['base']-finishes['cand']),'CSV_SGM':sgm,'CSV_ratio':sgm['cand']/sgm['base'],'killed':[4,4],'CPU_all_null':True,'target':target,'limits':'Uses the authenticated CSV classes; does not requalify the full reference classifier, official reviews, or any server causal claim.'},indent=2))
