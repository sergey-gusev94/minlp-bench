"""Independent retained-data audit. No solver, remote access or live harness import."""
from pathlib import Path
from collections import Counter
import ast, csv, hashlib, json, math, subprocess

OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
REPO=Path('/home/sgusev/repo/minlp-bench')
DATA=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-resource-band/40616061160')
RAW=Path('/home/sgusev/work/minlp-campaign/downloads/40616061160/bench-40616061160/results.jsonl')
REF=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
H='255831890a6a446257916e8f9e2df039976a9456'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(RAW)=='a75c6b8765a005dce627d205a8edc8c2ae776d22972a4cbc1cd2d199bdff23c5'
assert sha(DATA/'run.json')=='bbba9f21e9839248d696f2e1d79078df18855fb1fdc0ee9c02ad8434015e90a6'
source=subprocess.check_output(['git','show',H+':bench.py'],cwd=REPO,text=True)
(OUT/'measured-bench.py').write_text(source)
nodes=[]
for n in ast.parse(source).body:
    if isinstance(n,ast.FunctionDef) and n.name in {'fnum','tol','classify','gap','compare'}: nodes.append(n)
    elif isinstance(n,ast.Assign):
        names={x.id for t in n.targets for x in ast.walk(t) if isinstance(x,ast.Name)}
        if names & {'ATOL','RTOL','FINISHED'}:nodes.append(n)
