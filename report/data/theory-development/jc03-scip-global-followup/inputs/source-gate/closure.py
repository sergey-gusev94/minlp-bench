"""Necessary ordinary scalar/edge closure screens, not hull membership tests."""
from pathlib import Path
from fractions import Fraction as R
import importlib.util,json,collections,hashlib
P=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('price',P/'price.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
TOL=R(1,10**8)
def screen(p,u,leaves):
 scalar=[u-p*p]+[Q-v*v for _,v,Q,V in leaves]
 edge=[s for _,v,Q,V in leaves for s in (V,p-V,v-V,1-p-v+V)]
 covariance=[(u-p*p)*(Q-v*v)-(V-p*v)**2 for _,v,Q,V in leaves]
 return {'scalar':min(scalar),'edge':min(edge),'covariance':min(covariance)}
def main():
 result=[]
 for folder,names in [('native',(P/'native-structural.txt').read_text().split()),('late-native',(P/'late-prospective.txt').read_text().split())]:
  for name in names:
   records=[]
   for pt in list(m.points(P/folder/(name+'.log')))[-2:]:
    for c,p,u,leaves in m.queries(pt):
     s=screen(p,u,leaves);records.append({'point':pt['number'],'center':c,'leaves':len(leaves),'minimum_slacks':{k:str(v) for k,v in s.items()},'failure_beyond_1e-8':[k for k,v in s.items() if v < -TOL]})
   result.append({'folder':folder,'name':name,'eligible_center_points':len(records),'passes':sum(not r['failure_beyond_1e-8'] for r in records),'records':records})
 (P/'closure.json').write_text(json.dumps({'scope':'necessary normalized scalar epigraph, edge McCormick, pair covariance PSD only; not exact star hull or exhaustion of native separation','screen_tolerance':str(TOL),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':result},indent=2)+'\n')
 print([(r['folder'],r['name'],r['eligible_center_points'],r['passes']) for r in result]);print('totals',sum(r['eligible_center_points'] for r in result),sum(r['passes'] for r in result))
if __name__=='__main__':main()
