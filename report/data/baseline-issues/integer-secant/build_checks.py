from pathlib import Path
import os,shlex,subprocess
root=Path('/home/sgusev/worktrees/minlp-scip-fix-integer-log-secant')
evidence=Path('/home/sgusev/work/minlp-campaign/baseline-issues/integer-secant')
base=Path('/home/sgusev/build-scip/fix-244-245');criterion=Path('/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2')
cc='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc'
cxx='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/c++'
env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1'}
for mode in ['debug','release']:
 b=base/'debug' if mode=='debug' else base/'release/build';out=evidence/mode;out.mkdir(exist_ok=True)
 flags={}
 for line in (b/'src/CMakeFiles/scip.dir/flags.make').read_text().splitlines():
  if ' = ' in line:
   k,v=line.split(' = ',1);flags[k]=shlex.split(v)
 for name,source,extra in [('test',root/'tests/src/expr/log/estimation.c',['-I'+str(root/'tests'),'-I'+str(criterion/'include')]),('expr_log',root/'src/scip/expr_log.c',[])]:
  cmd=[cc,*flags['C_DEFINES'],'-I'+str(root/'src'),*flags['C_INCLUDES'],*flags['C_FLAGS'],*extra,'-c',str(source),'-o',str(out/(name+'.o'))]
  subprocess.run(cmd,check=True)
 subprocess.run([cxx,str(out/'test.o'),'-L'+str(base/'debug/lib'),'-Wl,-rpath,'+str(base/'debug/lib'),'-lscip','-L'+str(criterion/'lib'),'-Wl,-rpath,'+str(criterion/'lib'),'-lcriterion','-lm','-o',str(out/'test')],check=True)
 with (out/'tests.log').open('w') as log:subprocess.run([str(out/'test'),'--verbose'],env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
 link=shlex.split((b/'src/CMakeFiles/scip.dir/link.txt').read_text())
 link=[str(out/'expr_log.o') if x=='CMakeFiles/scip.dir/scip/expr_log.c.o' else x for x in link]
 i=link.index('-o');link[i+1]=str(out/'scip')
 subprocess.run(link,cwd=b/'src',check=True)
 print(mode,'tests and executable built')
