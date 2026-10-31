"""Small exact checks for note.md; no solver or external dependencies.

The proposed two-dimensional reduction is compared with exhaustive original
face stationarity. This is a bounded research check, not a production oracle.
"""
from fractions import Fraction as F
from itertools import product, combinations
import random


def solve(a, b):
    n = len(b)
    z = [[F(t) for t in row] + [F(v)] for row, v in zip(a, b)]
    for j in range(n):
        piv = next((i for i in range(j, n) if z[i][j]), None)
        if piv is None:
            return None
        z[j], z[piv] = z[piv], z[j]
        v = z[j][j]
        z[j] = [t / v for t in z[j]]
        for i in range(n):
            if i != j and z[i][j]:
                v = z[i][j]
                z[i] = [t - v * u for t, u in zip(z[i], z[j])]
    return [row[-1] for row in z]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def value(data, z):
    a0, a1, a2, d, e, f, beta, gamma, weights = data
    y, *x = z
    return a0 + a1*y + a2*y*y + sum(
        (di*xi*xi + (ei*y+fi)*xi for di, ei, fi, xi in zip(d,e,f,x)), F(0))


def original_faces(data):
    a0,a1,a2,d,e,f,beta,gamma,weights = data
    n = len(d)+1
    h = [[F(0) for _ in range(n)] for _ in range(n)]
    h[0][0] = 2*a2
    for i in range(1,n):
        h[i][i] = 2*d[i-1]
        h[0][i] = h[i][0] = e[i-1]
    c = [a1]+f
    a = [-gamma]+weights
    best = None
    for statuses in product((-1,0,1), repeat=n):
        free = [i for i,s in enumerate(statuses) if s == -1]
        fixed = [i for i,s in enumerate(statuses) if s != -1]
        z = [F(max(s,0)) for s in statuses]
        rhs = beta-sum((a[i]*z[i] for i in fixed),F(0))
        if not free:
            if rhs:
                continue
        else:
            af = [a[i] for i in free]
            eq = any(af)
            if not eq and rhs:
                continue
            mat = [[h[i][j] for j in free]+([a[i]] if eq else []) for i in free]
            vec = [-c[i]-sum((h[i][j]*z[j] for j in fixed),F(0)) for i in free]
            if eq:
                mat.append(af+[F(0)])
                vec.append(rhs)
            ans = solve(mat,vec)
            if ans is None:
                continue
            for i,v in zip(free,ans):
                z[i] = v
        if any(v<0 or v>1 for v in z):
            continue
        v = value(data,z)
        if best is None or v<best[0]:
            best = (v,z)
    return best


def clip(poly, line):
    """Closed halfplane line[0]+line[1]*y+line[2]*lambda >= 0."""
    if not poly:
        return []
    out = []
    def val(z):
        return line[0]+line[1]*z[0]+line[2]*z[1]
    for p,q in zip(poly,poly[1:]+poly[:1]):
        vp,vq = val(p),val(q)
        if vp>=0:
            out.append(p)
        if (vp<0<vq) or (vq<0<vp):
            t = vp/(vp-vq)
            out.append(tuple(x+t*(y-x) for x,y in zip(p,q)))
    cleaned = []
    for z in out:
        if not cleaned or z != cleaned[-1]:
            cleaned.append(z)
    if len(cleaned)>1 and cleaned[0]==cleaned[-1]:
        cleaned.pop()
    return cleaned


def area(poly):
    return sum((p[0]*q[1]-p[1]*q[0] for p,q in zip(poly,poly[1:]+poly[:1])),F(0))


def poly_quad(data, rules):
    a0,a1,a2,d,e,f,beta,gamma,weights = data
    # Constant, y, lambda, y^2, y*lambda, lambda^2.
    q = [a0,a1,F(0),a2,F(0),F(0)]
    for (r,s,t),di,ei,fi in zip(rules,d,e,f):
        terms = [di*r*r+fi*r,2*di*r*s+ei*r+fi*s,
                 2*di*r*t+fi*t,di*s*s+ei*s,2*di*s*t+ei*t,di*t*t]
        q = [a+b for a,b in zip(q,terms)]
    return q


def eval2(q,z):
    y,l = z
    return q[0]+q[1]*y+q[2]*l+q[3]*y*y+q[4]*y*l+q[5]*l*l


