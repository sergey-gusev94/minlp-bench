"""Exact, offline comparison of the complete sealed source and saved readback.
No solver imports or solves. --out must be new, allowing independent replay.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, hashlib, json, math, runpy, time
R=Path(__file__).resolve().parent
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/nonsteady-growth-chains')
def need(x,s):
    if not x:raise ValueError(s)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def enc(x):
    if isinstance(x,Q):return str(x)
    raise TypeError(type(x).__name__)
def dump(p,x):p.write_text(json.dumps(x,indent=2,default=enc)+'\n')
def forms(key):
    """Exact affine combination of var and var^r atoms in THIS source grammar."""
    tag=key[0]
    if tag=='var':return {('var',key[1]):Q(1)},Q(0)
    if tag=='pow':
        need(key[1][0]=='var','power base');return {('pow',key[1][1],Q(key[2])):Q(1)},Q(0)
    if tag=='const':return {},Q(key[1])
    need(tag=='sum','bounded canonical grammar '+str(tag));d={};c=Q(key[2])
    for coeff,child in key[1]:
        v,b=forms(child);c+=Q(coeff)*b
        for atom,a in v.items():d[atom]=d.get(atom,Q(0))+Q(coeff)*a
    return {k:v for k,v in d.items() if v},c
def compare(lo,hi,proposed):
    rows=[]
    for j,((pl,pu),l,u) in enumerate(zip(proposed,lo,hi)):
        pl,pu=Q(pl),Q(pu);l,u=Q(l),Q(u)
        rows.append(dict(index=j,native_lo=l,native_hi=u,projection_lo=pl,projection_hi=pu,lower_gain=pl-l,upper_gain=u-pu,lower_gain_relative_width=(pl-l)/(u-l) if u>l else Q(0),upper_gain_relative_width=(u-pu)/(u-l) if u>l else Q(0)))
    return rows
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False);start=time.perf_counter()
    auth=json.loads((R/'authentication.json').read_text())
    for e in auth['python_files']+[auth['native']]:need(sha(Path(e['path']))==e['sha256'],'frozen installed file '+e['path'])
    need(sha(T/'closure.json')==auth['theory_closure']['sha256'],'theory closure unchanged')
    for e in json.loads((R/'theory-inventory.json').read_text()):need(sha(Path(e['path']))==e['sha256'],'theory inventory '+e['path'])
    for name in ['imports-before.json','imports-after.json']:
        imp=json.loads((R/name).read_text());expected={e['path']:e['sha256'] for e in auth['python_files']+[auth['native']]}
        for e in imp['modules']:
            if e['module']=='discopt' or e['module'].startswith('discopt.'):
                need(e['path'] in expected and e['sha256']==expected[e['path']],'actual imported identity')
    frozen=runpy.run_path(str(T/'check_packet.py'));nl=frozen['NL']((R/'chakra.nl').read_bytes());data=frozen['audit_chakra'](nl)
    m=json.loads((R/'original-model.json').read_text());need(len(m['domains'])==62 and len(m['rows'])==41,'full dimensions');need(m['sense']=='ObjectiveSense.MINIMIZE','sense')
    need(m['builder_present'] is False and m['model_constraint_count']==41,'all rows materialized')
    mapping=[]
    for j,v in enumerate(m['domains']):
        l,u=nl.bounds[j];need(Q(v['lb'])==l and ((math.isinf(v['ub']) and u is None) or Q(v['ub'])==u),'original bound '+str(j));need(v['index']==j and v['type']=='VarType.CONTINUOUS','coordinate/type')
        mapping.append(dict(column=j,name=v['name'],role=('k' if j<21 else 'c' if j<41 else 'y'),stage=(j if j<21 else j-21 if j<41 else j-41)))
    for i,row in enumerate(m['rows']):
        need(row['source']==i and row['sense']=='==','row coordinate/sense');actual=forms(row['body'])
        expected=({('pow',i,Q(3,4)):-data['a'][i],('var',41+i):Q(1)},Q(0)) if i<=20 else ({('var',i-21):-data['delta'],('var',i-20):Q(1),('var',i):Q(1),('var',i+20):Q(-1)},Q(0))
        need(actual==expected,'whole row coefficients '+str(i))
    need(forms(m['objective'])==({('pow',21+t,data['utility_exponent']):-w for t,w in enumerate(data['weights'])},Q(0)),'all objective coefficients')
    h=json.loads((T/'checks/run-03/hulls.json').read_text());need(len(h['root_receipts'])==227,'all roots')
    for root in h['root_receipts']:
        coeff=list(map(Q,root['coeff']));l,u,s=Q(root['lo']),Q(root['hi']),Q(root['target'])
        need(l<=u and sum(c*l**j for j,c in enumerate(coeff))<=s<=sum(c*u**j for j,c in enumerate(coeff)),'exact bracket sign')
    for name in ['decoded-nl.json','hulls.json','exact-checks.json','baseline-observations.json']:
        need((R/'theory-replay'/name).read_bytes()==(T/'checks/run-03'/name).read_bytes(),'sealed theory replay '+name)
    proposed=h['state_outer']+h['control_outer']+h['production_outer'];exports=[]
    for j,(l,u) in enumerate(proposed):
        l,u=Q(l),Q(u);lf,uf=float(l),float(u)
        if Q(lf)>l:lf=math.nextafter(lf,-math.inf)
        if Q(uf)<u:uf=math.nextafter(uf,math.inf)
        need(Q(lf)<=l and Q(uf)>=u,'outward binary64 conversion');exports.append(dict(column=j,lower_hex=lf.hex(),upper_hex=uf.hex()))
    ev=[json.loads(s) for s in (R/'events.jsonl').read_text().splitlines()];comparisons={};snapshots=0
    for i,e in enumerate(ev):
        if 'model' in e:
            observed=e['model'];need(observed['rows']==m['rows'] and observed['objective']==m['objective'] and len(observed['domains'])==62,'observed transformed full source');snapshots+=1
            need([(v['name'],v['type']) for v in observed['domains']]==[(v['name'],v['type']) for v in m['domains']],'transformed coordinates')
        if e['function']=='run_root_presolve' and e['event']=='return':
            stats=e['result'][1];comparisons['presolve_repr']=compare(stats['bounds_lo'],stats['bounds_hi'],proposed)
        if e['function']=='solve_at_node' and e['event']=='call' and 'node_lb' in e:
            need(len(e['node_lb'])==62 and len(e['node_ub'])==62,'root coordinates');comparisons['lp_call_'+str(e['call'])]=compare(e['node_lb'],e['node_ub'],proposed)
    dump(a.out/'complete-source-map.json',dict(mapping=mapping,production_coefficients=data['a'],delta=data['delta'],weights=data['weights'],utility_exponent=data['utility_exponent'],canonical_source_checks='41 complete rows, objective, 62 original domains/types, initial/final production, all side channels via sealed NL reader',snapshots_same_complete_model=snapshots,transformed_model='No captured model-space lift or elimination: all 62 columns/41 rows retain identical coordinates and source coefficients. LP-internal auxiliary boxes were not captured.'))
    dump(a.out/'bound-comparisons.json',comparisons);dump(a.out/'outward-exports.json',exports)
    summary={}
    for key,rows in comparisons.items():
        groups={}
        for name,sl in [('capital',rows[:21]),('control',rows[21:41]),('production',rows[41:])]:
            groups[name]=dict(max_positive_lower_gain=float(max(Q(0),max(x['lower_gain'] for x in sl))),max_positive_upper_gain=float(max(Q(0),max(x['upper_gain'] for x in sl))),max_fraction_native_width=float(max(Q(0),max(max(x['lower_gain_relative_width'],x['upper_gain_relative_width']) for x in sl if x['native_hi']-x['native_lo']>Q(1,10**6)))),sides_gain_gt_1e_6=sum(x[s]>Q(1,10**6) for x in sl for s in ['lower_gain','upper_gain']))
        summary[key]=groups
    obs=json.loads((R/'observation.json').read_text());r=obs['result'];first=next(e for e in ev if e['function']=='solve_at_node' and e['event']=='return');x=first['result']['x']
    prod_res=[x[41+t]-float(data['a'][t])*x[t]**.75 for t in range(21)]
    balance_res=[x[t+1]+x[21+t]-float(data['delta'])*x[t]-x[41+t] for t in range(20)]
    dump(a.out/'summary.json',dict(bound_gain_summary=summary,source_map_PASS=True,root_brackets_exact=227,result={k:r[k] for k in ['status','termination','objective','bound','gap','root_bound','root_gap','root_time','wall_time','node_count','algorithm_route','bound_valid','gap_certified']},root_point_floating_residuals=dict(production=prod_res,balances=balance_res,max_abs_production=max(map(abs,prod_res)),max_abs_balance=max(map(abs,balance_res)),authority='diagnostic binary64 evaluation only; not an exact infeasibility or objective certificate'),incremental_native_delivery=False,performance_comparison=False,ready_for_code=False,checker_seconds=time.perf_counter()-start))
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
