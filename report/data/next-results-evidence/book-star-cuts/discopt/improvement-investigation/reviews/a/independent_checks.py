"""Reviewer-owned checks. Only pure modules and immutable source objects are used."""
import ast
import csv
import hashlib
import importlib.util
import itertools
import json
import math
import random
import statistics
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
P = HERE.parent.parent
D = P.parent / 'release-87540072'
REPORT = '629bc42cfe805a7c4f88ff757c2cec02f1d243e2'
HEAD = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def obj(repo, commit, path):
    return subprocess.check_output(['git', '-C', repo, 'show', commit + ':' + path])
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m
out = {}
manifest = json.loads((P/'candidate-manifest.json').read_text())
assert sha(P/'candidate-manifest.json') == '5cc47f2bcb84fa014deb23bd9fa7e65f617be24ef1c6fb0e075dfb9379e5239d'
assert len(manifest['files']) == 60
for name, expected in manifest['files'].items(): assert sha(P/name) == expected, name
assert obj('/home/sgusev/repo/minlp-bench',REPORT,'PROTOCOL.md') == (P/'PROTOCOL.md').read_bytes()
for name in ('source-authentication.json','source-context-authentication.json'):
    auth=json.loads((P/name).read_text())
    for rel,h in auth['files'].items():
        raw=obj('/home/sgusev/repo/discopt-dev',HEAD,rel)
        assert hashlib.sha256(raw).hexdigest()==h and raw==(P/'source'/rel).read_bytes()
for rec in json.loads((P/'envelope/published-authentication.json').read_text()):
    raw=obj('/home/sgusev/repo/minlp-bench',REPORT,'report/data/theory-development/jc03-scip-global-followup/'+rec['file'])
    assert raw==(P/'envelope'/rec['local_path']).read_bytes()
global_packet=P.parent.parent/'scip/global-followup'
gm=json.loads((global_packet/'candidate-manifest.json').read_text())
for rel,h in gm['files'].items(): assert sha(global_packet/rel)==h
for rel in ('run.json','instances.csv'):
    assert obj('/home/sgusev/repo/minlp-bench',REPORT,'report/data/discopt-count-frontier/40616068911/'+rel)==(P/'phases/origin40616068911'/rel).read_bytes()
out['bindings']={'candidate_files':60,'frozen_discopt_files':8,'accepted_prior_files':len(gm['files']),'published_envelope_copies':8,'protocol':'published629bc42 exact'}

capture_path=D/'diagnostic-points/nvs13-default.json'
capture=json.loads(capture_path.read_text());call=capture['calls'][0]
s=call['spec_and_options'];obs=call['observations'][0]
point=list(map(Q,obs['x'][:s['n_cols']]))
assert len(capture['calls'])==1 and len(call['observations'])==1
assert sha(capture_path)=='c3c145b63e38e5e11f65840992856000f901a39e125170354751f8e658b23399'
assert obs['id']==1 and obs['status']=='optimal'
assert s['cut_rounds_root']==30 and s['n_cols']==20 and s['n_orig']==5
assert len(obs['x'])==154 and (obs['m'],obs['n'])==(65,85)
assert capture['kwargs']=={'deterministic':True,'max_nodes':1,'threads':1,'time_limit':600}
assert capture['env']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'} and 'book_cut_callback' not in s
auth=json.loads((D/'source-audit/baseline-source-binding.json').read_text())
for rel in ['python/discopt/solver.py','python/discopt/_relax/spatial_producer.py','crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-python/src/spatial_bindings.rs']:
    assert hashlib.sha256(obj('/home/sgusev/repo/discopt-dev',BASE,rel)).hexdigest()==auth['critical_source_sha256'][rel]
for file,h in capture['files'].items():
    if file.endswith('solver.py'): assert h==auth['critical_source_sha256']['python/discopt/solver.py']
    if file.endswith('spatial_producer.py'): assert h==auth['critical_source_sha256']['python/discopt/_relax/spatial_producer.py']
