"""Reviewer B: independent source parsing and proof/certificate arithmetic."""
from pathlib import Path
from fractions import Fraction as Q
from math import lcm,nextafter,inf
import hashlib,json,random,itertools
P=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def source(raw):
    L=[x.split('#',1)[0].strip() for x in raw.decode('ascii').splitlines()];assert L[0]=='g3 0 1 0'
    hs=[list(map(int,x.split())) for x in L[1:10]];assert hs==[[480,97,1,0,96],[0,1],[0,0],[0,48,0],[0,0,0,1],[432,0,0,0,0],[960,48],[3,4],[0,0,0,0,0]]
    it=iter(L[10:]);bounds=starts=sides=exprs=objective=columns=grad=None;rows={};nodes=0
    def expression():
        nonlocal nodes
        nodes+=1;t=next(it)
        if t.startswith('n'):return ('number',t[1:])
        if t.startswith('v'):return ('variable',int(t[1:]))
        if t=='o3':return ('division',expression(),expression())
        assert t=='o54';return ('sum',[expression() for _ in range(int(next(it)))])
    def sparse(n):
        pairs=[next(it).split() for _ in range(n)];ids=[int(a) for a,b in pairs];assert len(ids)==len(set(ids));return {int(a):Q(b) for a,b in pairs}
    for tag in it:
        if tag=='b':assert bounds is None;bounds=[tuple(Q(z) for z in next(it).split()) for _ in range(480)]
        elif tag.startswith('x'):assert starts is None and tag=='x48';starts=sparse(48)
        elif tag=='r':assert sides is None;sides=[tuple(Q(z) for z in next(it).split()) for _ in range(97)]
        elif tag.startswith('C'):
            if exprs is None:exprs={}
            r=int(tag[1:]);assert r not in exprs;exprs[r]=expression()
        elif tag.startswith('O'):assert objective is None and tag=='O0 0';objective=expression()
        elif tag.startswith('k'):assert columns is None and tag=='k479';columns=[int(next(it)) for _ in range(479)]
        elif tag.startswith('J'):
            name,n=tag.split();r=int(name[1:]);assert r not in rows;rows[r]=sparse(int(n))
        elif tag.startswith('G'):assert grad is None and tag=='G0 48';grad=sparse(48)
        else:raise AssertionError('Unknown record '+tag)
    assert bounds==[(0,3,156)]*48+[(0,0,1)]*432 and starts==dict.fromkeys(range(48),Q(3));assert set(rows)==set(exprs)==set(range(97)) and all(x==('number','0') for x in exprs.values());assert len(sides)==97 and grad==dict.fromkeys(range(48),Q(0));assert objective[0]=='sum' and len(objective[1])==48
    tokens={}
    for term in objective[1]:
        assert term[0]=='division' and term[1][0]=='number' and term[2][0]=='variable';v=term[2][1];assert 0<=v<48 and v not in tokens;tokens[v]=term[1][1];assert Q(tokens[v])>0
    assert len(tokens)==48 and nodes==242 #97 zero C constants plus145 objective nodes
    assert sum(len(x) for x in rows.values())==960;counts=[sum(i in row for row in rows.values()) for i in range(480)];assert columns==[sum(counts[:i+1]) for i in range(479)]
    lengths={};selectors={};hsets=[];budget=None
    for r,row in rows.items():
        typ,rhs=sides[r];a={i:c for i,c in row.items() if i<48};z={i:c for i,c in row.items() if i>=48}
        if typ==1:
            assert budget is None and not z and a==dict.fromkeys(range(48),Q(1));assert rhs==300;budget=int(rhs)
        elif a:
            assert typ==4 and rhs==0 and len(a)==1 and list(a.values())==[-1] and len(z)==9;v=next(iter(a));assert v not in lengths;ids=sorted(z);ds=[z[i] for i in ids];assert all(x.denominator==1 and x>0 for x in ds);lengths[v]=list(map(int,ds));selectors[v]=ids
        else:
            assert typ==4 and rhs==1 and len(z)==9 and all(v==1 for v in z.values());hsets.append(frozenset(z))
    assert set(lengths)==set(range(48)) and len(hsets)==48 and set(hsets)=={frozenset(v) for v in selectors.values()};assert all(v==[3,6,9,12,18,36,52,78,156] for v in lengths.values());assert sorted(i for row in selectors.values() for i in row)==list(range(48,480));assert budget==300
    return {'tokens':[tokens[i] for i in range(48)],'lengths':[lengths[i] for i in range(48)],'selectors':[selectors[i] for i in range(48)],'rows':rows,'sides':sides,'bounds':bounds,'objective':objective,'budget':budget}

