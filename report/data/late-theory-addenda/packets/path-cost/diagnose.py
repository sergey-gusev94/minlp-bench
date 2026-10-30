"""Pure exact offline analysis. No native module, LP, or solver execution."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import hashlib
import importlib.util
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
FILE = OUT/'immutable/candidate/python/discopt/_relax/path_cuts.py'
loader = importlib.util.spec_from_file_location('immutable_path_cuts', FILE)
pc = importlib.util.module_from_spec(loader)
loader.loader.exec_module(pc)

def encode(x):
    if isinstance(x, F): return str(x)
    if isinstance(x, dict): return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x, (tuple,list)): return [encode(v) for v in x]
    return x

def signature(row):
    return json.dumps(row, separators=(',',':'))

def efficacy(row, x):
    cols, coeff, rhs = row
    violation = sum(F(a)*F(x[c]) for c,a in zip(cols,coeff))-F(rhs)
    norm2 = sum(F(a)**2 for a in coeff)
    activity = sum(abs(F(a)*F(x[c])) for c,a in zip(cols,coeff))
    margin = F(1,10**6)*(1+activity+abs(F(rhs)))
    assert violation > margin
    return {'violation':violation,'violation_float':float(violation),
            'margin':margin,'efficacy_squared':violation**2/norm2,
            'efficacy_float':float(violation)/float(norm2)**0.5,
            'row':row}

def square_row(source, x, weights):
    """Directed graph-valid (sum t_i*(ell_i-m_i))^2 >= 0 comparator.

    This is a standard square/minor witness, not a new solver feature.
    """
    _,sq,edges,bounds,_=source
    a={};ranges={};c=F(0)
    def add(i,v,lo,hi):
        a[i]=a.get(i,F(0))+v;ranges[i]=(lo,hi)
    for i,t in weights.items():
        lo,hi=bounds[i];w=hi-lo
        c-=t*F(x[i])/w
    terms={i:t/(bounds[i][1]-bounds[i][0]) for i,t in weights.items()}
    constant=c*c
    for i,t in terms.items():
        lo,hi=bounds[i]
        add(i,2*c*t,lo,hi)
        sl=F(0) if lo<=0<=hi else min(lo*lo,hi*hi)
        add(sq[i],t*t,sl,max(lo*lo,hi*hi))
    keys=sorted(terms)
    for k,i in enumerate(keys):
        for j in keys[k+1:]:
            corners=[u*v for u in bounds[i] for v in bounds[j]]
            add(edges[i,j],2*terms[i]*terms[j],min(corners),max(corners))
    scale=max([F(1),abs(constant)]+[abs(v) for v in a.values()])
    exact={i:v/scale for i,v in a.items() if v}
    rounded={i:float(v) for i,v in exact.items()}
    reserve=sum(min((F(rounded[i])-v)*z for z in ranges[i]) for i,v in exact.items())
    b=pc._down(-constant/scale+reserve)
    row=(sorted(rounded),[-rounded[i] for i in sorted(rounded)],-b)
    lhs=sum(F(v)*F(x[i]) for i,v in zip(row[0],row[1]))
    if lhs-F(row[2])<=F(1,10**6)*(1+sum(abs(F(v)*F(x[i])) for i,v in zip(row[0],row[1]))+abs(F(row[2]))):
        return None
    assert all(rounded.get(o,0)>=0 for o in sq.values())
    return {'weights':weights,**efficacy(row,x)}

def cached_moments(source, x):
    """Algebraic prototype, NOT a replacement callback or capped-contract proof."""
    _, sq, edges, bounds, _ = source
    needed = set(bounds) | {sq[i] for i in bounds}
    needed |= {o for (i,j),o in edges.items() if i in bounds and j in bounds}
    exact = {i:pc._f(x[i]) for i in sorted(needed)}
    m,q,p = {},{},{}
    for i,(lo,hi) in bounds.items():
        w=hi-lo
        m[i]=pc._bounded((exact[i]-lo)/w)
        q[i]=pc._bounded((exact[sq[i]]-2*lo*exact[i]+lo*lo)/(w*w))
    for (i,j),o in edges.items():
        if i not in bounds or j not in bounds: continue
        lo,hi=bounds[i]; a,b=bounds[j]
        p[i,j]=pc._bounded((exact[o]-lo*exact[j]-a*exact[i]+lo*a)/((hi-lo)*(b-a)))
    def moments(path, flags):
        means=[1-m[i] if f else m[i] for i,f in zip(path,flags)]
        seconds=[1-2*m[i]+q[i] if f else q[i] for i,f in zip(path,flags)]
        products=[]
        for k in range(3):
            i,j=path[k:k+2]; a,b=flags[k:k+2]; ti,tj=1-2*a,1-2*b
            products.append(pc._bounded(a*b+a*tj*m[j]+ti*b*m[i]+ti*tj*p[tuple(sorted((i,j)))]))
        return means,seconds,products
    return moments, {'exact_query_conversions':len(needed),'normalized_means':len(m),
                     'normalized_squares':len(q),'normalized_edges':len(p)}

def analyze(name, spec, query):
    x=query[:spec['n_cols']]
    source=pc._source(spec)
    assert source is not None
    counts=Counter()
    original_f=pc._f
    original_bounded=pc._bounded
    maxbits=0
    def count_f(v):
        counts['f_calls']+=1
        return original_f(v)
    def count_bounded(q):
        nonlocal maxbits
        counts['bounded_calls']+=1
        maxbits=max(maxbits,q.numerator.bit_length(),q.denominator.bit_length())
        return original_bounded(q)
    pc._f=count_f; pc._bounded=count_bounded
    cached,cache_work=cached_moments(source,x)
    cache_build_counts=dict(counts);counts.clear()
    records=[];prefix_proposals=[];prefix_paths=0;prefix_done=False
    failures=[]
    for index,path in enumerate(source[4]):
        path_proposals=[]
        for flags in product((0,1),repeat=4):
            before=counts.copy()
            reference=pc._moments(source,x,path,flags)
            counts['reference_moment_f_calls']+=counts['f_calls']-before['f_calls']
            counts['reference_moment_bounded_calls']+=counts['bounded_calls']-before['bounded_calls']
            alternative=cached(path,flags)
            assert reference == alternative, (path,flags)
            u,value=pc._price(*reference)
            assert (u,value)==pc._price(*alternative)
            rec={'path_index':index,'path':path,'flags':flags,'U':u,'value':value,
                 'score':value/(1+8*u+10*u*u), 'violated':value<0}
            if value<0:
                row=pc._export(source,path,flags,u,x)
                rec['export']=efficacy(row,x) if row else None
                path_proposals.append((rec['score'],path,flags,u,len(records)))
            records.append(rec)
        if not prefix_done:
            prefix_paths+=1
            prefix_proposals+=path_proposals
            if len(prefix_proposals)>=pc.MAX_PROPOSALS:prefix_done=True
    pc._f=original_f;pc._bounded=original_bounded
    selected=[];seen=set();attempted=[]
    for _,path,flags,u,index in sorted(prefix_proposals)[:pc.MAX_PROPOSALS]:
        if len(selected)==pc.MAX_ROWS:break
        rec=records[index];attempted.append(index)
        if rec['export']:
            key=signature(rec['export']['row'])
            if key not in seen:seen.add(key);selected.append(index)
    # Verify complete production callback on this saved finite point, no native calls.
    replay=pc.make_separator(spec)(x)
    selected_rows=[records[i]['export']['row'] for i in selected]
    assert replay==selected_rows, 'Deadline or replay mismatch: preserve failure and investigate.'
    all_exports=[i for i,r in enumerate(records) if r.get('export')]
    def best(indices):
        if not indices:return None
        i=max(indices,key=lambda i:records[i]['export']['efficacy_squared'])
        return {'record':i,**records[i]['export']}
    # Exact cheap conditions of the compact promise. These are diagnostics only.
    unit={}
    for i in source[3]:
        lo,hi=source[3][i];w=hi-lo
        unit[i]=((F(x[i])-lo)/w,(F(x[source[1][i]])-2*lo*F(x[i])+lo*lo)/w**2)
    squares=[];pairs=[]
    for i,(mi,qi) in unit.items():
        squares.append({'i':i,'q_minus_m2':qi-mi*mi,'m_minus_q':mi-qi})
    for (i,j),o in source[2].items():
        li,hi=source[3][i];lj,hj=source[3][j]
        pij=(F(x[o])-li*F(x[j])-lj*F(x[i])+li*lj)/((hi-li)*(hj-lj))
        mi,qi=unit[i];mj,qj=unit[j]
        var_i=qi-mi*mi;var_j=qj-mj*mj;cov=pij-mi*mj
        pairs.append({'pair':(i,j),'q_iq_j_minus_p2':qi*qj-pij*pij,
                      'centered_minor':var_i*var_j-cov*cov,
                      'rlt_min':min(pij,mi-pij,mj-pij,1-mi-mj+pij)})
    cheap=[];cheap_attempts=[]
    for i in source[3]:
        weights={i:F(1)}
        row=square_row(source,x,weights)
        cheap_attempts.append({'weights':weights,'exported':row is not None})
        if row:cheap.append(row)
    for i,j in source[2]:
        for sign in [-1,1]:
            weights={i:F(1),j:F(sign)}
            row=square_row(source,x,weights)
            cheap_attempts.append({'weights':weights,'exported':row is not None})
            if row:cheap.append(row)
    summary={'name':name,'source_paths':len(source[4]),'source_path_cap':len(source[4])==pc.MAX_PATHS,
             'orientations':len(records),'violated':sum(r['violated'] for r in records),
             'nonviolated':sum(not r['violated'] for r in records),
             'exported':len(all_exports),'export_refused':sum(r['violated'] and not r.get('export') for r in records),
             'prefix_paths':prefix_paths,'prefix_orientations':16*prefix_paths,
             'prefix_proposals':len(prefix_proposals),'selected_records':selected,
             'attempted_exports':attempted,'callback_rows_identical':True,
             'cached_moments_identical_all_orientations':True,
             'cache_build_counts':cache_build_counts,'cache_work':cache_work,
             'reference_full_counts':dict(counts),'maximum_checked_bits':maxbits,
             'reference_prefix_moment_f_calls':21*16*prefix_paths,
             'best_selected':best(selected),'best_all_source_paths':best(all_exports),
             'squares':squares,'pairs':pairs,'records':records,'failures':failures,
             'cheap_square_attempts':cheap_attempts,'cheap_square_exports':cheap,
             'best_cheap_square':max(cheap,key=lambda r:r['efficacy_squared']) if cheap else None}
    return summary

def main():
    results=[]
    for name in ['nvs13','nvs18']:
        capture=json.loads((OUT/'native'/f'{name}-default.json').read_text())
        assert len(capture['calls'])==1
        call=capture['calls'][0];spec=call['spec_and_options'];obs=call['observations']
        assert len(obs)==1 and obs[0]['id']==1 and obs[0]['status']=='optimal'
        activation=json.loads((OUT/'native'/f'activation-{name}.json').read_text())
        assert len(activation['path'])==1
        path=activation['path'][0]
        print(name,'activation keys',list(path),flush=True)
        results.append(analyze(name+'-baseline-post-OA',spec,obs[0]['x']))
        # Every previously preserved activation query is retained, even identical ones.
        for k,q in enumerate(path['calls']):
            result=analyze(name+f'-saved-activation-query-{k}',path['spec'],q['query'])
            rows=[result['records'][i]['export']['row'] for i in result['selected_records']]
            assert encode(rows)==q['rows']
            result['saved_rows_identical']=True
            result['query_identical_to_saved_baseline']=q['query']==obs[0]['x'][:spec['n_cols']]
            results.append(result)
    out={'schema':1,'authority':'exact stored binary64 query coordinates; offline only',
         'selection_rule':'Both final-194824b5 baseline source-admission root observations; all saved activation pre-callback queries; no outcome selection. All source paths up to existing128 cap, all16 reflections, existing U in[0,8], unchanged exporter.',
         'native_solver_processes':0,'new_observations':0,'results':results}
    (OUT/'diagnostic-results.json').write_text(json.dumps(encode(out),indent=2)+'\n')
    for r in results:
        print(json.dumps({k:encode(r[k]) for k in ['name','source_paths','orientations','violated','nonviolated','exported','export_refused','prefix_paths','prefix_proposals','cache_work','reference_prefix_moment_f_calls','maximum_checked_bits']}))

if __name__=='__main__':
    main()
