from pathlib import Path
import json,hashlib,subprocess,os,csv
O=Path(__file__).parent;U=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench');env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def h(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 with (O/n).open('x') as f:f.write(json.dumps(v,indent=2,default=str)+'\n')
states=[]
for name,path in [('R',R),('H',H)]:
 for ix,args in enumerate([['rev-parse','HEAD'],['status','--porcelain=v1','--untracked-files=all'],['diff','--cached','--raw'],['diff','--raw']]):
  p=subprocess.run(['git','-C',str(path),*args],env=env,capture_output=True);assert p.returncode==0
  for ext,b in [('stdout',p.stdout),('stderr',p.stderr)]:
   with (O/'streams'/f'final-{name}-{ix}.{ext}').open('xb') as f:f.write(b)
  assert p.stdout==(O/'streams'/f'initial-{name}-{ix}.stdout').read_bytes() and p.stderr==(O/'streams'/f'initial-{name}-{ix}.stderr').read_bytes(),(name,args)
  states.append(dict(repository=str(path),args=args,returncode=p.returncode,unchanged=True,stdout_sha256=h(p.stdout)))
assert (O/'streams/final-R-2.stdout').stat().st_size==0 and (O/'streams/final-H-1.stdout').stat().st_size==0
subject=json.loads((U/'dc07-actual-review-subject-01.json').read_text());checks=[]
for n,e in subject['files'].items():
 p=R/n;assert p.resolve(strict=True)==p and h(p.read_bytes())==e['sha256'];checks.append(dict(path=str(p),**e))
put('terminal-subject.json',checks)
originals=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text());checks=[]
for n,expected in originals['files'].items():
 p=R/n;assert p.resolve(strict=True)==p and h(p.read_bytes())==expected;checks.append(dict(path=str(p),sha256=expected,bytes=p.stat().st_size))
assert len(checks)==476;put('terminal476-originals-exact-unstaged.json',checks)
assert h((R/'report/main.pdf').read_bytes())=='e87ae8e04150cd138023c41fb04a5d319c1151e84f0b897ec1697fee61e21fbf'
# Plain data only; exact loader/current-return and all51 bindings remain prior accepted scope.
sources=json.loads((R/'report/data/campaign-execution/current-source-chapters.json').read_text());matrix=json.loads((R/'report/data/campaign-decisions/measured-decisions.json').read_text());events=json.loads((R/'report/data/source-history/baseline-events.json').read_text());ledger=list(csv.DictReader((R/'report/decisions.csv').open()));assert len(matrix)==85 and len(ledger)==98 and len(sources['features'])==51 and len(events['events'])==2
put('canonical-current-counts-and-pins.json',dict(matrix=len(matrix),ledger=len(ledger),immutable_source_maps=len(sources['features']),baseline_events=len(events['events']),source_sha=h((R/'report/tools/source_history.py').read_bytes()),caller_sha=h((R/'report/tools/test_legacy_admission.py').read_bytes()),history_pin=h((R/'report/data/source-history/revisions.json').read_bytes()),baseline_pin=h((R/'report/data/source-history/baseline-events.json').read_bytes()),fresh_loader_run=False))
put('terminal-state-receipt.json',dict(git=states,protected_originals=476,empty_R_index=True,H_clean_pinned=True,all_inherited_GIT_removed=True,GIT_OPTIONAL_LOCKS='0',R_exclusively_parent_owned=True,subject_unchanged=True))
print('Final R HEAD/status/diff/subject unchanged; index empty;476 exact unstaged;H clean25583189;85/98/51/2 exact.')