ns={'math':math}
exec(compile(ast.Module(body=nodes,type_ignores=[]),H+':pure-audit-functions','exec'),ns)
fnum,tol,classify,gap,compare=[ns[k] for k in ('fnum','tol','classify','gap','compare')]
checksums=subprocess.check_output(['git','show',H+':data/minlplib.sha256'],cwd=REPO,text=True)
assert [x.split()[0] for x in checksums.splitlines() if x.split()[-1].endswith('instancedata.csv')]==[sha(REF)]
full=subprocess.check_output(['git','show',H+':sets/full.txt'],cwd=REPO,text=True)
(OUT/'measured-full.txt').write_text(full)
expected=[s.strip() for s in full.splitlines() if s.strip() and not s.strip().startswith('#')]
refs={r['name']:r for r in csv.DictReader(REF.open(),delimiter=';')}
meta=json.loads((DATA/'run.json').read_text())
assert meta['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert meta['arms']['cand']['sha']=='5b026aa999f5fec5029928487342f79e13831bbc'
assert meta['arms']['base']['opts']=={} and meta['arms']['cand']['opts']=={'presolving/resourceband/enabled':'TRUE'}
assert (meta['solver'],meta['set'],meta['time_limit'],meta['memory_mb'],meta['workers'],meta['cpus'])==('scip','full',60,16000,24,None)
assert meta['base_reused_from'] is None and meta['bench_commit']==H
assert meta['results_recipe']=='ec76801e5129'
rows=[json.loads(x) for x in RAW.read_text().splitlines()]
raw={};lines={}
for i,r in enumerate(rows,1):
    k=(r['name'],r['arm']);assert k not in raw;raw[k]=r;lines[k]=i
    assert 'cpu' in r and r['cpu'] is None
assert len(rows)==len(raw)==3218 and len(expected)==len(set(expected))==1609
assert set(raw)=={(n,a) for n in expected for a in ('base','cand')}
cs={r['instance']:r for r in csv.DictReader((DATA/'instances.csv').open())};assert set(cs)==set(expected)
summary=json.loads((DATA/'summary.json').read_text());classes={};counts={a:Counter() for a in ('base','cand')}

def signed(n,v):
    v=fnum(v);return None if v is None else (-v if refs[n].get('objsense')=='max' else v)
def detail(n):
    return {'name':n,'reference':{k:refs[n].get(k) for k in ('objsense','primalbound','dualbound')},'csv':cs[n],
            'raw':{a:raw[n,a] for a in ('base','cand')},'raw_lines':{a:lines[n,a] for a in ('base','cand')}}
wrong=[];errors=[];process=[];inversions=[];severe=[];gains=[];losses=[]
for n in expected:
    for a in ('base','cand'):
        r=raw[n,a];c=classify(r,refs[n]);classes[n,a]=c;counts[a][c]+=1
        assert c==cs[n][a+'_class'] and (r.get('status') or '')==cs[n][a+'_status']
        for k in ('objective','bound','nodes'):assert fnum(r.get(k))==fnum(cs[n][a+'_'+k]),(n,a,k)
        assert round(r['wall'],2)==float(cs[n][a+'_time'])
        assert fnum(cs[n]['ref_primal'])==fnum(refs[n].get('primalbound'))
        assert fnum(cs[n]['ref_dual'])==fnum(refs[n].get('dualbound'))
        o,b=signed(n,r.get('objective')),signed(n,r.get('bound'))
        if o is not None and b is not None and b>o:inversions.append({'name':n,'arm':a,'difference':b-o,'tolerance':tol(o),'within_tolerance':b<=o+tol(o),'raw_line':lines[n,a]})
        if r.get('rc')!=0 or r.get('killed') or r.get('status') in (None,'error'):
            process.append({'name':n,'arm':a,'class':c,'rc':r.get('rc'),'killed':r.get('killed'),'status':r.get('status'),
                'wall':r['wall'],'solver_time':r.get('solver_time'),'raw_line':lines[n,a],
                'diagnostics':[s for s in r.get('output_tail','').splitlines() if 'ERROR:' in s or 'SCIP Error' in s]})
    b,c=raw[n,'base'],raw[n,'cand']
    if c['wall']>2*b['wall'] and c['wall']-b['wall']>5:severe.append(detail(n))
    if classes[n,'base'] not in ns['FINISHED'] and classes[n,'cand'] in ns['FINISHED']:gains.append(n)
    if classes[n,'base'] in ns['FINISHED'] and classes[n,'cand'] not in ns['FINISHED']:losses.append(n)
    if 'wrong' in (classes[n,'base'],classes[n,'cand']):
        d=detail(n);d['minimization_sense_checks']={}
        for a in ('base','cand'):
            r=raw[n,a];o,b=signed(n,r.get('objective')),signed(n,r.get('bound'));p,q=signed(n,refs[n].get('primalbound')),signed(n,refs[n].get('dualbound'))
            d['minimization_sense_checks'][a]={'bound_minus_reference_primal':None if b is None or p is None else b-p,
              'primal_tolerance':None if p is None else tol(p),'reference_dual_minus_objective':None if q is None or o is None else q-o,
              'dual_tolerance':None if q is None else tol(q),'optimal_objective_minus_reference_primal':None if o is None or p is None else o-p}
        wrong.append(d)
    if 'error' in (classes[n,'base'],classes[n,'cand']):errors.append(detail(n))
assert sorted(gains)==sorted(summary['gained']) and sorted(losses)==sorted(summary['lost'])
for c,pair in summary['classes'].items():assert pair==[counts[a][c] for a in ('base','cand')]
assert summary['killed']==[sum(bool(raw[n,a].get('killed')) for n in expected) for a in ('base','cand')]
lim=[n for n in sorted(expected) if classes[n,'base']==classes[n,'cand']=='limit']
qualityrows=[]
for n in lim:
    o={a:signed(n,raw[n,a].get('objective')) for a in ('base','cand')};b={a:signed(n,raw[n,a].get('bound')) for a in ('base','cand')}
    ic=compare(o['base'],o['cand']) if any(x is not None for x in o.values()) else None
    bc=compare(-b['base'] if b['base'] is not None else None,-b['cand'] if b['cand'] is not None else None) if any(x is not None for x in b.values()) else None
    qualityrows.append({'name':n,'sense':refs[n]['objsense'],'objective':o,'bound':b,'incumbent_comparison':ic,'bound_comparison':bc,
       'incumbent_disappears':o['base'] is not None and o['cand'] is None,'incumbent_appears':o['base'] is None and o['cand'] is not None,
       'final_gap':{a:gap(o[a],b[a]) for a in ('base','cand')},'raw_lines':{a:lines[n,a] for a in ('base','cand')}})
def changes(k):
    c=Counter(r[k] for r in qualityrows);return {'better':c[1],'worse':c[-1],'same':c[0],'missing':c[None]}
mean=lambda x:sum(x)/len(x) if x else None
known=[n for n in lim if signed(n,refs[n].get('primalbound')) is not None]
quality={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(signed(n,raw[n,a].get('objective')) is not None for n in lim)for a in ('base','cand')],
 'final_gap':[mean([gap(signed(n,raw[n,a].get('objective')),signed(n,raw[n,a].get('bound')))for n in lim])for a in ('base','cand')],
 'primal_gap':[mean([gap(signed(n,raw[n,a].get('objective')),signed(n,refs[n].get('primalbound')))for n in known])for a in ('base','cand')],
 'dual_gap':[mean([gap(signed(n,raw[n,a].get('bound')),signed(n,refs[n].get('primalbound')))for n in known])for a in ('base','cand')],
 'incumbent_change':changes('incumbent_comparison'),'bound_change':changes('bound_comparison')}
