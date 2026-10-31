"""Independent small exact PL check of T5/T6; no imported packet logic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import json
out=[]
# Fixed complete PL functions, with literal knots and each admitted slope tuple.
knots=[F(0),F(1,3),F(5,6),F(1)]
for slopes in combinations_with_replacement([F(0),F(1),F(3)],3):
 def slope(y,right):
  if right:
   return next(slopes[i] for i in range(3) if knots[i]<=y<knots[i+1])
  return next(slopes[i] for i in range(3) if knots[i]<y<=knots[i+1])
 exact=sum((knots[i+1]-knots[i])*slopes[i] for i in range(3))
 for K in [1,2,3,5,8]:
  def bounds(part):
   lo=sum((b-a)*slope(a,True) for a,b in zip(part,part[1:]));hi=sum((b-a)*slope(b,False) for a,b in zip(part,part[1:]))
   width=hi-lo;maxwidth=max(b-a for a,b in zip(part,part[1:]));assert lo<=exact<=hi and width<=maxwidth*(slopes[-1]-slopes[0]);return lo,hi
  uniform=[F(i,K) for i in range(K+1)];ul,uu=bounds(uniform)
  part=[F(0),F(1)];history=[]
  for _ in range(K):
   lo,hi=bounds(part)
   if history:assert lo>=history[-1][0] and hi<=history[-1][1]
   history.append((lo,hi))
   if lo==hi:break
   i=max(range(len(part)-1),key=lambda i:(part[i+1]-part[i])*(slope(part[i+1],False)-slope(part[i],True)))
   part.insert(i+1,(part[i]+part[i+1])/2)
  # Last insert may construct next unused partition; all actual tested histories remain bounded.
  out.append(dict(knots=list(map(str,knots)),slopes=list(map(str,slopes)),K=K,exact=str(exact),uniform=[str(ul),str(uu)],adaptive_history=[[str(a),str(b)] for a,b in history]))
p=Path(__file__).resolve().parents[1]
(p/'independent-cells-results.json').write_text(json.dumps(dict(cases=out,count=len(out),all_pass=True),indent=2)+'\n')
print(json.dumps(dict(cases=len(out),all_pass=True)))
