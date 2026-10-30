"""Distinct exact model/certificate boundary checks. Only private authored imports."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from copy import deepcopy
import json,random
import diagnostic as d
import verify as v
H=Path(__file__).resolve().parent
counts={}
def mark(k):counts[k]=counts.get(k,0)+1
def refuses(call):
    try:call()
    except (d.Refusal,ValueError,AssertionError):return
    raise AssertionError('expected refusal')
def enumeration(ds,qs,B):
    vals=[sum(row[k] for row,k in zip(qs,choice)) for choice in product(*(range(len(row)) for row in ds)) if sum(row[k] for row,k in zip(ds,choice))<=B]
    return min(vals) if vals else None

def vertices(ds,qs,B):
    answers=[];R=len(ds)
    for choice in product(*(range(len(row)) for row in ds)):
        if sum(row[k] for row,k in zip(ds,choice))<=B:answers.append(sum(row[k] for row,k in zip(qs,choice)))
    for r in range(R):
        others=[i for i in range(R) if i!=r]
        for choice in product(*(range(len(ds[i])) for i in others)):
            used=sum(ds[i][k] for i,k in zip(others,choice));cost=sum(qs[i][k] for i,k in zip(others,choice))
            for a,b in combinations(range(len(ds[r])),2):
                alpha=F(B-used-ds[r][a],ds[r][b]-ds[r][a])
                if 0<=alpha<=1:answers.append(cost+(1-alpha)*qs[r][a]+alpha*qs[r][b])
    return min(answers) if answers else None

rng=random.Random(91835)
for _ in range(120):
    R=rng.randrange(1,5);ds=[[rng.randrange(1,7) for k in range(rng.randrange(1,5))] for r in range(R)];qs=[[F(rng.randrange(-10,11),rng.randrange(1,8)) for k in row] for row in ds];B=rng.randrange(0,21);cert=d.solve_dp(ds,qs,B);expected=enumeration(ds,qs,B)
    assert (F(cert['objective']) if cert['status']=='optimal' else None)==expected;v.check_dp(ds,qs,B,cert);mark('DP_vs_complete_integer_choices_signed_zero_duplicates')
for _ in range(100):
    R=rng.randrange(1,4);ds=[sorted(rng.sample(range(1,9),rng.randrange(2,5))) for r in range(R)];cs=[F(rng.randrange(1,20),rng.randrange(1,6)) for r in range(R)];qs=[[c/x for x in row] for c,row in zip(cs,ds)];B=rng.randrange(0,25);cert=d.sweep(ds,qs,B);expected=vertices(ds,qs,B)
    if expected is None:assert cert['status']=='infeasible'
    else:assert cert['objective']==expected;v.check_sweep(ds,qs,B,cert)
    mark('sweep_vs_independent_full_fractional_vertices_and_dual')
for ds,qs,B in [([[1,3]],[[F(3),F(1)]],2),([[1,3]],[[F(3),F(1)]],10),([[1,3],[1,3]],[[F(3),F(1)],[F(3),F(1)]],4)]:
    cert=d.sweep(ds,qs,B);v.check_sweep(ds,qs,B,cert);assert cert['objective']==vertices(ds,qs,B);mark('fractional_last_segment_unused_budget_or_tie')
cert=d.sweep([[1,3]],[[F(3),F(1)]],2);assert not cert['integral'] and d.solve_dp([[1,3]],[[F(3),F(1)]],2)['objective']-cert['objective']==1
for action in [lambda:d.solve_dp([[0]],[[F(1)]],5),lambda:d.solve_dp([[True]],[[F(1)]],5),lambda:d.solve_dp([[1]],[[F(1)]],True),lambda:d.solve_dp([[1]],[[F(1)]],-1),lambda:d.solve_dp([[1]],[[F(1)]],100000),lambda:d.solve_dp([[1]*1000],[[F(1)]*1000],2000),lambda:d.solve_dp([[1]],[[F(1<<600)]],1),lambda:d.solve_dp([[1]],[[F(1,1<<600)]],1),lambda:d.solve_dp([[1]]*4,[[F(1<<510)]]*4,4),lambda:d.sweep([[1,3]],[[F(0),F(0)]],3),lambda:d.sweep([[1,3]],[[-F(3),-F(1)]],3),lambda:d.sweep([[1,1]],[[F(3),F(3)]],3)]:refuses(action);mark('resource_bit_type_or_source_scope_refusal')
for q in [F(1,10),-F(1,10),F(1,1<<1100),-F(1,1<<1100),F(1)+F(1,1<<54)]:
    lo=d.outward(q,'lower');hi=d.outward(q,'upper');assert F(lo['exact_dyadic'])<=q<=F(hi['exact_dyadic']);mark('exact_outward_bound_boundary')
for q in [F(10**400),F(10**19),-F(10**19)]:refuses(lambda q=q:d.outward(q,'lower'));mark('overflow_or_effective_infinity_refusal')
for _ in range(50):
    ds=[[1,3],[1,2,4]];cs=[F(rng.randrange(1,20)),F(rng.randrange(1,20))];qs=[[c/x for x in row] for c,row in zip(cs,ds)];B=rng.randrange(2,8);price=F(rng.randrange(0,20),3);scan=d.fixed_price(ds,qs,B,price);best=enumeration(ds,qs,B);assert scan['dual_bound']<=best
    if scan['attains_global_bound']:assert scan['selected_cost']==best
    mark('arbitrary_price_lower_bound_and_attainment_safety')
scan=d.fixed_price([[1,3]],[[F(3),F(1)]],2,F(1));assert not scan['attains_global_bound'] and scan['dual_bound']<=3;mark('fractional_gap_not_closed_by_source_selection')
raw=(H/'inputs/stockcycle.nl').read_bytes();lines=raw.decode().splitlines()
for i in range(1,10):
    bad=lines[:];s=bad[i].split('#',1)[0].split();s[0]=str(int(s[0])+1);bad[i]=' '.join(s);refuses(lambda bad=bad:d.parse_nl(('\n'.join(bad)+'\n').encode()));mark('every_header_record_mutation')
for old,new in [('O0 0','O0 1'),('C0\nn0','C0\nn1'),('n30.06\nv0','n30.06\nv1'),('n30.06','n0'),('n30.06','n-1'),('J1 10','J1 9'),('0 -1\n48 3','0 -2\n48 3'),('48 1\n49 1','48 2\n49 1'),('0 0 1','0 0 2')]:
    source=raw.decode();assert old in source;bad=source.replace(old,new,1).encode();refuses(lambda bad=bad:d.parse_nl(bad));mark('whole_source_required_premise_mutation')
refuses(lambda:d.parse_nl(raw+b'n0\n'));mark('trailing_source_refusal')
original=v.source(raw)
for mode in ['literal_decimal','conditional_binary64_coefficients']:
    minimal=json.loads((H/(mode+'-minimal-certificate.json')).read_text());v.check_minimal(original,mode,minimal);v.check_minimal(original,mode,json.loads((H/(mode+'-integer-price-certificate.json')).read_text()))
    for mutation in ['dual_high','point','source','lambda','scale']:
        c=deepcopy(minimal)
        if mutation=='dual_high':c['scaled_reduced_minima'][0]+=1
        elif mutation=='point':c['point'][0]+=1
        elif mutation=='source':c['source_sha256']='0'*64
        elif mutation=='lambda':c['lambda']='-1';c['scaled_lambda']=-c['common_scale']
        else:c['common_scale']+=1
        refuses(lambda c=c:v.check_minimal(original,mode,c));mark('minimal_primal_dual_certificate_mutation')
    cs=original['literal_costs' if mode=='literal_decimal' else 'binary64_costs'];ds=original['lengths'];qs=[[c/x for x in row] for c,row in zip(cs,ds)];dp=json.loads((H/(mode+'-dp.json')).read_text())
    for delta in [-1,1]:
        bad=deepcopy(dp);bad['layers'][1][3]+=delta;refuses(lambda bad=bad:v.check_dp(ds,qs,300,bad));mark('DP_Bellman_under_or_overstatement_mutation')
    bad=json.loads((H/(mode+'-sweep.json')).read_text());bad['reduced_minima'][0]=str(F(bad['reduced_minima'][0])+1);refuses(lambda:v.check_sweep(ds,qs,300,bad));mark('sweep_dual_mutation')
    # Nearby but different binary64 numerator is a distinct mathematical source model.
    assert F.from_float(float('30.06'))!=F('30.06');mark('decimal_vs_exact_dyadic_not_conflated')
out={'status':'PASS','cases':counts,'total_cases':sum(counts.values()),'imports':'Only standard library and these two independently authored private modules; no saved scientific/native code.'};(H/'checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
