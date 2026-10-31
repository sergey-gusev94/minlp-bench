"""Reviewer B's pure offline reconstruction. Imports no submitted program."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import csv
import hashlib
import json
import math
import subprocess

HERE = Path(__file__).resolve().parent
PACKET = HERE.parents[1]
ROOT = PACKET.parents[2]
TARGET = '8767e92f7e5ff9f34c7eae8659d44cda167b01facb8962a72ed531a6427f96dc'

def read(p):
    return json.loads(p.read_text())

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def inventory():
    assert digest(PACKET/'review-target.json') == TARGET
    target = read(PACKET/'review-target.json')
    for p,r in target['files'].items():
        assert digest(PACKET/p)==r['sha256'] and (PACKET/p).stat().st_size==r['bytes'],p
    inp = read(PACKET/'input-manifest.json')
    for p,r in inp['inputs'].items():
        assert digest(Path(p))==r['sha256'] and Path(p).stat().st_size==r['bytes'],p
    for p,r in inp['objects'].items():
        command=['git','-C',r['repo']]
        assert subprocess.check_output(command+['rev-parse',r['commit']+'^{commit}']).decode().strip()==r['commit']
        assert subprocess.check_output(command+['rev-parse',r['commit']+':'+r['path']]).decode().strip()==r['blob']
        b=subprocess.check_output(command+['show',r['commit']+':'+r['path']])
        assert hashlib.sha256(b).hexdigest()==r['sha256']
        if p.startswith('immutable/'):
            assert (PACKET/p).read_bytes()==b
    final=PACKET.parent/'release-35233f68/final-194824b5'
    release=read(final/'manifest.json')
    for p,h in release['files_sha256'].items():
        assert digest(final/p)==h,p
    theory=ROOT/'theory/jc02'
    freeze=read(theory/'freeze-manifest.json')
    for p,r in freeze['files'].items():
        assert digest(theory/p)==r['sha256'] and (theory/p).stat().st_size==r['bytes'],p
    assert digest(theory/'packet.json')==freeze['packet_sha256']
    assert digest(theory/'report-theory.tex')=='71a7704d404c4259f1ef9cf5bd25b5d19b1d125ab4cab8063179f34642675770'
    run=PACKET.parent/'benchmark-41002436370'
    for name in ['run.json','summary.json','results.jsonl','instances.csv','report.md']:
        assert (run/'download/bench-41002436370'/name).read_bytes()==(run/'data-review-b/report-replay'/name).read_bytes()
        assert (run/'download/bench-41002436370'/name).read_bytes()==(run/'data-review-a/canonical-reconstruction'/name).read_bytes()
    for name in ['nvs13','nvs18']:
        for src,dst in [('source-admission/'+name+'-default.json','native/'+name+'-default.json'),('checks/activation-'+name+'-0.json','native/activation-'+name+'.json')]:
            assert (final/src).read_bytes()==(PACKET/dst).read_bytes()
    return {'target_files':len(target['files']),'external_inputs':len(inp['inputs']),'git_objects':len(inp['objects']),'release_files':len(release['files_sha256']),'theory_files':len(freeze['files'])}

def maps(s):
    n,nc=s['n_orig'],s['n_cols']
    sq={}
    for k,i,o,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p'],strict=True):
        if k==1 and p==2 and 0<=i<n and n<=o<nc:
            sq.setdefault(i,o)
    edges={}
    for k,o in enumerate(s['blf_w']):
        a,z=s['blf_a_ptr'][k:k+2];b,w=s['blf_b_ptr'][k:k+2]
        if z-a!=1 or w-b!=1:continue
        i,j=s['blf_a_cols'][a],s['blf_b_cols'][b]
        if 0<=i<n and 0<=j<n and i!=j and n<=o<nc and s['blf_a_coeffs'][a]==s['blf_b_coeffs'][b]==1 and s['blf_a_const'][k]==s['blf_b_const'][k]==0:
            edges.setdefault(tuple(sorted((i,j))),o)
    assert len(set(sq.values())|set(edges.values()))==len(sq)+len(edges)
    bounds={i:(Q(s['global_lo'][i]),Q(s['global_hi'][i])) for i in sorted(sq) if -1e19<s['global_lo'][i]<s['global_hi'][i]<1e19}
    return sq,edges,bounds

def discovered(s,edges,bounds):
    adj={i:sorted(j for j in bounds if tuple(sorted((i,j))) in edges) for i in bounds}
    paths=[]
    # Simple exhaustive adjacency walk; no production nonbinary pruning.
    for b in adj:
        for d in adj[b]:
            for i in adj[b]:
                for j in adj[d]:
                    p=(i,b,d,j)
                    if len(set(p))!=4 or p>p[::-1]:continue
                    if all(s['integrality'][v] and bounds[v]==(0,1) for v in p):continue
                    paths.append(p)
                    if len(paths)==128:return paths
    return paths

def padd(p,key,v):
    p[key]=p.get(key,Q(0))+v

def polynomial(path,flags,u,bounds):
    # Expand directly in physical originals, then map monomials to carriers.
    p={():Q(1)};literals=[]
    for k,(i,f) in enumerate(zip(path,flags)):
        lo,hi=bounds[i];t=Q(1-2*f)/(hi-lo);c=f-t*lo
        literals.append((c,t))
        lin=2*u*(1 if k in (0,3) else -1)
        padd(p,(),u*u*c*c+lin*c);padd(p,(i,),2*u*u*c*t+lin*t);padd(p,(i,i),u*u*t*t)
    for k,sign in enumerate([-1,1,-1]):
        i,j=path[k:k+2];a,t=literals[k];b,v=literals[k+1];z=2*sign*u*u
        padd(p,(),z*a*b);padd(p,(i,),z*t*b);padd(p,(j,),z*a*v);padd(p,tuple(sorted((i,j))),z*t*v)
    return p

def physical(poly,sq,edges,bounds):
    coefficients={};ranges={}
    for key,v in poly.items():
        if not key:continue
        if len(key)==1:
            o=key[0];r=bounds[o]
        elif key[0]==key[1]:
            i=key[0];o=sq[i];lo,hi=bounds[i];r=(Q(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))
        else:
            o=edges[key];corners=[a*b for a in bounds[key[0]] for b in bounds[key[1]]];r=(min(corners),max(corners))
        padd(coefficients,o,v);ranges[o]=r
    return coefficients,ranges,poly.get((),Q(0))

def evaluate(poly,x,sq,edges):
    total=Q(0)
    for key,v in poly.items():
        o=key[0] if len(key)==1 else sq[key[0]] if len(key)==2 and key[0]==key[1] else edges[key] if key else None
        total+=v*(Q(1) if o is None else Q(x[o]))
    return total

def exported(poly,x,sq,edges,bounds):
    c,r,k=physical(poly,sq,edges,bounds)
    scale=max([Q(1),abs(k)]+[abs(v) for v in c.values()]);exact={i:v/scale for i,v in c.items() if v}
    floating={i:float(v) for i,v in exact.items()}
    assert all(math.isfinite(a) and a for a in floating.values())
    assert all(floating.get(o,0)>=0 for o in sq.values())
    reserve=sum(min((Q(floating[i])-v)*a for a in r[i]) for i,v in exact.items())
    rhs_exact=-k/scale+reserve;b=float(rhs_exact)
    if Q(b)>rhs_exact:b=math.nextafter(b,-math.inf)
    row=[sorted(floating),[-floating[i] for i in sorted(floating)],-b]
    cols,a,b=row;violation=sum(Q(v)*Q(x[i]) for i,v in zip(cols,a))-Q(b)
    margin=Q(1,10**6)*(1+sum(abs(Q(v)*Q(x[i])) for i,v in zip(cols,a))+abs(Q(b)))
    if violation<=margin:return None
    assert -Q(b)<=rhs_exact
    return row,violation**2/sum(Q(v)**2 for v in a),violation,margin

def comparator(weights,x,bounds):
    terms={i:Q(w)/(bounds[i][1]-bounds[i][0]) for i,w in weights.items()}
    constant=-sum(t*Q(x[i]) for i,t in terms.items())
    p={():constant*constant}
    for i,t in terms.items():
        padd(p,(i,),2*constant*t);padd(p,(i,i),t*t)
    for i in terms:
        for j in terms:
            if i<j:padd(p,(i,j),2*terms[i]*terms[j])
    return p

def analyses():
    allresults=read(PACKET/'diagnostic-results.json')['results'];counts=Counter();summaries=[]
    initial=read(PACKET/'initial-baseline-only-results.json')['results']
    for result in allresults:
        name=result['name'].split('-')[0]
        cap=read(PACKET/'native'/f'{name}-default.json');activation=read(PACKET/'native'/f'activation-{name}.json')
        assert cap['baseline_sha']=='8740242d1688072bd9b444cc106a5b2370ccad86'
        assert len(cap['calls'])==1 and len(cap['calls'][0]['observations'])==1
        s=cap['calls'][0]['spec_and_options'];obs=cap['calls'][0]['observations'][0];x=obs['x'][:s['n_cols']]
        assert obs['id']==1 and obs['status']=='optimal'
        ac=activation['path'][0]
        for key in ac['spec']:assert ac['spec'][key]==s[key],key
        assert len(ac['calls'])==1 and ac['calls'][0]['query']==x
        sq,edges,bounds=maps(s);paths=discovered(s,edges,bounds)
        expected=[(p,f) for p in paths for f in product((0,1),repeat=4)]
        assert len(expected)==len(result['records'])==result['orientations']
        assert result['source_paths']==len(paths)
        used=set(bounds)|{sq[i] for i in bounds}|set(edges.values())
        assert result['cache_work']=={'exact_query_conversions':len(used),'normalized_means':len(bounds),'normalized_squares':len(bounds),'normalized_edges':len(edges)}
        means={};seconds={};pairs={}
        for i,(lo,hi) in bounds.items():
            w=hi-lo;means[i]=(Q(x[i])-lo)/w;seconds[i]=(Q(x[sq[i]])-2*lo*Q(x[i])+lo*lo)/(w*w)
        for (i,j),o in edges.items():
            lo,hi=bounds[i];a,b=bounds[j]
            pairs[i,j]=(Q(x[o])-lo*Q(x[j])-a*Q(x[i])+lo*a)/((hi-lo)*(b-a))
        proposals=[];prefix=None
        for index,((path,flags),r) in enumerate(zip(expected,result['records'],strict=True)):
            assert tuple(r['path'])==path and tuple(r['flags'])==flags and r['path_index']==index//16
            m=[f+(1-2*f)*means[i] for i,f in zip(path,flags)]
            q=[f-2*f*means[i]+seconds[i] for i,f in zip(path,flags)]
            p=[]
            for k in range(3):
                i,j=path[k:k+2];f,g=flags[k:k+2]
                p.append(f*g+f*(1-2*g)*means[j]+(1-2*f)*g*means[i]+(1-2*f)*(1-2*g)*pairs[tuple(sorted((i,j)))])
            a=sum(q)-2*p[0]+2*p[1]-2*p[2];d=m[0]-m[1]-m[2]+m[3]
            candidates=[Q(0),Q(8),Q(3)]
            if a>0 and 0<-d/a<8:candidates.append(-d/a)
            u=min(candidates,key=lambda z:1+a*z*z+2*d*z);value=1+a*u*u+2*d*u
            assert Q(r['U'])==u and Q(r['value'])==value and r['violated']==(value<0)
            assert Q(r['score'])==value/(1+8*u+10*u*u)
            poly=polynomial(path,flags,u,bounds)
            assert evaluate(poly,x,sq,edges)==value
            if value<0:
                e=exported(poly,x,sq,edges,bounds)
                assert e is not None and r['export']['row']==e[0]
                assert Q(r['export']['efficacy_squared'])==e[1] and Q(r['export']['violation'])==e[2] and Q(r['export']['margin'])==e[3]
                counts['path_exports']+=1
                if prefix is None:proposals.append((Q(r['score']),path,flags,u,index))
            else:
                assert not r.get('export');counts['nonviolated']+=1
            if index%16==15 and prefix is None and len(proposals)>=32:prefix=index//16+1
            counts['orientations']+=1
        if prefix is None:prefix=len(paths)
        assert result['prefix_paths']==prefix and result['prefix_proposals']==len(proposals)
        assert result['reference_prefix_moment_f_calls']==21*16*prefix
        selected=[];seen=set()
        for *_,idx in sorted(proposals)[:32]:
            row=result['records'][idx]['export']['row'];key=json.dumps(row)
            if key not in seen:seen.add(key);selected.append(idx)
            if len(selected)==8:break
        assert result['selected_records']==selected
        assert [result['records'][i]['export']['row'] for i in selected]==ac['calls'][0]['rows']
        for k in ['best_selected','best_all_source_paths']:
            pool=selected if k=='best_selected' else [i for i,r in enumerate(result['records']) if r.get('export')]
            best=max(pool,key=lambda i:Q(result['records'][i]['export']['efficacy_squared']))
            assert Q(result[k]['efficacy_squared'])==Q(result['records'][best]['export']['efficacy_squared'])
        attempts=[{i:Q(1)} for i in bounds]+[{i:Q(1),j:Q(sign)} for i,j in edges for sign in [-1,1]]
        assert len(attempts)==len(result['cheap_square_attempts'])
        cheap=[]
        for weights,record in zip(attempts,result['cheap_square_attempts'],strict=True):
            assert {int(i):Q(v) for i,v in record['weights'].items()}==weights
            e=exported(comparator(weights,x,bounds),x,sq,edges,bounds)
            assert record['exported']==(e is not None)
            if e is not None:cheap.append((weights,e));counts['comparator_exports']+=1
            else:counts['comparator_no_separation']+=1
            counts['comparator_attempts']+=1
        assert len(cheap)==len(result['cheap_square_exports'])
        for (weights,e),record in zip(cheap,result['cheap_square_exports'],strict=True):
            assert {int(i):Q(v) for i,v in record['weights'].items()}==weights
            assert record['row']==e[0] and Q(record['efficacy_squared'])==e[1]
        assert Q(result['best_cheap_square']['efficacy_squared'])==max(e[1] for w,e in cheap)
        for record in result['squares']:
            i=record['i'];assert Q(record['q_minus_m2'])==seconds[i]-means[i]**2 and Q(record['m_minus_q'])==means[i]-seconds[i]
        for record in result['pairs']:
            i,j=record['pair'];p=pairs[i,j]
            assert Q(record['q_iq_j_minus_p2'])==seconds[i]*seconds[j]-p*p
            assert Q(record['centered_minor'])==(seconds[i]-means[i]**2)*(seconds[j]-means[j]**2)-(p-means[i]*means[j])**2
            assert Q(record['rlt_min'])==min(p,means[i]-p,means[j]-p,1-means[i]-means[j]+p)
        if 'baseline-post-OA' in result['name']:
            old=next(r for r in initial if r['name']==result['name'])
            for k,v in old.items():assert v==result[k],k
        summaries.append({'name':result['name'],'paths':len(paths),'prefix_paths':prefix,'exports':sum(r['violated'] for r in result['records']),'cheap_attempts':len(attempts),'cheap_exports':len(cheap),'negative_node_variances':sum(q-means[i]**2<0 for i,q in seconds.items()),'best_selected_efficacy':math.sqrt(float(Q(result['best_selected']['efficacy_squared']))),'best_all_efficacy':math.sqrt(float(Q(result['best_all_source_paths']['efficacy_squared']))),'best_cheap_efficacy':math.sqrt(float(Q(result['best_cheap_square']['efficacy_squared'])))})
    return dict(counts),summaries

def preservation():
    run=PACKET.parent/'benchmark-41002436370'
    raw=[json.loads(line) for line in (run/'download/bench-41002436370/results.jsonl').read_text().splitlines()]
    by_key={(r['name'],r['arm']):r for r in raw}
    assert len(raw)==len(by_key)==3218
    rows=list(csv.DictReader((run/'download/bench-41002436370/instances.csv').open()))
    assert len(rows)==len({r['instance'] for r in rows})==1609
    finished=lambda r,a:r[a+'_class'] in ['solved','unverified']
    losses=[r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand')]
    gains=[r['instance'] for r in rows if not finished(r,'base') and finished(r,'cand')]
    assert losses==['cvxnonsep_psig20','squfl020-150','squfl040-080','tspn08'] and not gains
    counts={a:dict(Counter(r[a+'_class'] for r in rows)) for a in ['base','cand']}
    sgm={a:math.exp(sum(math.log1p(float(r[a+'_time']) if finished(r,a) else 60) for r in rows)/len(rows))-1 for a in ['base','cand']}
    assert abs(sgm['cand']/sgm['base']-1.0383383188604651)<1e-12
    leads=set((PACKET.parent/'release-35233f68/final-194824b5/raw-source-leads.txt').read_text().splitlines())
    assert len(leads)==45
    leadrows=[r for r in rows if r['instance'] in leads]
    assert all(sum(finished(r,a) for r in leadrows)==14 for a in ['base','cand'])
    leadsgm={a:math.exp(sum(math.log1p(float(r[a+'_time']) if finished(r,a) else 60) for r in leadrows)/45)-1 for a in ['base','cand']}
    assert abs(leadsgm['cand']/leadsgm['base']-1.038408740314)<1e-11
    paired=read(run/'data-review-a/paired-limit-rows.json')
    assert len(paired)==1000
    affected=set();inc=0;dual=0
    def change(base,cand,sense,higher):
        if base is None:return 'missing' if cand is None else 'better'
        if cand is None:return 'worse'
        sign=1 if sense=='min' else -1
        delta=(cand-base)*sign
        if abs(delta)<=1e-6+1e-4*max(1,abs(base)):return 'same'
        return 'better' if (delta>0)==higher else 'worse'
    for p in paired:
        n=p['instance']
        for field in ['objective','bound']:
            for a in ['base','cand']:
                v=by_key[n,a].get(field)
                assert p[field][a]==(None if v is None else v*(1 if p['sense']=='min' else -1))
        iw=change(by_key[n,'base'].get('objective'),by_key[n,'cand'].get('objective'),p['sense'],False)=='worse'
        bw=change(by_key[n,'base'].get('bound'),by_key[n,'cand'].get('bound'),p['sense'],True)=='worse'
        inc+=iw;dual+=bw
        if iw or bw:affected.add(n)
    assert inc==66 and dual==235 and len(affected)==278
    assert affected=={r['name'] for r in read(run/'data-review-b/paired-limit-adverse.json')}
    killed={a:[r['name'] for r in raw if r['arm']==a and r['killed']] for a in ['base','cand']}
    assert len(killed['base'])==4 and len(killed['cand'])==3 and 'parabol_p' in killed['cand']
    wall={a:sum(r['wall'] for r in raw if r['arm']==a) for a in ['base','cand']}
    assert abs(wall['base']-66528.299373605)<1e-6 and abs(wall['cand']-67307.416282582)<1e-6
    return {'unique_raw_name_arm':len(by_key),'unique_instances':len(rows),'classes':counts,'losses':losses,'gains':gains,'csv_full_sgm':sgm,'csv_full_ratio':sgm['cand']/sgm['base'],'lead_count':len(leads),'csv_lead_ratio':leadsgm['cand']/leadsgm['base'],'paired_limits':len(paired),'incumbent_deteriorations':inc,'bound_deteriorations':dual,'directional_adverse_names':len(affected),'killed':killed,'uncapped_wall_sums':wall}

if __name__=='__main__':
    output={'status':'PASS','review_target_sha256':TARGET,'inventory':inventory()}
    output['counts'],output['results']=analyses()
    output['preservation']=preservation()
    (HERE/'independent-results.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))
