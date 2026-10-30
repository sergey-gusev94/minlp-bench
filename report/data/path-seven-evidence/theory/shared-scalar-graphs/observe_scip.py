from pathlib import Path
import subprocess,json,hashlib,os,time
R=Path(__file__).resolve().parent;E=R/'evidence';E.mkdir(exist_ok=True)
S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
r=json.loads((S/'snapshot-receipt.json').read_text());b=Path(r['modes']['release']['baseline_binary'])
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(b)==r['modes']['release']['baseline_binary_sha256']
commands=[f'set load {E}/scip.set','read /home/sgusev/minlp-bench-data/minlplib/nl/waterno2_06.nl',f'write problem {E}/scip-original.cip','optimize',f'write transproblem {E}/scip-transformed.cip','display statistics','quit']
argv=[str(b)]
for c in commands:argv+=['-c',c]
t=time.monotonic();env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
try:
 q=subprocess.run(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env=env,cwd=R,timeout=35);out=q.stdout;status=q.returncode
except subprocess.TimeoutExpired as e:out=e.stdout or b'';status='external-timeout-35'
(E/'scip-observation.log').write_bytes(out)
(E/'scip-observation.json').write_text(json.dumps({'binary':str(b),'binary_sha256':sha(b),'receipt_sha256':sha(S/'snapshot-receipt.json'),'source':r['core_source'],'argv':argv,'env':{k:env[k] for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']},'returncode':status,'elapsed':time.monotonic()-t,'purpose':'read-only default-presolve/native-carrier diagnostic, no feature and no comparison; bounds are solver output only'},indent=2)+'\n')
print(status);print(out.decode(errors='replace')[-2000:])
