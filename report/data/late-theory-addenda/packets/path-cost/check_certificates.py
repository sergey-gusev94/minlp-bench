"""Independent coefficient-level certificates; no import of the pricing program."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

OUT=Path(__file__).resolve().parent

def add(a,b):
    c=a.copy()
    for k,v in b.items():c[k]=c.get(k,F(0))+v
    return c

def scaled(a,t):return {k:v*t for k,v in a.items()}

def mul(a,b):
    c={}
    for i,v in a.items():
        for j,w in b.items():
            k=tuple(sorted(i+j));c[k]=c.get(k,F(0))+v*w
    return c

def literal(spec,i,flag):
    lo,hi=F(spec['global_lo'][i]),F(spec['global_hi'][i]);w=hi-lo
    t=F(1-2*flag)/w
    return {():F(flag)-t*lo,(i,):t}

def evaluate(spec,poly,x):
    squares=dict(zip(spec['term_i'],spec['term_out']))
    edges={}
    for k,o in enumerate(spec['blf_w']):
        i=spec['blf_a_cols'][spec['blf_a_ptr'][k]]
        j=spec['blf_b_cols'][spec['blf_b_ptr'][k]]
        edges[tuple(sorted((i,j)))]=o
    total=F(0)
    for key,v in poly.items():
        if not key:total+=v
        elif len(key)==1:total+=v*F(x[key[0]])
        elif key[0]==key[1]:total+=v*F(x[squares[key[0]]])
        else:total+=v*F(x[edges[key]])
    return total

def verify(spec,poly,row,x):
    squares=dict(zip(spec['term_i'],spec['term_out']))
    edges={}
    for k,o in enumerate(spec['blf_w']):
        i=spec['blf_a_cols'][spec['blf_a_ptr'][k]]
        j=spec['blf_b_cols'][spec['blf_b_ptr'][k]]
        edges[tuple(sorted((i,j)))]=o
    coeff={};ranges={};constant=poly.get((),F(0))
    for key,v in poly.items():
        if not key or not v:continue
        if len(key)==1:
            col=key[0];bounds=[F(spec['global_lo'][col]),F(spec['global_hi'][col])]
        elif key[0]==key[1]:
            i=key[0];col=squares[i];lo,hi=F(spec['global_lo'][i]),F(spec['global_hi'][i])
            bounds=[F(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi)]
        else:
            i,j=key;col=edges[i,j]
            corners=[F(a)*F(b) for a in [spec['global_lo'][i],spec['global_hi'][i]] for b in [spec['global_lo'][j],spec['global_hi'][j]]]
            bounds=[min(corners),max(corners)]
        coeff[col]=coeff.get(col,F(0))+v;ranges[col]=bounds
    scale=max([F(1),abs(constant)]+[abs(v) for v in coeff.values()])
    exact={i:v/scale for i,v in coeff.items() if v}
    cols,values,rhs=row
    exported={i:-F(a) for i,a in zip(cols,values)}
    assert set(exported)==set(exact)
    # Check universal sufficient publication condition over true graph ranges.
    reserve=sum(min((exported[i]-v)*b for b in ranges[i]) for i,v in exact.items())
    assert -F(rhs)<=-constant/scale+reserve
    assert all(exported.get(o,F(0))>=0 for o in squares.values())
    violation=sum(F(a)*F(x[i]) for i,a in zip(cols,values))-F(rhs)
    activity=sum(abs(F(a)*F(x[i])) for i,a in zip(cols,values))
    assert violation>F(1,10**6)*(1+activity+abs(F(rhs)))
    return violation**2/sum(F(a)**2 for a in values)

def main():
    data=json.loads((OUT/'diagnostic-results.json').read_text())
    checked=0;nonviolated=0
    for result in data['results']:
        name=result['name'].split('-')[0]
        cap=json.loads((OUT/'native'/f'{name}-default.json').read_text())
        spec=cap['calls'][0]['spec_and_options'];x=cap['calls'][0]['observations'][0]['x'][:spec['n_cols']]
        assert len(result['records'])==16*result['source_paths']
        for r in result['records']:
            literal_list=[literal(spec,i,f) for i,f in zip(r['path'],r['flags'])]
            u=F(r['U']);quad={};linear={}
            for k,ell in enumerate(literal_list):
                quad=add(quad,mul(ell,ell))
                linear=add(linear,scaled(ell,2*(1 if k in [0,3] else -1)))
            for k,sign in enumerate([-1,1,-1]):
                quad=add(quad,scaled(mul(literal_list[k],literal_list[k+1]),2*sign))
            a=evaluate(spec,quad,x);b=evaluate(spec,linear,x)
            candidates=[F(0),F(8)]
            if a>0 and 0<-b/(2*a)<8:candidates.append(-b/(2*a))
            value=1+a*u*u+b*u
            assert 0<=u<=8 and value==min(1+a*t*t+b*t for t in candidates)
            assert value==F(r['value']) and (value<0)==r['violated']
            poly=add({():F(1)},add(scaled(quad,u*u),scaled(linear,u)))
            if r.get('export'):
                score=verify(spec,poly,r['export']['row'],x)
                assert score==F(r['export']['efficacy_squared']);checked+=1
            else:
                assert not r['violated'];nonviolated+=1
        for r in result['cheap_square_exports']:
            affine={}
            for i,w in r['weights'].items():
                i=int(i);w=F(w)/(F(spec['global_hi'][i])-F(spec['global_lo'][i]))
                affine=add(affine,{(i,):w,():-w*F(x[i])})
            score=verify(spec,mul(affine,affine),r['row'],x)
            assert score==F(r['efficacy_squared']);checked+=1
    manifest=json.loads((OUT/'input-manifest.json').read_text())
    for path,record in manifest['inputs'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==record['sha256'],path
    out={'status':'PASS','exported_row_certificates':checked,
         'retained_nonviolated_orientations':nonviolated,
         'frozen_input_files_unchanged':len(manifest['inputs']),
         'authority':'Exact coefficient reserve and physical square recession signs; finite saved query separation. No LP objective/search/speed claim.'}
    (OUT/'certificate-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))

if __name__=='__main__':main()
