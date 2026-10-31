"""New independent bounded-uniform check over retained complete tiny originals."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'sandbox/checks'))
from exact_check import admit,uniform,value,Refusal

def ge(d,X,Y):
    if d==0:return X>=Y
    if d>0:
        z=Y-X-d*d
        return z<=0 or z*z<=4*d*d*X
    t=-d;z=X-Y-t*t
    return z>=0 and z*z>=4*t*t*Y
nchecks=0
for source in json.loads((R/'independent-originals.json').read_text()):
 for B in (Q(1,2),Q(2),Q(3),Q(5),Q(7),Q(12)):
    f=admit(source,B);r=f['r'];j=r+2;g=f['g'];alpha=f['alpha'];sigma=f['sigma'];b=f['b']
    if j not in f['counts'] or B<g*j:expected=True
    else:
        star=min(B,-g*alpha/sigma) if sigma<0 else B
        U=lambda k:(star-g*k)*(alpha+sigma*k)
        expected=ge(2*b,U(r),U(j))
    if uniform(f)!=expected:raise ValueError('uniform predicate disagreement')
    if not expected:
        try:value(f,star+f['offset'])
        except Refusal:pass
        else:raise ValueError('negative critical witness was accepted')
    nchecks+=1
print('PASS complete odd-cycle/fractional-g bounded-uniform and failing-critical-witness checks:',nchecks)
print('All source originals are retained in independent-originals.json; arithmetic is stdlib Fraction only.')
