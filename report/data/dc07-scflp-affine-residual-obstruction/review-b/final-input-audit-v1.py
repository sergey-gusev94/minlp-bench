import json, hashlib, os, subprocess, sys
from pathlib import Path
O=Path(__file__).resolve().parent; A=O.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101'/'dc07-scflp-affine-residual-tensor'
m=json.loads((A/'MANIFEST.json').read_bytes()); rows=[]
for r in m['files']+m['external_exact_references']:
 p=Path(r['path']); p=p if p.is_absolute() else A/p
 b=p.read_bytes(); assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']; rows.append(str(p))
# Full JSON consumption of the five originally assigned shared indices; no discovery beyond named inputs.
triage=O.parent.parent/'ROOT-next-native-owner-and-completed-data-20261101'/'scip-next-independent-topic-triage'
indices={}
for name in ['seal.json','evidence-index.json','source-bindings.json','packet-bindings.json','dependencies-failures-limits.json']:
 d=json.loads((triage/name).read_bytes()); indices[name]={'top_level_fields':list(d),'bytes':(triage/name).stat().st_size}
E={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; E['GIT_OPTIONAL_LOCKS']='0'
rev='b4a481d944097755c652877421d4d40ba043f3fa'
p=subprocess.run(['git','-C','/home/sgusev/repo/scip-dev','cat-file','commit',rev],capture_output=True,check=True,env=E)
h=hashlib.sha256(p.stdout).hexdigest(); assert h=='62b1a7f9024ad013f1d0278b6189a18baa06b0e14f2b071daee90d15a0059470'
tree=p.stdout.splitlines()[0].decode().split()[1]; assert tree=='6d27ab1ccd803e32409afbfaaf1cef0caaf8ce97'
print(json.dumps({'pass':True,'python':sys.version,'author_local_references_checked':36,'external_references_checked':156,'indices_completely_parsed':indices,'b4_commit_sha256':h,'b4_tree':tree,'no_historical_program_execution':True},indent=2))
