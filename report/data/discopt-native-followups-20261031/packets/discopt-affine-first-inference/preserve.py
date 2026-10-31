"""Fresh stdlib read-only preservation; ROOT report/index work is unconstrained."""
from pathlib import Path
import json,hashlib,subprocess,sys
D=Path(__file__).resolve().parent;B=D.parent.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');G=Path('/home/sgusev/repo/discopt-dev');entry=json.loads((D/'entry.json').read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=json.loads((B/'preserved-worktree.json').read_text());assert all(sha(R/f)==s for f,s in p['files'].items());staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'));assert not staged&set(p['files'])
prior=json.loads((B/'diagnostics/discopt-affine-native-acquisition/entry-authentication.json').read_text());V=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv')
for r in prior['venv_files']:assert sha(V/r['path'])==r['sha256'],r['path']
actual={str(p.relative_to(V)) for p in V.rglob('*') if p.is_file()};assert actual=={r['path'] for r in prior['venv_files']}
assert subprocess.check_output(['git','-C',str(G),'rev-parse','HEAD']).decode().strip()==entry['discopt_head'];assert subprocess.check_output(['git','-C',str(G),'status','--porcelain']).decode()==entry['discopt_status'];assert hashlib.sha256(subprocess.check_output(['git','-C',str(G),'show-ref'])).hexdigest()==entry['discopt_refs_sha256']
record=dict(protected_count=len(p['files']),protected_exact_unstaged=True,venv_files_unchanged=len(actual),discopt_head=entry['discopt_head'],discopt_status_and_refs_unchanged=True,report_head_at_cutoff=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip(),report_head_index_not_frozen_by_this_task=True,mutable_SCIP_not_accessed=True)
(D/sys.argv[1]).write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record))
