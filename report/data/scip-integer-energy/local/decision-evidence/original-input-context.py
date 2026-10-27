"""Read the already-qualified original NL input as exact integer literals.
This is a document/source audit, not a solver invocation or qualification test.
"""
from collections import Counter
import hashlib,json
from pathlib import Path

root=Path('/home/sgusev/work/minlp-campaign/integer-energy/scip/decision-investigation')
p=Path('/home/sgusev/minlp-bench-data/minlplib/nl/ball_mk4_15.nl')
lines=p.read_text().splitlines()
start=lines.index('C0')+1
assert lines[start:start+2]==['o54','90']
t=iter(lines[start+2:]); squares=Counter(); linear=Counter(); cross=Counter()
for _ in range(90):
    op=next(t)
    if op=='o2':
        coef=next(t)
        if coef=='n100':
            assert next(t)=='o5'
            var=next(t); assert var.startswith('v') and next(t)=='n2'
            squares[int(var[1:])]+=100
        else:
            assert coef=='n-98'
            var=next(t); assert var.startswith('v')
            linear[int(var[1:])]-=98
    else:
        assert op=='o16' and [next(t),next(t),next(t)]==['o2','o2','n2']
        a,b=next(t),next(t); assert a.startswith('v') and b.startswith('v')
        cross[tuple(sorted((int(a[1:]),int(b[1:]))))]-=2
assert next(t)=='O0 0'
assert squares==Counter({i:100 for i in range(30)})
assert dict(linear)=={i:-98 for i in range(30)}
pairs=[(0,29),*[(i,i+1) for i in range(1,29,2)]]
assert dict(cross)=={pair:-4 for pair in pairs}
r=lines.index('r'); assert lines[r+1]=='1 -1'
j=lines.index('J0 30');assert lines[j+1:j+31]==[f'{i} 0' for i in range(30)]
output=dict(scope='Read-only exact source-token/document audit of the prequalified input, no solve or feature qualification rerun.',
    input=str(p),input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),variables=30,
    original_nl_header=lines[:10],nonlinear_rows=1,upper_side=-1,
    diagonal_coefficients={str(i):v for i,v in squares.items()},
    linear_coefficients={str(i):v for i,v in linear.items()},
    cross_coefficients=[dict(pair=list(pair),coefficient=coef) for pair,coef in sorted(cross.items())],
    linear_jacobian_additions='all zero',
    identity='q(x)=98*sum_i x_i*(x_i-1)+2*sum_(i,j in matching) (x_i-x_j)^2',
    argument='Each x_i is an explicit integer. Both sums are nonnegative for every integer assignment, so q>=0 and q-(-1)>=1. Bounds are not used. This contradicts q<=-1.',
    normalized_row_residual_lower_bound=1,
    external_reference='No known primal; finite reference dual58.828859. Harness classunverified is preserved; this source argument is independent mathematical evidence, not external reference confirmation.')
q=root/'original-input-context.json'
if q.exists():assert json.loads(q.read_text())==output
else:
 with q.open('x') as f:f.write(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:output[k] for k in ('input_sha256','identity','argument','normalized_row_residual_lower_bound','external_reference')},indent=2))
