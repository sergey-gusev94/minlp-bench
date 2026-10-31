from pathlib import Path
import shlex,subprocess
base=Path('/home/sgusev/build-scip/fix-244-245/release/build')
src=Path('/home/sgusev/worktrees/minlp-scip-finite-log')
out=Path('/home/sgusev/work/minlp-campaign/finite-log/scip/build');out.mkdir(exist_ok=True)
flags={}
for line in (base/'src/CMakeFiles/scip.dir/flags.make').read_text().splitlines():
 if ' = ' in line:
  k,v=line.split(' = ',1);flags[k]=shlex.split(v)
cc='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc'
cxx='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/c++'
for name,lang,compiler in [('presol_finitelog.cpp','CXX',cxx),('scipdefplugins.c','C',cc)]:
 obj=out/(name+'.o')
 cmd=[compiler,'-DSCIP_WITH_FINITELOG',*flags[lang+'_DEFINES'],'-I'+str(src/'src'),'-isystem','/home/sgusev/minlp-bench-data/conda/scip-deps/include',*flags[lang+'_INCLUDES'],*flags[lang+'_FLAGS'],'-c',str(src/'src/scip'/name),'-o',str(obj)]
 subprocess.run(cmd,check=True)
link=shlex.split((base/'src/CMakeFiles/scip.dir/link.txt').read_text())
link=[str(out/'scipdefplugins.c.o') if x=='CMakeFiles/scip.dir/scip/scipdefplugins.c.o' else x for x in link]
i=link.index('-o');link[i+1]=str(out/'scip');link.insert(i,str(out/'presol_finitelog.cpp.o'))
subprocess.run(link,cwd=base/'src',check=True)
subprocess.run([str(out/'scip'),'-v'],check=True)
