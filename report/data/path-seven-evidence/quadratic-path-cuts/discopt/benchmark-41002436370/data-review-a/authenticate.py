"""Authenticate receipts and cached/historical results with read-only inputs."""
from pathlib import Path
import collections,csv,gzip,hashlib,json,subprocess,zipfile,datetime
O=Path(__file__).resolve().parent;P=Path('/home/sgusev/worktrees/minlp-campaign-report');W=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=W/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5';D=R.parent.parent/'benchmark-41002436370'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
J=lambda p:json.loads(p.read_text())
def save(n,x):(O/n).write_text(json.dumps(x,indent=2)+'\n')
# BASE raw copied exactly from authenticated upstream archive.
origin=J(O/'inputs/base-origin-artifacts.json')['artifacts'][0]
bz=O/'inputs/base-origin-artifact.zip'
if not bz.exists():
 with bz.open('wb') as f:subprocess.run(['gh','api',origin['archive_download_url']],check=True,stdout=f)
assert H(bz)==origin['digest'].split(':')[1]
with zipfile.ZipFile(bz) as z:
 for fn in ['run.json','summary.json','instances.csv','report.md']:assert z.read(fn)==(P/'report/data/discopt-count-frontier/40616068911'/fn).read_bytes()
 br=[x for x in z.read('results.jsonl').splitlines(keepends=True) if json.loads(x)['arm']=='base']
raw=(W/'quadratic-path-cuts/discopt/benchmark-41002436370/download/bench-41002436370/results.jsonl').read_bytes()
pr=[x for x in raw.splitlines(keepends=True) if json.loads(x)['arm']=='base'];assert pr==br and len(br)==1609
base_receipt={'artifact_id':origin['id'],'zip_sha256':H(bz),'base_raw_byte_identical_records':1609,'filtered_base_jsonl_sha256':hashlib.sha256(b''.join(br)).hexdigest(),'canonical_four_byte_equal':True}
# Historical noise origin authenticated too; no inference of current-profile variability.
ha=O/'inputs/historical-artifacts.json'
ha.write_bytes(subprocess.check_output(['gh','api','repos/sergey-gusev94/minlp-bench/actions/runs/40441271447/artifacts']))
hist=J(ha)['artifacts'][0];hz=O/'inputs/historical-artifact.zip'
if not hz.exists():
 with hz.open('wb') as f:subprocess.run(['gh','api',hist['archive_download_url']],check=True,stdout=f)
assert H(hz)==hist['digest'].split(':')[1]
with zipfile.ZipFile(hz) as z:
 for fn in ['run.json','summary.json','instances.csv','report.md']: assert z.read(fn)==(P/'report/data/discopt-baseline/40441271447'/fn).read_bytes()
 (O/'inputs/historical-results.jsonl').write_bytes(z.read('results.jsonl'))
hr=[json.loads(l) for l in (O/'inputs/historical-results.jsonl').read_text().splitlines()];hc=collections.Counter((r['name'],r['arm']) for r in hr);assert len(hr)==3218 and len(hc)==3218 and set(hc.values())=={1}
historical_receipt={'artifact_id':hist['id'],'zip_sha256':H(hz),'canonical_four_byte_equal':True,'raw_records':len(hr),'unique_name_arm_pairs':len(hc),'raw_sha256':H(O/'inputs/historical-results.jsonl')}
# Every live readiness path/hash seal, including pre-run whole-source reviews.
ready=J(R/'ready.json'); pairs=[]
def walk(x,path='ready'):
 if isinstance(x,dict):
  if 'path' in x and 'sha256' in x:
   p=Path(x['path']);actual=H(p);pairs.append({'key':path,'path':str(p),'sha256':actual,'matches':actual==x['sha256']}); assert actual==x['sha256'],path
  for k,v in x.items():walk(v,path+'.'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,f'{path}[{i}]')
walk(ready)
walk(J(R/'qualification.json'),'qualification')
assert len(ready['whole_final_reviews'])==2 and all(r['head']==ready['exact_head'] and r['verdict']=='PASS' and r['model']=='gpt-6.1-sol' and r['files_sha256']==ready['source_files_sha256'] for r in ready['whole_final_reviews'])
# Qualification source snapshots checked against immutable Git objects, never working solver files.
source=[]
for n,h in ready['source_files_sha256'].items():
 b=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',ready['exact_head']+':'+n]);assert hashlib.sha256(b).hexdigest()==h and b==(R/'sources'/n).read_bytes()
 source.append({'path':n,'git_commit':ready['exact_head'],'sha256':h})
