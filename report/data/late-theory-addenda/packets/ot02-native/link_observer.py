from pathlib import Path
import shlex,subprocess,json,hashlib,time
P=Path(__file__).resolve().parent
S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
a=json.loads((P/'authentication.json').read_text())
link=shlex.split((S/'release/src/CMakeFiles/scip.dir/link.txt').read_text())
objects=[x for x in sorted(a['solvers']['scip']['objects']) if x.endswith('.o') and not x.endswith('/main.c.o')]
for x in objects:assert hashlib.sha256(Path(x).read_bytes()).hexdigest()==a['solvers']['scip']['objects'][x]
# Original dependency flags, with the original executable output/rpath removed.
end=link[link.index('-o')+2:];end=[x for x in end if not x.startswith('-Wl,-rpath')]
cc=['/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc','-O2','-std=c99','-D_XOPEN_SOURCE=600','-DSCIP_STATIC_DEFINE','-I'+str(P/'source/generated'),'-I'+str(S/'source/src'),'-I'+str(S/'release'),'-c',str(P/'observe_scip.c'),'-o',str(P/'observe_scip.o')]
cmd=[link[0],str(P/'observe_scip.o'),*objects,*end,'-Wl,-rpath,/home/sgusev/minlp-bench-data/conda/scip-deps/lib','-o',str(P/'observe_scip')]
rows=[]
with (P/'raw/link.log').open('w') as f:
 for args in [cc,cmd]:
  start=time.perf_counter();run=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT)
  rows.append({'argv':args,'exit_code':run.returncode,'wall_s':time.perf_counter()-start})
  if run.returncode:break
(P/'raw/link-receipt.json').write_text(json.dumps(rows,indent=2)+'\n')
assert all(x['exit_code']==0 for x in rows)
print('linked observer',hashlib.sha256((P/'observe_scip').read_bytes()).hexdigest())
