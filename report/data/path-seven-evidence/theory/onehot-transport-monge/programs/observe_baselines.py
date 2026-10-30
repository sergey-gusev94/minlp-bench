"""One serial bounded baseline observer. No feature or changed source model."""
from pathlib import Path
import sys,subprocess,json,hashlib,os
D=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1');env.pop('PYTHONPATH',None)
base=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
binary=base/'release/bin/scip';receipt=base/'snapshot-receipt.json';r=json.loads(receipt.read_text())
assert sha(binary)==r['modes']['release']['baseline_binary_sha256']
settings=D/'results/baseline-observer.set';settings.write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 5\nlimits/nodes = 1\n')
commands=[]
for name in ['crossdock_15x7']:
 source=D/'inputs/corpus'/name/(name+'.nl');cip=D/'results'/(name+'-original.cip')
 cmd=[str(binary),'-s',str(settings),'-c','read '+str(source),'-c','write problem '+str(cip),'-c','optimize','-c','display statistics','-c','quit']
 with (D/'results'/(name+'-scip.log')).open('w') as out:
  z=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,env=env,timeout=25)
 commands.append(dict(command=cmd,exit_code=z.returncode))
(D/'results/baseline-observer.json').write_text(json.dumps(dict(authority='read-only source/baseline observation, NOT feature measurement or exact-bound certificate',scip_source=r['core_source'],binary=str(binary),binary_sha256=sha(binary),snapshot_receipt=str(receipt),snapshot_receipt_sha256=sha(receipt),settings_sha256=sha(settings),environment={k:env[k] for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']},commands=commands),indent=2)+'\n')
print('SCIP baseline observation complete')