tree=ast.parse((P/'source/python/tests/test_book_cuts.py').read_text())
fixture=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='POINT' for t in n.targets))
assert fixture==obs['x'][:20]
for n in ('nvs13-default.json','nvs17-default.json'):
    other=json.loads((D/'source-audit'/n).read_text())
    assert all('x' not in o for c in other['calls'] for o in c['observations'])
assert sha(Path('/home/sgusev/minlp-bench-data/minlplib/nl/nvs13.nl'))==capture['nl_sha256']
out['query']={'point_and_record_checks':'PASS','observer_build_chain':'incomplete; conditional saved-point arithmetic only','nvs17_primal_available':False}

book=load('review_frozen_book',P/'source/python/discopt/_relax/book_cuts.py')
new=load('review_proposed_book',P/'admission/book_cuts_proposed.py')
original=(P/'source/python/discopt/_relax/book_cuts.py').read_text()
proposed=(P/'admission/book_cuts_proposed.py').read_text()
addition='        # The current admission needs a center and four distinct square-bearing\n        # leaves, with one BLF descriptor for each center-leaf edge.\n        if len(spec["term_out"]) < 5 or len(spec["blf_w"]) < 4:\n            return None\n'
assert proposed.replace(addition,'',1)==original
for n in (5,12,32):
    for nt,ne in ((0,0),(4,4),(5,3),(4,3)):
        z={'n_orig':n,'n_cols':n+nt+ne,'global_lo':[0.]*(n+nt+ne),'global_hi':[10.]*(n+nt+ne),'integrality':[0]*(n+nt+ne),
           'term_kind':[1]*nt,'term_i':list(range(nt)),'term_out':list(range(n,n+nt)),'term_p':[2]*nt,
           'blf_w':list(range(n+nt,n+nt+ne)),'blf_a_ptr':list(range(ne+1)),'blf_b_ptr':list(range(ne+1)),
           'blf_a_cols':[0]*ne,'blf_b_cols':list(range(1,ne+1)), 'blf_a_coeffs':[1]*ne,'blf_b_coeffs':[1]*ne,'blf_a_const':[0]*ne,'blf_b_const':[0]*ne}
        assert book.make_separator(z) is None and new.make_separator(z) is None
for z in ({'n_orig':4,'n_cols':4},{'n_orig':33,'n_cols':33},{'n_orig':5,'n_cols':1025}):
    assert book.make_separator(z) is None and new.make_separator(z) is None
book.MAX_SECONDS=new.MAX_SECONDS=30
oldrows=book.make_separator(s)(list(map(float,point)))
assert len(oldrows)==8 and oldrows==new.make_separator(s)(list(map(float,point)))
out['guard']={'pure_impossible_specs':12,'dimension_cap_short_circuits':3,'admitted_rows_identical':8,'only_change':'necessary descriptor count guard'}

# An independently coded fixed-assignment oracle, with every rational knot and
# every convex cell vertex examined. It is used below against both algorithms.
def fixed(form,q,assignment):
    rr=Q(1) if q.constant else 1-2*q.p+q.u;rs=q.p if q.constant else q.p-q.u
    base=[form.a*rr,-2*form.a*rr+2*form.b*rs,form.a*rr-2*form.b*rs+form.c*q.u]
    knots={Q(0),Q(1)};lines=[]
    for (d,e,f),lit in zip(form.roles,assignment):
        if lit is None: lines.append(None); continue
        assert lit.Q>0
        v=e*lit.A; w=f*lit.V-v; den=d*lit.Q;lines.append((v,w,den))
        if w and 0<-v/w<1:knots.add(-v/w)
    candidates=set(knots);ordered=sorted(knots)
    for l,r in zip(ordered,ordered[1:]):
        poly=base.copy()
        for z in lines:
            if z is not None:
                v,w,den=z
                if v+w*(l+r)/2<0:
                    poly=[poly[0]-v*v/den,poly[1]-2*v*w/den,poly[2]-w*w/den]
        if poly[2]>0 and l< -poly[1]/(2*poly[2])<r:candidates.add(-poly[1]/(2*poly[2]))
    def val(x):return base[0]+base[1]*x+base[2]*x*x-sum(min(0,v+w*x)**2/den for v,w,den in (z for z in lines if z is not None))
    x=min(candidates,key=lambda x:(val(x),x))
    return val(x),x,tuple(Q(0) if z is None else max(Q(0),-z[0]-z[1]*x)/z[2] for z in lines)

