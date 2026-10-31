"""Fresh additional report/table/provenance readback over A's independent output."""
import csv,hashlib,io,json,math,tarfile
from pathlib import Path
O=Path(__file__).resolve().parent
D=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-b4a481d9')
P=[json.loads(x) for x in (O/'all-pairs-independent.jsonl').read_text().splitlines()]
N=json.loads((O/'noise-recalculated.json').read_text())
S=json.loads((O/'summary-recalculated.json').read_text())
with tarfile.open(D/'intake.tar.gz') as t:A={m.name.removeprefix('intake/'):t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
J=lambda n:json.loads(A[n])
sha=lambda b:hashlib.sha256(b).hexdigest()
V=lambda x:'null' if x is None else str(x)
text=(D/'self-evidence.md').read_text(); checked=[]
for p in P:
    b,c=p['base'],p['cand'];n=p['name']
    if p['incumbent_change'] in (1,-1) or p['bound_change'] in (1,-1):
        line=f"| {n} | {V(b['objective'])} → {V(c['objective'])} | {V(p['incumbent_change'])} | {V(b['bound'])} → {V(c['bound'])} | {V(p['bound_change'])} | {p['both_limit']} |"
        assert line in text, ('quality readable row',n)
    if b['killed']:
        assert f"| {n} | {b['wall']} | {c['wall']} |" in text,('kill readable row',n)
    if p['base_class'] in ('wrong','error'):
        line=f"| {n} | {p['base_class']} | {V(b['status'])} | {V(b['objective'])} | {V(b['bound'])} | {V(b['nodes'])} | {b['rc']} / {b['killed']} |"
        assert line in text,('wrong/error readable row',n)
    if any(n in v['names'] for k,v in N.items() if k!='full'):
        line=f"| {n} | {p['base_class']}/{V(b['status'])} | {p['cand_class']}/{V(c['status'])} | {b['wall']}/{c['wall']} | {V(b['objective'])}/{V(c['objective'])} | {V(b['bound'])}/{V(c['bound'])} | {V(b['nodes'])}/{V(c['nodes'])} | {b['rc']},{b['killed']}/{c['rc']},{c['killed']} |"
        assert line in text,('cohort readable row',n)
for c,counts in S['classes'].items():assert f'| {c} | {counts[0]} | {counts[1]} |' in text
checked.append('Every readable author quality, kill, wrong/error, cohort and class table row reconciles with fresh independent pairs')
assert (D/'tables/instances-recalculated.csv').read_bytes()==A['artifact/instances.csv']==(O/'recalculated-instances.csv').read_bytes()
assert json.loads((D/'tables/csv-discrepancies.json').read_text())==[]
binding=J('tables/calculation-binding.json')
for name,meta in binding['input_files'].items():assert sha(A[name])==meta['sha256'] and len(A[name])==meta['bytes'],name
assert sha(A['calculate.py'])==binding['calculator_sha256']
windows=J('tables/execution-windows.json');native=J('artifact/run.json');github=J('github/run.json')
assert windows['jobs']==J('github/jobs.json') and windows['run_started_host_naive']==native['started'] and windows['run_finished_host_naive']==native['finished']
assert windows['github_run_created_UTC']==github['created_at'] and windows['github_run_updated_UTC']==github['updated_at'] and windows['per_arm_finish_exported'] is False
assert all(v['matches'] for v in J('tables/profile-checks.json').values())
for k,v in J('tables/profile-checks.json').items():
    if 'actual' in v:assert v['actual']==native[k]==v['expected']
checked.append('Author calculator hash/input bindings, empty discrepancy table, exact recalculated CSV, actual workflow/native execution windows and profile checks')
cohorts=J('inputs/cohorts.json');impact=J('inputs/source-impact-action-matrix.json');cohort_bindings={}
for key,cohort in cohorts.items():
    if key=='JC04-original':continue
    matches=[x for f in impact['features'] for x in f['cohort_inputs'] if x['sha256']==cohort['sha256']]
    assert matches and all(x['names']==cohort['names'] for x in matches),key
    prep=J('inputs/cohorts/'+key+'-preparation-ready.json')
    assert 'b4a481d944097755c652877421d4d40ba043f3fa' in json.dumps(prep),key
    if key=='reflection-rescue':assert prep['original_cohort']==cohort['names']
    if key=='grid-counts':assert prep['original_cohort']['sha256']==cohort['sha256']
    if key=='integer-energy':assert prep['declaration_sha256']==cohort['sha256'] and prep['cohort_count']==len(cohort['names'])
    if key=='integer-quadratic':assert prep['original_cohort_count']==len(cohort['names'])
    if key=='boolean-lowreach':assert prep['declaration_names']==len(cohort['names'])
    cohort_bindings[key]={'matching_impact_bindings':len(matches),'exact_names_hash_verified':True,'preparation_names_or_count_and_source_checked':True}
checked.append('Every six-port cohort declaration matches source-impact plan exact names/hash and source-bound preparation; separate JC04 original binding was verified in calculator')
assert max(P,key=lambda p:p['wall_delta'])['name']=='cvxnonsep_pcon40'
assert min(P,key=lambda p:p['wall_delta'])['name']=='pinene100'
old={(r['name'],r['arm']):r for r in [json.loads(x) for x in A['inputs/old-to-b4/results.jsonl'].splitlines()]}
for a in ('base','cand'):
    assert sorted(p['name'] for p in P if p[a]['killed'])==sorted(n for (n,oa),r in old.items() if oa=='cand' and r['killed'])
    for p in P:
        if p[a]['killed']:assert p[a]['rc']==-9 and all(p[a][k] is None for k in ['status','objective','bound','nodes']) and p[a].get('output_tail')
        if p[a+'_class'] in ('wrong','error'):assert all(p[a][k]==old[p['name'],'cand'][k] for k in ['status','objective','bound','nodes','rc','killed'])
        if p[a+'_class']=='error':
            tail=p[a]['output_tail']
            if p[a]['rc']==255:assert 'SCIP Error (-6): error in LP solver' in tail
            else:assert 'unsupported construct in AMPL .nl file' in tail
checked.append('Extreme uncapped costs, all kill identities/null/native tail contracts, all wrong/error nonclock tuples and unsupported/LPERROR diagnostics')
leaf=(D/'report-ready.tex').read_text()
labels={'full':'Full','boolean-lowreach':'Boolean','grid-counts':'Grid','binary-aliases':'Binary aliases','integer-quadratic':'Integer quadratic','integer-energy':'Integer energy','reflection-rescue':'Reflection','JC04-original':'JC04 original'}
for k,v in N.items():
    m=v['csv'];line=f"{labels[k]} & {m['instances']} & {m['common_finished']} & {m['ratio']:.9f} & {m['common_ratio']:.9f}"
    assert line in leaf,('leaf numeric row',k)
    precise=f"| {labels[k]} | {m['instances']} | {m['common_finished']} | {m['ratio']:.16g} | {m['common_ratio']:.16g} |"
    # The full row uses a capitalized label; values in the readable table retain exact author rounding.
    assert precise in text,('readable noise row',k)
checked.append('Every compact leaf and full readable noise table numeric row verified from new independent raw/CSV calculations')
result={'status':'PASS','complete':True,'checks':checked,'cohort_preparation_and_impact_bindings':cohort_bindings,'saved_programs_executed':False}
(O/'supplement-results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2))
