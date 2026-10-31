"""Offline, conservative reach screen. No solver imports or native execution.
Accepts only an explicitly bounded text-NL subset; rejects unowned records.
All constants are the exact rational values of parsed finite binary64 numbers.
"""
from pathlib import Path
from fractions import Fraction as Q
import math, hashlib, json, re, sys
BASE=Path(__file__).resolve().parents[1]
ROOT=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
class Refuse(ValueError): pass

def number(s):
    v=float(s)
    if not math.isfinite(v): raise Refuse('nonfinite numeric token')
    return Q(v)

def parse(text):
    ls=[l.split('#')[0].strip() for l in text.splitlines()]
    if not ls[0].startswith('g'): raise Refuse('not text NL')
    hdr=[list(map(int,l.split())) for l in ls[1:10]]
    n,m,no=hdr[0][:3]
    if not (2<=n<=64 and m<=128 and no==1): raise Refuse('dimension/objective bound')
    if any(hdr[5]): raise Refuse('discrete variables')
    if any(hdr[8]): raise Refuse('defined expressions')
    ls=ls[10:];p=0; nodes=0
    def take():
        nonlocal p
        if p>=len(ls):raise Refuse('truncated record')
        s=ls[p];p+=1
        if not s: raise Refuse('empty record')
        return s
    def expr(depth=0):
        nonlocal nodes
        nodes+=1
        if nodes>20000 or depth>100:raise Refuse('expression work bound')
        s=take()
        if s[0]=='n':return ('n',number(s[1:]))
        if s[0]=='v':
            i=int(s[1:])
            if not 0<=i<n: raise Refuse('variable index')
            return ('v',i)
        if s[0]!='o':raise Refuse('unsupported expression record '+s[:32])
        op=int(s[1:])
        if op in (0,1,2,3,5):return (op,expr(depth+1),expr(depth+1))
        if op in (16,39):return (op,expr(depth+1))
        if op==54:
            k=int(take())
            if not 1<=k<=20000:raise Refuse('sum arity')
            return (54,*(expr(depth+1) for _ in range(k)))
        raise Refuse('unsupported opcode '+str(op))
    def bounds(k):
        out=[]
        for _ in range(k):
            t=take().split();c=int(t[0]);v=list(map(number,t[1:]))
            if c==0 and len(v)==2:out.append(tuple(v))
            elif c==1 and len(v)==1:out.append((None,v[0]))
            elif c==2 and len(v)==1:out.append((v[0],None))
            elif c==3 and not v:out.append((None,None))
            elif c==4 and len(v)==1:out.append((v[0],v[0]))
            else:raise Refuse('unsupported bound code')
        return out
    rows={};jac={};obj=None;grad={};box=None;rhs=None;sense=None;seen=set()
    while p<len(ls):
        s=take();tag=s[0];f=s[1:].split()
        if tag in 'COJG':
            i=int(f[0]);key=(tag,i)
            if key in seen:raise Refuse('duplicate indexed record')
            seen.add(key)
            if tag=='C':
                if not 0<=i<m:raise Refuse('row index')
                rows[i]=expr()
            elif tag=='O':
                if i!=0 or len(f)!=2 or int(f[1]) not in (0,1):raise Refuse('objective index/sense')
                sense=int(f[1]);obj=expr()
            else:
                count=int(f[1]);v={}
                if count<0 or count>n:raise Refuse('linear record count')
                for _ in range(count):
                    a,b=take().split();j=int(a)
                    if not 0<=j<n or j in v:raise Refuse('linear column index')
                    v[j]=number(b)
                if tag=='J':
                    if not 0<=i<m:raise Refuse('Jacobian row index')
                    jac[i]=v
                else:
                    if i!=0:raise Refuse('gradient index')
                    grad=v
        elif tag in 'br':
            if tag in seen:raise Refuse('duplicate bounds')
            seen.add(tag)
            if tag=='b':box=bounds(n)
            else:rhs=bounds(m)
        elif tag in 'xd':
            count=int(f[0]);limit=n if tag=='x' else m
            if not 0<=count<=limit:raise Refuse('start count')
            for _ in range(count):
                a,b=take().split()
                if not 0<=int(a)<limit:raise Refuse('start index')
                number(b)
        elif tag=='k':
            if int(f[0])!=n-1:raise Refuse('column offset count')
            for _ in range(n-1):int(take())
        else:raise Refuse('unsupported top-level '+tag)
    if obj is None or box is None or rhs is None:raise Refuse('missing required records')
    def linear_add(e,v):return (54,e,*[(2,('n',a),('v',i)) for i,a in v.items()])
    return {'n':n,'m':m,'box':box,'rhs':rhs,'sense':sense,'objective':linear_add(obj,grad),'rows':[linear_add(rows.get(i,('n',Q(0))),jac.get(i,{})) for i in range(m)],'nodes':nodes}