# Publication inventory for every file of this release packet; ignore other lanes.
manifest=J(O/'inputs/published/report/data/next-results-evidence/copy-omission-manifest.json');entries=[e for e in manifest['files'] if e['source'].startswith(str(R)+'/')];seen=set();pub=[]
for e in entries:
 p=Path(e['source']);assert p.is_file() and H(p)==e['source_sha256'] and p.stat().st_size==e['source_bytes'];seen.add(str(p));check={'source':str(p),'action':e['action'],'source_sha256':H(p)}
 if e.get('destination'):
  b=subprocess.check_output(['git','-C',str(P),'show','a0234554e6d7906b4a3f6e89085dc95883e3253a:'+e['destination']]);assert hashlib.sha256(b).hexdigest()==e['destination_sha256'] and len(b)==e['destination_bytes'];decoded=gzip.decompress(b) if e['action']=='gzip' else b
  assert decoded==p.read_bytes();check['destination']=e['destination'];check['destination_sha256']=e['destination_sha256']
 pub.append(check)
actual={str(p) for p in R.rglob('*') if p.is_file()};assert actual==seen,(actual-seen,seen-actual)
# Preserve the already-dirty report files. Read-only comparison; do not rewrite them.
preserved=J(W/'preserved-worktree.json');changed=[]
for n,h in preserved['files'].items():
 p=Path(preserved['root'])/n
 if not p.is_file() or H(p)!=h:changed.append(n)
assert len(preserved['files'])==476 and not changed
# All cache-key fields plus reconstructed stable key hash; no claim of server cache directory access.
run=J(W/'quadratic-path-cuts/discopt/benchmark-41002436370/download/bench-41002436370/run.json');names=sorted([r['instance'] for r in csv.DictReader((W/'quadratic-path-cuts/discopt/benchmark-41002436370/download/bench-41002436370/instances.csv').open())]);key={'solver':run['solver'],'sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':run['arms']['base']['opts'],'instances':names,**{k:run[k] for k in ['time_limit','workers','memory_mb','cpus','host']}}
# Actual current/historical recipe code difference.
diff=subprocess.check_output(['git','-C',str(P),'diff','172fd5139b7ad508a3a459cbb5027ff51644623a','255831890a6a446257916e8f9e2df039976a9456','--','bench.py','solvers/build_discopt.sh','solvers/discopt_worker.py','solvers/toolchain.env','solvers/discopt-constraints.txt']);(O/'inputs/historical-to-current-harness.diff').write_bytes(diff)
# Exact immutable report/source/tool inputs used in this DATA review.
input_paths=[W/'handoffs/path-discopt-data-r1.md',W/'protocol-preflight.md',W/'preserved-worktree.json',R/'ready.json',R/'qualification.json',R/'manifest.json',R/'baseline-source-binding.json',R/'build-receipt.json',R/'off-summary.json',R/'cost-audit.json',R/'implementation-draft.tex',R/'structural-census.json',R/'corpus-verification.json',R/'affected.txt',R/'raw-source-leads.txt',W/'quadratic-path-cuts/discopt/root-pre-dispatch.json',W/'quadratic-path-cuts/discopt/benchmark-41002436370/artifact-intake.json']
inputs=[{'path':str(p),'sha256':H(p),'bytes':p.stat().st_size} for p in input_paths]
for p in [P/'report/data/discopt-count-frontier/40616068911',P/'report/data/discopt-baseline/40441271447']:
 inputs.extend({'path':str(f),'sha256':H(f),'bytes':f.stat().st_size} for f in sorted(p.iterdir()) if f.name in ['run.json','summary.json','instances.csv','report.md'])
save('authentication.json',{'base_origin':base_receipt,'historical_origin':historical_receipt,'ready_path_hash_seals':pairs,'candidate_source':source,'publication_inventory':pub,'publication_actions':dict(collections.Counter(x['action'] for x in pub)),'release_packet_files_exhaustive':len(seen),'preserved_worktree':{'files':476,'mismatches':changed,'manifest_sha256':H(W/'preserved-worktree.json')},'cache_key':key,'cache_key_hash':hashlib.sha256(json.dumps(key,sort_keys=True).encode()).hexdigest()[:16],'inputs':inputs,'ready_recorded_utc':ready['recorded_utc'],'github_workflow_created':J(O/'inputs/github-run.json')['created_at']})
print(json.dumps({'base_origin':base_receipt,'historical_origin':historical_receipt,'ready_path_hash_seals':len(pairs),'publication_actions':dict(collections.Counter(x['action'] for x in pub)),'release_packet_files_exhaustive':len(seen),'preserved_report_files':476},indent=2))
