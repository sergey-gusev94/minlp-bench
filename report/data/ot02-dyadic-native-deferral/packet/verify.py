"""Read-only custody and report-evidence checks; never invokes a solver."""
from pathlib import Path
import hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent
B=P.parents[1]
REPO=Path('/home/sgusev/repo/scip-dev')
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def git(repo,*args):return subprocess.check_output(['git',*args],cwd=repo,text=True)
def load(name):return json.loads((P/name).read_text())
def main():
 manifest=load('payload-manifest.json')
 actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file() and 'reviews' not in f.relative_to(P).parts and '__pycache__' not in f.parts and f.name not in ['payload-manifest.json','ready.json']}
 assert actual==set(manifest['files'])
 for name,r in manifest['files'].items():assert sha(P/name)==r['sha256'] and (P/name).stat().st_size==r['bytes'],name
 a=load('authentication.json');release=a['release']
 for r in a['checks']:assert sha(r['path'])==r['expected']==r['actual']
 for r in a['published_git_objects_verified']:
  data=subprocess.check_output(['git','show',release['published_report_commit']+':'+r['path']],cwd=REPORT)
  assert hashlib.sha256(data).hexdigest()==r['sha256']
 # Bind actual antecedent payload and review bytes to the released manifest/ready.
 diagnostic=B/'diagnostics/ot02-dyadic-dual-price'
 antecedent=json.loads((diagnostic/'payload-manifest.json').read_text())
 for name,r in antecedent['files'].items():assert sha(diagnostic/name)==r['sha256'] and (diagnostic/name).stat().st_size==r['bytes'],name
 for name,h in json.loads((diagnostic/'ready.json').read_text())['review_files'].items():assert sha(diagnostic/name)==h,name
 for path,h in load('published-inputs.json')['files'].items():assert sha(P/'published'/path)==h
 before=load('upstream-before.json')
 assert git(REPO,'show-ref')==before['refs']
 assert git(REPO,'rev-parse','HEAD').strip()==before['head']
 assert git(REPO,'branch','--show-current').strip()==before['branch']
 assert not git(REPO,'status','--porcelain')
 for path,h in before['old_packets'].items():assert sha(B/path)==h,path
 ab=load('source-manifest.json');tree=git(REPO,'ls-tree','-r',ab['baseline']);blobs={}
 for line in tree.splitlines():
  header,path=line.split('\t',1);blobs[path]=header.split()[2]
 immutable=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/source')
 for name,r in ab['files'].items():
  data=(immutable/name).read_bytes()
  assert blobs[name]==r['git_blob'] and hashlib.sha256(data).hexdigest()==r['sha256'],name
  assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==r['git_blob'],name
 b=load('build-provenance.json')
 for group in ['build_inputs','libraries']:
  for path,h in b[group].items():assert sha(path)==h,path
 assert sha(b['executable']['path'])==b['executable']['sha256']
 assert sha(P/'source_scan')==b['new_probe']['binary_sha256']
 assert sha(P/'source/source_scan.c')==b['new_probe']['source_sha256']
 commands=load('commands.json');assert len(commands)==3
 for c in commands:assert sha(P/c['stdout'])==c['stdout_sha256'] and c['status']=='COMPLETED' and c['exit_code']==0
 native=(P/'raw/native.log').read_text();assert native.count('READBACK ')==4 and native.count('RESET ')==2
 for line in native.splitlines():
  if line.startswith('READBACK '):
   assert all(x in line.split() for x in ['status=0','active=1','direct=1','unit=1','infinity=1','scalar=0x1p+0','offset=0x0p+0'])
 assert 'vars=351 rows=317 visits=4947' in native
 audit=load('source-audit.json');assert sum(audit['witnesses'].values())==293 and len(audit['extra_rows'])==24
 assert audit['smallest_outward']=='0x1.33b7952d234ecp+0'
 tests=load('audit-tests.json');assert tests['total']==len(tests['cases'])==308 and all(c['pass'] for c in tests['cases'])
 decision=load('decision.json');assert decision['status']=='DEFERRED_SOURCE_RECOGNIZER_UNQUALIFIED'
 for key in ['code','production_source_recognizer_qualified','legal_bound_consumer_qualified','candidate_OFF_qualified','default_route_ON_activation_qualified','qualified_for_dispatch','speed_measured','DATA_accepted']:assert decision[key] is False
 assert decision['PR'] is None and decision['production_changes']==decision['experiments']==0
 assert (P/'solver-diff.patch').stat().st_size==0
 if '--payload-only' not in sys.argv:
  ready=load('ready.json');assert ready['payload_manifest_sha256']==sha(P/'payload-manifest.json')
  assert len(ready['review_receipts'])==2
  identities=[]
  for r in ready['review_receipts']:
   assert sha(P/r['path'])==r['sha256'];receipt=load(r['path'])
   assert receipt['payload_manifest_sha256']==ready['payload_manifest_sha256'] and receipt['verdict']=='PASS' and receipt['full_scope'] and not receipt['unresolved_findings']
   assert sha(P/receipt['review']['path'])==receipt['review']['sha256'];identities.append(receipt['identity'])
  assert len(set(identities))==2
  for name,h in ready['review_files'].items():assert sha(P/name)==h
  for key in ['code','ready_for_code','production_source_recognizer_qualified','legal_bound_consumer_qualified','candidate_OFF_qualified','qualified_for_dispatch','speed_measured']:assert ready[key] is False
 print('PASS custody, release/published Git, all predecessor bytes/refs, 1411 immutable source blobs, build inputs, native readback, saved-source audit and honest deferral'+(' (payload only)' if '--payload-only' in sys.argv else ', and both whole-final reviews'))
if __name__=='__main__':main()
