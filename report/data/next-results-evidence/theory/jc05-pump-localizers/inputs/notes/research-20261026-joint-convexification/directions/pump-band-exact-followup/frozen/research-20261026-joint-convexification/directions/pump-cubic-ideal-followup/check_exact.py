"""Exact four-atom pump witness beyond every affine head multiplier.

Uses the standard library only. Writes only beside this file. The proof
and scope are in note.md; this checker is not independent proof review.
"""

from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math


HERE = Path(__file__).resolve().parent
A = F('34.92732674')
B = F('2.03724124')
D = F('83.61644904')  # Network loss included, two operating pumps.
HEAD = F('12.9')
E = B / (2*A)
RADICAND = D/A + E*E
DELTA = HEAD/A
CENTER = F(29, 20)
ATOMS = [(F(6,25), F(7,10)), (F(7,20), F(137,170)),
         (F(23,50), F(7,10)), (F(1,2), F(82,85))]


def solve(matrix, rhs):
    rows = [list(row)+[value] for row, value in zip(matrix, rhs)]
    n = len(rows)
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [value/divisor for value in rows[col]]
        for i in range(n):
            if i != col:
                factor = rows[i][col]
                rows[i] = [x-factor*y for x,y in zip(rows[i],rows[col])]
    return [row[-1] for row in rows]


# Quadratic-field elements represent a+b*sqrt(RADICAND).
def add(x,y):
    return (x[0]+y[0],x[1]+y[1])


def scale(x,c):
    return (x[0]*c,x[1]*c)


