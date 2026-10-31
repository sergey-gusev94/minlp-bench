"""Exact source map and six-atom certificate for head-superlevel cubics.

Uses the standard library only. Writes only in this directory. Arithmetic
checks supplement the proof in note.md; they are not independent reviews.
"""

from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import re


HERE = Path(__file__).resolve().parent
A = F('34.92732674')
B = F('2.03724124')
D = F('68.61644904')
HEAD = F(10)
E = B / (2*A)
RADICAND = D/A + E*E
DELTA = HEAD/A
CENTER = F(3, 2)
ATOMS = [(F(1,3), F(7,10)), (F(1679,5000), F(7,10)),
         (F(3203,7500), F(317,400)), (F(7627,15000), F(7,10)),
         (F(4313,7500), F(19,20)), (F(8663,15000), F(19,20))]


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
                rows[i] = [x-factor*y for x,y in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


# Quadratic-field elements represent a+b*sqrt(RADICAND).
def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def scale(x, c):
    return (x[0]*c, x[1]*c)


def multiply(x, y):
    return (x[0]*y[0]+RADICAND*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def sign(x):
    a, b = x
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
        target[exponent] = add(target.get(exponent, (F(0), F(0))),
                               scale(coefficient, factor))


def poly_multiply(left, right):
    result = {}
    for (i,j), x in left.items():
        for (k,l), y in right.items():
            exponent = (i+k, j+l)
            result[exponent] = add(result.get(exponent, (F(0), F(0))),
                                   multiply(x, y))
    return result


def poly_power(poly, degree):
    result = {(0,0): (F(1), F(0))}
    for _ in range(degree):
        result = poly_multiply(result, poly)
    return result


def rational_upper(x, denominator):
    # Floating point starts a search certified by exact field comparisons.
    estimate = float(x[0])+float(x[1])*math.sqrt(float(RADICAND))
    integer = math.ceil(estimate*denominator)
    while sign(add((F(integer,denominator), F(0)), scale(x,-1))) < 0:
        integer += 1
    while sign(add((F(integer-1,denominator), F(0)), scale(x,-1))) >= 0:
        integer -= 1
    return F(integer,denominator)


def source_map(source_text):
    compact = re.sub(r'\s+', '', source_text)
    rows = {int(number): re.sub(r'\s+', '', body)
            for number, body in re.findall(r'e(\d+)\.\.(.*?);', source_text, re.S)}
    checked = []

    def row(number, body):
        assert rows[number] == re.sub(r'\s+', '', body), (number, rows[number], body)
        checked.append('e'+str(number))

    def marker(value):
        assert re.sub(r'\s+', '', value) in compact, value
        checked.append(value)

    def unique_result(pattern):
        matches = re.findall(pattern, compact)
        assert len(matches)==1, (pattern, matches)
        return int(matches[0])

    maps = []
    for j in range(6):
        row(75+j, f'-x{224+2*j}+x{225+2*j}=E=0')
        row(516+j, f'x{225+2*j}-x{362+2*j}-x{374+2*j}=E=0')
        row(240+j, f'-x{254+2*j}+x{392+j}=E=90')
        row(246+j, f'-x{266+2*j}+x{398+j}=E=103')
        row(264+j, f'-x{398+j}+x{434+2*j}-x{435+2*j}=E=0')
        row(282+j, f'-x{392+j}+x{434+2*j}-x{464+j}=E=0')
        row(720+2*j, f'sqr(x{224+2*j})-x{836+j}=E=0')
        row(721+2*j, f'x{435+2*j}-5*x{836+j}=E=0')
        if j == 0:
            marker('x254.fx=4.1;')
            marker('x266.fx=4;')
        else:
            marker(f'x{254+2*j}.up=5;')
            marker(f'x{266+2*j}.lo=2;')
        speed = 542+j
        marker(f'x{speed}.lo=0.7;')
        marker(f'x{speed}.up=1;')
        w2 = unique_result(r'sqr\(x'+str(speed)+r'\)-x(\d+)=E=0')
        w3 = unique_result(r'POWER\(x'+str(speed)+r',3\)-x(\d+)=E=0')
        for pump in range(2):
            gate = 44+6*pump+j
            flow = 362+12*pump+2*j
            head = 146+4*j if pump == 0 else 170+3*j
            row(168+6*pump+j, f'-0.24*b{gate}+x{flow}=G=0')
            row(222+6*pump+j, f'-0.58*b{gate}+x{flow}=L=0')
            row(564+6*pump+j, f'-2000*b{gate}+x{head}-x{464+j}=G=-2000')
            row(618+6*pump+j, f'1095*b{gate}+x{head}-x{464+j}=L=1095')
            q2 = unique_result(r'sqr\(x'+str(flow)+r'\)-x(\d+)=E=0')
            q3 = unique_result(r'POWER\(x'+str(flow)+r',3\)-x(\d+)=E=0')
            qw = unique_result(r'x'+str(flow)+r'\*x'+str(speed)+r'-x(\d+)=E=0')
            q2w = unique_result(r'x'+str(speed)+r'\*x'+str(q2)+r'-x(\d+)=E=0')
            qw2 = unique_result(r'x'+str(flow)+r'\*x'+str(w2)+r'-x(\d+)=E=0')
            head_body = rows[44+6*pump+j]
            assert f'-2.03724124*x{qw}' in head_body
            head_w2 = int(re.search(r'-34\.92732674\*x(\d+)', head_body)[1])
            head_q2 = int(re.search(r'\+63\.61644904\*x(\d+)', head_body)[1])
            marker(f'x{head_w2}-x{w2}=E=0')
            marker(f'x{head_q2}-x{q2}=E=0')
            # The remaining head term must be exactly its declared head variable.
            expected_terms = [f'x{head}', f'-2.03724124*x{qw}',
                              f'-34.92732674*x{head_w2}', f'+63.61644904*x{head_q2}']
            actual_terms = re.findall(r'[+-]?(?:\d+(?:\.\d+)?\*)?x\d+', head_body.split('=E=')[0])
            assert sorted(term.lstrip('+') for term in actual_terms) == sorted(term.lstrip('+') for term in expected_terms)
            maps.append(dict(period=j+1, pump=pump+1, gate=f'b{gate}',
                 q=f'x{flow}', w=f'x{speed}', w2=f'x{w2}', w3=f'x{w3}',
                 qw=f'x{qw}', q2=f'x{q2}', q3=f'x{q3}', qw2=f'x{qw2}', q2w=f'x{q2w}'))
    marker('x764.up=42.066542469172;')
    marker('17.4714791*x765-39.98407808*x766+134.55943082*x767-135.88441782*x768=L=0')
    return maps, checked


def main():
    source = HERE.parents[2]/'research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms'
    source_bytes = source.read_bytes()
    mappings, checked = source_map(source_bytes.decode())

    def g(q,w):
        return A*w*w+B*q*w-D*q*q-HEAD

    values = [g(q,w) for q,w in ATOMS]
    equations = [[F(1)]*6, values,
                 [q*v for (q,w),v in zip(ATOMS, values)],
                 [w*v for (q,w),v in zip(ATOMS, values)],
                 [q for q,w in ATOMS], [w for q,w in ATOMS]]
    rhs = [F(1), F(0), F(0), F(0), F(11,25), F(2019,2500)]
    weights = solve(equations, rhs)
    assert min(weights)>0 and sum(weights)==1
    for row, value in zip(equations, rhs):
        assert sum(x*y for x,y in zip(row, weights))==value

    # Sharp coordinates of the bare, fixed-head input graph are bracketed
    # rationally. Positive g means w lies above the positive curve.
    ql_low, ql_high = F(6651,20000), F(4157,12500)  # .33255, .33256
    wu_low, wu_high = F(47823,50000), F(95647,100000)  # .95646, .95647
    assert g(ql_low,F(7,10))>0 and g(ql_high,F(7,10))<0
    assert g(F(29,50),wu_low)<0 and g(F(29,50),wu_high)>0
    mean_q, mean_w = rhs[-2:]
    assert RADICAND*(RADICAND-E*E)*F(6,25)**2 > E*E*DELTA
    assert g(mean_q,mean_w)>0
    lower_secant = F(7,10)+(wu_low-F(7,10))*(mean_q-ql_high)/(F(29,50)-ql_high)
    assert mean_w < lower_secant
    powers = []
    for q,w in ATOMS:
        assert ql_high<q<=F(29,50) and F(7,10)<=w<wu_low
        power = (F('17.4714791')*w**3-F('39.98407808')*q*w*w
                 +F('134.55943082')*q*q*w-F('135.88441782')*q**3)
        assert 0<=power<=F('0.309838295393634')*F('42.066542469172')
        powers.append(power)
        assert sign((w+E*q,-q))>0

    moments = {(i,j):sum(p*q**i*w**j for p,(q,w) in zip(weights, ATOMS))
               for i in range(4) for j in range(4-i)}
    t = {(0,1):(F(1),F(0)), (1,0):(E,F(1))}
    u = {(0,1):(F(1),F(0)), (1,0):(E,F(-1))}
    polynomial = {}
    poly_add(polynomial, poly_power(t,3))
    poly_add(polynomial, poly_power(t,2), -6*CENTER)
    poly_add(polynomial, t, 15*CENTER**2)
    poly_add(polynomial, {(0,0):(F(1),F(0))}, -20*CENTER**3)
    poly_add(polynomial, u, 15*CENTER**4/DELTA)
    poly_add(polynomial, poly_power(u,2), -6*CENTER**5/DELTA**2)
    poly_add(polynomial, poly_power(u,3), CENTER**6/DELTA**3)
    field_value = (F(0),F(0))
    for exponent, coefficient in polynomial.items():
        field_value = add(field_value, scale(coefficient,moments[exponent]))
    assert sign(field_value)<0
    rational_cut = {exponent:rational_upper(coefficient,10**10)
                    for exponent,coefficient in polynomial.items()}
    for exponent, coefficient in polynomial.items():
        error = add((rational_cut[exponent],F(0)), scale(coefficient,-1))
        assert sign(error)>=0 and sign(add(error,(F(-1,10**10),F(0))))<0
    rational_value = sum(coefficient*moments[exponent]
                         for exponent,coefficient in rational_cut.items())
    assert rational_value < -F(1,5000)
    # A direct identity identifies the cubic family as classical matrix
    # localizing inequalities, rather than a new positivity theorem.
    first = dict(t)
    poly_add(first, {(0,0):(F(1),F(0))}, -3*CENTER)
    second = {(0,0):(3*CENTER**2,F(0))}
    poly_add(second, u, -CENTER**3/DELTA)
    identity = {}
    poly_add(identity, poly_multiply(t,poly_power(first,2)))
    poly_add(identity, poly_multiply(first,second), 2)
    poly_add(identity, poly_multiply(u,poly_power(second,2)), 1/DELTA)
    poly_add(identity, poly_multiply(t,u), 2*CENTER**3/DELTA)
    poly_add(identity, {(0,0):(F(1),F(0))}, -2*CENTER**3)
    assert all(identity.get(key,(F(0),F(0))) == polynomial.get(key,(F(0),F(0)))
               for key in identity.keys() | polynomial.keys())

    # A fully rational 9-by-9 Lorentz-matrix localizer uses the same cubic
    # coordinates and needs neither radicals nor coefficient rounding.
    exponents = [(0,0),(1,0),(0,1)]
    def arrow(q,w):
        s = w+E*q
        return [[s,RADICAND*q,DELTA],
                [RADICAND*q,RADICAND*s,F(0)],
                [DELTA,F(0),DELTA*s]]
    localizer = [[sum(prob*q**(exponents[a][0]+exponents[b][0])
                             *w**(exponents[a][1]+exponents[b][1])
                             *arrow(q,w)[i][j]
                       for prob,(q,w) in zip(weights,ATOMS))
                  for j in range(3) for b in range(3)]
                 for i in range(3) for a in range(3)]
    direction = [496,701,-1000,-391,-738,890,-241,195,192]
    rational_matrix_value = sum(F(direction[i])*localizer[i][j]*F(direction[j])
                                for i in range(9) for j in range(9))
    assert rational_matrix_value < -F(9,10)
    wl = F(7,10)
    beta = (wl**3-6*CENTER*wl**2+15*CENTER**2*wl-20*CENTER**3
            +15*CENTER**4*wl/DELTA-6*CENTER**5*wl**2/DELTA**2
            +CENTER**6*wl**3/DELTA**3)
    assert A*wl**2>HEAD and beta>0
    result = dict(status='exact six-atom head-band separation passed',
         source_path=str(source.relative_to(HERE.parents[2])),
         source_sha256=hashlib.sha256(source_bytes).hexdigest(),
         source_checks=len(checked), source_mappings=mappings,
         atoms=[[str(q),str(w)] for q,w in ATOMS], weights=list(map(str,weights)),
         means=[str(mean_q),str(mean_w)], exact_head_residuals=['0','0','0'],
         sharp_input_box_and_exact_bare_input_curve_hull=True,
         box_and_bounded_power_epigraph=True, powers=list(map(str,powers)),
         radicand=str(RADICAND), center=str(CENTER), off_lift_beta=str(beta),
         algebraic_cut_value=[str(x) for x in field_value],
         cubic_localizer_identity_verified=True,
         rational_arrow_localizer_order=9, rational_arrow_direction=direction,
         rational_arrow_value=str(rational_matrix_value),
         rational_cut={f'q^{i} w^{j}':str(value)
                       for (i,j),value in sorted(rational_cut.items())},
         rational_cut_value=str(rational_value), rational_violation_exceeds='1/5000',
         scope='Exact arithmetic/source mapping; two independent full reviews pending.')
    (HERE/'certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['status','source_checks',
          'sharp_input_box_and_exact_bare_input_curve_hull',
          'box_and_bounded_power_epigraph','rational_violation_exceeds','scope']},indent=2))


if __name__=='__main__':
    main()