assert quality==summary['limits'],(quality,summary['limits'])
assert (ROOT/'affected.txt').read_bytes()==b''
# Summary SGM uses unrounded raw wall times for finished solves; other classes count as60.
def sgm(a,names):return math.exp(sum(math.log((raw[n,a]['wall'] if classes[n,a] in ns['FINISHED'] else 60)+1)for n in names)/len(names))-1
assert all(math.isclose(sgm(a,sorted(expected)),summary['sgm'][i],abs_tol=1e-12)for i,a in enumerate(('base','cand')))
processdiff=[]
for n in expected:
    keys=('status','rc','killed');b={k:raw[n,'base'].get(k) for k in keys};c={k:raw[n,'cand'].get(k)for k in keys}
    if b!=c:processdiff.append({'name':n,'base':b,'cand':c})
inputs=[RAW,REF,DATA/'run.json',DATA/'summary.json',DATA/'instances.csv',DATA/'report.md',ROOT/'affected.txt',OUT/'measured-bench.py',OUT/'measured-full.txt',ROOT/'decision-prebinding-sol-p32-5b026aa9/prebinding.json',ROOT/'decision-prebinding-sol-p32-profile24-40616061160/override.json']
result={'run_id':40616061160,'candidate':meta['arms']['cand']['sha'],'measured_harness':H,'records':len(raw),'instances':len(expected),
 'all_raw_classes_status_values_rounded_wall_times_and_reference_fields_match_csv':True,'all_cpu_keys_explicit_null':True,'classes':{a:dict(v)for a,v in counts.items()},
 'comparison_base':{'arm':'base in this same run','base_reused_from':None,'workers':24,'cpus':None,'harness':H,'recipe':meta['results_recipe'],'host':meta['host'],'base_commit':meta['arms']['base']['sha'],'normal_first_profile_both_arms_measured':True,'historical_noise_only':40077599340,'no_historical_raw_base_substitution':True},
 'cohort':{'count':0,'unchanged':True,'no_sgm':True,'no_inactivity_inference':True},'gains':[detail(n)for n in gains],'losses':[detail(n)for n in losses],
 'actual_wall_severe_slowdowns':severe,'wrong_instances':wrong,'error_instances':errors,'process_events':process,'process_field_differences':processdiff,
 'strict_primal_dual_inversions':inversions,'paired_limit_quality':quality,'paired_limit_rows':qualityrows,
 'all_adverse_incumbents':[r for r in qualityrows if r['incumbent_comparison']==-1],
 'all_adverse_bounds':[r for r in qualityrows if r['bound_comparison']==-1],
 'incumbent_disappearances':[r['name']for r in qualityrows if r['incumbent_disappears']],
 'input_sha256':{str(p):sha(p)for p in inputs},'run_metadata':meta,'judgment':'No recommendation; root owns metrics, CSV/meta, freeze and final judgment.'}
(OUT/'raw-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k]for k in ('records','instances','classes','process_field_differences','paired_limit_quality','incumbent_disappearances')},indent=2))
print('wrong', [d['name']for d in wrong]);print('errors',[d['name']for d in errors]);print('gains',gains,'losses',losses,'actual-wall severe',[d['name']for d in severe]);print('adverse incumbents',[r['name']for r in result['all_adverse_incumbents']]);print('adverse bounds',len(result['all_adverse_bounds']));print('strict inversions',len(inversions),'process events',len(process))
