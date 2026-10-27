"""Independent finite truth tables; never calls an ordinary solver."""
import itertools
import json
import random
from pathlib import Path

from discopt.solvers import reflection_rescue as rr

rng=random.Random(271028)
counts={'seed':271028,'kernel_models':0,'kernel_admitted':0,'kernel_refused':0,'kernel_original_masks':0,'full_stabilizer_checks':0,'window_models':0,'window_original_masks':0,'all_equal':True}

def spin(poly,support,coefficient):
    mask=sum(1<<i for i in support)
    sub=mask
    while True:
        poly[sub]=poly.get(sub,0)+coefficient*(-2)**sub.bit_count()
        if sub==0:break
        sub=(sub-1)&mask

def values(poly,n):
    return [sum(c for mask,c in poly.items() if mask&point==mask) for point in range(1<<n)]

for trial in range(210):
    n=3+trial%8
    generator=rng.randrange(1,1<<n)
    supports=[s for degree in range(1,min(4,n)+1) for s in itertools.combinations(range(n),degree)
              if (sum(1<<i for i in s)&generator).bit_count()%2==0]
    poly={0:rng.randrange(-35,36)}
    for support in rng.sample(supports,min(len(supports),12)):
        spin(poly,support,rng.choice((-11,-3,-1,1,2,7)))
    poly={m:c for m,c in poly.items() if c}
    truth=values(poly,n);counts['kernel_models']+=1;counts['kernel_original_masks']+=len(truth)
    try:
        result,point,stats=rr.minimize(poly,n,production=False)
    except rr.Refusal as error:
        assert str(error)=='reflection dimension'
        counts['kernel_refused']+=1
        continue
    counts['kernel_admitted']+=1
    assignment=sum(b<<i for i,b in enumerate(point))
    assert result==min(truth)==truth[assignment]
    assert all(point[i]==0 for i in stats['pivots'])
    if n<=8:
        full=[g for g in range(1<<n) if all(truth[x]==truth[x^g] for x in range(1<<n))]
        basis=rr._reflection_basis(poly,n,rr.Budget())
        span={0}
        for g in basis:span|={v^g for v in tuple(span)}
        assert span==set(full)
        counts['full_stabilizer_checks']+=1

for trial in range(280):
    n=rng.randrange(2,14);width=rng.randrange(1,min(n,8)+1)
    poly={0:rng.randrange(-100,101)}
    for _ in range(15):
        first=rng.randrange(n);positions=list(range(first,min(n,first+width)))
        degree=rng.randrange(1,min(4,len(positions))+1)
        mask=sum(1<<i for i in rng.sample(positions,degree))
        poly[mask]=poly.get(mask,0)+rng.randrange(-1000,1001)
    if trial%13==0:poly[0]=-(1<<29)
    actual=max((m.bit_length()-(m&-m).bit_length()+1 for m in poly if m),default=0)
    assert actual<=width and sum(abs(c) for c in poly.values())<1<<30
    truth=values(poly,n)
    value,point,stats=rr._window(poly,n,width,rr.Budget())
    assignment=sum(b<<i for i,b in enumerate(point))
    assert value==min(truth)==truth[assignment]
    counts['window_models']+=1;counts['window_original_masks']+=len(truth)

root=Path('/home/sgusev/work/minlp-campaign/reflection-rescue/discopt')
(root/'reviewer-independent-truth.json').write_text(json.dumps(counts,indent=2)+'\n')
print(json.dumps(counts,indent=2))