# Coefficient dictionary: ('x',i), ('sqrt',i), ('const',0).
def collect(e):
    op=e[0]
    if op=='n':return {('const',0):e[1]}
    if op=='v':return {('x',e[1]):Q(1)}
    if op in (0,1,54):
        out={}
        for k,a in enumerate(e[1:]):
            sign=-1 if op==1 and k==1 else 1
            for key,v in collect(a).items():out[key]=out.get(key,Q(0))+sign*v
        return {k:v for k,v in out.items() if v}
    if op==16:return {k:-v for k,v in collect(e[1]).items()}
    if op in (2,3):
        if op==2 and e[1][0]=='n':return {k:e[1][1]*v for k,v in collect(e[2]).items()}
        if e[2][0]=='n' and (op==2 or e[2][1]):return {k:(v*e[2][1] if op==2 else v/e[2][1]) for k,v in collect(e[1]).items()}
        raise Refuse('nonconstant multiplier/divisor')
    arg=e[1]
    if (op==39 or op==5 and e[2]==('n',Q(1,2))) and arg[0]=='v':return {('sqrt',arg[1]):Q(1)}
    raise Refuse('outside direct affine/sqrt grammar')

def qualify(model):
    n=model['n'];rows=list(map(collect,model['rows']));obj=collect(model['objective'])
    if any(k[0]=='sqrt' for k in obj):raise Refuse('nonlinear objective outside selected grammar')
    if any(l!=0 or u is None or u<0 for l,u in model['box']):raise Refuse('requires zero lower and finite nonnegative upper bounds')
    budgets=[];totals=[]
    for j,(r,(lo,hi)) in enumerate(zip(rows,model['rhs'])):
        c=r.get(('const',0),Q(0))
        if lo==hi and lo is not None and not any(k[0]=='sqrt' for k in r):
            a=[r.get(('x',i),Q(0)) for i in range(n)]
            if all(v>0 for v in a):totals.append((j,a,lo-c))
        if hi is not None and all(k[0]!='x' for k in r):
            a=[r.get(('sqrt',i),Q(0)) for i in range(n)]
            if all(v>0 for v in a):budgets.append((j,a,hi-c))
    if not budgets:raise Refuse('no full-support positive direct sqrt budget')
    for j,a,B in budgets:
        for k,r,D in totals:
            alpha=r[0]/a[0]**2
            if all(ri==alpha*ai**2 for ri,ai in zip(r,a)) and D>=0:
                return {'budget_row':j,'resource_row':k,'a':a,'alpha':alpha,'d':D/alpha,'B':B,'caps':[ai**2*u for ai,(_,u) in zip(a,model['box'])],'objective':[(kind,i,v) for (kind,i),v in sorted(obj.items())],'sense':model['sense'],'extra_rows':[v for v in range(model['m']) if v not in (j,k)],'authority':'containing-domain only' if model['m']!=2 or model['rhs'][j][0] is not None else 'complete displayed grammar, no original optimum claim'}
    raise Refuse('no matching positive resource equality proportional to a_i squared')

def screen():
    records=[]
    for path in sorted(ROOT.glob('*.nl')):
        size=path.stat().st_size
        rec={'file':path.name,'bytes':size}
        if size>262144:rec['disposition']='not screened: file byte cap';records.append(rec);continue
        b=path.read_bytes();rec['sha256']=hashlib.sha256(b).hexdigest()
        try:
            text=b.decode('ascii')
            # Necessary lexical candidate only, never semantic qualification.
            if not re.search(r'^o39\s*(?:#.*)?$|^n(?:\.5|0\.5|5e-1)\s*(?:#.*)?$',text,re.M):raise Refuse('no selected lexical sqrt signature')
            model=parse(text);rec['parsed']={'n':model['n'],'m':model['m'],'nodes':model['nodes']}
            rec['qualification']=qualify(model);rec['disposition']='qualified offline grammar'
            dest=BASE/'sources/official'/path.name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
        except (ValueError,IndexError,UnicodeDecodeError,RecursionError,OverflowError) as e:rec['disposition']='refused: '+str(e)
        records.append(rec)
    counts={}
    for r in records:counts[r['disposition']]=counts.get(r['disposition'],0)+1
    return {'bounds':{'bytes_per_file':262144,'variables':[2,64],'max_rows':128,'max_expr_nodes':20000,'max_expr_depth':100,'grammar':'direct affine and positive variable sqrt costs; all stored coefficients as binary64 rationals; unsupported records refused'},'native_execution':False,'counts':counts,'records':records}
if __name__=='__main__':
    data=screen();out=Path(sys.argv[1]);out.write_text(json.dumps(data,indent=2,default=str)+'\n');print(json.dumps(data['counts'],indent=2))
