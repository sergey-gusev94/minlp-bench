from pathlib import Path
import subprocess,json,shlex,hashlib
R=Path(__file__).resolve().parent;C=Path('/home/sgusev/repo/scip-dev');F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d');T=Path('/home/sgusev/minlp-bench-data/conda/scip-deps')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for e in json.loads((F/'snapshot-receipt.json').read_text())['files']:
 if e.get('mode')=='release':assert sha(Path(e['snapshot']))==e['sha256']
(R/'include/scip').mkdir(parents=True,exist_ok=True)
header=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/jc04-native-checkpoint/include/scip/scip_export.h')
(R/'include/scip/scip_export.h').write_bytes(header.read_bytes())
flags=['-O3','-DNDEBUG','-DSCIP_STATIC_DEFINE','-std=c99','-ffp-contract=off','-I'+str(R/'include'),'-I'+str(F/'release'),'-I'+str(C/'src')]
commands=[];replacements={}
def run(cmd,name):
 commands.append(cmd);p=subprocess.run(cmd,capture_output=True,text=True);(R/(name+'.log')).write_text(p.stdout+p.stderr);assert p.returncode==0,(name,p.stderr)
for name in ['scipdefplugins','sepa_sharedscalar']:
 obj=R/(name+'.o');run([str(T/'bin/cc'),*flags,'-c',str(C/'src/scip'/ (name+'.c')),'-o',str(obj)],name+'-compile');replacements[name+'.c.o']=str(obj)
link=shlex.split((F/'release/src/CMakeFiles/scip.dir/link.txt').read_text())
objects=[replacements.get(Path(s).name,str(F/'release/src'/s)) for s in link if s.endswith('.o')]
libs=[s for s in link if s.endswith(('.so','.a'))]
objects.append(str(R/'sepa_sharedscalar.o'))
run([str(T/'bin/c++'),*objects,*libs,'-Wl,-rpath,'+str(T/'lib'),'-o',str(R/'scip')],'link')
(R/'build.json').write_text(json.dumps({'commands':commands,'head':subprocess.check_output(['git','-C',str(C),'rev-parse','HEAD'],text=True).strip(),'source_sha256':{str(p):sha(p) for p in [C/'src/scip/sepa_sharedscalar.c',C/'src/scip/sepa_sharedscalar.h',C/'src/scip/scipdefplugins.c',C/'src/scip/scipdefplugins.h',C/'src/CMakeLists.txt']},'binary_sha256':sha(R/'scip'),'replaced_AB5_objects':['scipdefplugins.c.o'],'added_objects':['sepa_sharedscalar.o'],'unchanged_objects':len(objects)-2,'config_sha256':sha(F/'release/scip/config.h'),'direct_libraries':{p:sha(Path(p)) for p in libs},'fresh_full_rebuild':False,'scope':'Recompile changed translation units against authenticated AB5 configuration and objects; generated visibility header copied from sealed baseline diagnostic; no algorithmic build flag change'},indent=2)+'\n')
print('PASS built',sha(R/'scip'))
