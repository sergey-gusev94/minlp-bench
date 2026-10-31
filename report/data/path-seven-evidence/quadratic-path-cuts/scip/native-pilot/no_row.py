from pathlib import Path
import subprocess,json,time,re,hashlib
P=Path(__file__).resolve().parent;rows=[]
for name in ['nvs13','arki0005','elec25']:
 cmd=[str(P/'release/scip'),'-s',str(P/'on.set'),'-c','read /home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl','-c','optimize','-c','display statistics','-c','checksol','-c','quit'];start=time.monotonic()
 try:
  r=subprocess.run(cmd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=30);out=r.stdout;rc=r.returncode
 except subprocess.TimeoutExpired as e:out=e.stdout.decode() if isinstance(e.stdout,bytes) else e.stdout;rc='external30s_timeout'
 file=P/(name+'-limited-on.log');file.write_text(out or '');stat=re.findall(r'^  pathcuts\s*:\s*(.*)$',out or '',re.M)
 rows.append({'name':name,'command':cmd,'return':rc,'wall':time.monotonic()-start,'pathcuts_statistics':stat,'published':(out or '').count('pathcuts: certified root row'),'log_sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'binary_sha256':hashlib.sha256((P/'release/scip').read_bytes()).hexdigest()})
(P/'no-row-results.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
