"""Independent finite exact oracles for the global research diagnostic.

No source imports beyond the diagnostic under test. All writes stay in this
packet. The exhaustive oracle derives moments and all clipping cells itself.
"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import contextlib
import hashlib
import io
import json
import random
import time
import diagnostic as d

P = Path(__file__).resolve().parent
MENU = [(1,2,3,4),(1,2,4,5),(1,2,4,6),(1,3,4,6)]


def form(th):
    A,B,C,D = map(F,th)
    assert 0 < A < B < C < D
    mu = (B*D-A*C)/(B-A+D-C)
    w = ((C-mu)/(C-A),(mu-A)/(C-A),(D-mu)/(D-B),(mu-B)/(D-B))
    assert all(x > 0 for x in w)
    return d.Book((A+C)*mu-A*C,-mu,1,
                  ((w[0],-w[0]*A,w[0]),(w[1],-w[1]*C,w[1]),
                   (w[2],w[2]*B,-w[2]),(w[3],w[3]*D,-w[3])))


def literals(query, complements, flipped=False):
    p = 1-query.p if flipped else query.p
    out=[]
    for i,(m,Q,V) in enumerate(query.leaves):
        if flipped: V=m-V
        out.append((i,False,m if query.constant else m-V,V,Q))
        if complements:
            out.append((i,True,1-m if query.constant else 1-p-m+V,p-V,1-2*m+Q))
    return out


def fixed_min(book, query, assignments, flipped=False):
    """Independent complete minimum over alpha+beta=1, positive chosen squares.

    Return minimum, x and scales. Assignments are independent 5-tuples or None.
    Does not use diagnostic hub_poly/objective_poly/fixed_recover/evaluation.
    """
    p = 1-query.p if flipped else query.p
    u = 1-2*query.p+query.u if flipped else query.u
    rr = F(1) if query.constant else 1-2*p+u
    rs = p if query.constant else p-u
    base = [book.a*rr,-2*book.a*rr+2*book.b*rs,
            book.a*rr-2*book.b*rs+book.c*u]
    lines=[]
    knots={F(0),F(1)}
    for (w,e,f), lit in zip(book.roles, assignments):
        if lit is None:
            lines.append(None)
            continue
        _,_,A,B,D=lit
        assert D>0
        z=e*A
        slope=f*B-z
        lines.append((w,D,z,slope))
        if slope and 0 < -z/slope < 1:
            knots.add(-z/slope)
    candidates=set(knots)
    for left,right in zip(sorted(knots),sorted(knots)[1:]):
        abc=base.copy()
        for line in lines:
            if line is None: continue
            w,D,z,slope=line
            if z+slope*(left+right)/2 < 0:
                abc[0] -= z*z/(w*D)
                abc[1] -= 2*z*slope/(w*D)
                abc[2] -= slope*slope/(w*D)
        if abc[2]>0:
            vertex=-abc[1]/(2*abc[2])
            if left < vertex < right: candidates.add(vertex)
    best=None
    for x in sorted(candidates):
        v=base[0]+base[1]*x+base[2]*x*x
        gam=[]
        for line in lines:
            if line is None:
                gam.append(F(0));continue
            w,D,z,slope=line
            g=max(F(0),-(z+slope*x))/(w*D)
            gam.append(g)
            v += w*D*g*g+2*(z+slope*x)*g
        if best is None or v<best[0]: best=(v,x,tuple(gam))
    return best


def exhaustive(book,query,complements,center_complements):
    best=None
    count=0
    for flipped in range(2 if center_complements else 1):
        ls=literals(query,complements,flipped)
        # Negative square or a negative zero-square endpoint proves a cut.
        if any(lit[4]<0 for lit in ls): return True,None,count
        for w,e,f in book.roles:
            if any(lit[4]==0 and (e*lit[2]<0 or f*lit[3]<0) for lit in ls):
                return True,None,count
        useful=[lit for lit in ls if lit[4]>0]
        # None adds a disabled role and covers empty/all-zero literal lists.
        for assignment in product([None]+useful,repeat=4):
            count += 1
            result=fixed_min(book,query,assignment,bool(flipped))
            if best is None or result[0]<best: best=result[0]
    return best<0,best,count


def poly_add(*polys):
    out={}
    for p in polys:
        for k,v in p.items(): out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}


def poly_scale(p,c): return {k:c*v for k,v in p.items() if c*v}


def poly_mul(a,b):
    out={}
    for k,v in a.items():
        for kk,vv in b.items():
            key=tuple(sorted(k+kk))
            out[key]=out.get(key,F(0))+v*vv
    return {k:v for k,v in out.items() if v}


def independent_row(book,cut):
    """Expand literal substitutions directly as sparse polynomials."""
    t={():F(1),(0,):F(-1)} if cut.center_complement else {(0,):F(1)}
    r=poly_scale({():F(1)} if cut.constant else poly_add({():F(1)},poly_scale(t,-1)),cut.alpha)
    s=poly_scale(t,cut.beta)
    row=poly_add(poly_scale(poly_mul(r,r),book.a),poly_scale(poly_mul(r,s),2*book.b),poly_scale(poly_mul(s,s),book.c))
    for (w,e,f),lit,g in zip(book.roles,cut.assignments,cut.gammas):
        if lit is None: continue
        atom={():F(1),(lit.index+1,):F(-1)} if lit.complement else {(lit.index+1,):F(1)}
        z=poly_scale(atom,g)
        row=poly_add(row,poly_scale(poly_mul(z,z),w),poly_scale(poly_mul(poly_add(poly_scale(r,e),poly_scale(s,f)),z),2))
    result={}
    for key,value in row.items():
        if key==(): name='constant'
        elif key==(0,): name='p'
        elif key==(0,0): name='u'
        elif len(key)==1: name='m'+str(key[0]-1)
        elif key[0]==key[1]: name='Q'+str(key[0]-1)
        else:
            assert key[0]==0
            name='V'+str(key[1]-1)
        result[name]=value
    return result


def row_value(row,query):
    values={'constant':F(1),'p':query.p,'u':query.u}
    for i,(m,Q,V) in enumerate(query.leaves):
        values.update({f'm{i}':m,f'Q{i}':Q,f'V{i}':V})
    return sum((c*values[k] for k,c in row.items()),F(0))


def check_cut(book,query,cut):
    assert cut is not None
    assert all(isinstance(x,(F,int)) and x>=0 for x in (cut.alpha,cut.beta,*cut.gammas))
    expected=independent_row(book,cut)
    actual={k:v for k,v in cut.row(book).items() if v}
    assert actual==expected,(actual,expected)
    value=row_value(actual,query)
    assert value<0,value
    assert actual.get('u',0)>=0
    assert all(v>=0 for k,v in actual.items() if k.startswith('Q'))
    return value


def certificate_check():
    source=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/theory-development/jc03-book-star/checks/witness_check.py')
    certificate=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/theory-development/jc03-book-star/supporting/rational-certificate.json')
    original=Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/book6-cone-structure/rational-certificate.json')
    assert certificate.read_bytes()==original.read_bytes()
    text=source.read_text()
    text=text.replace("SOURCE = Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/book6-cone-structure/rational-certificate.json')",'SOURCE = CERTIFICATE')
    text=text.replace("OUT = Path(__file__).with_name('witness-results.json')",'OUT = CAPTURE')
    class Capture:
        result=None
        def write_text(self,text): self.result=json.loads(text)
    captured=Capture()
    namespace={'__file__':str(source),'CERTIFICATE':certificate,'CAPTURE':captured}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(text,str(source),'exec'),namespace)
    return captured.result,{'checker':str(source),'checker_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'certificate':str(certificate),'certificate_sha256':hashlib.sha256(certificate.read_bytes()).hexdigest()}


def main():
    started=time.monotonic()
    counts={'exhaustive_queries':0,'ordered_assignments':0,'returned_rows':0,'manual_rows':0,'envelope_grid_values':0,'refusals':0}
    rng=random.Random(451779)
    fixtures=[d.Query(F(1,2),F(1,3),((F(1,3),F(1,4),F(1,5)),)),
              d.Query(F(0),F(0),((F(0),F(0),F(0)),)),
              d.Query(F(1),F(1),((F(1),F(1),F(1)),)),
              d.Query(F(1,2),F(1,4),((F(1,2),F(1,4),F(1,4)),))]
    for n in (1,1,2,2):
        p=F(rng.randrange(-2,11),8);u=F(rng.randrange(-2,11),8)
        leaves=tuple((F(rng.randrange(-2,11),8),F(rng.randrange(1,10),8),F(rng.randrange(-2,11),8)) for _ in range(n))
        fixtures.append(d.Query(p,u,leaves))
    for th,constant,complements,center_complements in product(MENU,(False,True),(False,True),(False,True)):
        book=form(th)
        for fixture in fixtures:
            query=d.Query(fixture.p,fixture.u,fixture.leaves,constant)
            expected,minimum,n=exhaustive(book,query,complements,center_complements)
            counts['ordered_assignments']+=n
            cut=d.separate(book,query,complements,center_complements)
            assert (cut is not None)==expected,(th,constant,complements,center_complements,query,minimum)
            if cut is not None:
                check_cut(book,query,cut);counts['returned_rows']+=1
            counts['exhaustive_queries']+=1
        # Independent row expansions even where the emitted first row is an endpoint.
        query=d.Query(F(3,7),F(2,5),((F(1,3),F(2,7),F(1,9)),(F(3,5),F(2,3),F(1,6))),constant)
        for flipped in (False,True):
            ls=(query.center_flip() if flipped else query).literals(True)
            assignments=tuple(ls[i] for i in (0,1,2,3))
            cut=d.Cut(F(2,5),F(3,5),assignments,(F(1,7),F(2,7),F(3,7),F(4,7)),flipped,constant)
            assert {k:v for k,v in cut.row(book).items() if v}==independent_row(book,cut)
            counts['manual_rows']+=1
    # Explicit endpoint exceptional and zero-square discarded cases, both orientations.
    exceptional=[d.Query(F(1,2),F(1,4),((F(0),F(-1,10),F(0)),)),
                 d.Query(F(1,2),F(1,4),((F(1,2),F(0),F(0)),)),
                 d.Query(F(1,2),F(1,4),((F(1),F(1),F(1,2)),)),
                 d.Query(F(2),F(0),((F(0),F(0),F(0)),))]
    for th,constant,fixture in product(MENU,(False,True),exceptional):
        query=d.Query(fixture.p,fixture.u,fixture.leaves,constant)
        expected,minimum,n=exhaustive(form(th),query,True,True)
        cut=d.separate(form(th),query,True,True)
        assert (cut is not None)==expected
        if cut: check_cut(form(th),query,cut);counts['returned_rows']+=1
        counts['ordered_assignments']+=n;counts['exhaustive_queries']+=1
    # Tied slopes, identical normalized lines, concurrent knots, zero line,
    # and rationalized-square crossing denominator boundary.
    sets=[[(0,0,1),(0,0,4),(1,0,1),(2,0,4)],
          [(1,-F(1,2),1),(2,-1,1),(3,-F(3,2),1)],
          [(1,-F(1,3),2),(-1,F(1,4),3),(0,F(1,5),1)],
          [(1,0,4),(2,-1,1),(0,-1,1)]]
    for lines in sets:
        source=[d.Line(F(k),F(l),F(D),d.Literal(i,False,F(0),F(0),F(D))) for i,(k,l,D) in enumerate(lines)]
        diagram=d.envelope(source)
        for ix in range(65):
            x=F(ix,64);selected=diagram[0][1]
            for start,line in diagram:
                if start<=x:selected=line
            sv=selected.slope*x+selected.intercept
            assert sv>=0
            for line in source:
                v=line.slope*x+line.intercept
                if v>0: assert sv*sv*line.Q>=v*v*selected.Q
            counts['envelope_grid_values']+=1
    # Known exact witness with full independent certificate replay.
    certificate,binding=certificate_check()
    data=json.loads(Path(binding['certificate']).read_text())
    M=[[F(x) for x in row] for row in data['M']]
    witness=d.Query(M[0][1],M[1][1],tuple((M[0][i],M[i][i],M[1][i]) for i in range(2,6)))
    witness_results=[]
    for constant,zero_leaves in product((False,True),(0,20)):
        query=d.Query(witness.p,witness.u,witness.leaves+((F(0),F(0),F(0)),)*zero_leaves,constant)
        cut=d.separate(form(MENU[0]),query,True,True)
        record={'constant_hub':constant,'appended_zero_leaves':zero_leaves,'negative':cut is not None}
        if cut:
            record['value']=str(check_cut(form(MENU[0]),query,cut))
            record['actual_physical_support']=len({l.index for l,g in zip(cut.assignments,cut.gammas) if l is not None and g>0})
            counts['returned_rows']+=1
        if not constant: assert cut is not None
        witness_results.append(record)
    # Refusals cannot silently become no-cut results.
    query=fixtures[0];book=form(MENU[0])
    for budget in (d.Budget(checkpoints=0),d.Budget(seconds=-1),d.Budget(bits=1)):
        d.BUDGET=budget
        try: d.separate(book,query,True,True)
        except d.Limit: counts['refusals']+=1
        else: raise AssertionError('missing budget refusal')
    d.BUDGET=None
    for query in (d.Query(0,0,((0,0,0),)*129),d.Query(F(1,1<<4097),0,((0,0,0),))):
        try:d.separate(book,query)
        except d.Limit: counts['refusals']+=1
        else: raise AssertionError('missing input refusal')
    try:d.separate(d.Book(1,2,1,((1,0,0),)*4),fixtures[0])
    except ValueError: counts['refusals']+=1
    else: raise AssertionError('b>0 accepted')
    result={'status':'PASS','scope':'Finite independent exact oracle tests; not a proof of envelope theorem, production export or solver benefit.',
            'diagnostic_sha256':hashlib.sha256((P/'diagnostic.py').read_bytes()).hexdigest(),
            'validation_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'counts':counts,'forms':MENU,'witness':witness_results,'certificate_replay':certificate,'bindings':binding,
            'elapsed_seconds':time.monotonic()-started,
            'boundaries':['both hub families','leaf and center complements','repeated and opposite literals','zero and negative literal squares','zero hubs','linear/flat/clipping endpoints','identical and tied lines','concurrent envelope knots','square radical rationalization','budget refusals'],
            'limitations':['Finite fixtures corroborate the supplied theorem rather than proving quantified completeness.','Constant family need not cut the known complementary-family witness.','No production rounding, source lifetime or native efficacy is tested.']}
    (P/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('status','counts','witness','elapsed_seconds')},indent=2))

if __name__=='__main__':main()
