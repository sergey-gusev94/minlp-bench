"""Independent review checks; writes only this reviewer directory; no solver imports."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import ast, csv, hashlib, importlib.util, json, math, random, statistics, subprocess

HERE = Path(__file__).resolve().parent
P = HERE.parent.parent
REPO = '/home/sgusev/repo/discopt-dev'
REPORT = '/home/sgusev/repo/minlp-bench'
COMMIT = '629bc42cfe805a7c4f88ff757c2cec02f1d243e2'
HEAD = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def obj(repo, commit, name):
    return subprocess.check_output(['git','-C',repo,'show',commit+':'+name])
def read(p): return json.loads(Path(p).read_text())

out = {'scope': 'Independent pure arithmetic and cached artifact review, not DATA acceptance or production qualification'}
m = read(P/'candidate-manifest.json')
assert sha(P/'candidate-manifest.json') == '5cc47f2bcb84fa014deb23bd9fa7e65f617be24ef1c6fb0e075dfb9379e5239d'
out['candidate_manifest_sha256']=sha(P/'candidate-manifest.json')
for name,h in m['files'].items(): assert sha(P/name)==h, name
out['candidate_bindings'] = len(m['files'])
for binding in ('source-authentication.json','source-context-authentication.json'):
    b = read(P/binding)
    for name,h in b['files'].items():
        assert hashlib.sha256(obj(REPO,HEAD,name)).hexdigest()==h==sha(P/'source'/name)
out['source_git_equalities'] = 8
bindings = read(P/'input-authentication.json')
for name,h in bindings['context_files'].items(): assert sha(name)==h,name
oldglobal = P.parent.parent/'scip/global-followup'
gm = read(oldglobal/'candidate-manifest.json')
for name,h in gm['files'].items(): assert sha(oldglobal/name)==h,name
for name,h in bindings['published_object_equality'].items():
    assert hashlib.sha256(obj(REPORT,COMMIT,'report/data/theory-development/jc03-scip-global-followup/'+name)).hexdigest()==h
for record in read(P/'envelope/published-authentication.json'):
    data=obj(REPORT,COMMIT,'report/data/theory-development/jc03-scip-global-followup/'+record['file'])
    assert hashlib.sha256(data).hexdigest()==record['sha256']==sha(P/'envelope'/record['local_path'])
out['accepted_theory_manifest_bindings'] = len(gm['files'])
out['context_bindings'] = len(bindings['context_files'])
out['published_prior_input_equalities'] = 8
sub=read(P/'envelope/subpacket-manifest.json')
for name,h in sub['files'].items(): assert sha(P/'envelope'/name)==h,name
for name,h in sub['external_independent_control_sha256'].items(): assert sha(name)==h,name

sys.path.insert(0,str(P/'envelope'))
import compare as c
c.dump=lambda *_: None  # authentication must never overwrite frozen artifacts
s,pt=c.authenticate()
out['capture_authentication']={'sha256':sha(c.OLD/'diagnostic-points/nvs13-default.json'),'structural_columns':len(pt),'full_observer_build_chain':'not independently available; conclusions conditional on saved point'}

# Exact optional patch identity, without applying anything to frozen source.
oldpath=P/'source/python/discopt/_relax/book_cuts.py'
before=oldpath.read_text(); after=(P/'admission/book_cuts_proposed.py').read_text()
added='        # The current admission needs a center and four distinct square-bearing\n        # leaves, with one BLF descriptor for each center-leaf edge.\n        if len(spec["term_out"]) < 5 or len(spec["blf_w"]) < 4:\n            return None\n'
assert after.replace(added,'',1)==before
spec=importlib.util.spec_from_file_location('review_guard',P/'admission/book_cuts_proposed.py')
new=importlib.util.module_from_spec(spec);spec.loader.exec_module(new)
# Execute only pure test fixture definitions and the synthetic-layout function.
ns={}
class Arrays:
    array=staticmethod(lambda x,dtype=None:list(x))
    ones=staticmethod(lambda n,dtype=None:[1]*n)
ns['np']=Arrays
t=ast.parse((P/'source/python/tests/test_book_cuts.py').read_text())
nodes=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='spec_and_maps']
exec(compile(ast.Module(body=nodes,type_ignores=[]),'fixture','exec'),ns)
t=ast.parse((P/'admission/check_guard.py').read_text())
nodes=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='impossible']
exec(compile(ast.Module(body=nodes,type_ignores=[]),'synthetic','exec'),ns)
counts=[]
for nt,ne in ((4,4),(5,3),(1,0)):
    ss=ns['impossible'](32,nt,ne); cc=[]
    for module in (c.book,new):
        original=module._q; count=[0]
        def observe(x): count[0]+=1;return original(x)
        module._q=observe
        try: assert module.make_separator(ss) is None
        finally: module._q=original
        cc.append(count[0])
    assert cc==[64,0];counts.append(cc)
for small in ({'n_orig':33,'n_cols':33},{'n_orig':5,'n_cols':1025}):
    assert c.book.make_separator(small) is None and new.make_separator(small) is None
source_seconds=c.book.MAX_SECONDS
c.book.MAX_SECONDS=new.MAX_SECONDS=30
f=c.book.make_separator(s); g=new.make_separator(s)
assert f is not None and g is not None
oldrows=f(pt);newrows=g(pt)
assert oldrows==newrows and len(oldrows)==8 and f(pt)==[] and g(pt)==[]
c.book.MAX_SECONDS=source_seconds
out['guard']={'synthetic_conversion_counts':counts,'existing_size_refusals':2,'admitted_rows_identical':8,'single_callback_lifetime':True,'exact_replacement_only':True}

# Independent active-pattern oracle: enumerate all 16 clipping patterns and
# admit each stationary point only when it satisfies that pattern's signs.
rng=random.Random(830041)
def reference(hub,roles,lits,assignment):
    lines=[(e*lits[k][0],f*lits[k][1]-e*lits[k][0],d*lits[k][2]) for (d,e,f),k in zip(roles,assignment)]
    candidates={F(0),F(1)}
    for a,b,D in lines:
        if b and 0<=-a/b<=1: candidates.add(-a/b)
    for active in product((False,True),repeat=4):
        z0,z1,z2=hub
        for on,(a,b,D) in zip(active,lines):
            if on:z0-=a*a/D;z1-=2*a*b/D;z2-=b*b/D
        if z2>0:
            x=-z1/(2*z2)
            if 0<x<1 and all((a+b*x<=0) if on else (a+b*x>=0) for on,(a,b,D) in zip(active,lines)):
                candidates.add(x)
    def value(x): return hub[0]+hub[1]*x+hub[2]*x*x-sum(min(F(0),a+b*x)**2/D for a,b,D in lines)
    x=min(candidates,key=lambda v:(value(v),v))
    gam=tuple(max(F(0),-a-b*x)/D for a,b,D in lines)
    return value(x),(1-x,x,gam)
for _ in range(400):
    roles=tuple((F(rng.randrange(1,8),7),F(rng.randrange(-9,10),5),F(rng.randrange(-9,10),5)) for _ in range(4))
    ls=[(F(rng.randrange(-9,10),7),F(rng.randrange(-9,10),7),F(rng.randrange(1,10),7)) for _ in range(3)]
    ass=tuple(rng.randrange(3) for _ in range(4));hub=tuple(F(rng.randrange(-20,21),9) for _ in range(3))
    value,scales=reference(hub,roles,ls,ass)
    got=c.book._reprice(hub,roles,ls,ass)
    assert got==(scales if value<0 else None)
out['independent_active_pattern_fixed_repricing_cases']=400
out['targeted_complete_checks']=c.targeted_checks()

sampled=c.run('sampled',s,pt,256,30)
envelope=c.run('envelope',s,pt,256,30)
complete=c.run('envelope',s,pt,1024,30)
for rawgot in (sampled,envelope,complete):
    got=json.loads(json.dumps(rawgot))  # JSON artifacts represent tuples as lists
    expected=({'sampled':read(P/'envelope/comparison.json')['results'][0],
               'envelope':read(P/'envelope/comparison.json')['results'][1]}[got['method']]
              if got['caps']['fixed_repricings']==256 else read(P/'envelope/complete-positive-three-form.json'))
    for name in ('status','families_started','fixed_repricings','exported_distinct_before_8_row_cap','best_hub_sum_value','records','retained'):
        assert got[name]==expected[name],name
    out.setdefault('replayed_positive_policies',[]).append({k:got[k] for k in ('method','status','families_started','fixed_repricings','exported_distinct_before_8_row_cap','best_hub_sum_value')})
assert {tuple(r[0])+tuple(r[1])+(r[2],) for r in oldrows}=={tuple(r['export'][0])+tuple(r['export'][1])+(r['export'][2],) for r in sampled['retained']}
primary=c.primary_exceptional(s,pt)
positive=c.primary_exceptional(s,pt,True)
assert json.loads(json.dumps(primary))==read(P/'envelope/primary-complete-family.json')['records']
assert json.loads(json.dumps(positive))==read(P/'envelope/first-negative-positive.json')['records']
oldbands=c.book.BANDS
c.book.BANDS=((1,2,3,4),(1,2,4,5),(1,2,4,6),(1,3,4,6))
try:
    fourth=[]
    for method,expected in zip(('sampled','envelope'),read(P/'envelope/four-form-extension.json')['results']):
        got=json.loads(json.dumps(c.run(method,s,pt,1024,30)))
        for k in ('status','families_started','fixed_repricings','exported_distinct_before_8_row_cap','best_hub_sum_value','records','retained'):
            assert got[k]==expected[k],k
        fourth.append({k:got[k] for k in ('method','status','families_started','fixed_repricings','exported_distinct_before_8_row_cap')})
    out['fourth_form_replay']=fourth
finally:c.book.BANDS=oldbands

# Independent scalar tangent and directed coefficient reserve, using only
# source squares and graph box ranges. Do not execute the author's writer.
ctx=c.adapter(s,pt);lo,hi,sq,ed,ranges,*_=ctx
scalar=[]
for i,col in sq.items():
    t=pt[i];row={col:F(1),i:-2*t,-1:t*t}
    ex=c.book._export(row,pt,ranges,set(sq.values())) if pt[col]-t*t<0 else None
    if ex is not None:
        score=c.independent_export_check(row,ex,pt,ranges,set(sq.values()))
        scalar.append({'original':i,'reserve':str(score),'reserve_float':float(score),'export':ex})
assert [r['reserve_float'] for r in scalar]==[r['relative_reserve_float'] for r in read(P/'improvement-review/simple-results.json')['rows'] if r['exported']]
out['independent_scalar_control']=scalar
out['query_scores']=[max(r['score_float'] for r in sampled['retained']),max(r['score_float'] or 0 for r in primary),max(r['reserve_float'] for r in scalar)]
chart=read(P/'query-reserve-data.json')
assert [v for _,v in chart['values']]==out['query_scores']
assert out['query_scores']==sorted(out['query_scores'])

# Exact graph checks corroborate the accepted copositive proof and rounding;
# square signs, not an observed finite slack bound, extend them to square rays.
rows={}
for r in complete['records']+primary:
    if r.get('exported'):
        ex=r['export'];rows[(tuple(ex[0]),tuple(ex[1]),ex[2])]=ex
for r in scalar:
    ex=r['export'];rows[(tuple(ex[0]),tuple(ex[1]),ex[2])]=ex
for ex in rows.values():
    cols,coefs,rhs=ex
    assert all(a<=0 for k,a in zip(cols,coefs) if k in sq.values())
    for x in product(*[(lo[i],hi[i]) for i in range(s['n_orig'])]):
        z=list(x)+[F(0)]*(s['n_cols']-s['n_orig'])
        for i,col in sq.items():z[col]=x[i]*x[i]
        for (i,j),col in ed.items():z[col]=x[i]*x[j]
        assert sum(F(a)*z[k] for k,a in zip(cols,coefs))<=F(rhs)
out['directed_binary64_graph_corner_rows']=len(rows)
out['graph_corners_each']=32
# A pre-existing exceptional-conversion limitation: no row escapes, but this
# helper raises an OverflowError rather than its documented graceful refusal.
R=F(10)**308
try:
    c.book._export({2:F(1),0:F(-6),-1:F(9)},[F(3),F(0),F(0)],{0:(-R,R),2:(F(0),R*R)},{2})
except OverflowError as e:
    out['preexisting_extreme_export_conversion']={'observed_exception':type(e).__name__,'message':str(e),'invalid_row_exported':False,'native_producer_or_default_route_exposure':'not established; no solver run','disposition':'nonblocking for research deferral; not a production robustness qualification'}
else:raise AssertionError('extreme export behavior changed')

# Independently recompute the research phase data, avoiding author entrypoints.
phase=read(P/'phases/results.json')
for name,h in phase['additional_input_sha256'].items():assert sha(name)==h,name
for item in phase['authenticated_artifacts'].values():
    assert sha(item['path'])==item['sha256'] and Path(item['path']).stat().st_size==item['bytes']
paths={k:Path(v['path']) for k,v in phase['authenticated_artifacts'].items()}
run=read(paths['run.json']);origin=read(P/'phases/origin40616068911/run.json')
for name in ('run.json','instances.csv'):
    assert obj(REPORT,COMMIT,'report/data/discopt-count-frontier/40616068911/'+name)==(P/'phases/origin40616068911'/name).read_bytes()
for name in ('bench.py','solvers/build_discopt.sh','solvers/discopt_worker.py'):
    assert obj(REPORT,run['bench_commit'],name)==(P/'phases/harness'/name).read_bytes()
cr={r['instance']:r for r in csv.DictReader(paths['instances.csv'].open())}
oc={r['instance']:r for r in csv.DictReader((P/'phases/origin40616068911/instances.csv').open())}
assert set(cr)==set(oc) and len(cr)==1609
fields=[k for k in next(iter(cr.values())) if k.startswith('base_')]
assert all(cr[n][k]==oc[n][k] for n in cr for k in fields)
for k in phase['reuse_checks']['same_profile_fields']:assert run[k]==origin[k]
assert origin['base_reused_from'] is None
assert run['base_reused_from']=={'run':origin['dir'],'measured':origin['finished']}
raw=[json.loads(v) for v in paths['results.jsonl'].read_text().splitlines()]
paired={}
for r in raw:
    n,a=r['name'],r['arm'];assert a not in paired.setdefault(n,{})
    paired[n][a]=r
    for k in ('status','objective','bound','nodes'):
        actual=cr[n][a+'_'+k]
        assert (actual=='' if r[k] is None else actual==r[k] if k=='status' else float(actual)==r[k])
    assert float(cr[n][a+'_time'])==round(r['wall'],2)
assert len(raw)==3218 and len(paired)==1609 and all(set(p)=={'base','cand'} for p in paired.values())
timed=lambda r:all(k in r and isinstance(r[k],(float,int)) and math.isfinite(r[k]) for k in ('wall','load_time','solver_time'))
value=lambda r,k:r['wall']-r['load_time']-r['solver_time'] if k=='residual' else r[k]
names=[n for n,p in paired.items() if all(timed(r) for r in p.values())]
for k in ('wall','load_time','solver_time','residual'):
    ds=[value(paired[n]['cand'],k)-value(paired[n]['base'],k) for n in names]
    expected=phase['groups']['all_timed_pairs']['deltas_cand_minus_base_s'][k]
    assert math.isclose(math.fsum(ds),expected['sum'],abs_tol=1e-10)
    assert statistics.median(ds)==expected['median']
assert len(names)==1606
group_predicates={
    'both_protocol_finished':lambda n,p:all(cr[n][a+'_class'] in ('solved','unverified') for a in ('base','cand')),
    'both_optimal_wall_under_2s':lambda n,p:all(p[a]['status']=='optimal' and p[a]['wall']<2 for a in ('base','cand')),
    'identical_status_objective_bound_nodes':lambda n,p:all(p['base'][k]==p['cand'][k] for k in ('status','objective','bound','nodes')),
}
for group,predicate in group_predicates.items():
    subset=[n for n in names if predicate(n,paired[n])]
    assert len(subset)==phase['groups'][group]['n']
    for k in ('wall','load_time','solver_time','residual'):
        ds=[value(paired[n]['cand'],k)-value(paired[n]['base'],k) for n in subset]
        expected=phase['groups'][group]['deltas_cand_minus_base_s'][k]
        assert math.isclose(math.fsum(ds),expected['sum'],abs_tol=1e-10)
        assert statistics.median(ds)==expected['median']
for arm in ('base','cand'):
    assert math.fsum(r['wall'] for r in raw if r['arm']==arm)==phase['by_arm'][arm]['all_wall_sum_s']
out['phase_checks']={'raw_records':len(raw),'complete_pairs':len(paired),'both_inner_timers':len(names),'origin_base_csv_equalities':1609,'origin_published_equalities':2,'harness_published_equalities':3,'status':'PRELIMINARY only'}
# Recalculate the stated protocol summaries directly from rounded CSV. This
# checks reported numbers without accepting correctness attribution or DATA.
finished=lambda row,arm:row[arm+'_class'] in ('solved','unverified')
sgm=lambda arm,records:math.expm1(math.fsum(math.log1p(float(r[arm+'_time']) if finished(r,arm) else 60) for r in records)/len(records))
allrecords=list(cr.values());both=[r for r in allrecords if finished(r,'base') and finished(r,'cand')]
ratios=[sgm('cand',allrecords)/sgm('base',allrecords),sgm('cand',both)/sgm('base',both)]
assert math.isclose(ratios[0],1.0206397933,abs_tol=1e-10)
assert math.isclose(ratios[1],1.0682210379,abs_tol=1e-10)
gains=[r['instance'] for r in allrecords if finished(r,'cand') and not finished(r,'base')]
losses=[r['instance'] for r in allrecords if finished(r,'base') and not finished(r,'cand')]
assert gains==[] and sorted(losses)==['cvxnonsep_psig20','squfl020-150']
out['preliminary_csv_summary']={'finished':[sum(finished(r,a) for r in allrecords) for a in ('base','cand')],'full_sgm_ratio':ratios[0],'both_finished_sgm_ratio':ratios[1],'gains':gains,'losses':losses,'DATA_acceptance':False}
assert not any(name=='discopt' or name.startswith('discopt.') for name in sys.modules)
out['actual_solver_imports']=False
overflow=json.loads(subprocess.check_output([sys.executable,'-B',str(P/'numerical-limit/check_overflow.py')],text=True))
assert overflow==read(P/'numerical-limit/result.json')
out['final_documented_numerical_limit_reproduced']=overflow
for name,h in m['files'].items():assert sha(P/name)==h,name
out['frozen_bindings_preserved_after_checks']=len(m['files'])
(HERE/'checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('targeted_complete_checks','independent_scalar_control')},indent=2))
