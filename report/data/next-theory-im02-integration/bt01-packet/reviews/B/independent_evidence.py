"""Read-only archived-data audit; no archived modules or solver imports/execution."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import json,hashlib,gzip,random,math
root=Path(__file__).resolve().parents[2]
e=root/'inputs/notes/research-20261003-adaptive-obbt/experiments';r=e/'runs/campaign-01'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((e/'frozen/manifest.json').read_text());c=json.loads((r/'campaign.json').read_text());summary=json.loads((r/'summary.json').read_text())
hashes=json.loads((r/'artifact_hashes.json').read_text())
assert len(hashes)==246
for rel,h in hashes.items():assert digest(r/rel)==h
models={v['name']:v for v in m['models']};assert len(models)==20
assert digest(e/'frozen/manifest.json')==c['manifest_sha256'];assert digest(r/'campaign.json')==summary['campaign_sha256']
assert digest(e/'frozen/models.py')==m['generation_sha256'];assert digest(e/'frozen/prepare.py')==m['preparation_sha256']
assert c['source_sha256']==summary['source_sha256']
for rel,h in c['source_sha256'].items():assert digest(r/'source'/rel)==h
for v in models.values():
    assert digest(e/'frozen'/v['model'])==v['model_sha256']
    if v['kind']=='public':assert hashlib.sha256(gzip.decompress((e/'frozen/osil'/f"{v['name']}.osil.gz").read_bytes())).hexdigest()==v['source_sha256']
expected=[]
for v in m['models']:
    for seed in m['seeds']:
        for arm in m['arms']:expected.append({**v,'seed':seed,'arm':arm,'time_limit':m['time_limit_seconds'],'key':f"{v['name']}__{arm}__{seed}"})
random.Random(m['task_order_seed']).shuffle(expected);assert expected==c['tasks']
assert {p.stem for p in (r/'raw').glob('*.json')}=={t['key'] for t in expected}
assert {p.stem for p in (r/'logs').glob('*.log')}=={t['key'] for t in expected}
totals=defaultdict(Counter);bad=[];npoints=0;configs=set()
for t in expected:
    v=json.loads((r/'raw'/f"{t['key']}.json").read_text());assert v['task']==t
    assert v['process_complete'] and v['process_exitcode']==0 and not v['hard_timeout'] and 'error' not in v
    out=v['outcome'];assert (out['name'],out['seed'],out['policy'])==(t['name'],t['seed'],t['arm'])
    log=(r/'logs'/f"{t['key']}.log").read_text();assert 'SCIP Status' in log
    if out['status']=='optimal':assert 'optimal solution found' in log
    else:assert out['status']=='timelimit' and 'time limit reached' in log
    configs.add(json.dumps(out['config'],sort_keys=True));q=totals[t['arm']];ob=out['obbt']
    q['records']+=1;q['solved']+=out['status']=='optimal';q['no_incumbent']+=out['solution'] is None
    q['process_seconds']+=v['process_wall_seconds'];q['call_seconds']+=v['call_wall_seconds']
    q['par2_sum']+=v['process_wall_seconds'] if out['status']=='optimal' and v['validation']['valid'] else 20
    for k in ['calls','lp_calls','lp_failures','screened','unsupported','time','tightened','nonroot_calls','incumbent_retriggers']:q[k]+=ob[k]
    q['errors']+=len(ob['errors'])
    for ev in ob['events']:q['stop_'+ev['stop']]+=1
    if out['solution'] is not None:
        npoints+=1;d=json.loads((e/'frozen'/t['model']).read_text());x=list(map(F,out['solution']))
        obj=F(d['c0'])+sum((F(a)*b for a,b in zip(d['c'],x)),F(0))+sum((F(a)*x[i]*x[j] for i,j,a in d['oq']),F(0));obj*=d['sense']
        assert obj==F(out['objective_exact']);assert float(obj)==out['objective']==v['validation']['objective_min'];assert v['validation']['valid']
        # Independent evaluation of declared numerical contract, with exact stored dyadics.
        violations=[];scaled=[]
        for i,xx in enumerate(x):
            lo,hi=map(float,(d['lb'][i],d['ub'][i]));vv=max(float(lo-xx),float(xx-hi),0);violations.append(vv);scaled.append(vv/(1+abs(float(xx))))
            if d['vtype'][i] in ['B','I']:scaled.append(abs(float(xx)-round(float(xx))))
        vals=[F(0)]*len(d['rlo']);sc=[F(1)]*len(vals)
        for rr,j,a in zip(d['A']['row'],d['A']['col'],d['A']['value']):vals[rr]+=F(a)*x[j];sc[rr]+=abs(F(a)*x[j])
        for rr,terms in d['rq'].items():
            rr=int(rr)
            for i,j,a in terms:vals[rr]+=F(a)*x[i]*x[j];sc[rr]+=abs(F(a)*x[i]*x[j])
        for i,z in enumerate(vals):
            lo,hi=map(float,(d['rlo'][i],d['rhi'][i]));vv=max(float(lo-z),float(z-hi),0)
            scale=max(float(sc[i]),abs(lo) if math.isfinite(lo) else 0,abs(hi) if math.isfinite(hi) else 0);scaled.append(vv/scale)
        if max(scaled,default=0)>1e-6:bad.append(t['key'])
assert npoints==117 and not bad and len(configs)==1
for arm,q in totals.items():
    ss=summary['strata']['all'][arm];assert q['records']==40 and q['solved']==ss['solved']==14 and q['no_incumbent']==ss['no_incumbent']==1
    assert q['lp_calls']==ss['total_obbt_calls'];assert math.isclose(q['process_seconds'],ss['total_process_seconds'],abs_tol=1e-9)
    assert math.isclose(q['par2_sum']/40,ss['mean_par2_seconds'],abs_tol=1e-12)
out={'status':'PASS','archive_hashes':len(hashes),'raw_log_task_bindings':120,'frozen_models':20,'compressed_original_source_bindings':12,'stored_exact_objectives_checked':npoints,'numerical_validation_refusals':bad,'identical_configs':len(configs),'recorded_scip':c['scip'],'recorded_pyscipopt':c['pyscipopt'],'AB5_executable_identity_established':False,'totals':dict(totals)}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
