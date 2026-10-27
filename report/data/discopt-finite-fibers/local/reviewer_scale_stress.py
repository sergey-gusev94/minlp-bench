import math,time,resource
import discopt.modeling as dm
from discopt.modeling.core import Constant
from discopt.solvers.finite_fibers import prove
m=dm.Model(); xs=[m.integer(f'x{k}',lb=1,ub=2) for k in range(9)]
monomials=[Constant(1)]
for mask in range(1,512):
    bit=(mask&-mask).bit_length()-1
    monomials.append(monomials[mask^(1<<bit)]*xs[bit])
numbers=[];candidate=2**52+1
while len(numbers)<512:
    if all(math.gcd(candidate,p)==1 for p in numbers):numbers.append(candidate)
    candidate+=2
terms=[monomial/((Constant(p)**8)**8) for monomial,p in zip(monomials,numbers)]
while len(terms)>1:terms=[terms[k]+terms[k+1] for k in range(0,len(terms),2)]
e=terms[0];m.minimize(e)
for _ in range(32):m.subject_to(e<=0)
start=time.perf_counter();r=prove(m,deadline=start+2.0)
print('elapsed',time.perf_counter()-start,'answer',r,'maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