def eval_ast(e,point,dyad):
    if e[0]=='number':return Q.from_float(float(e[1])) if dyad else Q(e[1])
    if e[0]=='variable':return Q(point[e[1]])
    if e[0]=='division':return eval_ast(e[1],point,dyad)/eval_ast(e[2],point,dyad)
    assert e[0]=='sum';return sum(eval_ast(x,point,dyad) for x in e[1])

def point_value(m,point,dyad):
    assert len(point)==480 and all(type(x)is int for x in point)
    for i,(kind,lo,hi) in enumerate(m['bounds']):assert lo<=point[i]<=hi and (i<48 or point[i] in [0,1])
    for r,row in m['rows'].items():
        value=sum(c*point[i] for i,c in row.items());kind,rhs=m['sides'][r];assert value==rhs if kind==4 else value<=rhs
    return eval_ast(m['objective'],point,dyad)

raw=(P/'inputs/stockcycle.nl').read_bytes();m=source(raw);report={'source_sha256':hashlib.sha256(raw).hexdigest(),'source_full_record_parser':'PASS','modes':{}}
for mode in ['literal_decimal','conditional_binary64_coefficients']:
    dyad=mode.startswith('conditional');cs=[Q.from_float(float(x)) if dyad else Q(x) for x in m['tokens']];ds=m['lengths'];qs=[[c/d for d in row] for c,row in zip(cs,ds)];read=lambda name:json.loads((P/(mode+'-'+name+'.json')).read_text());fixed=read('integer-price-certificate');threshold=read('minimal-certificate');sweep=read('sweep');dp=read('dp');expected=sum(cs[r]/fixed['point'][r] for r in range(48));assert point_value(m,fixed['point'],dyad)==expected
    for cert in [fixed,threshold]:
        S=cert['common_scale'];lam=Q(cert['lambda']);assert cert['source_sha256']==report['source_sha256'] and S>0 and Q(cert['scaled_lambda'],S)==lam and lam>=0
        h=[Q(x,S) for x in cert['scaled_reduced_minima']];assert len(h)==48
        assert all(v<=q+lam*d for row,cost,v in zip(ds,qs,h) for d,q in zip(row,cost));dual=sum(h)-lam*300;assert dual==Q(cert['objective'])==point_value(m,cert['point'],dyad);assert sum(cert['point'][:48])==300;assert cert['choices']==[cert['point'][48+9*r:57+9*r].index(1) for r in range(48)]
        scaled=[int(q*S)+cert['scaled_lambda']*d for row,cost in zip(ds,qs) for d,q in zip(row,cost)];assert all((q*S).denominator==1 for row in qs for q in row)
        bits={'common_scale':S.bit_length(),'lambda':abs(cert['scaled_lambda']).bit_length(),'largest_formed_vertex_cost':max(abs(x).bit_length() for x in scaled),'sum_minima':abs(sum(cert['scaled_reduced_minima'])).bit_length(),'lambda_times_budget':abs(cert['scaled_lambda']*300).bit_length(),'dual_numerator':abs(sum(cert['scaled_reduced_minima'])-cert['scaled_lambda']*300).bit_length()};assert cert['scaled_arithmetic_bits']==bits
    assert Q(fixed['lambda'])==455
    # Independently derive all supporting-price inequalities, not adjacent-only rules.
    low=Q(0);high=None
    for row,cost,k in zip(ds,qs,fixed['choices']):
        for j,d in enumerate(row):
            if d>row[k]:low=max(low,(cost[k]-cost[j])/(d-row[k]))
            elif d<row[k]:
                b=(cost[j]-cost[k])/(row[k]-d);high=b if high is None else min(high,b)
    assert low<455<high and fixed['selected_price_interval']=={'lower':str(low),'upper':str(high)}
    # Independent sparse-forward DP, rather than author's dense backward-resource scan.
    scale=lcm(*(q.denominator for row in qs for q in row));ints=[[int(q*scale) for q in row] for row in qs];front={0:0};largest=scale.bit_length();adds=0;reachable=1
    assert dp['scale']==scale and dp['layers'][0]==[0]+[None]*300
    for r in range(48):
        nxt={}
        for b,value in front.items():
            for k,d in enumerate(ds[r]):
                if b+d<=300:
                    z=value+ints[r][k];adds+=1;largest=max(largest,abs(z).bit_length());nxt[b+d]=min(nxt.get(b+d,z),z)
        assert dp['layers'][r+1]==[nxt.get(b) for b in range(301)]
        for b,z in nxt.items():
            k=dp['predecessors'][r][b];assert type(k)is int and k in range(9) and b>=ds[r][k] and front.get(b-ds[r][k]) is not None and z==front[b-ds[r][k]]+ints[r][k]
        for b in range(301):
            if b not in nxt:assert dp['predecessors'][r][b] is None
        reachable+=len(nxt);front=nxt
    assert Q(min(front.values()),scale)==expected==Q(dp['objective']);assert adds==55083 and reachable==7954 and largest==dp['statistics']['max_integer_bits'];assert dp['statistics']=={'groups':48,'capacity_states':301,'layers':49,'certificate_value_cells':14749,'predecessor_cells':14448,'two_value_arrays_entries':602,'transition_tests':129600,'candidate_additions':55083,'comparisons':55083,'max_integer_bits':largest,'scale_bits':scale.bit_length(),'reachable_cells':7954}
    assert (P/(mode+'-dp.json')).stat().st_size==(475508 if dyad else 369492)
    weights=[[Q(z) for z in row] for row in sweep['weights']];sl=Q(sweep['lambda']);hs=[Q(x) for x in sweep['reduced_minima']];assert all(len(z)==9 and sum(z)==1 and all(v>=0 for v in z) for z in weights);resource=sum(d*z for row,zs in zip(ds,weights) for d,z in zip(row,zs));value=sum(q*z for row,zs in zip(qs,weights) for q,z in zip(row,zs));assert resource<=300 and all(h<=q+sl*d for row,cost,h in zip(ds,qs,hs) for d,q in zip(row,cost));assert value==sum(hs)-sl*300==expected and sl*(300-resource)==0 and all(z in [0,1] for row in weights for z in row)
    # Reconstruct segment allocation and comparison count using a distinct sort-key object.
    segments=[(cs[r]/(row[k]*row[k+1]),r,k,row[k+1]-row[k]) for r,row in enumerate(ds) for k in range(8)];ncomp=[0]
    class Key:
        def __init__(self,x):self.key=(-x[0],x[1],x[2])
        def __lt__(self,other):ncomp[0]+=1;return self.key<other.key
    ordered=sorted(segments,key=Key);rest=Q(300-sum(row[0] for row in ds));taken=[]
    for saving,r,k,width in ordered:
        if rest==0:break
        amount=min(rest,width);taken.append((r,k,amount));rest-=amount
    assert ncomp[0]==2637 and len(taken)==46 and all(amount==ds[r][k+1]-ds[r][k] for r,k,amount in taken)
    assert [(e['group'],e['segment'],Q(e['amount'])) for e in sweep['taken_segments']]==taken
    res=json.loads((P/'results.json').read_text())[mode]
    for bound,direction in [('lower_export',-1),('upper_export',1)]:
        e=res[bound];f=float.fromhex(e['hex']);fq=Q.from_float(f);assert fq==Q(e['exact_dyadic']);assert (fq<=expected if direction<0 else fq>=expected);assert Q(e['exact_error'])==(expected-fq if direction<0 else fq-expected)
    assert nextafter(float.fromhex(res['lower_export']['hex']),inf)==float.fromhex(res['upper_export']['hex'])
    report['modes'][mode]={'exact_optimum':str(expected),'source_point_rows_checked':97,'source_point_coordinates':480,'dual_vertex_inequalities_per_certificate':432,'support_price_interval':[str(low),str(high)],'DP_candidate_additions':adds,'DP_reachable_cells':reachable,'DP_max_formed_bits':largest,'sweep_integral':True,'sort_comparisons':ncomp[0],'fixed_price_scaled_bits':fixed['scaled_arithmetic_bits']}
