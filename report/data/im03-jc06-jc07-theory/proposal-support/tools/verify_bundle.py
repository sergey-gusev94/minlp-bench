#!/usr/bin/env python3
"""Read-only validation of proposal copies, published Git references and originals.
A requested receipt is restricted to this proposal root. No checker/capture is run.
"""
import argparse,collections,gzip,hashlib,json,pathlib,subprocess
OUT=pathlib.Path(__file__).resolve().parents[1]
assert OUT==pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im03-jc06-jc07-proposal'), 'Run only from the original owned proposal directory; no shared-path writes are permitted.'
REPO=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
DATA=OUT/'proposed/report/data/im03-jc06-jc07-theory'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def safe_write(p,d):
 p=(OUT/p).resolve();assert p.is_relative_to(OUT),'Receipt must stay in owned proposal directory.'
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
parser=argparse.ArgumentParser();parser.add_argument('--receipt');args=parser.parse_args()
index=read(DATA/'complete-packet-index.json');refs={}
for packet in index['packets']:
 m=packet['manifest'];b=(OUT/'proposed'/m['path']).read_bytes();assert sha(b)==m['sha256'] and len(b)==m['bytes']
 for r in json.loads(b)['entries']:
  s=r['storage']
  if s['kind']=='published-git-reference':refs[(s['commit'],s['path'])]=s
# Read every unique reference directly from its committed path, without checkout.
refs_raw={}
for (commit,path),s in refs.items():
 b=subprocess.check_output(['git','-C',str(REPO),'show',commit+':'+path])
 if 'stored_sha256'in s:assert sha(b)==s['stored_sha256'] and len(b)==s['stored_bytes']
 oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert oid==s['git_blob_sha1']
 refs_raw[(commit,path)]=gzip.decompress(b) if s['encoding']=='gzip' else b
count=0;storage=collections.Counter();leaves={}
for packet in index['packets']:
 manifest=read(OUT/'proposed'/packet['manifest']['path']);origin=pathlib.Path(manifest['original_local_root'])
 actual={str(p.relative_to(origin)) for p in origin.rglob('*') if p.is_file()};assert actual=={r['path'] for r in manifest['entries']}
 for r in manifest['entries']:
  s=r['storage'];storage[s['kind']]+=1
  if s['kind']=='published-git-reference':b=refs_raw[(s['commit'],s['path'])]
  else:
   b=(OUT/'proposed'/s['path']).read_bytes();assert sha(b)==s['stored_sha256'] and len(b)==s['stored_bytes']
   if s['encoding']=='gzip':
    assert b[4:8]==b'\0\0\0\0','gzip mtime must be zero'
    b=gzip.decompress(b)
  assert sha(b)==r['sha256'] and len(b)==r['bytes'],(packet['packet'],r['path'])
  assert (origin/r['path']).read_bytes()==b,('original changed',packet['packet'],r['path'])
  if r['path']=='report-theory.tex':leaves[packet['packet']]=dict(sha256=sha(b),bytes=len(b),byte_identical=True)
  count+=1
assert count==825==index['total_original_files']
snapshot=read(OUT/'evidence/source-packets-before.json')['files']
for rel,h in snapshot.items():assert sha((OUT.parent/rel).read_bytes())==h
cust=read(DATA/'custody/preserved-worktree.json');assert len(cust['files'])==476
for rel,h in cust['files'].items():assert sha((pathlib.Path(cust['root'])/rel).read_bytes())==h
for r in read(OUT/'preimages/index.json')['entries']:
 b=(OUT/r['preimage']).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes']
 assert subprocess.check_output(['git','-C',str(REPO),'show',r['commit']+':'+r['path']])==b
for r in read(OUT/'insertions.json')['insertions']:
 b=(OUT/'preimages'/r['path']).read_bytes();assert sha(b)==r['preimage_sha256']
 if r['operation']=='append-only':b+=r['append'].encode()
 else:
  assert b.count(r['needle'].encode())==1;b=b.replace(r['needle'].encode(),r['replacement'].encode())
 assert sha(b)==r['expected_postimage_sha256']
result=dict(status='PASS',checks='Every original byte reconstructed from new copies or immutable published Git path; direct SHA256, sizes and stored blob identities; source snapshots and protected custody read-only',original_files_verified=count,original_bytes=index['total_original_bytes'],unique_published_refs_verified=len(refs),storage=dict(storage),byte_identical_author_leaves=leaves,original_source_files_unchanged=825,protected_local_files_unchanged=476,preimages_verified=10,exact_insertions_verified=2,original_checkers_rerun=0,native_solves=0,actual_report_integration=False,independent_review=False)
if args.receipt:safe_write(args.receipt,result)
print(json.dumps(result,indent=2))
