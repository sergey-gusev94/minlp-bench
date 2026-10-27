from pathlib import Path
from fractions import Fraction as Q
import json, math, re
import discopt.modeling as dm
from discopt.solvers import boolean_exact as exact
ROOT=Path('/home/sgusev/work/minlp-campaign/reflection-rescue/scip')
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
records={}
for name,n in [('reflection-cycle-25',25),('autocorr_bern30-23',30),('autocorr_bern35-26',35)]:
    point={}
    for line in Path(json.loads((ROOT/'local-results.json').read_text())['activation'][name]['solution_file']).read_text().splitlines():
        match=re.match(r'^([A-Za-z_][A-Za-z0-9_]*)\s+([-+0-9.eE]+)\s',line)
        if match:point[match.group(1)]=Q(match.group(2))
    model=dm.from_nl(str(ROOT/(name+'.nl') if name=='reflection-cycle-25' else NL/(name+'.nl')))
    budget=exact._Budget(None)
    source=exact._Source(model,budget)
    values=[Q(point.get('i'+str(i),0)) for i in range(n)]
    assert all(v in (0,1) for v in values)
    if source.auxiliary is not None:
        assert source.auxiliary==n
        values.append(point.get('x'+str(n),Q(0)))
    def evaluate(poly):
        result=Q(0)
        for mask,c in poly.items():
            product=c
            for i,v in enumerate(values):
                if mask & (1<<i):product*=v
            result+=product
        return result
    objective=evaluate(source.polynomial(model._objective.expression))
    residuals=[]
    for row in model._constraints:
        residual=evaluate(source.polynomial(row.body));residuals.append(str(residual))
        assert ((row.sense=='<=' and residual<=0) or (row.sense=='>=' and residual>=0) or (row.sense=='==' and residual==0)),(name,residual)
    for index,(variable,element) in enumerate(source.variables):
        assert Q(float(variable.lb.reshape(-1)[element])) <= values[index] <= Q(float(variable.ub.reshape(-1)[element])) if math.isfinite(float(variable.lb.reshape(-1)[element])) and math.isfinite(float(variable.ub.reshape(-1)[element])) else True
    expected={'reflection-cycle-25':-25,'autocorr_bern30-23':-30460,'autocorr_bern35-26':-55288}[name]
    assert objective==expected,(name,objective)
    if name=='reflection-cycle-25':
        spins=[2*int(v)-1 for v in values[:n]]
        assert sum(spins[i]*spins[i+1] for i in range(n-1))-spins[0]*spins[-1]==expected
    records[name]=dict(objective=str(objective),original_rows=len(residuals),residuals=residuals,binary_coordinates=n,exact_original_point_replay=True)
(ROOT/'point-replay.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
