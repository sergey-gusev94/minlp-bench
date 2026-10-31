from pathlib import Path
import json,os,re,subprocess
r=Path('/home/sgusev/work/minlp-campaign/baseline-issues/integer-secant')
source=Path('/home/sgusev/work/minlp-campaign/finite-log/scip/baseline-issues/integer-secant.cip')
(r/'integer-secant.cip').write_bytes(source.read_bytes())
env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1'}
bins={'baseline-debug':'/home/sgusev/build-scip/fix-244-245/debug/bin/scip','baseline-release':'/home/sgusev/build-scip/fix-244-245/release/build/bin/scip','fix-debug':str(r/'debug/scip'),'fix-release':str(r/'release/scip')}
records=[]
for name,binary in bins.items():
 p=subprocess.run([binary,'-c',f'read {r}/integer-secant.cip','-c','optimize','-c','quit'],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30)
 (r/(name+'.log')).write_text(p.stdout)
 def number(label):
  m=re.search(r'^'+label+r'\s*:\s*([-+0-9.eE]+)',p.stdout,re.M);return float(m.group(1)) if m else None
 rec={'build':name,'binary':binary,'returncode':p.returncode,'objective':number('Primal Bound'),'bound':number('Dual Bound'),'assertion':"Assertion `f > 0.0' failed" in p.stdout};records.append(rec)
 if name.startswith('fix'):
  assert p.returncode==0,rec
  assert rec['objective'] is not None and abs(rec['objective'])<1e-6,rec
  assert rec['bound'] is not None and abs(rec['bound'])<1e-6,rec
assert records[0]['returncode']!=0 and records[0]['assertion'],records[0]
(r/'reproduction.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
