"""Review B independent exact graph/recession and source inventory checks."""
from fractions import Fraction as R
from itertools import product
from pathlib import Path
import json,random,time
from discopt._relax import path_cuts
rng=random.Random(8172)
rows=atoms=refusals=0
# Fixed exact-theory witness; physical source boxes vary independently.
means=[R(21,200),R(69,250),R(69,250),R(21,200)]
squares=[R(3,50),R(181,1000),R(181,1000),R(3,50)]
products=[R(19,200),R(0),R(19,200)]
start=time.perf_counter()
for case in range(12):
    lower=[R(rng.randrange(-10,10),3) for _ in range(4)]
    upper=[a+R(rng.randrange(1,30),7) for a in lower]
    # Source bounds are exactly their stored binary64 values, as required.
    lower=list(map(lambda z:R(float(z)),lower));upper=list(map(lambda z:R(float(z)),upper))
    width=[b-a for a,b in zip(lower,upper)]
    spec={'n_orig':4,'n_cols':11,'term_kind':[1]*4,'term_i':[0,1,2,3],
          'term_out':[4,5,6,7],'term_p':[2]*4,'blf_w':[8,9,10],
          'blf_a_ptr':[0,1,2,3],'blf_b_ptr':[0,1,2,3],
          'blf_a_cols':[0,1,2],'blf_b_cols':[1,2,3],
          'blf_a_coeffs':[1]*3,'blf_b_coeffs':[1]*3,
          'blf_a_const':[0]*3,'blf_b_const':[0]*3,
          'global_lo':list(map(float,lower))+[0]*7,
          'global_hi':list(map(float,upper))+[0]*7,'integrality':[0]*11}
    source=path_cuts._source(spec)
    for mask in product((0,1),repeat=4):
        mm=[1-a if f else a for a,f in zip(means,mask)]
        qq=[1-2*a+b if f else b for a,b,f in zip(means,squares,mask)]
        pp=[]
        for i in range(3):
            f,g=mask[i:i+2];t,u=1-2*f,1-2*g
            pp.append(f*g+f*u*means[i+1]+t*g*means[i]+t*u*products[i])
        q=[lower[i]+width[i]*mm[i] for i in range(4)]
        q.extend(lower[i]**2+2*lower[i]*width[i]*mm[i]+width[i]**2*qq[i] for i in range(4))
        q.extend(lower[i]*lower[i+1]+lower[i]*width[i+1]*mm[i+1]+width[i]*lower[i+1]*mm[i]+width[i]*width[i+1]*pp[i] for i in range(3))
        # U=10/3 deliberately has non-binary exact coefficients.
        row=path_cuts._export(source,(0,1,2,3),mask,R(10,3),list(map(float,q)))
        if row is None:refusals+=1;continue
        rows+=1;cols,coefs,rhs=row
        for z in product((R(0),R(3,10),R(1)),repeat=4):
            original=[a+w*t for a,w,t in zip(lower,width,z)]
            graph=original+[x*x for x in original]+[original[i]*original[i+1] for i in range(3)]
            assert sum(R(a)*graph[c] for c,a in zip(cols,coefs))<=R(rhs)
            for c in range(4,8):graph[c]+=10**100
            assert sum(R(a)*graph[c] for c,a in zip(cols,coefs))<=R(rhs)
            atoms+=1
print(json.dumps({'status':'PASS','rows':rows,'graph_and_huge_square_slack_atoms':atoms,'refusals':refusals,'seconds':time.perf_counter()-start},indent=2))
