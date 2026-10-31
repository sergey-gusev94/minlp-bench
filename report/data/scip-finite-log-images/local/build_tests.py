from pathlib import Path
import subprocess
r=Path('/home/sgusev/worktrees/minlp-scip-finite-log');o=Path('/home/sgusev/work/minlp-campaign/finite-log/scip/build');b=Path('/home/sgusev/build-scip/fix-244-245');c=Path('/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2');cc='/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc';cxx=cc[:-2]+'c++'
subprocess.run([cc,'-DSCIP_WITH_FINITELOG','-std=c99','-g','-I'+str(r/'src'),'-I'+str(b/'debug'),'-I'+str(r/'tests'),'-I'+str(c/'include'),'-c',str(r/'tests/src/presol/finitelog.c'),'-o',str(o/'test.o')],check=True)
subprocess.run([cxx,str(o/'test.o'),str(o/'presol_finitelog.cpp.o'),'-L'+str(b/'debug/lib'),'-Wl,-rpath,'+str(b/'debug/lib'),'-lscip','-L'+str(c/'lib'),'-Wl,-rpath,'+str(c/'lib'),'-lcriterion','-lm','-o',str(o/'test')],check=True)
