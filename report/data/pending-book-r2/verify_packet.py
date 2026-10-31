"""Read-only verification of this proposal; never applies or normalizes history."""
from pathlib import Path
import hashlib,json,gzip,subprocess,sys
P=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
sha=lambda b:hashlib.sha256(b).hexdigest()
def verify():
 m=json.loads((P/'candidate-manifest.json').read_text());seal=json.loads((P/'seal.json').read_text());assert sha((P/'candidate-manifest.json').read_bytes())==seal['candidate_manifest_sha256']
 for p,v in m['files'].items():
  b=(P/p).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes'],p
 inv=json.loads((P/'copy-omission-inventory.json').read_text())
 for x in inv['files']:
  if x['action']=='reference':b=subprocess.check_output(['git','-C',str(R),'show',x['commit']+':'+x['path']])
  elif x['action']=='copy':b=(P/x['path']).read_bytes()
  else:continue
  assert sha(b)==x['stored_sha256'];b=gzip.decompress(b) if x['encoding']=='gzip' else b;assert sha(b)==x['sha256'] and len(b)==x['bytes'],x['source']
 app=json.loads((P/'root-apply-manifest.json').read_text())
 for x in app['operations']:
  b=(P/x['source']).read_bytes();assert sha(b)==x['sha256'],x
 # Explicit unchanged source-history state in the published Git object.
 b=subprocess.check_output(['git','-C',str(R),'show',m['report_input_commit']+':report/tools/source_history.py']);assert b'HISTORY_SHA256 = None' in b
 assert not (R/'report/data/source-history/revisions.json').exists()
 a=json.loads((P/'derived/analysis.json').read_text());assert a['accepted_R2_judgment'] is None and not a['official_R2_DATA_reviews'] and a['numeric_default']=='OFF'
 if '--apply-preflight' in sys.argv:
  for x in app['operations']:
   t=R/x['destination']
   if x['operation']=='add':assert not t.exists(),str(t)+' must be absent'
   else:assert sha(t.read_bytes())==x['preimage_sha256'],str(t)+' moved: ROOT must rebase the single include without overwriting other work'
 print(json.dumps({'core_manifest':seal['candidate_manifest_sha256'],'core_files':len(m['files']),'input_dispositions':len(inv['files']),'status':'PASS_CORE_PROPOSAL_ONLY','R2_DATA_acceptance':None,'R2_ROOT_judgment':None,'apply_preflight':'PASS' if '--apply-preflight' in sys.argv else 'not requested'}))
if __name__=='__main__':verify()
