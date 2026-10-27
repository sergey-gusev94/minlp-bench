from pathlib import Path
import json
root=Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/scip/targets');root.mkdir(exist_ok=True)

def write(name,variables,rows,sense='minimize'):
 s=['STATISTICS',f'  Problem name     : {name}',f'  Variables        : {len(variables)}',f'  Constraints      : {len(rows)} initial, {len(rows)} maximal','OBJECTIVE',f'  Sense            : {sense}','VARIABLES']
 for kind,n,obj,lb,ub in variables:
  s.append(f'  [{kind}] <{n}>: obj={obj}, original bounds=[{lb},{ub}]')
 s+=['CONSTRAINTS']+rows+['END']
 (root/(name+'.cip')).write_text('\n'.join(s)+'\n')

def grid(width,cross=False,hypograph=False,mixed=False):
 name=f'grid-{width}'+('-cross' if cross else '-hypograph' if hypograph else '-mixed' if mixed else '')
 variables=[('integer',f'x{r}_{c}',2 if mixed and r==0 and c==0 else 0,-2,2) for r in range(width) for c in range(width)]
 variables.append(('continuous','tau',1,'-inf','+inf'))
 rows=[]
 for r in range(width):
  rows.append(f'  [linear] <row{r}>: '+' '.join(f'+1<x{r}_{c}>[I]' for c in range(width))+' == 0;')
  rows.append(f'  [linear] <col{r}>: '+' '.join(f'+1<x{c}_{r}>[I]' for c in range(width))+' == 0;')
 names=[f'x{r}_{c}' for r in range(width) for c in range(width)]
 rows.append('  [nonlinear] <energy>: '+'+'.join(f'(<{n}>)^2' for n in names)+' <= 5;')
 expression='+'.join(f'({(1 if hypograph else -1)*(r+1)*(c+1)})*(<x{r}_{c}>)^2' for r in range(width) for c in range(width))
 if cross:expression+=f'+(-1000)*<x0_0>*<x{width-1}_{width-1}>'
 expression+='+(-1)*<tau>'
 rows.append('  [nonlinear] <carrier>: '+expression+(' >= 0;' if hypograph else ' <= 0;'))
 write(name,variables,rows,'maximize' if hypograph else 'minimize')
 return name
cases={grid(12):-529,grid(6,True):-1049,grid(2,hypograph=True):9,grid(2,mixed=True):-11}
variables=[('binary',f'x{i}',-1,0,1) for i in range(3)]
rows=[f'  [linear] <balance{i}>: +1<x{i}>[B] -1<x{(i+1)%3}>[B] == 0;' for i in range(3)]
write('signed-triangle',variables,rows);cases['signed-triangle']=-3
write('weighted-parallel',[('binary','x0',-1,0,1),('binary','x1',-4,0,1)],[
 '  [linear] <balance0>: +1<x0>[B] +2<x1>[B] == 2;',
 '  [linear] <balance1>: -3<x0>[B] -6<x1>[B] == -6;']);cases['weighted-parallel']=-4
variables=[('integer',f'x{i}',-1,-1,1) for i in range(3)]
rows=['  [nonlinear] <energy>: '+'+'.join(f'(<x{i}>)^2+(-0.987420882906575)*<x{i}>' for i in range(3))+' <= 0.00390625;']
write('positive-slack-fiber',variables,rows);cases['positive-slack-fiber']=0
for name,allowance in [('midpoint-zero',0),('midpoint-positive',0.75)]:
 variables=[('integer',f'x{i}',-1,-2,2) for i in range(12)]
 squares='+'.join(f'(<x{i}>)^2' for i in range(12))
 linear='+'.join(f'<x{i}>' for i in range(12))
 rows=[f'  [nonlinear] <plus>: {squares}+2*({linear}) <= {allowance};',
       f'  [nonlinear] <minus>: {squares}-2*({linear}) <= {allowance};']
 write(name,variables,rows);cases[name]=0
(root/'references.json').write_text(json.dumps(cases,indent=2)+'\n')
print(json.dumps(cases))
