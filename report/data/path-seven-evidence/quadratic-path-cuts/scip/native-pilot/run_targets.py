from pathlib import Path
import subprocess,json,time,hashlib,concurrent.futures
P=Path(__file__).resolve().parent
opts='lp/threads = 1\nparallel/maxnthreads = 1\nrandomization/randomseedshift = 0\nrandomization/permutationseed = 0\nrandomization/lpseed = 0\nlimits/nodes = 1\nlimits/time = 3600\ndisplay/verblevel = 5\n'
(P/'on.set').write_text(opts+'separating/pathcuts/enabled = TRUE\n')
def run(name):
 cmd=[str(P/'release/scip'),'-s',str(P/'on.set'),'-c','read /home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl','-c','optimize','-c','display statistics','-c','checksol','-c','quit'];start=time.monotonic()
 try:r=subprocess.run(cmd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=90);out=r.stdout;rc=r.returncode
 except subprocess.TimeoutExpired as e:out=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else e.stdout;rc='timeout'
 (P/(name+'-on.log')).write_text(out or '');return {'name':name,'command':cmd,'return':rc,'wall':time.monotonic()-start,'binary_sha256':hashlib.sha256((P/'release/scip').read_bytes()).hexdigest()}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:res=list(ex.map(run,['nvs17','nvs19','nvs24']))
(P/'targets.initial.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
