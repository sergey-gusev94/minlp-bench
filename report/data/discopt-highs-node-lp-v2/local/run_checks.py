import os
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
venv = os.environ.get('FEATURE_PYTHON', '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs/venv/bin/python')
base = '/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
env = dict(os.environ, DISCOPT_MILP_CONCURRENT_CROSS='0', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
for name in sys.argv[1:]:
    for arm, py, switch in [('base1',base,None),('base2',base,None),('off1',venv,None),('off2',venv,None),('on',venv,'highs')]:
        current = env.copy()
        current.pop('DISCOPT_NATIVE_LP',None)
        if switch:
            current['DISCOPT_NATIVE_LP'] = switch
        print(name, arm, flush=True)
        with open(here / 'solves' / f'{name}.{arm}.log', 'w') as log:
            subprocess.run([py,'-I',str(here/'solve_local.py'),name,str(here/'solves'/f'{name}.{arm}.json')],env=current,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=400)