def polygon_min(q,poly):
    if not poly:
        return None
    candidates = list(poly)
    for p,r in zip(poly,poly[1:]+poly[:1]):
        v = tuple(b-a for a,b in zip(p,r))
        aa = q[3]*v[0]**2+q[4]*v[0]*v[1]+q[5]*v[1]**2
        bb = (q[1]+2*q[3]*p[0]+q[4]*p[1])*v[0] + (q[2]+q[4]*p[0]+2*q[5]*p[1])*v[1]
        if aa>0:
            t = -bb/(2*aa)
            if 0<t<1:
                candidates.append(tuple(a+t*b for a,b in zip(p,v)))
    z = solve([[2*q[3],q[4]],[q[4],2*q[5]]],[-q[1],-q[2]])
    if z is not None and area(poly):
        signs = []
        for p,r in zip(poly,poly[1:]+poly[:1]):
            signs.append((r[0]-p[0])*(z[1]-p[1])-(r[1]-p[1])*(z[0]-p[0]))
        if all(v>=0 for v in signs) or all(v<=0 for v in signs):
            candidates.append(tuple(z))
    return min((eval2(q,z),z) for z in candidates)


def reduced(data):
    a0,a1,a2,d,e,f,beta,gamma,weights = data
    pos = [i for i,di in enumerate(d) if di>0]
    nonpos = [i for i,di in enumerate(d) if di<=0]
    bound = 1+max([(abs(e[i])+abs(f[i])+2*d[i])/weights[i] for i in pos]+[F(0)])
    cells = [[(F(0),-bound),(F(1),-bound),(F(1),bound),(F(0),bound)]]
    lines = [(f[i],e[i],weights[i]) for i in pos]+[(f[i]+2*d[i],e[i],weights[i]) for i in pos]
    for i,j in combinations(nonpos,2):
        lines.append((d[i]+f[i]-d[j]-f[j],e[i]-e[j],F(0)))
    for line in lines:
        if not line[1] and not line[2]:
            continue
        new = []
        for poly in cells:
            p = clip(poly,line)
            q = clip(poly,tuple(-v for v in line))
            if area(p):
                new.append(p)
            if area(q):
                new.append(q)
        cells = new
    best = None
    count = 0
    for cell in cells:
        y = sum((z[0] for z in cell),F(0))/len(cell)
        lam = sum((z[1] for z in cell),F(0))/len(cell)
        rules = [(F(0),F(0),F(0)) for _ in d]
        for i in pos:
            u = -(e[i]*y+f[i]+weights[i]*lam)/(2*d[i])
            rules[i] = ((F(0),F(0),F(0)) if u<=0 else
                        (F(1),F(0),F(0)) if u>=1 else
                        (-f[i]/(2*d[i]),-e[i]/(2*d[i]),-weights[i]/(2*d[i])))
        groups = [[i for i in nonpos if weights[i]==w] for w in sorted(set(weights[i] for i in nonpos))]
        options = []
        for j in nonpos:
            orders = [sorted((i for i in group if i!=j),key=lambda i:(d[i]+e[i]*y+f[i],i)) for group in groups]
            for counts in product(*(range(len(order)+1) for order in orders)):
                selected = [i for order,k in zip(orders,counts) for i in order[:k]]
                options.append((j,selected))
        if not nonpos:
            options = [(None,[])]
        for j,selected in options:
            rr = list(rules)
            for i in selected:
                rr[i] = (F(1),F(0),F(0))
            residual = [beta-sum((weights[i] for i in selected),F(0)),gamma,F(0)]
            for i in pos:
                residual = [a-weights[i]*b for a,b in zip(residual,rr[i])]
            if j is not None:
                residual = [v/weights[j] for v in residual]
            poly = clip(cell,tuple(residual))
            if j is None:
                poly = clip(poly,tuple(-v for v in residual))
            else:
                poly = clip(poly,(1-residual[0],-residual[1],-residual[2]))
                rr[j] = tuple(residual)
            if not poly:
                continue
            count += 1
            ans = polygon_min(poly_quad(data,rr),poly)
            if ans is not None and (best is None or ans[0]<best[0]):
                z = [ans[1][0]]+[r+s*ans[1][0]+t*ans[1][1] for r,s,t in rr]
                assert all(0<=v<=1 for v in z)
                assert dot(weights,z[1:])==beta+gamma*z[0]
                assert ans[0]==value(data,z)
                best = (ans[0],z)
    return best,len(cells),count


