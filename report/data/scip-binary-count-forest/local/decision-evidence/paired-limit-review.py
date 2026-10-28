"""Read-only paired-limit review of completed binary-count-forest decision artifacts; stdlib only."""
from pathlib import Path
from decimal import Decimal, InvalidOperation
import csv, hashlib, json, math
C = Path('/home/sgusev/work/minlp-campaign')
F = C/'binary-count-forest/scip'
D = C/'downloads/40596222927/bench-40596222927'
R = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-binary-count-forest/40596222927')
P = {'raw':D/'results.jsonl','csv':R/'instances.csv','summary':R/'summary.json','run':R/'run.json',
     'reference':Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),'affected':F/'affected.txt','script':Path(__file__)}
ref = {x['name']:x for x in csv.DictReader(P['reference'].open(),delimiter=';')}
rows = {x['instance']:x for x in csv.DictReader(P['csv'].open())}
raw = {(x['name'],x['arm']):x for x in map(json.loads,P['raw'].read_text().splitlines())}
run = json.loads(P['run'].read_text())
assert run['arms']['cand']['sha']=='2cf0392d952bf755dcb2b094d632c8e49599138f'
assert run['solver']=='scip' and run['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert len(rows)==1609 and len(raw)==3218
Dcm = Decimal

def val(x):
    if x in ('',None):return None
    try:y=Dcm(str(x))
    except InvalidOperation:return None
    return y if y.is_finite() else None

def eps(x):return Dcm('0.000001')+Dcm('0.0001')*max(Dcm(1),abs(x))

def compare(b,c):
    if b is None or c is None:return (b is None)-(c is None)
    return 1 if c<b-eps(b) else -1 if c>b+eps(b) else 0

def gap(a,b):
    if a is None or b is None:return Dcm(1)
    if abs(a-b)<=eps(b):return Dcm(0)
    if a*b<0:return Dcm(1)
    return abs(a-b)/max(abs(a),abs(b))

def label(x):return {1:'better',0:'same',-1:'worse'}[x]

def summarize(names):
    ss=[evidence[n] for n in names]
    def mean(k,a):
        xs=[v[k][a] for v in ss if v[k][a] is not None]
        return sum(xs)/len(xs) if xs else None
    changes={k:{x:sum(z[k]==x for z in ss) for x in ['better','worse','same','missing']} for k in ['incumbent_change','bound_change']}
    return {'instances':len(ss),'with_reference':sum(x['has_reference'] for x in ss),
        'incumbents':[sum(x['values'][a]['objective'] is not None for x in ss) for a in ['base','cand']],
        'final_gap':[mean('final_gap',a) for a in ['base','cand']],
        'primal_gap':[mean('primal_gap',a) for a in ['base','cand']],
        'dual_gap':[mean('dual_gap',a) for a in ['base','cand']],**changes}

affected=set(P['affected'].read_text().split())
names=sorted(n for n,x in rows.items() if x['base_class']=='limit' and x['cand_class']=='limit')
evidence={}
for n in names:
    sign=-1 if ref[n]['objsense']=='max' else 1
    transform=lambda x:None if val(x) is None else sign*val(x)
    v={a:{k:transform(raw[n,a][k]) for k in ['objective','bound']} for a in ['base','cand']}
    pref=transform(ref[n]['primalbound'])
    bc,cc=v['base']['objective'],v['cand']['objective'];bb,cb=v['base']['bound'],v['cand']['bound']
    e={'instance':n,'affected':n in affected,'sense':ref[n]['objsense'],'has_reference':pref is not None,
       'reference_bounds':{'primal':ref[n]['primalbound'],'dual':ref[n]['dualbound']},
       'values':{a:{k:float(v[a][k]) if v[a][k] is not None else None for k in v[a]} for a in v},
       'raw_values':{a:{k:raw[n,a][k] for k in ['objective','bound','status','wall','nodes','killed','rc']} for a in v},
       'incumbent_change':'missing' if bc is None and cc is None else label(compare(bc,cc)),
       'bound_change':'missing' if bb is None and cb is None else label(compare(-bb if bb is not None else None,-cb if cb is not None else None)),
       'final_gap':{a:float(gap(v[a]['objective'],v[a]['bound'])) for a in v},
       'primal_gap':{a:float(gap(v[a]['objective'],pref)) if pref is not None else None for a in v},
       'dual_gap':{a:float(gap(v[a]['bound'],pref)) if pref is not None else None for a in v}}
    for a in ['base','cand']:
        assert abs(float(rows[n][a+'_gap'])-e['final_gap'][a]) <= 0.500000001e-6,(n,a,rows[n][a+'_gap'],e['final_gap'][a])
    e['final_gap_delta']=e['final_gap']['cand']-e['final_gap']['base']
    evidence[n]=e
summary=summarize(names)
artifact=json.loads(P['summary'].read_text())['limits']
assert summary['instances']==artifact['instances']
for k in ['with_reference','incumbents','incumbent_change','bound_change']:assert summary[k]==artifact[k],(k,summary[k],artifact[k])
for k in ['final_gap','primal_gap','dual_gap']:
    for a,b in zip(summary[k],artifact[k]):assert a==b or abs(a-b)<1e-12,(k,a,b)
result={'scope':'Paired limit quality only, read-only retained raw/scalar artifacts; no harness/report code imports, tests, solves, source or state changes.',
 'run':'40596222927','candidate':run['arms']['cand']['sha'],
 'input_sha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in P.items()},
 'summary':summary,'affected':summarize([n for n in names if n in affected]),'outside_affected':summarize([n for n in names if n not in affected]),
 'summary_artifact_mismatches':[],
 'largest_final_gap_worsenings':sorted(evidence.values(),key=lambda x:(-x['final_gap_delta'],x['instance']))[:20],
 'largest_final_gap_improvements':sorted(evidence.values(),key=lambda x:(x['final_gap_delta'],x['instance']))[:20],
 'changed_incumbents':[evidence[n] for n in names if evidence[n]['incumbent_change'] in ['better','worse']],
 'changed_bounds':[evidence[n] for n in names if evidence[n]['bound_change'] in ['better','worse']],
 'all_rows':evidence,
 'limits':'Paired quality counts do not alter classifications or timing scores. Gap-to-reference is a distance, not proof shortfall. Single executions do not identify feature-specific cause of every quality change.'}
(F/'paired-limit-review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'summary':summary,'affected':result['affected'],'outside_affected':result['outside_affected']},indent=2))
