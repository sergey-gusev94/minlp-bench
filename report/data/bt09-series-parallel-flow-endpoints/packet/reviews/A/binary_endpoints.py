"""Independent indexed query check for T3, on new profiles only."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'new-checks-copy'))
from exact_profiles import PL,engine

def compile_query(p):
    best=min(p.y);left=p.y.index(best);right=max(i for i,v in enumerate(p.y) if v==best)
    def query(U):
        if U<best:return None
        if p.y[0]<=U:low=p.x[0]
        else:
            a,b=0,left
            while b-a>1:
                k=(a+b)//2
                if p.y[k]<=U:b=k
                else:a=k
            assert p.y[a]>U>=p.y[b]
            low=p.x[a]+(p.x[b]-p.x[a])*(U-p.y[a])/(p.y[b]-p.y[a])
        if p.y[-1]<=U:high=p.x[-1]
        else:
            a,b=right,len(p.y)-1
            while b-a>1:
                k=(a+b)//2
                if p.y[k]<=U:a=k
                else:b=k
            assert p.y[a]<=U<p.y[b]
            high=p.x[a]+(p.x[b]-p.x[a])*(U-p.y[a])/(p.y[b]-p.y[a])
        return low,high
    return query

profiles=[]
for raw in json.loads((here/'independent-inputs.json').read_text()):profiles.extend(engine(raw)[0].values())
# Explicit ties, flat minima, zero slopes, singleton and signed domains.
extras=[{'lo':'-2','v':'8','seg':[['1','-3'],['2','-1'],['3','0'],['1','0'],['2','4']]},{'lo':'-1/5','v':'3/7','seg':[]},{'lo':'-9/2','v':'-4/3','seg':[['2','0'],['1/3','0']]},{'lo':'0','v':'0','seg':[['1','1/10'],['2','1/10']]}]
for v in extras:profiles.append(PL(F(v['lo']),F(v['v']),[(F(a),F(b)) for a,b in v['seg']]))
checks=0
for p in profiles:
    query=compile_query(p);levels=set(p.y+[min(p.y)-1,max(p.y)+1])
    for a,b in zip(sorted(levels),sorted(levels)[1:]):levels.add((a+b)/2)
    for U in levels:assert query(U)==p.endpoints(U);checks+=1
(here/'binary-endpoint-results.json').write_text(json.dumps({'status':'PASS','profile_count':len(profiles),'cutoff_checks':checks,'explicit_extra_inputs':extras,'limit':'indexed query implementation over bounded new profiles only; no native execution or setup timing inference'},indent=2)+'\n')
print('PASS',len(profiles),'profiles,',checks,'indexed endpoint queries')
