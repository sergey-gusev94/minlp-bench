from pathlib import Path
import subprocess,os
r=Path('/home/sgusev/worktrees/minlp-scip-finite-log');o=Path('/home/sgusev/work/minlp-campaign/finite-log/scip/build');b=Path('/home/sgusev/build-scip/fix-244-245');c=Path('/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2');nb=Path('/home/sgusev/work/minlp-campaign/finite-log/scip/no-boost-check');cc='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc';cxx=cc[:-2]+'c++'
subprocess.run([cxx,'-std=c++11','-I'+str(r/'src'),'-I'+str(nb),'-c',str(r/'src/scip/presol_finitelog.cpp'),'-o',str(o/'no-boost-plugin.o')],check=True)
subprocess.run([cc,'-std=c99','-I'+str(r/'src'),'-I'+str(nb),'-I'+str(r/'tests'),'-I'+str(c/'include'),'-c',str(r/'tests/src/presol/finitelog.c'),'-o',str(o/'no-boost-test.o')],check=True)
subprocess.run([cxx,str(o/'no-boost-test.o'),str(o/'no-boost-plugin.o'),'-L'+str(b/'debug/lib'),'-Wl,-rpath,'+str(b/'debug/lib'),'-lscip','-L'+str(c/'lib'),'-Wl,-rpath,'+str(c/'lib'),'-lcriterion','-lm','-o',str(o/'no-boost-test')],check=True)
env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1'}
subprocess.run([str(o/'no-boost-test'),'--verbose'],check=True,env=env)
subprocess.run([cxx,'-std=c++14','-DSCIP_WITH_FINITELOG','-I'+str(r/'src'),'-I'+str(b/'debug'),'-isystem','/home/sgusev/minlp-bench-data/conda/scip-deps/include','-c',str(r/'src/scip/presol_finitelog.cpp'),'-o',str(o/'cxx14-plugin.o')],check=True)
print('C++14 supported and C++11 unavailable production objects compile; explicit unavailable request test passes.')
