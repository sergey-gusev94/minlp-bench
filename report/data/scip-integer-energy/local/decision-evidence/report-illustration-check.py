#!/usr/bin/env python3
"""Independent exact check of one literal NL row; no solver/parser imports."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse, csv, hashlib, json
P=argparse.ArgumentParser()
P.add_argument('--nl',type=Path,default=Path('/home/sgusev/minlp-bench-data/minlplib/nl/ball_mk4_15.nl'))
P.add_argument('--extract',type=Path,default=Path('/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/original-input-context.json'))
P.add_argument('--csv',type=Path,default=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-integer-energy/40581615311/instances.csv'))
P.add_argument('--out',type=Path,default=Path('/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation/report-illustration-check.json'))
a=P.parse_args()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(a.nl)=='6eb378b0a6dd50fc97705ca0bcb03ce7d7fa10e163d504e35eb9c1c40c0ce193'
assert sha(a.extract)=='8df0b678715970928e26c827256e8de0fbfa9df67ed23698adb0ca13267fa975'
raw=a.nl.read_text().splitlines(); lines=[s.split('#',1)[0].strip() for s in raw]
h=[list(map(int,lines[i].split())) for i in range(1,10)]
assert lines[0].split()[0]=='g3' and h[0]==[30,1,1,0,0] and h[1]==[1,0]
assert h[3]==[30,0,0] and h[5]==[0,0,0,30,0] and sum(h[5])==30
assert h[8]==[0,0,0,0,0]  # No common-expression definitions.
b=lines.index('b'); assert lines[b+1:b+31]==['2 -100']*30
assert lines[b+31:b+33]==['r','1 -1'] and lines.count('C0')==1

def clean(p): return {m:c for m,c in p.items() if c}
def add(p,q):
    r=dict(p)
    for m,c in q.items(): r[m]=r.get(m,F(0))+c
    return clean(r)
def mul(p,q):
    r={}
    for m,c in p.items():
        for n,d in q.items():
            k=tuple(sorted(m+n)); r[k]=r.get(k,F(0))+c*d
    return clean(r)
# Independent decoder for the four operator kinds in this particular row.
# Meanings are checked against AMPL MP's opcode/header declarations, not by
# importing or executing its parser, the production reader or auditor code.
i=lines.index('C0')+1; ops=Counter()
def decode():
    global i
    s=lines[i]; i+=1
    if s.startswith('n'): return clean({():F(s[1:])})
    if s.startswith('v'):
        k=int(s[1:]); assert 0<=k<30; return {(k,):F(1)}
    assert s in {'o2','o5','o16','o54'},(i,s)
    ops[s]+=1
    if s=='o2': return mul(decode(),decode())
    if s=='o5':
        p,e=decode(),decode(); assert e=={():F(2)}; return mul(p,p)
    if s=='o16': return {m:-c for m,c in decode().items()}
    n=int(lines[i]); i+=1; p={}
    for _ in range(n): p=add(p,decode())
    return p
assert lines[i:i+2]==['o54','90']
p=decode(); assert lines[i:i+2]==['O0 0','n0']
assert ops['o54']==1 and ops['o5']==30 and ops['o16']==30
j=lines.index('J0 30'); jac=[tuple(map(int,s.split())) for s in lines[j+1:j+31]]
assert jac==[(k,0) for k in range(30)]
for k,c in jac: p=add(p,{(k,):F(c)})
assert p.get((),0)==0 and len(p)==75 and max(map(len,p))==2
M=[(0,29)]+[(k,k+1) for k in range(1,29,2)]
diag={k:p.get((k,k),F(0)) for k in range(30)}; lin={k:p.get((k,),F(0)) for k in range(30)}
cross={m:c for m,c in p.items() if len(m)==2 and m[0]!=m[1]}
assert diag=={k:F(100) for k in range(30)} and lin=={k:F(-98) for k in range(30)}
assert cross=={m:F(-4) for m in M} and Counter(k for m in M for k in m)==Counter(range(30))
# Expand the proposed two sums independently and compare every coefficient.
q={}
for k in range(30): q=add(q,{(k,k):F(98),(k,):F(-98)})
for k,l in M: q=add(q,{(k,k):F(2),(l,l):F(2),(k,l):F(-4)})
assert q==p
# x=0 obeys all variable bounds and gives q=0, so q>=1 would be false.
assert p.get((),F(0))==0
x=json.loads(a.extract.read_text())
assert x['input_sha256']==sha(a.nl) and x['original_nl_header']==raw[:10]
assert (x['variables'],x['nonlinear_rows'],x['upper_side'])==(30,1,-1)
assert x['diagonal_coefficients']=={str(k):100 for k in range(30)}
assert x['linear_coefficients']=={str(k):-98 for k in range(30)}
assert {tuple(t['pair']):t['coefficient'] for t in x['cross_coefficients']}=={m:-4 for m in M}
assert x['linear_jacobian_additions']=='all zero' and x['normalized_row_residual_lower_bound']==1
# One-row reference/class transcription, not a classification or raw audit.
r=next(r for r in csv.DictReader(a.csv.open()) if r['instance']=='ball_mk4_15')
assert r['ref_primal']=='' and r['ref_dual']=='58.828859'
assert r['cand_class']=='unverified' and r['cand_status']=='infeasible'
assert r['cand_objective']==r['cand_bound']==''
mp=Path('/home/sgusev/worktrees/minlp-scip-aliases/src/amplmp')
sem=[mp/'include/mp/nl-opcodes.h',mp/'include/mp/nl-reader.h',mp/'src/nl-reader.cpp']
out={'verdict':'PASS','scope':'Independent literal NL header, bounds, constraint and J0 decoding plus exact coefficient expansion for one report illustration. No raw classification, solver, harness, production parser or auditor-extractor execution/import.','source_sha256':sha(a.nl),'extract_sha256':sha(a.extract),'literal_header':raw[:10],'integer_coordinates_zero_based':list(range(30)),'header_interpretation':'No linear discrete or both/objective nonlinear integer variables; 30 nonlinear-constraint integer variables account for all 30 coordinates.','bounds':'30 lower-only -100 bounds; no upper bounds; not needed by the proof.','constraint':{'index':0,'upper':-1,'lower':'-infinity','sum_terms':90,'combined_monomials':75,'constant':0},'coefficients':{'diagonal_count':30,'diagonal':100,'linear_count':30,'linear':-98,'combined_cross_count':15,'cross':-4,'J0':'30 literal zeros'},'matching_zero_based':M,'matching_covers_every_coordinate_once':True,'opcode_counts':dict(ops),'identity':'q=98*sum_i x_i*(x_i-1)+2*sum_(i,j in M) (x_i-x_j)^2','proof':'For integer t, either t<=0 or t>=1, hence t*(t-1)>=0. Squares are nonnegative. Thus q>=0 on the declared integer domain, contradicting q<=-1. The normalized residual q+1>=1. At x=0, q=0, so do not assert q>=1.','reference_context':{'ref_primal':None,'ref_dual':'58.828859','candidate_class':'unverified','candidate_status':'infeasible','candidate_primal_and_bound':'both absent','classification_changed':False},'primary_format_semantics_sha256':{str(z):sha(z) for z in sem},'inputs_sha256':{str(z):sha(z) for z in (a.nl,a.extract,a.csv)},'actions':{'shared_report_or_source_edit':False,'solver_or_test_run':False,'raw_JSONL_read':False,'auditor_extractor_imported_or_executed':False}}
a.out.write_text(json.dumps(out,indent=2)+'\n')
print('PASS: literal 30-integer NL row, zero J0, exact identity; q>=0 and q+1>=1; UNVERIFIED unchanged.')