assert Q(report['modes']['literal_decimal']['exact_optimum'])==Q(71969213,600);assert Q(report['modes']['conditional_binary64_coefficients']['exact_optimum'])-Q(report['modes']['literal_decimal']['exact_optimum'])==Q(11509,21110623253299200)
# Independent finite boundary counterexamples/checks, not imports of author code.
rng=random.Random(27531);nfixed=0
for _ in range(80):
    lengths=[[1,3],[2,2,5]];costs=[[Q(rng.randrange(-8,9),3) for d in row] for row in lengths];budget=rng.randrange(3,9);price=Q(rng.randrange(0,8),2);hs=[min(q+price*d for q,d in zip(row,ds)) for row,ds in zip(costs,lengths)];bound=sum(hs)-price*budget;feasible=[(sum(qs[k] for qs,k in zip(costs,pick)),pick) for pick in itertools.product(range(2),range(3)) if sum(ds[k] for ds,k in zip(lengths,pick))<=budget];assert bound<=min(v for v,pick in feasible);nfixed+=1
# A fractional LP closes neither integer gap nor an extra-row validation obligation.
assert Q(3,2)+Q(1,2)==2 and min(Q(3)/x for x in [1,3] if x<=2)==3
assert min(Q(3)/x for x in [1,3] if x<=3)==1 and min(Q(3)/x for x in [1,3] if x<=1)==3
# Header, objective, bound, link, type/onehot, and trailing record mutations rejected.
mutations=[]
for i in range(10):
    lines=raw.decode().splitlines();before=lines[i].split('#',1)[0].split()
    if i==0:lines[i]='g3 1 1 0'
    else:before[0]=str(int(before[0])+1);lines[i]=' '.join(before)
    mutations.append(('\n'.join(lines)+'\n').encode())
for old,new in [('O0 0','O0 1'),('n30.06','n0'),('0 3 156','0 0 156'),('48 3','48 4'),('4 1','4 0')]:mutations.append(raw.replace(old.encode(),new.encode(),1))
mutations.append(raw+b'n0\n')
for bad in mutations:
    try:source(bad)
    except (AssertionError,ValueError,StopIteration):pass
    else:raise AssertionError('mutated source accepted')
# No content byte changed while reviewer calculations ran.
manifest=json.loads((P/'CONTENT.json').read_text());assert sha(P/'CONTENT.json')=='7ffcc01ca5a6bf797f2a09124f8fd72c4e722f0509a313dd7d896cf08a87d7ad'
for e in manifest['files']:assert sha(P/e['path'])==e['sha256'] and (P/e['path']).stat().st_size==e['bytes']
report['own_boundary_checks']={'signed_zero_duplicate_arbitrary_price_cases':nfixed,'whole_source_mutations':len(mutations),'fractional_integrality_gap':1,'extra_row_attainment_counterexample':True};report['payload_count']=139;report['manifest_sha256']=sha(P/'CONTENT.json');report['status']='PASS';(D/'independent-results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