sys.path.insert(0,str(P/'envelope'))
dg=load('diagnostic',P/'envelope/diagnostic.py')
# compare's import has declarations only, and functions selected here never write.
c=load('review_compare',P/'envelope/compare.py')
rng=random.Random(471639)
global_cases=0;assignments=0
for constant,flip in itertools.product((False,True),repeat=2):
    for bands in book.BANDS:
        for rep in range(2):
            q=dg.Query(Q(rng.randrange(1,7),8),Q(rng.randrange(1,7),8),tuple((Q(rng.randrange(1,7),8),Q(1),Q(rng.randrange(0,7),8)) for _ in range(2)),constant)
            q=q.center_flip() if flip else q
            form=dg.Book(*book._form(bands)[0],book._form(bands)[1]);ls=q.literals(True)
            assert all(l.Q>0 for l in ls)
            exhaustive=min(fixed(form,q,a)[0] for a in itertools.product([None]+ls,repeat=4))
            winners=c.winners(form.roles,ls)
            selected=min(fixed(form,q,a)[0] for a in winners)
            assert selected==exhaustive
            cut=dg.separate(form,q,True,False)
            assert (cut is not None)==(exhaustive<0)
            if cut is not None:
                m,x,g=fixed(form,q,cut.assignments)
                assert m<0
            global_cases+=1;assignments+=625
out['independent_envelope_global_minimum']={'cases':global_cases,'exhaustive_assignments':assignments,'both_hubs_center_leaf_reflections':True,'repeated_roles':True}

# Explicit exceptional-square and cost refusal tests at the pure boundary.
exceptional=0
for constant,flip in itertools.product((False,True),repeat=2):
    form=dg.Book(*book._form(book.BANDS[0])[0],book._form(book.BANDS[0])[1])
    for leaf in ((Q(0),Q(-1,10),Q(0)),(Q(1,2),Q(0),Q(0))):
        q=dg.Query(Q(1,2),Q(1,4),(leaf,),constant)
        q=q.center_flip() if flip else q
        cut=dg.separate(form,q,True,False)
        assert cut is not None
        val=dg.scaled_evaluation(form,q,cut.alpha,cut.beta,cut.assignments,cut.gammas)
        assert val<0 and all(v>=0 for v in (cut.alpha,cut.beta,*cut.gammas))
        assert all(v>=0 for k,v in cut.row(form).items() if k=='u' or k.startswith('Q'))
        exceptional+=1
refusals=0
q=dg.Query(Q(1,2),Q(1,3),((Q(1,3),Q(1,4),Q(1,5)),))
for budget in (dg.Budget(seconds=-1),dg.Budget(checkpoints=0),dg.Budget(bits=1)):
    dg.BUDGET=budget
    try: dg.separate(form,q,True,True)
    except dg.Limit: refusals+=1
    else: raise AssertionError('unobserved envelope refusal')
    finally: dg.BUDGET=None
for target in (dg.Query(0,0,((0,0,0),)*129),dg.Query(Q(1,1<<4097),0,((0,0,0),))):
    try: dg.separate(form,target)
    except dg.Limit: refusals+=1
    else: raise AssertionError('unobserved input refusal')
assert book.make_separator(s,deadline=0)(list(map(float,point)))==[]
out['exceptional_and_caps']={'negative_or_zero_square_cases':exceptional,'envelope_refusals':refusals,'expired_production_callback':True}

# Reproduce completed cached passes in memory and verify exact recorded rows.
reproduced=[]
for method,cap,file,index in [('sampled',256,'comparison.json',0),('envelope',256,'comparison.json',1),('envelope',1024,'complete-positive-three-form.json',None)]:
    fresh=c.run(method,s,point,cap,30)
    saved=json.loads((P/'envelope'/file).read_text())
    saved=saved['results'][index] if index is not None else saved
    for key in ('status','fixed_repricings','families_started','negative_embeddings','exported_distinct_before_8_row_cap','best_hub_sum_value','retained','records'):
        assert json.loads(json.dumps(fresh[key]))==saved[key],(method,key)
    reproduced.append({'method':method,'repricings':fresh['fixed_repricings'],'status':fresh['status']})
