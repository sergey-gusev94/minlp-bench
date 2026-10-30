from pathlib import Path
import subprocess,shlex,re,os,json,hashlib
p=Path(__file__).resolve().parent
base=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/release')
src=Path('/home/sgusev/repo/scip-dev')
f=dict(re.findall(r'^(\w+) = (.*)$',(base/'src/CMakeFiles/scip.dir/flags.make').read_text(),re.M))
commands=[]
def run(c):
 commands.append(c);r=subprocess.run(c,cwd=base/'src',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(p/f'build-observer-delayed-{len(commands)}.log').write_text(r.stdout);r.check_returncode()
run(['/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc','-I'+str(src/'src'),'-I'+str(base)]+shlex.split(f['C_DEFINES'])+shlex.split(f['C_INCLUDES'])+shlex.split(f['C_FLAGS'])+['-c',str(p/'observer-delayed.c'),'-o',str(p/'observer-delayed.o')])
link=shlex.split((base/'src/CMakeFiles/scip.dir/link.txt').read_text());cmd=[];skip=False;objects=[]
for t in link:
 if skip:skip=False;continue
 if t=='-o':skip=True;continue
 if t.startswith('-Wl,--dependency-file=') or t=='CMakeFiles/scip.dir/main.c.o':continue
 if t.endswith('.o'):t=str((base/'src'/t).resolve());objects.append(t)
 cmd.append(t)
cmd += [str(p/'observer-delayed.o'),'-Wl,-rpath,/home/sgusev/minlp-bench-data/conda/scip-deps/lib','-o',str(p/'observer-delayed')]
run(cmd)
h=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
(p/'build-observer-delayed.json').write_text(json.dumps({'kind':'read-only diagnostic, not candidate solver','source_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=src,text=True).strip(),'source_sha256':h(p/'observer-delayed.c'),'binary_sha256':h(p/'observer-delayed'),'commands':commands,'AB5_reused_objects':{x:h(x) for x in objects}},indent=2)+'\n')
print('built observer-delayed')
