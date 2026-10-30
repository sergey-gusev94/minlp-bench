from pathlib import Path
import subprocess,hashlib,json,time
P=Path(__file__).resolve().parent;records=[]
for name in ['nvs17','nvs24']:
 cmd=[str(P/'debug/scip'),'-s',str(P/'on.set'),'-c','set limits nodes 5','-c','read /home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl','-c','optimize','-c','display statistics','-c','checksol','-c','quit'];start=time.monotonic();r=subprocess.run(cmd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90);out=P/(name+'-debug5.log');out.write_text(r.stdout);assert r.returncode==0;assert r.stdout.count('pathcuts: certified root row')==1;assert 'solution is feasible in original problem' in r.stdout
 records.append({'name':name,'command':cmd,'return':r.returncode,'wall':time.monotonic()-start,'binary_sha256':hashlib.sha256((P/'debug/scip').read_bytes()).hexdigest(),'log_sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
(P/'debug-descendants.json').write_text(json.dumps(records,indent=2)+'\n');print('PASS debug native descendant solves (nodes5), one row per solve')
