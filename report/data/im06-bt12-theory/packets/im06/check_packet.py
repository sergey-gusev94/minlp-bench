"""IM06 bounded source audit and rational enclosure checks; no solver imports.
Run with --out NEW_DIRECTORY. Refuses to overwrite any earlier run.
"""
from pathlib import Path
from fractions import Fraction as Q
import argparse, csv, hashlib, json, math, sys, time

ROOT = Path(__file__).resolve().parent
BITS = 96
D = 1 << BITS

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def q(token):
    x = float(token)
    need(math.isfinite(x), 'finite binary64 token')
    return Q.from_float(x)

def encode(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)

def down(x):
    return Q(x.numerator * D // x.denominator, D)

def up(x):
    return -down(-x)

class NL:
    """Whole-file reader for only the record/opcode set in these two files.
    This is an audit reader, not a native admission facility.
    """
    def __init__(self, data):
        self.lines = [s.split('#', 1)[0].strip() for s in data.decode().splitlines()]
        self.lines = [s for s in self.lines if s]
        self.header = self.lines[:10]
        need(self.header[0].startswith('g3 '), 'text NL g3')
        h = [list(map(int, s.split())) for s in self.header[1:]]
        self.n, self.m, no, nr, ne = h[0]
        need(no == 1 and nr == 0 and h[2] == [0, 0], 'one objective/no network/ranges')
        need(h[4][1:3] == [0, 0] and h[5] == [0]*5 and h[8] == [0]*5,
             'no functions/arithmetic/discretes/common expressions')
        self.i = 10
        self.rows, self.jac, self.grad, self.starts = {}, {}, {}, {}
        self.bounds = self.sides = self.obj = self.k = None
        self.tokens = {}
        while self.i < len(self.lines):
            s = self.take(); tag = s[0]; parts = s[1:].split()
            if s == 'b':
                need(self.bounds is None, 'duplicate b')
                self.bounds = [self.bound() for _ in range(self.n)]
            elif s == 'r':
                need(self.sides is None, 'duplicate r')
                self.sides = [self.bound() for _ in range(self.m)]
            elif tag == 'x':
                need(not self.starts, 'duplicate x')
                for _ in range(int(parts[0])):
                    a, b = self.take().split();j=int(a)
                    need(0 <= j < self.n and j not in self.starts, 'start index')
                    self.starts[j] = self.num(b)
            elif tag == 'C':
                j=int(parts[0]); need(0 <= j < self.m and j not in self.rows, 'row index')
                self.rows[j] = self.expr()
            elif tag == 'O':
                need(self.obj is None and parts == ['0','0'], 'single minimize objective')
                self.obj = self.expr()
            elif tag == 'k':
                need(self.k is None and int(parts[0]) == self.n-1, 'k length')
                self.k = [int(self.take()) for _ in range(self.n-1)]
            elif tag in ('J','G'):
                j, count = map(int, parts); target = self.jac if tag == 'J' else self.grad
                need(j not in target and 0 <= j < (self.m if tag == 'J' else 1), 'J/G row')
                entries = {}
                for _ in range(count):
                    a,b=self.take().split();v=int(a)
                    need(0 <= v < self.n and v not in entries, 'J/G column')
                    entries[v] = self.num(b)
                target[j] = entries
            else:
                raise ValueError('unsupported NL record '+s)
        need(self.bounds is not None and self.sides is not None and self.obj is not None, 'complete bodies')
        need(set(self.rows)==set(range(self.m)) and set(self.jac)==set(range(self.m)) and set(self.grad)=={0}, 'complete row/gradient coverage')
        counts=[sum(j in row for row in self.jac.values()) for j in range(self.n)]
        cumulative=[];total=0
        for count in counts[:-1]:total+=count;cumulative.append(total)
        need(cumulative==self.k and sum(counts)==h[6][0] and len(self.grad[0])==h[6][1], 'Jacobian/gradient metadata')
        need(sum(lo==hi for lo,hi in self.sides)==ne, 'equality count')
    def take(self):
        need(self.i<len(self.lines), 'unexpected EOF');s=self.lines[self.i];self.i+=1;return s
    def num(self, token):
        value=q(token);self.tokens[token]=dict(binary64_hex=float(token).hex(), exact=value);return value
    def bound(self):
        p=self.take().split();kind=int(p[0]);a=[self.num(s) for s in p[1:]]
        if kind==0 and len(a)==2:return a[0],a[1]
        if kind==1 and len(a)==1:return None,a[0]
        if kind==2 and len(a)==1:return a[0],None
        if kind==4 and len(a)==1:return a[0],a[0]
        raise ValueError('unsupported bound')
    def expr(self):
        s=self.take();tag=s[0]
        if tag=='n':return ('n',self.num(s[1:]))
        if tag=='v':
            j=int(s[1:]);need(0<=j<self.n,'expression var');return ('v',j)
        need(tag=='o', 'expression opcode');op=int(s[1:])
        if op in (2,5):return (op,self.expr(),self.expr())
        if op in (16,43):return (op,self.expr())
        if op==54:
            count=int(self.take());need(count>0,'sum count');return (54,tuple(self.expr() for _ in range(count)))
        raise ValueError('unsupported opcode '+str(op))
    def export(self):
        return dict(header=self.header, bounds=self.bounds, row_sides=self.sides,
                    nonlinear_rows=self.rows, jacobian=self.jac, objective=self.obj,
                    gradient=self.grad, starts=self.starts, k=self.k, numeric_tokens=self.tokens)

def production(expr, var, sign, exponent):
    need(expr[0]==2 and expr[1][0]=='n' and expr[2]==(5,('v',var),('n',exponent)), 'production AST')
    a=expr[1][1]*sign;need(a>0,'positive production');return a

def audit_chakra(nl):
    need((nl.n,nl.m)==(62,41), 'chakra dimensions')
    a=[]
    for t in range(21):
        a.append(production(nl.rows[t],t,-1,Q(3,4)))
        need(nl.jac[t]=={t:Q(0),41+t:Q(1)} and nl.sides[t]==(Q(0),Q(0)), 'chakra production row')
    for t in range(20):
        need(nl.rows[21+t]==('n',Q(0)) and nl.jac[21+t]=={t:-q('.95'),t+1:Q(1),21+t:Q(1),41+t:Q(-1)} and nl.sides[21+t]==(Q(0),Q(0)), 'chakra balance')
    need(nl.bounds==[(Q(1),None)]*41+[(q('4.275'),q('4.275'))]+[(Q(1),None)]*19+[(q('13.7105041437099'),q('13.7105041437099'))], 'chakra full domains/endpoints')
    need(nl.obj[0]==16 and nl.obj[1][0]==54 and len(nl.obj[1][1])==20, 'chakra objective')
    weights=[]
    for t,e in enumerate(nl.obj[1][1]):
        need(e[0]==2 and e[1][0]=='n' and e[1][1]>0 and e[2]==(5,('v',21+t),('n',q('.1'))), 'chakra utility')
        weights.append(e[1][1])
    need(nl.grad[0]=={t:Q(0) for t in range(21,41)}, 'chakra G complete')
    return dict(a=a,delta=q('.95'),weights=weights,utility_exponent=q('.1'),initial_production=nl.bounds[41][0],terminal_production=nl.bounds[61][0],interior_proposal=[nl.starts[t] for t in range(1,20)])

def audit_ramsey(nl):
    need((nl.n,nl.m)==(33,22),'ramsey dimensions')
    a=[production(nl.rows[t],t,1,Q(1,4)) for t in range(11)]
    for t in range(11):
        need(nl.jac[t]=={t:Q(0),11+t:Q(-1),22+t:Q(-1)} and nl.sides[t]==(Q(0),Q(0)), 'ramsey production/balance')
    for t in range(10):need(nl.rows[11+t]==('n',Q(0)) and nl.jac[11+t]=={t:Q(-1),t+1:Q(1),22+t:Q(-1)} and nl.sides[11+t]==(Q(0),Q(0)), 'ramsey accumulation')
    need(nl.rows[21]==('n',Q(0)) and nl.jac[21]=={10:q('.03'),32:Q(-1)} and nl.sides[21]==(None,Q(0)), 'ramsey terminal growth')
    need(nl.bounds[:22]==[(Q(3),Q(3))]+[(Q(3),None)]*10+[(q('.95'),None)]*11, 'ramsey states/controls')
    need(nl.bounds[22]==(q('.05'),q('.05')) and all(lo==q('.05') and hi>=lo for lo,hi in nl.bounds[23:]), 'ramsey investment bounds')
    need(nl.obj[0]==16 and nl.obj[1][0]==54 and len(nl.obj[1][1])==11,'ramsey objective')
    for t,e in enumerate(nl.obj[1][1]):need(e[0]==2 and e[1][0]=='n' and e[1][1]>0 and e[2]==(43,('v',11+t)), 'ramsey log utility')
    need(nl.grad[0]=={t:Q(0) for t in range(11,22)},'ramsey G')
    return dict(a=a,selected=False,reason='investment boxes and terminal growth; outside chosen single contract')

class Roots:
    def __init__(self):self.receipts=[]
    def isolate(self, coeff, target):
        """Unique nonnegative root of strictly increasing positive polynomial."""
        need(target>=0 and all(c>=0 for c in coeff) and coeff[0]==0 and any(coeff[1:]), 'monotone polynomial')
        def poly(z):return sum(c*z**j for j,c in enumerate(coeff))
        lo=Q(0);hi=Q(1)
        while poly(hi)<target:hi*=2;need(hi<=2**32,'bounded root work')
        for _ in range(BITS+40):
            mid=(lo+hi)/2
            if poly(mid)<target:lo=mid
            else:hi=mid
        lo=down(lo);hi=up(hi)
        need(poly(lo)<=target<=poly(hi),'exact root sign bracket')
        self.receipts.append(dict(coeff=coeff,target=target,lo=lo,hi=hi))
        return lo,hi
    def fx(self,x,a,delta):
        zlo,zhi=self.isolate([Q(0),Q(0),Q(0),Q(0),Q(1)],x)
        return down(delta*x+a*zlo**3),up(delta*x+a*zhi**3)
    def inv(self,s,a,delta):
        if s<=0:return Q(0),Q(0)
        lo,hi=self.isolate([Q(0),Q(0),Q(0),a,delta],s)
        return down(lo**4),up(hi**4)
    def endpoint(self,y,a):
        lo,hi=self.isolate([Q(0),Q(0),Q(0),Q(1)],y/a)
        return down(lo**4),up(hi**4)

def hulls(data):
    roots=Roots();a=data['a'];delta=data['delta'];T=20
    k0=roots.endpoint(data['initial_production'],a[0]);kT=roots.endpoint(data['terminal_production'],a[T])
    lower=[max(Q(1),roots.endpoint(Q(1),at)[0]) for at in a]
    R=[(max(k0[0],lower[0]),k0[1])]
    for t in range(T):
        hi=roots.fx(R[-1][1],a[t],delta)[1]-1
        R.append((lower[t+1],up(hi)))
    B=list(R);B[T]=(max(lower[T],kT[0]), min(R[T][1],kT[1]))
    for t in reversed(range(T)):
        lo=roots.inv(B[t+1][0]+1,a[t],delta)[0]
        B[t]=(max(R[t][0],lo),R[t][1])
    need(all(lo<=hi for lo,hi in B),'strict nonempty outer boxes (not feasibility proof)')
    C=[];Y=[]
    for t,(lo,hi) in enumerate(B):
        flo,fhi=roots.fx(lo,a[t],Q(0))[0], roots.fx(hi,a[t],Q(0))[1]
        Y.append((max(Q(1),flo),fhi))
        if t<T:
            C.append((max(Q(1),roots.fx(lo,a[t],delta)[0]-B[t+1][1]),up(roots.fx(hi,a[t],delta)[1]-B[t+1][0])))
    Y[0]=(data['initial_production'],)*2;Y[T]=(data['terminal_production'],)*2
    # A rational capital skeleton proves original existence by defining exact
    # irrational y and c from its capitals; each c lower bound is strict.
    capitals=[k0]+[(x,x) for x in data['interior_proposal']]+[kT]
    witness_production=[]
    for t,(kl,ku) in enumerate(capitals):
        yl=roots.fx(kl,a[t],Q(0))[0];yu=roots.fx(ku,a[t],Q(0))[1]
        need(yl>1,'constructive production lower bound')
        witness_production.append((yl,yu))
    controls=[]
    for t in range(T):
        l=roots.fx(capitals[t][0],a[t],delta)[0]-capitals[t+1][1]
        u=roots.fx(capitals[t][1],a[t],delta)[1]-capitals[t+1][0]
        need(l>1,'constructive original control lower bound')
        controls.append((l,u))
    return dict(state_outer=B,forward_outer=R,control_outer=C,production_outer=Y,
                endpoint_outer=[k0,kT],constructive_witness=dict(capitals=capitals,controls=controls,production=witness_production,semantics='exact endpoint roots, rational interior capitals; production and controls defined by original rows'),root_receipts=roots.receipts)

def rational_checks():
    # Complete feasible trajectories for identity growth on two edges.
    # k0=5,k2=2; c0 in[1,2],c1 in[0,2] -> k1 in[3,4], c1 in[1,2].
    R0=(Q(5),Q(5));R1=(Q(3),Q(4));B2=(Q(2),Q(2))
    B1=(max(R1[0],B2[0]+0),min(R1[1],B2[1]+2))
    need(B1==(Q(3),Q(4)),'exact backward state hull')
    c1=(max(Q(0),B1[0]-2),min(Q(2),B1[1]-2))
    need(c1==(Q(1),Q(2)),'exact control hull')
    # Marginally admitted coordinates can fail an edge: k1=3,c0=1.
    need(Q(3)+Q(1)!=R0[0], 'marginals are not a feasible Cartesian product')
    # Explicit intermediate cap obstruction, no floating square root needed.
    need(Q(10)>Q(3)**2,'sqrt(10)-2 >1; midpoint violates c<=1')
    # Fork equality model optimum -11, relaxed witness -18 (exact arithmetic).
    need(-(7+2*Q(2))==Q(-11) and -(1+1+2*8)==-18,'fork counterexample')
    return dict(identity_state_hull=B1,identity_control_hull=c1,noncartesian_counterexample=True,intermediate_cap_counterexample=True,fork_gap=7)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    need(not args.out.exists(),'disjoint output required');args.out.mkdir(parents=True)
    start=time.perf_counter()
    for rec in json.loads((ROOT/'inputs-manifest.json').read_text()):
        need(hashlib.sha256((ROOT/rec['path']).read_bytes()).hexdigest()==rec['sha256'],'snapshot hash '+rec['path'])
    decoded={};models={}
    for name in ('chakra','ramsey'):
        raw=(ROOT/'inputs/nl'/f'{name}.nl').read_bytes();nl=NL(raw);models[name]=nl
        decoded[name]=dict(sha256=hashlib.sha256(raw).hexdigest(),model=nl.export(),admission=(audit_chakra(nl) if name=='chakra' else audit_ramsey(nl)))
    result=hulls(decoded['chakra']['admission']);checks=rational_checks()
    baselines={}
    for name in ('discopt','scip'):
        folder=ROOT/'inputs/baseline'/name
        meta=json.loads((folder/'run.json').read_text())
        rows=[row for row in csv.DictReader((folder/'instances.csv').open()) if row['instance'] in ('chakra','ramsey')]
        baselines[name]=dict(metadata=meta,rows=rows,limitation='run artifacts contain no per-instance NL digest; current NL identity is not authenticated for those historical executions')
    for name,value in [('decoded-nl.json',decoded),('hulls.json',result),('exact-checks.json',checks),('baseline-observations.json',baselines)]:
        (args.out/name).write_text(json.dumps(value,indent=2,default=encode)+'\n')
    receipt=dict(checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),input_manifest_sha256=hashlib.sha256((ROOT/'inputs-manifest.json').read_bytes()).hexdigest(),command=sys.argv,python=sys.version,bits=BITS,root_checks=len(result['root_receipts']),elapsed_seconds=time.perf_counter()-start,authority='source audit + necessary outward projections + constructive implicit feasible witness; no objective bound/native qualification/speed judgment',ready_for_code=False)
    (args.out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))
if __name__=='__main__':main()
