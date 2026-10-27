from pathlib import Path
import shlex,subprocess,sys
src=Path('/home/sgusev/worktrees/minlp-scip-fix-log-domain')
p=Path('/home/sgusev/work/minlp-campaign/baseline-issues/log-domain')
criterion=Path('/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2')
cc='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc'
for mode,base in [('debug',Path('/home/sgusev/build-scip/fix-244-245/debug')),('release',Path('/home/sgusev/build-scip/fix-244-245/release/build'))]:
 out=p/('build-'+mode);out.mkdir(exist_ok=True)
 flags={}
 for line in (base/'src/CMakeFiles/scip.dir/flags.make').read_text().splitlines():
  if ' = ' in line:
   k,v=line.split(' = ',1);flags[k]=shlex.split(v)
 common=[cc,*flags['C_DEFINES'],'-I'+str(src/'src'),*flags['C_INCLUDES'],*flags['C_FLAGS']]
 obj=out/'expr_log.c.o'
 subprocess.run([*common,'-c',str(src/'src/scip/expr_log.c'),'-o',str(obj)],check=True)
 original=shlex.split((base/'src/CMakeFiles/scip.dir/link.txt').read_text())
 original=[a for a in original if not a.startswith('-Wl,--dependency-file=')]
 fixed=[str(obj) if x=='CMakeFiles/scip.dir/scip/expr_log.c.o' else x for x in original]
 fixed[fixed.index('-o')+1]=str(out/'scip')
 subprocess.run(fixed,cwd=base/'src',check=True)
 for test in ['expr/monotonicity','cons/nonlinear/locks','cons/nonlinear/logdomain','expr/log/estimation']:
  name=test.replace('/','-');testobj=out/(name+'.o')
  subprocess.run([*common,'-I'+str(src/'tests'),'-I'+str(criterion/'include'),'-c',str(src/'tests/src'/(test+'.c')),'-o',str(testobj)],check=True)
  link=[str(testobj) if x=='CMakeFiles/scip.dir/main.c.o' else x for x in fixed]
  if test=='expr/log/estimation':link=[x for x in link if x!=str(obj)]
  link[link.index('-o')+1]=str(out/name)
  link+=['-L'+str(criterion/'lib'),'-Wl,-rpath,'+str(criterion/'lib'),'-lcriterion']
  subprocess.run(link,cwd=base/'src',check=True)
  print('built',mode,test,flush=True)
  if test=='cons/nonlinear/logdomain':
   baseline=[str(testobj) if x=='CMakeFiles/scip.dir/main.c.o' else x for x in original]
   baseline[baseline.index('-o')+1]=str(out/(name+'-baseline'))
   baseline+=['-L'+str(criterion/'lib'),'-Wl,-rpath,'+str(criterion/'lib'),'-lcriterion']
   subprocess.run(baseline,cwd=base/'src',check=True)