def rowkey(r):return tuple(r[0]),tuple(r[1]),r[2]
assert {rowkey(r) for r in oldrows}=={rowkey(r['export']) for r in json.loads((P/'envelope/comparison.json').read_text())['results'][0]['retained']}
out['cached_reproductions']=reproduced

# Independently expand substituted physical polynomials rather than trusting
# Cut.row or the diagnostic's source-column affine adapter.
def padd(*terms):
    result={}
    for term in terms:
        for key,v in term.items():result[key]=result.get(key,Q(0))+v
    return {key:v for key,v in result.items() if v}
def pscale(p,a):return {k:v*a for k,v in p.items() if v*a}
def pmul(p,q):
    result={}
    for k,v in p.items():
        for j,w in q.items():
            key=tuple(sorted(k+j));result[key]=result.get(key,Q(0))+v*w
    return {key:v for key,v in result.items() if v}
squaremap={i:o for k,i,o,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']) if k==1 and p==2}
edgemap={tuple(sorted((s['blf_a_cols'][s['blf_a_ptr'][z]],s['blf_b_cols'][s['blf_b_ptr'][z]]))):col for z,col in enumerate(s['blf_w'])}
def normvariable(i):
    l,h=Q(s['global_lo'][i]),Q(s['global_hi'][i]);return {():-l/(h-l),(i,):1/(h-l)}
def expandrecord(rec):
    center=rec['center'];p=normvariable(center)
    if rec['flip']:p=padd({():Q(1)},pscale(p,-1))
    alpha,beta=Q(rec['alpha']),Q(rec['beta']);gammas=list(map(Q,rec['gamma']))
    r=pscale({():Q(1)} if rec['constant'] else padd({():Q(1)},pscale(p,-1)),alpha)
    ss=pscale(p,beta);(a,b,cc),roles=book._form(rec['bands'])
    poly=padd(pscale(pmul(r,r),a),pscale(pmul(r,ss),2*b),pscale(pmul(ss,ss),cc))
    for (d,e,f),assignment,g in zip(roles,rec['assignment'],gammas):
        if assignment is None:continue
        i,complement=assignment;ell=normvariable(i)
        if complement:ell=padd({():Q(1)},pscale(ell,-1))
        z=pscale(ell,g)
        poly=padd(poly,pscale(pmul(z,z),d),pscale(pmul(r,z),2*e),pscale(pmul(ss,z),2*f))
    result={}
    for monomial,v in poly.items():
        key=-1 if not monomial else monomial[0] if len(monomial)==1 else squaremap[monomial[0]] if monomial[0]==monomial[1] else edgemap[monomial]
        result[key]=result.get(key,Q(0))+v
    return {str(k):str(v) for k,v in result.items() if v}
expanded=0
for filename in ('comparison.json','complete-positive-three-form.json','four-form-extension.json'):
    saved=json.loads((P/'envelope'/filename).read_text())
    for block in saved.get('results',[saved]):
        for rec in block['records']:
            if 'physical' in rec:assert expandrecord(rec)==rec['physical'];expanded+=1
out['physical_polynomial_expansions']=expanded

# Check the directed physical export independently on every stored candidate,
# including exact graph-range errors, query reserve and square-ray monotonicity.
lo,hi=list(map(Q,s['global_lo'])),list(map(Q,s['global_hi']))
sq={i:o for k,i,o,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']) if k==1 and p==2}
ranges={i:(lo[i],hi[i]) for i in range(5)}
for i,o in sq.items():ranges[o]=(Q(0) if lo[i]<=0<=hi[i] else min(lo[i]**2,hi[i]**2),max(lo[i]**2,hi[i]**2))
edges={}
for z,col in enumerate(s['blf_w']):
    i=s['blf_a_cols'][s['blf_a_ptr'][z]];j=s['blf_b_cols'][s['blf_b_ptr'][z]];edges[col]=(i,j)
    vals=[x*y for x in (lo[i],hi[i]) for y in (lo[j],hi[j])];ranges[col]=(min(vals),max(vals))
def exportcheck(raw,r):
    norm={k:v/max(map(abs,raw.values())) for k,v in raw.items()}
    assert all(norm.get(o,0)>=0 for o in sq.values())
    cols,coefs,rhs=r
    assert cols==sorted(set(cols)) and len(cols)<=15
    assert all(math.isfinite(v) for v in [rhs,*coefs]) and all(v<=0 for k,v in zip(cols,coefs) if k in sq.values())
    assert min(abs(v) for v in coefs if v)>=1e-10
    converted={k:-Q(v) for k,v in zip(cols,coefs)}
    assert converted=={k:Q(float(v)) for k,v in norm.items() if k!=-1}
    safe=-norm.get(-1,0)+sum(min((converted[k]-norm[k])*x for x in ranges[k]) for k in converted)
    assert -Q(rhs)<=safe
    violation=sum(Q(v)*point[k] for k,v in zip(cols,coefs))-Q(rhs)
    activity=1+sum(abs(Q(v)*point[k]) for k,v in zip(cols,coefs))
    assert violation>Q(1,100000)*activity
    return violation/activity
checked=0
for file in ('comparison.json','complete-positive-three-form.json','four-form-extension.json','primary-complete-family.json','first-negative-positive.json'):
    d=json.loads((P/'envelope'/file).read_text())
    blocks=d.get('results',[d])
    for block in blocks:
        for r in block['records']:
            if r.get('exported'):
                raw={int(k):Q(v) for k,v in r['physical'].items()}
                score=exportcheck(raw,r['export']);assert score==Q(r['score'])
                if 'minimum' in r:assert sum(v*(1 if k==-1 else point[k]) for k,v in raw.items())==Q(r['minimum'])
                checked+=1
out['stored_physical_exports_independently_checked']=checked

# An independent simplest scalar control, with exact graph/ray checks.
scalar=[]
for i,o in sq.items():
    t=point[i];raw={o:Q(1),i:-2*t,-1:t*t}
    r=book._export(raw,point,ranges,set(sq.values()))
    if r is not None:
        score=exportcheck(raw,r)
        for x in (lo[i],hi[i],t):
            for slack in (Q(0),Q(10**100)):
                values={i:x,o:x*x+slack}
                assert sum(Q(v)*values[k] for k,v in zip(r[0],r[1]))<=Q(r[2])
        scalar.append((i,float(score)))
out['scalar_control']={'exported':scalar,'best':max(v for i,v in scalar)}

# Raw phase reproduction uses no reviewer findings or solver imports.
B=P.parent/'benchmark-40995788260';intake=json.loads((B/'artifact-intake.json').read_text())
paths={k:Path(v['source']) for k,v in intake['files'].items()}
for k,p in paths.items():assert sha(p)==intake['files'][k]['sha256'] and p.stat().st_size==intake['files'][k]['bytes']
run=json.loads(paths['run.json'].read_text());origin=json.loads((P/'phases/origin40616068911/run.json').read_text())
csvrows=list(csv.DictReader(paths['instances.csv'].open()));originrows={r['instance']:r for r in csv.DictReader((P/'phases/origin40616068911/instances.csv').open())}
csvmap={r['instance']:r for r in csvrows};assert len(csvmap)==len(csvrows)==1609
raw=[json.loads(l) for l in paths['results.jsonl'].read_text().splitlines()];pairs={}
for r in raw:
    name,arm=r['name'],r['arm'];assert arm not in pairs.setdefault(name,{})
    pairs[name][arm]=r;cr=csvmap[name]
    assert float(cr[arm+'_time'])==round(r['wall'],2)
    for k in ('status','objective','bound','nodes'):
        v=r[k];sv=cr[arm+'_'+k]
        assert (v is None and sv=='') or (sv==v if k=='status' else v is not None and float(sv)==v)
for name in csvmap:
    assert all(csvmap[name][k]==originrows[name][k] for k in csvmap[name] if k.startswith('base_'))
    assert set(pairs[name])=={'base','cand'}
assert len(raw)==3218 and run['base_reused_from']=={'run':origin['dir'],'measured':origin['finished']}
for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit']:
    assert run[k]==origin[k]
assert run['arms']['base']['sha']==BASE and run['arms']['cand']['sha']==HEAD
assert run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_BOOK_CUTS':'1'}
assert run['workers']==24 and run['cpus'] is None
pr=json.loads((P/'phases/results.json').read_text())
for path,h in pr['additional_input_sha256'].items():assert sha(Path(path))==h
def timed(r):return all(k in r and isinstance(r[k],(int,float)) and math.isfinite(r[k]) for k in ('wall','load_time','solver_time'))
names=[n for n,p in pairs.items() if all(timed(p[a]) for a in ('base','cand'))]
def value(r,k):return r['wall']-r['load_time']-r['solver_time'] if k=='residual' else r[k]
for k in ('wall','load_time','solver_time','residual'):
    delta=[value(pairs[n]['cand'],k)-value(pairs[n]['base'],k) for n in names]
    saved=pr['groups']['all_timed_pairs']['deltas_cand_minus_base_s'][k]
    assert math.isclose(math.fsum(delta),saved['sum'],abs_tol=1e-9)
    assert math.isclose(statistics.median(delta),saved['median'],abs_tol=1e-12)
for arm in ('base','cand'):
    assert math.fsum(p[arm]['wall'] for p in pairs.values())==pr['by_arm'][arm]['all_wall_sum_s']
out['preliminary_phases']={'raw_rows':len(raw),'origin_base_csv_equal':1609,'complete_timer_pairs':len(names),'artifact_bindings':5,'phase_sums_and_medians':'PASS','causal_attribution':False,'DATA_acceptance':False}

# Independent CSV arithmetic corroboration, while preserving the root calculator
# as the authoritative preliminary protocol analysis.
finished=lambda r,a:r[a+'_class'] in ('solved','unverified')
nf={a:sum(finished(r,a) for r in csvrows) for a in ('base','cand')}
losses=[r['instance'] for r in csvrows if finished(r,'base') and not finished(r,'cand')]
gains=[r['instance'] for r in csvrows if finished(r,'cand') and not finished(r,'base')]
def sgm(a,rows):return math.expm1(math.fsum(math.log1p(float(r[a+'_time']) if finished(r,a) else 60) for r in rows)/len(rows))
ratio=sgm('cand',csvrows)/sgm('base',csvrows)
assert nf=={'base':609,'cand':607} and set(losses)=={'cvxnonsep_psig20','squfl020-150'} and gains==[]
assert math.isclose(ratio,1.0206397933,rel_tol=1e-10)
out['preliminary_csv_summary']={'finished':nf,'losses':losses,'gains':gains,'full_SGM_ratio_independent_corroboration':ratio}

# The owner-level change consists solely of the guarded factory attachment.
# Removing it from the final AST recovers the complete frozen baseline solver.
base_ast=ast.parse(obj('/home/sgusev/repo/discopt-dev',BASE,'python/discopt/solver.py'))
head_ast=ast.parse((P/'source/python/discopt/solver.py').read_text())
owner=next(n for n in head_ast.body if isinstance(n,ast.FunctionDef) and n.name=='_try_native_spatial_kernel')
feature_nodes=[n for n in owner.body if isinstance(n,ast.If) and 'DISCOPT_BOOK_CUTS' in ast.unparse(n.test)]
assert len(feature_nodes)==1;owner.body.remove(feature_nodes[0])
assert ast.dump(head_ast,include_attributes=False)==ast.dump(base_ast,include_attributes=False)
out['OFF_owner_AST']='final complete solver AST minus the guarded attachment equals baseline AST'

# Preserve the complete candidate binding map in the reviewer result.
out['status']='PASS'
out['candidate_manifest_sha256']=sha(P/'candidate-manifest.json')
out['substantive_files_sha256']=manifest['files']
out['independent_check_script_sha256']=sha(Path(__file__))
(HERE/'check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='substantive_files_sha256'},indent=2))