def witness():
    # Nine variables: y and eight leaves, sum leaves = 3+y.
    m = [F(1,2)]+[F(7,16)]*8
    z = [[F(0)]*9 for _ in range(9)]
    z[0][0] = F(1,4)
    for i in range(1,9):
        z[0][i] = z[i][0] = F(7,32)
        z[i][i] = F(7,16)
        for j in range(1,i):
            z[i][j] = z[j][i] = F(5,32)
    a = [-1]+[1]*8
    assert dot(a,m)==3
    assert all(dot(row,a)==3*v for row,v in zip(z,m))
    for i in range(9):
        for j in range(9):
            assert z[i][j]>=0
            assert m[i]-z[i][j]>=0
            assert 1-m[i]-m[j]+z[i][j]>=0
    cov = [[z[i][j]-m[i]*m[j] for j in range(9)] for i in range(9)]
    assert all(cov[0][i]==cov[i][0]==0 for i in range(9))
    assert all(cov[i][j]==F(9,256)*(8*(i==j)-1) for i in range(1,9) for j in range(1,9))
    # Exact laws for every triple, including center triples.
    triple = [((0,0,0),F(5,32))]
    triple += [(tuple(int(i==j) for i in range(3)),F(1,8)) for j in range(3)]
    triple += [(tuple(int(i!=j) for i in range(3)),F(5,32)) for j in range(3)]
    pair = [((0,0),F(9,32)),((1,0),F(9,32)),((0,1),F(9,32)),((1,1),F(5,32))]
    assert sum(w for _,w in triple)==sum(w for _,w in pair)==1
    for atoms in (triple,pair):
        s = len(atoms[0][0])
        for i in range(s):
            assert sum(w*v[i] for v,w in atoms)==F(7,16)
            for j in range(i):
                assert sum(w*v[i]*v[j] for v,w in atoms)==F(5,32)
    cut = 3+z[0][0]-sum(z[i][i] for i in range(1,9))
    assert cut==F(-1,4)
    # A support bound strictly sharper than adding two nonnegative squares
    # to the budget-square inequality. See the three branch proof in note.md.
    sharp = (F(401,128),F(-7,16),F(13,8),
             [F(-1,2)]+[F(-1)]*7,[F(-1,2)]+[F(0)]*7,
             [F(-1,8)]+[F(0)]*7,F(3),F(1),[F(1)]*8)
    ans,_,_ = reduced(sharp)
    assert ans[0]==F(1,160)
    qmoment = (F(401,128)-F(7,16)*m[0]+F(13,8)*z[0][0]
               -F(1,2)*z[1][1]-sum(z[i][i] for i in range(2,9))
               -F(1,2)*z[0][1]-F(1,8)*m[1])
    assert qmoment==F(-1,8)
    # This witness also satisfies every degree-two product of affine
    # inequalities valid on the budget polytope. The note proves this
    # stronger assertion by a PSD+Farkas argument; it is not sampled here.
    print('Exact nine-variable witness: Shor PSD, bound RLT, lifted budget, all projected triple hulls; violation =',cut)
    print('Sharpened nonzero-cross support: exact minimum =',ans[0],
          '; witness evaluation =',qmoment,'; violation =',qmoment-ans[0])


def main():
    rng = random.Random(20261026)
    cases = []
    # Include zero curvature, constant objective, no positive leaves,
    # all-positive leaves, and a budget forcing a single endpoint.
    cases += [(0,0,0,[0,0],[0,0],[0,0],0,0),
              (0,-1,1,[-1]*4,[0]*4,[1]*4,1,1),
              (0,2,-3,[1,2,3],[1,-2,3],[-1,1,0],1,1),
              (1,0,0,[-1,0,2],[2,1,-1],[0,0,1],3,1)]
    for n in range(2,6):
        for _ in range(6):
            cases.append((rng.randint(-2,2),rng.randint(-3,3),rng.randint(-3,3),
                          [rng.randint(-2,3) for _ in range(n)],
                          [rng.randint(-3,3) for _ in range(n)],
                          [rng.randint(-3,3) for _ in range(n)],
                          F(rng.randint(0,2*n),2),F(rng.randint(-2,2),2)))
        for _ in range(4):
            cases.append((rng.randint(-2,2),rng.randint(-3,3),rng.randint(-3,3),
                          [rng.randint(-2,3) for _ in range(n)],
                          [rng.randint(-3,3) for _ in range(n)],
                          [rng.randint(-3,3) for _ in range(n)],
                          F(rng.randint(0,2*n),2),F(rng.randint(-2,2),2),
                          [rng.choice([1,2]) for _ in range(n)]))
    maxcells = maxpolys = 0
    for k,raw in enumerate(cases):
        if len(raw)==8:
            raw = raw+([1]*len(raw[3]),)
        data = tuple([F(v) for v in z] if isinstance(z,list) else F(z) for z in raw)
        ans,cells,polys = reduced(data)
        other = original_faces(data)
        assert (ans is None)==(other is None),(k,data,ans,other)
        if ans is not None:
            assert ans[0]==other[0],(k,data,ans,other)
        maxcells,maxpolys = max(maxcells,cells),max(maxpolys,polys)
    print(f'{len(cases)} exact comparisons against exhaustive original face stationarity passed; max arrangement cells={maxcells}, max candidate polygons={maxpolys}.')
    witness()


if __name__=='__main__':
    main()
