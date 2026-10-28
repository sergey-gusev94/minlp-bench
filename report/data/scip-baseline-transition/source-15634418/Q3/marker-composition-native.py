from pathlib import Path
import json,subprocess,hashlib,os
p=Path(__file__).resolve().parent
z=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/zero-domain-semantics')
c=json.loads((z/'additional-native/marker-power-composition/before.json').read_text())
h=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest();assert h(c['fixture'])==c['fixture_sha256']
env=os.environ.copy();env.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
rows=[]
for mode in ['debug','release']:
 exe=p/mode/'scip';cmd=[str(exe),'-s',str(z/'single-threaded.set'),'-c','read '+c['fixture'],'-c','optimize','-c','quit'];r=subprocess.run(cmd,capture_output=True,text=True,env=env,timeout=40);s=r.stdout+r.stderr;log=p/(mode+'-marker-composition-native.log');log.write_text(s)
 ok=r.returncode==0 and '[infeasible]' in s and 'best solution is not feasible' not in s
 rows.append({'mode':mode,'command':cmd,'returncode':r.returncode,'pass':ok,'binary_sha256':h(exe),'fixture':c['fixture'],'fixture_sha256':c['fixture_sha256'],'expected_status':c['expected_status'],'mathematical_reason':c['mathematical_reason'],'summary':[l for l in s.splitlines() if 'SCIP Status' in l or 'Primal Bound' in l or 'Dual Bound' in l],'log':str(log),'log_sha256':h(log)})
(p/'marker-composition-native.json').write_text(json.dumps({'source_sha':p.name,'passed':sum(r['pass'] for r in rows),'total':len(rows),'results':rows},indent=2)+'\n');assert all(r['pass'] for r in rows);print('PASS',len(rows))
