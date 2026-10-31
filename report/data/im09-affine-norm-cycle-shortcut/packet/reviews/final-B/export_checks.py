"""New reviewer test of both-sense point export and bracket orientation."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
sys.path.insert(0,str(Path(__file__).parent/'sandbox/checks'))
from exact_check import admit,value,export_point,bracket,Refusal
from run_checks import original,direct
out=[]
for sense in ('min','max'):
 for parity in (0,1):
    model=original(4,parity,F(-1),F(3,2),sense,offset=F(7,3))
    f=admit(model,F(8));theta=F(4)+F(7,3);p=export_point(f,theta);v=value(f,theta)
    if direct(model['rows'][0]['lhs'],p)>theta:raise RuntimeError('row')
    if any(p[i] not in (0,1) for i in range(4)):raise RuntimeError('binary')
    obj=direct(model['objective'],p)
    L,U=bracket(v['s'],32)
    lo,hi=(v['original_h']-U,v['original_h']-L) if sense=='min' else (v['original_h']+L,v['original_h']+U)
    if not lo<=obj<=hi or lo!=hi:raise RuntimeError('sense/bracket')
    out.append({'sense':sense,'parity':parity,'objective':str(obj),'point':[str(x) for x in p]})
print(json.dumps({'status':'PASS','complete_exports':out,'limits':'strict exact binary64 point export only; no native solver or rounding repair'},indent=2))
