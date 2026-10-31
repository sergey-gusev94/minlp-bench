from pathlib import Path
import subprocess
r=Path('/home/sgusev/work/minlp-campaign/binary-aliases')
b='/home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/bin/scip'
for n in ['chimera_k64ising-01','chimera_k64ising-02']:
 p=subprocess.run([b,'-s',str(r/'activation-complete.set'),'-c','read /home/sgusev/minlp-bench-data/minlplib/nl/'+n+'.nl','-c','optimize','-c','display statistics','-c','quit'],capture_output=True,text=True,timeout=180)
 (r/('complete-'+n+'.log')).write_text(p.stdout+p.stderr)
 if p.returncode or 'optimal solution found' not in p.stdout or 'ERROR:' in p.stdout:raise RuntimeError(n)
 print(n,'optimal',flush=True)
