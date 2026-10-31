"""Own stdlib-only metadata capture. Never executes captured programs."""
from pathlib import Path
import hashlib,json,shutil,subprocess
O=Path(__file__).resolve().parents[1]
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
I=B/'benchmarks/scip-ot02-41097288193'; E=R/'report/data/three-component-ot02-ot04-jc04-b883'
def meta(b): return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(p,b):
 p=O/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,x):put(p,(json.dumps(x,indent=2,sort_keys=True)+'\n').encode())
def readj(p):return json.loads(p.read_bytes())
entries=[]
def cp(p,dest,expect=None):
 b=p.read_bytes();m=meta(b)
 if expect: assert all(m[k]==v for k,v in expect.items() if k in m),(str(p),m,expect)
 put(dest,b);entries.append({'source':str(p),**m,'recovery':{'copy':dest}})
 return m
cp(B/'three-component-root-integration-b883/TASK-OT02-results-proposal.txt','authority/task.txt',{'sha256':'94172ce625f65059d382b2706f056c7eb48e7cae9a4c0d4ccb0c41878de1ab8c'})
cp(B/'three-component-root-integration-b883/OT02-results-private-release.json','authority/release.json')
cp(R/'report/chapters/nuclear-root-bounds.tex','support/owner-preimage.tex',{'bytes':6327,'sha256':'944097964e122d154f86b02c5df6aa05495c18ba48d05849bccce605733b9477'})
cp(R/'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json','support/ROOT-draft-checkpoint.json',{'sha256':'5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670'})
seal=readj(I/'seal.json');assert len(seal['files'])==112
assert meta((I/'seal.json').read_bytes())['sha256']=='a2f6f154717e50ec3e96212c9057b7f03c95140e5deef4745288709358c63936'
for rel,m in seal['files'].items():cp(I/rel,'evidence/intake/'+rel,m)
cp(I/'seal.json','evidence/intake/seal.json')
cp(I/'ready.json','evidence/intake/ready.json',{'sha256':'40979fd05fc5997f7b0274d5c090a1a6af3aa9fec348f6bdc23da5a5eb63e92e'})
C=B/'diagnostics/ot02-r1-cost-options';rec=readj(C/'receipt.json')
cp(C/'receipt.json','evidence/cost-options/receipt.json',{'sha256':'ccd623f3b5c9c319f70a7da1e42a0f7c2c7639a317e06d034cdd710bd611345b'})
for rel,m in rec['outputs'].items():cp(C/rel,'evidence/cost-options/'+rel,m)
# Retain any other physical cost-audit inputs and failed preparations without executing them.
for p in sorted(C.rglob('*')):
 if p.is_file() and not any(e['source']==str(p) for e in entries):cp(p,'evidence/cost-options/'+str(p.relative_to(C)))
for rel in ['README.md','physical-files.json','objects.json','bundle.json','embedded-archive-members.json','external-baseline-build-inputs.json','json-read-inventory.json']:
 cp(E/rel,'support/inherited-storage/'+rel)
physical=readj(E/'physical-files.json');objects=readj(E/'objects.json');bundle=readj(E/'bundle.json')
byhash={f['sha256']:f for f in physical['files'] if f['storage']=='object'}
existing={e['sha256']:e['recovery'] for e in entries}
pins=readj(I/'intake/pinned-inputs.json');pinmap=[]
for path,m in pins['local_inputs'].items():
 p=Path(path);assert meta(p.read_bytes())==m,('pinned source changed',path)
 h=m['sha256']
 if h in existing: recovery=existing[h]
 elif h in byhash:
  f=byhash[h];recovery={'inherited_object':h,'logical_example':f['root']+'/'+f['path']}
 else:
  dest='evidence/supplemental/'+h;cp(p,dest,m);recovery={'copy':dest};existing[h]=recovery
 pinmap.append({'source':path,**m,'recovery':recovery})
for g in pins['git_inputs']:
 b=subprocess.check_output(['git','-C',g['repository'],'show',g['commit']+':'+g['source']]);assert meta(b)=={k:g[k] for k in ['bytes','sha256']}
 pinmap.append({'source':g['repository']+'@'+g['commit']+':'+g['source'],'bytes':g['bytes'],'sha256':g['sha256'],'recovery':{'copy':'evidence/intake/'+g['copy']},'git':g})
js('support/pinned-input-recovery.json',pinmap)
# Bind every existing recoverable physical object and TAR part, with no >600 MB duplication.
js('support/inherited-bindings.json',{'directory':str(E),'parts':bundle['parts'],'tar_bytes':bundle['tar_bytes'],'tar_sha256':bundle['concatenated_tar_sha256'],'physical_count':len(physical['files']),'object_count':len(objects),'maps':{n:meta((E/n).read_bytes()) for n in ['physical-files.json','objects.json','bundle.json','embedded-archive-members.json','external-baseline-build-inputs.json','json-read-inventory.json']}})
prot=readj(R/'report/data/three-component-integration-b883/proposal-support/support/protected-before.json')
assert len(prot['files'])==476
for rel,h in prot['files'].items():assert meta((R/rel).read_bytes())['sha256']==h,rel
js('support/protected476.json',{'root':str(R),'files':prot['files']})
# Source/PDF custody snapshots, independent of administrative checkpoint refs.
for rel in ['report/main.tex','report/preamble/ot05-calibration.tex','report/chapters/nuclear-root-bounds.aux','report/chapters/evidence/scip-ot02-source-r2-implementation.tex','report/chapters/evidence/nuclear-root-bounds.tex','report/chapters/evidence/ot04-ray-normalization.tex','report/chapters/evidence/jc04-centered-cost-strength.tex','report/data/jc01-certificate-integration-636ec01/root-integration.json','report/data/measured-topic-extension/tranche.json','report/data/three-component-integration-b883/ROOT-checks/current-validation.json','report/data/three-component-integration-b883/preliminary-PDF-readback/receipt.json']:
 cp(R/rel,'support/context/'+rel)
# Full main input sources: bind checkpoint inventory and every report TeX, so source changes are detectable.
sources={str(p.relative_to(R)):meta(p.read_bytes()) for p in sorted((R/'report').rglob('*.tex'))}
js('support/report-source-snapshot.json',sources)
js('support/draft-pdf.json',{'source':str(R/'report/main.pdf'),**meta((R/'report/main.pdf').read_bytes()),'role':'custody only, not private actual-report review'})
# Git reads do not refresh the index or write refs.
gitstate={}
for args in [['rev-parse','HEAD'],['rev-parse','--git-path','index'],['for-each-ref','--format=%(refname) %(objectname)']]:
 gitstate[' '.join(args)]=subprocess.check_output(['git','-C',str(R),*args],env={'PATH':'/usr/bin:/bin','GIT_OPTIONAL_LOCKS':'0'}).decode()
index=Path(gitstate['rev-parse --git-path index'].strip());index=index if index.is_absolute() else R/index
gitstate['index_hash']=meta(index.read_bytes());js('support/git-custody-before.json',gitstate)
js('support/input-recovery.json',entries)
js('support/capture-result.json',{'intake_payloads':112,'intake_controls':2,'pinned_local':len(pins['local_inputs']),'pinned_git':len(pins['git_inputs']),'protected':476,'inherited_physical':len(physical['files']),'copied_inputs':len(entries),'shared_writes':False,'native_or_scientific_execution':False})
print(json.dumps(readj(O/'support/capture-result.json'),indent=2))
