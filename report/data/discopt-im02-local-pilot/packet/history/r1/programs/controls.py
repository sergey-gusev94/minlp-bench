"""Run actual baseline/OFF controls serially and retain each process outcome."""
import subprocess,os,json,sys
from pathlib import Path
D=Path(__file__).resolve().parents[1]
python='/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'
receipts=[]
for case in ['nvs03','nvs04','gear']:
    for mode in ['baseline','off']:
        for repeat in ['1','2']:
            env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
            env.pop('PYTHONPATH',None)
            if mode=='off':env['PYTHONPATH']='/home/sgusev/repo/discopt-dev/python'
            cmd=[python,'-B',str(D/'programs/qualify.py'),mode,case,repeat]
            path=D/'results'/f'qualify-{mode}-{case}-{repeat}.log'
            with path.open('w') as f:
                try:r=subprocess.run(cmd,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=90);code=r.returncode
                except subprocess.TimeoutExpired:code='TIMEOUT_90s'
            receipts.append({'case':case,'mode':mode,'repeat':repeat,'returncode':code,'cmd':cmd,'PYTHONPATH':env.get('PYTHONPATH')})
            print(receipts[-1],flush=True)
(D/'results/controls-processes.json').write_text(json.dumps(receipts,indent=2)+'\n')
if any(r['returncode']!=0 for r in receipts):sys.exit(1)
keys=['status','objective','bound','node_count']
comparison={}
for case in ['nvs03','nvs04','gear']:
    rows=[json.loads((D/'results'/f'qualify-{mode}-{case}-{repeat}.json').read_text()) for mode in ['baseline','off'] for repeat in ['1','2']]
    values=[{k:r['result'][k] for k in keys} for r in rows]
    comparison[case]={'values':values,'identical':all(v==values[0] for v in values),'feature_import_absent':all(not r['feature_imported'] for r in rows),'max_wall':max(r['result']['wall_time'] for r in rows),'nonbinding_global_600':all(r['result']['wall_time']<60 for r in rows)}
(D/'results/controls-summary.json').write_text(json.dumps(comparison,indent=2)+'\n')
print(json.dumps(comparison,indent=2))
if not all(r['identical'] and r['feature_import_absent'] and r['nonbinding_global_600'] for r in comparison.values()):sys.exit(2)
