"""Fresh stdlib dependency/source inventory; no native imports."""
from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).resolve().parent;G=Path('/home/sgusev/repo/discopt-dev');SHA='8740242d1688072bd9b444cc106a5b2370ccad86'
def record(p):p=Path(p);b=p.read_bytes();return dict(path=str(p.resolve()),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
loaded=[];mapped={};runtime_limits=[]
for folder in sorted((D/'raw').iterdir()):
 events=folder/'events.jsonl';maps=folder/'maps'
 if events.exists():
  ev=[json.loads(s) for s in events.read_text().splitlines()];r=next(x for x in ev if x['event']=='runtime');loaded+=r['files'];content=r['maps'];mapped[str(Path(r['executable_realpath']))]=record(r['executable_realpath'])
 elif maps.exists():content=maps.read_text()
 else:runtime_limits.append(dict(process=folder.name,limit='first observer did not record actual maps; binary build/readelf only'));continue
 paths=sorted({s.split(None,5)[-1] for s in content.splitlines() if len(s.split(None,5))==6 and s.split(None,5)[-1].startswith('/')})
 for p in paths:
  if Path(p).is_file():mapped[p]=record(p)
 for f in loaded:
  if record(f['path'])['sha256']!=f['sha256']:
   alternatives=[p for p in (D/'history').iterdir() if p.is_file() and record(p)['sha256']==f['sha256']]
   assert alternatives,(f['module'],f['path'])
   f['archived_equal_bytes']=str(alternatives[0])
stdlib=Path(subprocess.check_output(['rustc','--print','target-libdir']).decode().strip())
compiler=Path(subprocess.check_output(['rustup','which','rustc']).decode().strip());compiler_inventory=[record(compiler)]+[record(p) for p in sorted(stdlib.iterdir()) if p.is_file()]
# Literal shared collector consumers: static source, not an execution census.
grep=subprocess.check_output(['git','-C',str(G),'grep','-n','try_polynomial',SHA,'--','crates/discopt-core/src']).decode();(D/'literal-consumers.txt').write_text(grep)
files=sorted({s.split(':')[1] for s in grep.splitlines() if s.split(':')[1].endswith('.rs')})
files+=['python/discopt/io/nl.py'] if subprocess.run(['git','-C',str(G),'cat-file','-e',SHA+':python/discopt/io/nl.py'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0 else []
consumer_source=[]
for f in files:
 p=D/'source'/f
 if not p.exists():p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(subprocess.check_output(['git','-C',str(G),'show',SHA+':'+f]))
 consumer_source.append(dict(commit=SHA,source=f,**record(p)))
# Relevant immutable Python box ownership source excerpt. Static attribution is distinct from observed writes.
base=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/discopt-affine-native-acquisition/source/python/discopt/solver.py')
text=base.read_text();lines=text.splitlines();hits=[i for i,s in enumerate(lines) if ('._lb' in s or '._ub' in s or '._set_bounds' in s or '.lb =' in s or '.ub =' in s or 'object.__setattr__' in s)]
(D/'bound-owner-hits.txt').write_text('\n'.join(f'{i+1}:{lines[i]}' for i in hits)+'\n')
(D/'runtime-provenance.json').write_text(json.dumps(dict(loaded_modules=loaded,mapped_files=list(mapped.values()),runtime_limits=runtime_limits,compiler_and_stdlib=compiler_inventory,consumer_sources=consumer_source,baseline_artifact_claim='Content identity of installed extension and Python files; no new attestation of historical native build source or transitive toolchain.',observer_claim='New native changed-unit executable from six frozen units with disclosed logging diff and offline libm; independent of installed extension.'),indent=2)+'\n')
print('bound loaded modules, mapped libraries, compiler and literal native consumers')
