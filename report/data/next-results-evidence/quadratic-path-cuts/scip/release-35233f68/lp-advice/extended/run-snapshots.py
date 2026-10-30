from pathlib import Path
import subprocess,os,json,hashlib,time
P=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
records=[]
for name,visit in [('nvs17',3),('nvs19',3),('nvs24',10)]:
 f=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl');snap=P/(name+'-point'+str(visit)+'.tsv');log=P/(name+'-snapshot.log');cmd=[str(P/'observer-snapshot'),'native',str(f),str(snap),str(visit)];t=time.monotonic()
 with log.open('w') as out:r=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'),timeout=25)
 records.append({'name':name,'visit':visit,'command':cmd,'returncode':r.returncode,'elapsed_s':time.monotonic()-t,'binary_sha256':h(P/'observer-snapshot'),'source_sha256':h(P/'observer-snapshot.c'),'input_sha256':h(f),'log_sha256':h(log),'snapshot_sha256':h(snap) if snap.exists() else None,'threads':1,'node_limit':1,'solver_time_limit_s':10,'only_diagnostic_reads':True})
 print(name,r.returncode,snap.exists(),flush=True)
(P/'run-snapshots.results.json').write_text(json.dumps(records,indent=2)+'\n')
