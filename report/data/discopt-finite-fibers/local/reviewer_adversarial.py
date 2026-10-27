"""Independent original-grid checks for private image and domain interactions."""
import math
import random
import time
from fractions import Fraction as F
from itertools import product
import discopt.modeling as dm
from discopt.solvers.finite_fibers import prove, solve

rng = random.Random(1782309)
checked = returned = 0
for kind in ('copies', 'bits', 'plain'):
    for case in range(120):
        m = dm.Model()
        a = rng.choice((-3, -2, -1, 1, 2, 3))
        b = rng.randrange(-12, 13)
        c = rng.randrange(-8, 9)
        maximize = rng.choice((False, True))
        hole = rng.choice((False, True))
        cutoff = rng.randrange(0, 50)
        expected = []
        if kind == 'copies':
            y = m.continuous('y', lb=-5, ub=7)
            bounds = [(rng.randrange(-5, 1), rng.randrange(1, 8)) for _ in range(2)]
            z = [m.integer(f'z{k}', lb=lo, ub=hi) for k,(lo,hi) in enumerate(bounds)]
            for child in z:
                m.subject_to(y == child)
            m.subject_to(y*y <= cutoff)
            objective = a*y*y+b*y+c+(0/z[0] if hole else 0)
            for i in range(-5,8):
                if all(lo <= i <= hi for lo,hi in bounds) and i*i <= cutoff and (i or not hole):
                    expected.append(F(a*i*i+b*i+c))
        elif kind == 'bits':
            y = m.continuous('y', lb=0, ub=7)
            bits = [m.binary(f'b{k}') for k in range(3)]
            m.subject_to(y == sum(2**k*v for k,v in enumerate(bits)))
            m.subject_to(y*y <= cutoff)
            h = rng.randrange(3)
            objective = a*y*y+b*y+c+(0/bits[h] if hole else 0)
            for xs in product((0,1), repeat=3):
                i = sum(2**k*v for k,v in enumerate(xs))
                if i*i <= cutoff and (xs[h] or not hole):
                    expected.append(F(a*i*i+b*i+c))
        else:
            x=m.integer('x',lb=-4,ub=5)
            y=m.integer('y',lb=-3,ub=4)
            m.subject_to(x*x+y*y <= cutoff)
            objective=a*x*x+b*x*y+c*y*y+(0/x if hole else 0)
            for i,j in product(range(-4,6),range(-3,5)):
                if i*i+j*j<=cutoff and (i or not hole):
                    expected.append(F(a*i*i+b*i*j+c*j*j))
        (m.maximize if maximize else m.minimize)(objective)
        result=prove(m, deadline=time.perf_counter()+3)
        checked+=1
        if result is not None:
            assert expected, (kind,case,'false nonempty')
            optimum=(max if maximize else min)(expected)
            assert result[0]*result[1]==optimum,(kind,case,result,optimum)
            returned+=1
print({'independent_original_grid_models':checked,'completed_proofs_checked':returned})