def multiply(x,y):
    return (x[0]*y[0]+RADICAND*x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def sign(x):
    a,b = x
    if not b:
        return (a>0)-(a<0)
    if not a:
        return (b>0)-(b<0)
    if (a>0)==(b>0):
        return (a>0)-(a<0)
    difference = a*a-b*b*RADICAND
    return ((difference>0)-(difference<0))*((a>0)-(a<0))


def poly_add(target, source, factor=F(1)):
    for exponent, coefficient in source.items():
        target[exponent] = add(target.get(exponent,(F(0),F(0))),
                               scale(coefficient,factor))


def poly_multiply(left,right):
    result = {}
    for (i,j),x in left.items():
        for (k,l),y in right.items():
            exponent = (i+k,j+l)
            result[exponent] = add(result.get(exponent,(F(0),F(0))),multiply(x,y))
    return result


def poly_power(poly,degree):
    result = {(0,0):(F(1),F(0))}
    for _ in range(degree):
        result = poly_multiply(result,poly)
    return result


def rational_upper(x,denominator):
    # A floating estimate starts the search; exact comparisons certify it.
    estimate = float(x[0])+float(x[1])*math.sqrt(float(RADICAND))
    integer = math.ceil(estimate*denominator)
    while sign(add((F(integer,denominator),F(0)),scale(x,-1))) < 0:
        integer += 1
    while sign(add((F(integer-1,denominator),F(0)),scale(x,-1))) >= 0:
        integer -= 1
    return F(integer,denominator)


def main():
    source = (HERE.parents[2]/'research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms')
    source_bytes = source.read_bytes()
    source_text = source_bytes.decode()
    source_markers = [
        'x146 - 2.03724124*x147 - 34.92732674*x148 + 63.61644904*x149 =E= 0',
        'sqr(x224) - x836 =E= 0', 'x435 - 5*x836 =E= 0',
        'x254.fx = 4.1;', 'x266.fx = 4;',
        'sqr(x362) - x926 =E= 0', 'POWER(x362,3) - x927 =E= 0',
        'sqr(x542) - x986 =E= 0', 'POWER(x542,3) - x987 =E= 0',
        'x362*x542 - x147 =E= 0', 'x542*x926 - x767 =E= 0',
        'x362*x986 - x766 =E= 0',
        '17.4714791*x765 - 39.98407808*x766',
        '+ 134.55943082*x767 - 135.88441782*x768 =L= 0',
        'x764.up = 42.066542469172;'
    ]
    assert all(marker in source_text for marker in source_markers)
    def g(q,w):
        return A*w*w+B*q*w-D*q*q-HEAD
    values = [g(q,w) for q,w in ATOMS]
    equations = [[F(1)]*4, values,
                 [q*v for (q,w),v in zip(ATOMS,values)],
                 [w*v for (q,w),v in zip(ATOMS,values)]]
    weights = solve(equations,[F(1),F(0),F(0),F(0)])
    assert min(weights)>0 and sum(weights)==1
    for row,value in zip(equations,[F(1),F(0),F(0),F(0)]):
        assert sum(x*y for x,y in zip(row,weights))==value
    kappa = F('0.309838295393634')
    cost_upper = F('42.066542469172')
    powers = []
    for q,w in ATOMS:
        assert F(6,25)<=q<=F(29,50) and F(7,10)<=w<=1
        power = (F('17.4714791')*w**3-F('39.98407808')*q*w*w
                 +F('134.55943082')*q*q*w-F('135.88441782')*q**3)
        assert 0<=power<=kappa*cost_upper
        powers.append(power)
        assert sign((w+E*q,-q))>0  # u=w+(e-r)q is positive even off the fiber.
    moments = {(i,j):sum(p*q**i*w**j for p,(q,w) in zip(weights,ATOMS))
               for i in range(4) for j in range(4-i)}
    # On g=0, tu=delta and t>0. Reduce (t-center)^6/t^3 to degree three.
    t = {(0,1):(F(1),F(0)),(1,0):(E,F(1))}
    u = {(0,1):(F(1),F(0)),(1,0):(E,F(-1))}
    numerator = [-CENTER**3,3*CENTER**2,-3*CENTER,F(1)]
    coefficients = [sum(numerator[i]*numerator[k-i]
                        for i in range(4) if 0<=k-i<4) for k in range(7)]
    polynomial = {}
    for k,coefficient in enumerate(coefficients):
        if k<3:
            poly_add(polynomial,poly_power(u,3-k),coefficient/DELTA**(3-k))
        else:
            poly_add(polynomial,poly_power(t,k-3),coefficient)
    field_value = (F(0),F(0))
    for exponent,coefficient in polynomial.items():
        field_value = add(field_value,scale(coefficient,moments[exponent]))
    assert sign(field_value)<0
    denominator = 10**10
    rational_cut = {exponent:rational_upper(coefficient,denominator)
                    for exponent,coefficient in polynomial.items()}
    for exponent,coefficient in polynomial.items():
        error = add((rational_cut[exponent],F(0)),scale(coefficient,-1))
        assert sign(error)>=0
        assert sign(add(error,(F(-1,denominator),F(0))))<0
    rational_value = sum(coefficient*moments[exponent]
                         for exponent,coefficient in rational_cut.items())
    assert rational_value < -F(1,2400)
    result = dict(status='exact four-atom separation passed',
                  source_path=str(source.relative_to(HERE.parents[2])),
                  source_sha256=hashlib.sha256(source_bytes).hexdigest(),
                  source_markers_checked=len(source_markers),
                  atoms=[[str(q),str(w)] for q,w in ATOMS],
                  weights=list(map(str,weights)),
                  head_multipliers=['1','q','w'],
                  exact_head_residuals=['0','0','0'],
                  box_and_power_epigraph_verified=True,
                  radicand=str(RADICAND),center=str(CENTER),
                  algebraic_cut_value=[str(x) for x in field_value],
                  rational_cut={f'q^{i} w^{j}':str(value)
                                for (i,j),value in sorted(rational_cut.items())},
                  rational_cut_value=str(rational_value),
                  rational_violation_exceeds='1/2400',
                  scope='Exact arithmetic and coefficient rounding; independent proof reviews pending.')
    (HERE/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['status','head_multipliers',
          'box_and_power_epigraph_verified','rational_violation_exceeds','scope']},indent=2))


if __name__=='__main__':
    main()
