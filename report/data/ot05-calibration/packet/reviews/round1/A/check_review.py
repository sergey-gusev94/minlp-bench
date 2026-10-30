"""Reviewer A's independent small stdlib checks; no saved code is executed/imported."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import subprocess
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
checks = []
def require(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

# Bind all sealed authored/retained bytes and all claimed frozen source blobs.
manifest_bytes = (BASE / 'final-content-manifest.json').read_bytes()
manifest = json.loads(manifest_bytes)
for item in manifest['files']:
    content = (BASE / item['path']).read_bytes()
    require('manifest ' + item['path'], len(content) == item['bytes'] and hashlib.sha256(content).hexdigest() == item['sha256'])
identities = json.loads((BASE / 'source-identities.json').read_text())
for item in identities['files']:
    content = (BASE / item['retained']).read_bytes()
    require('identity ' + item['retained'], len(content) == item['bytes'] and hashlib.sha256(content).hexdigest() == item['sha256'])
    if 'commit' in item:
        frozen = subprocess.check_output(['git', '-C', item['repository'], 'show', item['commit'] + ':' + item['path']])
        oid = hashlib.sha1(b'blob ' + str(len(frozen)).encode() + b'\0' + frozen).hexdigest()
        require('frozen blob ' + item['path'], frozen == content and oid == item['blob_oid'])

# Reconstruct every row from the current literal XML using variable names.
# Infer the chains from coefficient roles, then compare to the proposed index map.
content = (BASE / 'inputs/original/optcdeg2.osil').read_bytes()
root = ET.fromstring(content)
ns = {'o': 'os.optimizationservices.org'}
data = root.find('o:instanceData', ns)
local = lambda element: element.tag.split('}')[-1]
require('whole model sections', [local(e) for e in data] == ['variables', 'objectives', 'constraints', 'linearConstraintCoefficients', 'quadraticCoefficients'])
vars_ = data.find('o:variables', ns)
cons = data.find('o:constraints', ns)
obj = data.find('o:objectives', ns)
require('whole model counts/sense', len(vars_) == 150002 and len(cons) == 100000 and len(obj) == 1 and obj[0].get('maxOrMin') == 'min' and obj[0].get('numberOfObjCoef') == '0' and obj[0].get('constant','0') == '0' and len(obj[0]) == 0)
def values(element):
    result = []
    for e in element:
        require('XML vector node', local(e) == 'el' and set(e.attrib) <= {'mult', 'incr'} and len(e) == 0)
        n = int(e.get('mult', '1'))
        require('XML vector positive multiplicity', n > 0)
        result.extend(F(e.text) + i * F(e.get('incr', '0')) for i in range(n))
    return result
lcc = data.find('o:linearConstraintCoefficients', ns)
start, col, val = (values(e) for e in lcc)
start = [int(x) for x in start]
col = [int(x) for x in col]
N = len(cons) // 2
h,a,b,w = F(1,2500),F(1,125000),F(1,12500),F(1,5000)
require('matrix size', len(start) == len(cons)+1 and start[0] == 0 and start[-1] == len(col) == len(val) == 350000)
y = []; v = []; u = []
for t in range(N):
    row = dict(zip(col[start[t]:start[t+1]], val[start[t]:start[t+1]]))
    require('position row exact coefficient roles', len(row) == 3 and sorted(row.values()) == [-1,-h,1])
    bycoef = {z:j for j,z in row.items()}
    if not y:
        y.append(bycoef[F(-1)])
    require('position chain continuity', y[-1] == bycoef[F(-1)])
    y.append(bycoef[F(1)])
    v.append(bycoef[-h])
for t in range(N):
    k = N+t
    row = dict(zip(col[start[k]:start[k+1]], val[start[k]:start[k+1]]))
    require('velocity row exact coefficients', len(row) == 4 and row[v[t]] == -1 and row[y[t]] == a)
    rest = {z:j for j,z in row.items() if j not in (v[t], y[t])}
    require('velocity row control roles', set(rest) == {F(1),-h})
    require('velocity chain continuity', t+1 == N or rest[F(1)] == v[t+1])
    if t+1 == N:
        v.append(rest[F(1)])
    u.append(rest[-h])
require('complete index map', y == list(range(50001,100002)) and v == list(range(100002,150002))+[49999] and u == list(range(49999))+[50000] and len(set(y+v+u)) == len(vars_))
expected_bounds = {j:('-INF','INF') for j in y}
expected_bounds.update({j:('-1','INF') for j in v})
expected_bounds.update({j:('-.2','.2') for j in u})
expected_bounds[y[0]] = ('10','10')
expected_bounds[v[0]] = expected_bounds[v[-1]] = ('0','0')
for j,e in enumerate(vars_):
    require('all variable bounds/types', e.get('type','C') == 'C' and (e.get('lb','0'),e.get('ub','INF')) == expected_bounds[j] and len(e) == 0 and set(e.attrib) <= {'type','lb','ub','name'})
for e in cons:
    require('all equality rows', (e.get('lb'),e.get('ub')) == ('0','0') and e.get('constant','0') == '0' and len(e) == 0)
expected_quad = {(-1,j,j):w for j in y}
expected_quad.update({(N+t,v[t],v[t]):b for t in range(N)})
observed_quad = {}
for e in data.find('o:quadraticCoefficients',ns):
    key = tuple(int(e.get(name)) for name in ('idx','idxOne','idxTwo'))
    require('quadratic uniqueness', key not in observed_quad)
    observed_quad[key] = F(e.get('coef'))
require('all quadratic rows/objective terms', observed_quad == expected_quad)

# Sparse multivariate polynomial expansion from dynamics, rather than point-only checks.
def add(*ps):
    r = {}
    for p in ps:
        for exponent, coefficient in p.items():
            r[exponent] = r.get(exponent,F(0)) + coefficient
    return {exponent:coefficient for exponent,coefficient in r.items() if coefficient}
def scale(p,c):
    return {exponent:coefficient*c for exponent,coefficient in p.items() if coefficient*c}
def mul(p,q):
    r = {}
    for exponent, coefficient in p.items():
        for f,d in q.items():
            g = tuple(i+j for i,j in zip(exponent,f))
            r[g] = r.get(g,F(0))+coefficient*d
    return {exponent:coefficient for exponent,coefficient in r.items() if coefficient}
constant = lambda c: {(0,0,0):F(c)} if c else {}
Y,V,U = {(1,0,0):F(1)}, {(0,1,0):F(1)}, {(0,0,1):F(1)}
def storage(py,pv,q,c,yp,vp):
    delta = add(vp,constant(-c))
    return add(scale(yp,py),scale(vp,pv),scale(mul(delta,delta),q/2))
py,pv,q,c,ry,rv,r,d = map(F,(3,-2,5,7,11,13,17,19))
ynext = add(Y,scale(V,h))
vnext = add(V,scale(U,h),scale(Y,-a),scale(mul(V,V),-b))
rho = add(scale(mul(Y,Y),w),storage(ry,rv,r,d,ynext,vnext),scale(storage(py,pv,q,c,Y,V),-1))
e = add(V,scale(mul(V,V),-b),scale(U,h),constant(-d))
A = w+r*a*a/2
D = ry-py-a*rv
K = r*w/(2*A)
L = rv+D*r*a/(2*A)
Fpoly = add(scale(V,h*ry-pv),scale(mul(add(V,constant(-c)),add(V,constant(-c))),-q/2),constant(rv*d-D*D/(4*A)))
G = add(Fpoly,scale(mul(e,e),K),scale(e,L))
shiftedY = add(Y,constant(D/(2*A)),scale(e,-r*a/(2*A)))
require('symbolic whole completed-square identity', rho == add(scale(mul(shiftedY,shiftedY),A),G))
require('reduced endpoint degree at most four', all(sum(exponent) <= 4 for exponent in G))

# Analytic simultaneous y/u minimum: positive next curvature, rational v=0.
def original_residual(yy,vv,uu,z0,z1):
    def s(z,y0,v0):
        p0,p1,q0,c0 = z
        return p0*y0+p1*v0+q0*(v0-c0)**2/2
    return w*yy*yy+s(z1, yy+h*vv, vv+h*uu-a*yy-b*vv*vv)-s(z0,yy,vv)
z0 = (F(0),)*4
z1 = (F(0),F(0),F(2),h/10)
require('joint y/u interior optimizer exact', original_residual(0,0,F(1,10),z0,z1) == 0 and all(original_residual(yy,0,uu,z0,z1) >= 0 for yy in map(F,(-1,0,1)) for uu in (F(-1,5),0,F(1,5))))
r0 = -2*w/(a*a)
z1zero = (F(0),F(0),r0,F(0))
require('A zero singleton admitted; unbounded slice elsewhere', original_residual(1,0,0,z0,z1zero) == 0 and original_residual(-10**9,0,F(1,5),z0,z1zero) < -1)
require('A negative unbounded direction', original_residual(10**9,0,0,z0,(0,0,2*r0,0)) < -1)
require('relaxed interior attainer need not be admissible', F(1,4) > 0 and not (F(1,4) <= 0 <= F(5,4)))

# Independent univariate polynomial division, gcd and Sturm root counts on deliberately
# degenerate examples; no author polynomial implementation is imported or run.
def trim(p):
    while p and not p[-1]: p.pop()
    return p
def deriv(p):
    return trim([i*p[i] for i in range(1,len(p))])
def evalp(p,x):
    out = F(0)
    for z in p[::-1]: out = out*x+z
    return out
def divide(p,q):
    p = p[:]; result = [F(0)]*max(0,len(p)-len(q)+1)
    while p and len(p) >= len(q):
        n = len(p)-len(q); c = p[-1]/q[-1]; result[n] = c
        for k,z in enumerate(q): p[n+k] -= c*z
        trim(p)
    return trim(result),p
def squarefree(p):
    x,y0 = p[:],deriv(p)
    while y0: x,y0 = y0,divide(x,y0)[1]
    return divide(p,x)[0]
def count(p,left,right):
    seq = [p,deriv(p)]
    while seq[-1]:
        rem = divide(seq[-2],seq[-1])[1]
        if not rem: break
        seq.append([-z for z in rem])
    def variations(x):
        signs = [(z>0)-(z<0) for z in [evalp(s,x) for s in seq] if z]
        return sum(x != y0 for x,y0 in zip(signs,signs[1:]))
    return variations(left)-variations(right)
for name,P,expected in [('quartic tied minima',[F(1),0,F(-2),0,F(1)],3),('quartic triple critical',[0,0,0,0,F(1)],1),('cubic even critical',[0,0,0,F(1)],1)]:
    H = squarefree(deriv(P))
    require(name+' complete distinct critical count',count(H,F(-2),F(2)) == expected)
H = squarefree(deriv([0,0,0,0,F(1)]))
require('endpoint root exactly removable',evalp(H,0) == 0 and divide(H,[F(0),F(1)])[1] == [])
require('exact tied minima without algebraic ordering',(F(-1)**2-1)**2 == (F(1)**2-1)**2 == 0)
require('zero derivative and degree drops', deriv([F(7)]) == [] and deriv([F(7),0,0]) == [] and evalp([F(2),F(3)],F(-1)) == -1)

# A whole admissible small original trajectory, including terminal equality and nonzero c_N.
nsmall = 3
ys = [F(10)]*(nsmall+1); vs = [F(0)]*(nsmall+1); us = [F(1,5)]*nsmall
zs = [(F(i),F(-i),F(i+1),F(i+2)) for i in range(nsmall+1)]
def s(z,y0,v0):
    p0,p1,q0,c0 = z
    return p0*y0+p1*v0+q0*(v0-c0)**2/2
terms = w*ys[0]**2+s(zs[1],ys[1],vs[1])
terms += sum(original_residual(ys[t],vs[t],us[t],zs[t],zs[t+1]) for t in range(1,nsmall))
terms += w*ys[-1]**2-s(zs[-1],ys[-1],0)
require('whole feasible small telescope with terminal shift',terms == (nsmall+1)*100*w and all(h*uc == 10*a for uc in us))
require('N1 attainable calibration',100*w+10*(20*w)-(20*w)**2/(4*w) == 200*w == F(1,25))
terminal_py,terminal_q,terminal_c = F(3,7),F(5,11),F(13,17)
terminal_y = terminal_py/(2*w)
terminal_value = -terminal_py**2/(4*w)-terminal_q*terminal_c**2/2
require('terminal nonzero shift paid once',w*terminal_y**2-terminal_py*terminal_y-terminal_q*terminal_c**2/2 == terminal_value)
require('zero terminal weight constant or unbounded', -terminal_q*terminal_c**2/2 == -s((0,99,terminal_q,terminal_c),0,0) and -terminal_py*10**9 < -terminal_py)

# A one-sided bracket is safe even when it contains no exactly representable root.
# P=x^4-2x^2+1 has global min zero, derivative roots -1,0,1 and ties at +/-1.
P = [F(1),0,F(-2),0,F(1)]
left,right = F(1023,1024),F(1025,1024)
R = F(2)
M1 = sum(i*abs(P[i])*R**(i-1) for i in range(1,len(P)))
bracket_lower = evalp(P,left)-M1*(right-left)
require('Lipschitz critical bracket encloses true tied minimum', bracket_lower <= 0 <= evalp(P,left)+M1*(right-left))

# State inequalities, simple baseline, inverse branch and arithmetic boundary challenges.
upper = N*(h/5-10*a)+a*h*N*(N-1)/2
k = 25000
floor = w*h*h*k*(k+1)*(2*k+1)/6 + w*(100-(10-h)**2)
require('exact global velocity box and elementary floor',upper == F(49999,12500) and floor == F(5208645887499,31250000000))
g = lambda x: x-b*x*x
require('valid inverse branch',[1-2*b*F(z) > 0 for z in (-1,8)] == [True,True] and g(-1)<0<g(8) and 1/(2*b) == 6250)
require('full feasible point disproves inward domain',h/5-10*a == 0 and not (-1 <= 0 <= F(-1,10)))
def outward(x,direction):
    value = float(x)
    if (direction<0 and F(value)>x) or (direction>0 and F(value)<x): value = math.nextafter(value,math.copysign(math.inf,direction))
    return value
x = F(1,10)
require('outward comparisons correct nearest inward lower',F(float(x)) > x and F(outward(x,-1)) <= x <= F(outward(x,1)))
tiny = -F(1,2**1100)
require('negative underflow directed down',F(outward(tiny,-1)) < tiny < 0)
boundary = F(1)+F(3,2**54)
down = outward(boundary,-1)
require('one sided representable boundary',F(down) <= boundary < F(math.nextafter(down,math.inf)))
require('native decimal feasible proposal distinguished',F(float(F(1,5))) > F(1,5))
require('sentinel and NaN are not ordinary bound values',abs(F(10**19)) >= F(10**19) and not math.isfinite(float('nan')))
try:
    float(F(10**1000))
except OverflowError:
    require('conversion overflow is refusal',True)
else:
    require('conversion overflow is refusal',False)

result = {'status':'passed','assertions':len(checks),'report_sha256':manifest['report_sha256'],'content_manifest_sha256':hashlib.sha256(manifest_bytes).hexdigest(),'whole_literal_original_reconstructed':True,'reviewer_checks':'symbolic residual identity; exact branch/root/state/export fixtures; frozen source/manifest binding','limitations':['No saved author/reviewer/native program executed or imported.','No NPZ decoding, native solver/build/benchmark, network, package installation, TeX build, native incumbent or full saved calibration replay.','These are finite exact fixtures and source audits, not a production isolator or proof of acquisition/speed.']}
(HERE/'receipt.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
