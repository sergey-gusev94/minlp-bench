"""Fresh reviewer A checker: stdlib, saved bytes, no author/solver imports.

All writes are relative to this file's assigned review directory. Git commands
only read immutable objects. This does not replay a frozen capture or checker.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import csv
import hashlib
import json
import math
import subprocess
import traceback

OUT = Path(__file__).resolve().parent
TARGET = OUT.parents[1]
EXPECTED = '8767e92f7e5ff9f34c7eae8659d44cda167b01facb8962a72ed531a6427f96dc'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def authenticate():
    assert digest((TARGET/'review-target.json').read_bytes()) == EXPECTED
    target = read(TARGET/'review-target.json')
    for path, record in target['files'].items():
        data = (TARGET/path).read_bytes()
        assert len(data) == record['bytes'] and digest(data) == record['sha256'], path
    inputs = read(TARGET/'input-manifest.json')
    for path, record in inputs['inputs'].items():
        data = Path(path).read_bytes()
        assert len(data) == record['bytes'] and digest(data) == record['sha256'], path
    for path, record in inputs['objects'].items():
        args = ['git', '-C', record['repo']]
        obj = record['commit']+':'+record['path']
        data = subprocess.check_output(args+['show', obj])
        assert digest(data) == record['sha256'], path
        assert subprocess.check_output(args+['rev-parse', obj]).decode().strip() == record['blob']
        assert subprocess.check_output(args+['rev-parse', record['commit']+'^{commit}']).decode().strip() == record['commit']
        if path != 'scip-authentication-only':
            assert (TARGET/path).read_bytes() == data
    final = TARGET.parent/'release-35233f68/final-194824b5'
    release = read(final/'manifest.json')
    for path, expected in release['files_sha256'].items():
        assert digest((final/path).read_bytes()) == expected, path
    qual = read(final/'qualification.json')
    for path, expected in qual['files_sha256'].items():
        assert digest((TARGET/'immutable/candidate'/path).read_bytes()) == expected
    bench = TARGET.parent/'benchmark-41002436370'
    raw = bench/'download/bench-41002436370'
    canonical = bench/'data-review-b/report-replay'
    for path in ['run.json', 'summary.json', 'results.jsonl', 'instances.csv', 'report.md']:
        assert (raw/path).read_bytes() == (canonical/path).read_bytes()
    return {'author_files':len(target['files']), 'external_files':len(inputs['inputs']),
            'git_objects':len(inputs['objects']), 'release_files':len(release['files_sha256']),
            'raw_canonical_equal':5}


# Polynomials are sparse monomial -> rational maps, over original variables.
def plus(*polys):
    out = defaultdict(Q)
    for poly in polys:
        for term, value in poly.items():
            out[term] += value
    return {term:value for term,value in out.items() if value}


def times(left, right):
    out = defaultdict(Q)
    for a, u in left.items():
        for b, v in right.items():
            out[tuple(sorted(a+b))] += u*v
    return {term:value for term,value in out.items() if value}


def scale(poly, factor):
    return {term:value*factor for term,value in poly.items() if value*factor}


def proof_identity():
    a,b,g,d,e = [{(i,):Q(1)} for i in range(5)]
    square = lambda p:times(p,p)
    h = plus(*map(square,[a,b,g,d,e]),
             scale(times(a,b),-2), scale(times(b,g),-2),
             scale(times(g,d),-2), scale(times(d,e),-2),
             scale(times(a,g),2), scale(times(b,d),2), scale(times(g,e),2))
    first = plus(square(plus(b,scale(g,-1),d,scale(e,-1))),square(a),
                 scale(times(a,g),2),scale(times(plus(e,scale(a,-1)),b),2))
    second = plus(square(plus(a,scale(b,-1),g,scale(d,-1))),square(e),
                  scale(times(e,g),2),scale(times(plus(a,scale(e,-1)),d),2))
    assert h == first == second
    return 'Both exact identities verified; nonnegative terms on e>=a / a>=e prove orthant validity.'


def source(spec):
    # Authenticate the actual saved identity subset; do not infer from residuals.
    n,nc = spec['n_orig'],spec['n_cols']
    assert 4 <= n <= 32 and n <= nc <= 1024
    squares = {}
    for kind,i,out,p in zip(spec['term_kind'],spec['term_i'],spec['term_out'],spec['term_p'],strict=True):
        if kind == 1 and p == 2 and 0 <= i < n and n <= out < nc:
            squares.setdefault(i,out)
    edges = {}
    for k,out in enumerate(spec['blf_w']):
        a,az = spec['blf_a_ptr'][k:k+2]
        b,bz = spec['blf_b_ptr'][k:k+2]
        if az-a != 1 or bz-b != 1:
            continue
        i,j = spec['blf_a_cols'][a],spec['blf_b_cols'][b]
        if (0 <= i < n and 0 <= j < n and i != j and n <= out < nc
                and spec['blf_a_coeffs'][a] == spec['blf_b_coeffs'][b] == 1
                and spec['blf_a_const'][k] == spec['blf_b_const'][k] == 0):
            edges.setdefault(tuple(sorted((i,j))),out)
    outputs = list(squares.values())+list(edges.values())
    assert len(outputs) == len(set(outputs))
    bounds = {i:(Q(spec['global_lo'][i]),Q(spec['global_hi'][i])) for i in sorted(squares)
              if math.isfinite(spec['global_lo'][i]) and math.isfinite(spec['global_hi'][i])
              and -1e19 < spec['global_lo'][i] < spec['global_hi'][i] < 1e19}
    nonbinary = {i for i in bounds if not spec['integrality'][i] or bounds[i] != (0,1)}
    # Independently enumerate legal paths, then apply the source's deterministic
    # middle-edge / endpoint order and cap. Pruned loops remove only binary paths.
    paths = [p for p in permutations(bounds,4) if p <= p[::-1]
             and any(i in nonbinary for i in p)
             and all(tuple(sorted((p[k],p[k+1]))) in edges for k in range(3))]
    paths.sort(key=lambda p:(p[1],p[2],p[0],p[3]))
    return squares,edges,bounds,paths[:128],len(paths)


def physical(spec, i, flag):
    lo,hi = Q(spec['global_lo'][i]),Q(spec['global_hi'][i])
    t = Q(1-2*flag)/(hi-lo)
    return {():Q(flag)-t*lo,(i,):t}


def fan_parts(spec, path, flags):
    literal = [physical(spec,i,f) for i,f in zip(path,flags,strict=True)]
    quad = plus(*(times(p,p) for p in literal),
                *(scale(times(literal[k],literal[k+1]),s) for k,s in enumerate([-2,2,-2])))
    linear = plus(*(scale(p,s) for p,s in zip(literal,[2,-2,-2,2],strict=True)))
    return quad,linear


def lift(poly,squares,edges):
    coeff = defaultdict(Q)
    for term,value in poly.items():
        if not term:
            continue
        col = term[0] if len(term)==1 else squares[term[0]] if term[0]==term[1] else edges[term]
        coeff[col] += value
    return {col:value for col,value in coeff.items() if value},poly.get((),Q(0))


def evaluate(poly,x,squares,edges):
    coeff,constant = lift(poly,squares,edges)
    return constant+sum(value*Q(x[col]) for col,value in coeff.items())


def row_from_polynomial(poly,x,squares,edges,bounds):
    coeff,constant = lift(poly,squares,edges)
    ranges = {i:interval for i,interval in bounds.items()}
    for i,col in squares.items():
        if i not in bounds:
            continue
        lo,hi=bounds[i]
        ranges[col] = (Q(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))
    for (i,j),col in edges.items():
        if i not in bounds or j not in bounds:
            continue
        corners = [a*b for a in bounds[i] for b in bounds[j]]
        ranges[col] = (min(corners),max(corners))
    divisor = max([Q(1),abs(constant)]+[abs(value) for value in coeff.values()])
    exact = {i:value/divisor for i,value in coeff.items()}
    rounded = {i:float(value) for i,value in exact.items()}
    assert all(math.isfinite(value) and value != 0 for value in rounded.values())
    assert all(rounded.get(col,0)>=0 for col in squares.values())
    reserve = sum(min((Q(rounded[i])-v)*r for r in ranges[i]) for i,v in exact.items())
    lower = -constant/divisor+reserve
    exported_lower = float(lower)
    if Q(exported_lower)>lower:
        exported_lower = math.nextafter(exported_lower,-math.inf)
    cols = sorted(rounded)
    row = [cols,[-rounded[i] for i in cols],-exported_lower]
    violation = sum(Q(a)*Q(x[i]) for i,a in zip(row[0],row[1],strict=True))-Q(row[2])
    margin = Q(1,10**6)*(1+abs(Q(row[2]))+sum(abs(Q(a)*Q(x[i])) for i,a in zip(row[0],row[1],strict=True)))
    # This reserve proves graph atoms. Nonnegative final square action extends
    # it to arbitrary upward square slack; no product slack is assumed.
    assert -Q(row[2])<=lower
    if violation<=margin:
        return None,None
    norm2=sum(Q(a)**2 for a in row[1])
    return row,violation**2/norm2


def check_record(res,spec,x):
    squares,edges,bounds,paths,available = source(spec)
    assert res['source_paths'] == len(paths)
    assert res['source_path_cap'] == (len(paths)==128)
    expected_keys = [(index,list(path),list(flags)) for index,path in enumerate(paths) for flags in product((0,1),repeat=4)]
    assert [(r['path_index'],r['path'],r['flags']) for r in res['records']] == expected_keys
    # The cache is independently derived once from raw stored coordinates.
    m={};q={};p={}
    for i,(lo,hi) in bounds.items():
        width=hi-lo
        m[i]=(Q(x[i])-lo)/width
        q[i]=(Q(x[squares[i]])-2*lo*Q(x[i])+lo*lo)/(width*width)
    for (i,j),col in edges.items():
        if i in bounds and j in bounds:
            lo,hi=bounds[i];a,b=bounds[j]
            p[i,j]=(Q(x[col])-lo*Q(x[j])-a*Q(x[i])+lo*a)/((hi-lo)*(b-a))
    proposals=[];prefix=[];prefix_paths=0;done=False
    exported={};nonviolated=0
    for r in res['records']:
        path,flags=r['path'],r['flags']
        quad,linear=fan_parts(spec,path,flags)
        A=evaluate(quad,x,squares,edges);B=evaluate(linear,x,squares,edges)
        means=[Q(f)+(1-2*f)*m[i] for i,f in zip(path,flags,strict=True)]
        seconds=[Q(f)-2*f*m[i]+q[i] for i,f in zip(path,flags,strict=True)]
        prod=[]
        for k in range(3):
            i,j=path[k:k+2];f,g=flags[k:k+2]
            prod.append(f*g+f*(1-2*g)*m[j]+(1-2*f)*g*m[i]+(1-2*f)*(1-2*g)*p[tuple(sorted((i,j)))])
        assert A==sum(seconds)-2*prod[0]+2*prod[1]-2*prod[2]
        assert B==2*(means[0]-means[1]-means[2]+means[3])
        candidates=[Q(0),Q(8)]
        if A>0 and 0<-B/(2*A)<8:
            candidates.append(-B/(2*A))
        optimum=min(1+A*u*u+B*u for u in candidates)
        u=Q(r['U']);value=Q(r['value'])
        assert 0<=u<=8 and 1+A*u*u+B*u==optimum==value
        assert r['violated']==(value<0)
        rank=value/(1+8*u+10*u*u)
        assert rank==Q(r['score'])
        if value<0:
            poly=plus({():Q(1)},scale(quad,u*u),scale(linear,u))
            row,score=row_from_polynomial(poly,x,squares,edges,bounds)
            assert bool(r.get('export'))==(row is not None)
            if row:
                assert row==r['export']['row'] and score==Q(r['export']['efficacy_squared'])
                exported[len(proposals)] = score  # only used as an extra count
            proposals.append((rank,tuple(path),tuple(flags),u,r))
        else:
            assert not r.get('export')
            nonviolated+=1
    # Reconstruct source callback prefix and selected rows, without a clock or
    # invoking the callback. The author separately checks the real clock replay.
    bypath=defaultdict(list)
    for proposal in proposals:
        bypath[proposal[-1]['path_index']].append(proposal)
    for index in range(len(paths)):
        if done:
            break
        prefix_paths+=1
        prefix.extend(bypath[index])
        if len(prefix)>=32:
            done=True
    selected=[];seen=set();attempted=[]
    index_of={id(r):i for i,r in enumerate(res['records'])}
    for proposal in sorted(prefix,key=lambda v:v[:4])[:32]:
        if len(selected)==8:
            break
        r=proposal[-1];index=index_of[id(r)];attempted.append(index)
        if r.get('export'):
            key=json.dumps(r['export']['row'])
            if key not in seen:
                seen.add(key);selected.append(index)
    assert res['prefix_paths']==prefix_paths and res['prefix_proposals']==len(prefix)
    assert res['selected_records']==selected and res['attempted_exports']==attempted
    assert res['reference_prefix_moment_f_calls']==21*16*prefix_paths
    live=set(bounds)|{squares[i] for i in bounds}|{col for (i,j),col in edges.items() if i in bounds and j in bounds}
    assert res['cache_work']=={'exact_query_conversions':len(live),'normalized_means':len(m),'normalized_squares':len(q),'normalized_edges':len(p)}
    all_rows=[(i,r['export']) for i,r in enumerate(res['records']) if r.get('export')]
    assert res['violated']==len(proposals) and res['nonviolated']==nonviolated
    assert res['exported']==len(all_rows) and res['export_refused']==len(proposals)-len(all_rows)
    for name,indices in [('best_selected',selected),('best_all_source_paths',[i for i,r in all_rows])]:
        best=max(indices,key=lambda i:Q(res['records'][i]['export']['efficacy_squared']))
        assert res[name]['record']==best
        assert Q(res[name]['efficacy_squared'])==Q(res['records'][best]['export']['efficacy_squared'])
    attempts=[{i:Q(1)} for i in bounds]
    attempts += [{i:Q(1),j:Q(sign)} for i,j in edges for sign in [-1,1]]
    assert len(attempts)==len(res['cheap_square_attempts'])
    cheap=[];refused=0
    for weights,record in zip(attempts,res['cheap_square_attempts'],strict=True):
        assert {str(i):str(v) for i,v in weights.items()}==record['weights']
        affine=plus(*({(i,):weight/(bounds[i][1]-bounds[i][0]),():-weight*Q(x[i])/(bounds[i][1]-bounds[i][0])} for i,weight in weights.items()))
        row,score=row_from_polynomial(times(affine,affine),x,squares,edges,bounds)
        assert record['exported']==(row is not None)
        if row:
            cheap.append((weights,row,score))
        else:
            refused+=1
    assert len(cheap)==len(res['cheap_square_exports'])
    for (weights,row,score),record in zip(cheap,res['cheap_square_exports'],strict=True):
        assert row==record['row'] and score==Q(record['efficacy_squared'])
    assert max(c[2] for c in cheap)==Q(res['best_cheap_square']['efficacy_squared'])
    assert res['squares']==[{'i':i,'q_minus_m2':str(q[i]-m[i]*m[i]),'m_minus_q':str(m[i]-q[i])} for i in bounds]
    for record in res['pairs']:
        i,j=record['pair'];v=p[tuple(sorted((i,j)))];vi=q[i]-m[i]*m[i];vj=q[j]-m[j]*m[j]
        assert Q(record['q_iq_j_minus_p2'])==q[i]*q[j]-v*v
        assert Q(record['centered_minor'])==vi*vj-(v-m[i]*m[j])**2
        assert Q(record['rlt_min'])==min(v,m[i]-v,m[j]-v,1-m[i]-m[j]+v)
    return {'name':res['name'],'uncapped_source_paths':available,'kept_paths':len(paths),
            'orientations':len(res['records']),'nonviolated':nonviolated,'negative':len(proposals),
            'path_rows':len(all_rows),'comparator_attempts':len(attempts),
            'comparator_exports':len(cheap),'comparator_refused':refused,
            'best_selected_efficacy':math.sqrt(float(Q(res['best_selected']['efficacy_squared']))),
            'best_all_efficacy':math.sqrt(float(Q(res['best_all_source_paths']['efficacy_squared']))),
            'best_comparator_efficacy':math.sqrt(float(max(c[2] for c in cheap))),
            'negative_node_variances':sum(q[i]<m[i]*m[i] for i in m)}


def mathematics():
    data=read(TARGET/'diagnostic-results.json')
    checked=[]
    for result in data['results']:
        name=result['name'].split('-')[0]
        capture=read(TARGET/'native'/f'{name}-default.json')
        assert len(capture['calls'])==1
        call=capture['calls'][0];spec=call['spec_and_options']
        assert len(call['observations'])==1 and call['observations'][0]['status']=='optimal'
        obs=call['observations'][0];x=obs['x'][:spec['n_cols']]
        assert spec['cut_rounds_root']==30 and capture['kwargs']=={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600}
        act=read(TARGET/'native'/f'activation-{name}.json')
        assert len(act['path'])==1 and len(act['path'][0]['calls'])==1
        assert act['path'][0]['calls'][0]['query']==x
        expected_rows=[result['records'][i]['export']['row'] for i in result['selected_records']]
        assert expected_rows==act['path'][0]['calls'][0]['rows']
        # Observer assembly omits dynamic OA rows/slacks. Structural objective
        # columns are authoritative and the omitted trailing slacks cost zero.
        assert len(obs['c']) <= len(obs['x'])
        assert abs(sum(a*b for a,b in zip(spec['c'],x,strict=True))-obs['obj'])<1e-9
        checked.append(check_record(result,spec,x))
    assert len(checked)==4
    cert=read(TARGET/'certificate-results.json')
    assert sum(r['path_rows']+r['comparator_exports'] for r in checked)==cert['exported_row_certificates']==398
    assert sum(r['nonviolated'] for r in checked)==cert['retained_nonviolated_orientations']==5682
    return checked


def data_preservation():
    bench=TARGET.parent/'benchmark-41002436370'
    raw=bench/'download/bench-41002436370'
    rows=list(csv.DictReader((raw/'instances.csv').open()))
    assert len(rows)==1609 and len({r['instance'] for r in rows})==1609
    judgment=read(bench/'root-r1-data-judgment.json')
    finished=lambda row,arm:row[arm+'_class'] in ['solved','unverified']
    losses=sorted(r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand'))
    gains=sorted(r['instance'] for r in rows if not finished(r,'base') and finished(r,'cand'))
    assert losses==sorted(judgment['full']['lost']) and gains==[]
    sgm={arm:math.expm1(sum(math.log1p(float(r[arm+'_time']) if finished(r,arm) else 60) for r in rows)/len(rows)) for arm in ['base','cand']}
    assert abs(sgm['cand']/sgm['base']-judgment['full']['sgm_ratio'])<1e-13
    assert judgment['accepted_judgment']=='OFF' and judgment['override'] is False
    assert sum(finished(r,'base') for r in rows)==609
    assert sum(finished(r,'cand') for r in rows)==605
    assert all(r[arm+'_class'] not in ['wrong','error'] for r in rows for arm in ['base','cand'])
    assert not [r for r in rows if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5]
    raw_records=[json.loads(line) for line in (raw/'results.jsonl').read_text().splitlines()]
    assert len(raw_records)==3218
    return {'rows':len(rows),'accepted_judgment':judgment['accepted_judgment'],
            'raw_lines':len(raw_records),'losses':losses,'gains':gains,'sgm_ratio':sgm['cand']/sgm['base']}


def main():
    result={'status':'RUNNING','target_manifest_sha256':EXPECTED,'imports_author_or_solver':False,
            'write_boundary':str(OUT)}
    try:
        result['authentication']=authenticate()
        result['fan_proof']=proof_identity()
        result['mathematics']=mathematics()
        result['data_preservation']=data_preservation()
        result['status']='PASS'
    except Exception:
        result['status']='FAIL'
        result['failure']=traceback.format_exc()
    (OUT/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    if result['status']!='PASS':
        raise SystemExit(1)


if __name__=='__main__':
    main()
