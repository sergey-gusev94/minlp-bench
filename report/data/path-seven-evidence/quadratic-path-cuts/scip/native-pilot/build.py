from pathlib import Path
import subprocess,shlex,re,json,hashlib,sys
P=Path(__file__).resolve().parent; S=Path('/home/sgusev/repo/scip-dev'); B=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
receipt=json.loads((B/'snapshot-receipt.json').read_text());commands=[];reused={};sources={}
for mode in sys.argv[1:] or ['release','debug']:
 out=P/mode;out.mkdir(exist_ok=True);base=B/mode
 (out/'version/scip').mkdir(parents=True,exist_ok=True)
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=S,text=True).strip()
 (out/'version/scip/githash.c').write_text('#define SCIP_GITHASH '+json.dumps(head[:10])+'\n')
 f=dict(re.findall(r'^(\w+) = (.*)$',(base/'src/CMakeFiles/scip.dir/flags.make').read_text(),re.M))
 def run(cmd):
  commands.append(cmd);r=subprocess.run(cmd,cwd=base/'src',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(out/f'build-{len(commands)}.log').write_text(r.stdout)
  if r.returncode: print(r.stdout);r.check_returncode()
 replacements={}
 for name in ['scip/sepa_pathcuts.c','scip/scipdefplugins.c','scip/scipgithash.c']:
  source=S/'src'/name;obj=out/(source.stem+'.o');sources[str(source)]=sha(source)
  run(['/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc','-I'+str(out/'version'),'-I'+str(S/'src'),'-I'+str(base)]+shlex.split(f['C_DEFINES'])+shlex.split(f['C_INCLUDES'])+shlex.split(f['C_FLAGS'])+['-c',str(source),'-o',str(obj)])
  replacements['CMakeFiles/scip.dir/'+name+'.o']=str(obj)
 cmd=[];skip=False
 for t in shlex.split((base/'src/CMakeFiles/scip.dir/link.txt').read_text()):
  if skip: skip=False;continue
  if t=='-o':skip=True;continue
  if t.startswith('-Wl,--dependency-file='):continue
  if t in replacements:cmd.append(replacements.pop(t));continue
  if t.endswith('.o'):
   path=(base/'src'/t).resolve();h=sha(path);assert any(r['snapshot']==str(path) and r['sha256']==h for r in receipt['files']);reused[str(path)]=h;t=str(path)
  cmd.append(t)
 cmd+=list(replacements.values())+['-Wl,-rpath,/home/sgusev/minlp-bench-data/conda/scip-deps/lib','-o',str(out/'scip')];run(cmd)
 (out/'receipt.json').write_text(json.dumps({'mode':mode,'head':head,'generated_version_sha256':sha(out/'version/scip/githash.c'),'kind':'candidate exact-source overlay on verified approved AB5 object composition','commands':commands,'source':sources,'reused_objects':reused,'snapshot_sha256':sha(B/'snapshot-receipt.json'),'binary_sha256':sha(out/'scip')},indent=2)+'\n')
 print(mode,sha(out/'scip'))
