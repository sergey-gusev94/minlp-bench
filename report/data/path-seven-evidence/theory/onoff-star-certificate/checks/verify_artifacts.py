"""Read-only source/corpus/native receipt verification; never runs a solver."""
from pathlib import Path
import hashlib,json,subprocess,zipfile
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(v,m):
 if not v:raise RuntimeError(m)
m=json.loads((R/'inputs/manifest.json').read_text())
for name,item in m['sources'].items():
 p=R/item['copy'];require(sha(p)==item['sha256'],'snapshot changed '+name)
 if name.startswith(('discopt-dev:','scip-dev:')):
  repo,commit,file=name.split(':',2);b=subprocess.check_output(['git','-C','/home/sgusev/repo/'+repo,'show',commit+':'+file]);require(b==p.read_bytes(),'immutable source '+name)
n=json.loads((R/'evidence/native-identities.json').read_text())
require(sha(Path(n['extension']))==n['extension_sha256'],'extension changed')
require(sha(Path(n['wheel']))==n['wheel_sha256'],'wheel changed')
require(n['differences']==[] and n['checked_python_count']==377 and n['extension_matches_wheel'],'baseline receipt')
require(sha(Path(n['scip']['binary']))==n['scip']['sha256']==n['scip']['expected_sha256'],'AB5 binary')
require(sha(Path(n['scip']['receipt']))==n['scip']['receipt_sha256'],'AB5 receipt')
c=json.loads((R/'evidence/corpus-identities.json').read_text())
for a in c['archives']:require(sha(Path(a['file']))==a['sha256'],'archive or metadata')
z=zipfile.ZipFile(c['archives'][0]['file'])
for a in c['selected_instances']:
 b=z.read(a['zip_entry']);require(hashlib.sha256(b).hexdigest()==a['sha256'],'selected archive source')
 local=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(a['name']+'.nl');require(b==local.read_bytes(),'selected local source')
s=json.loads((R/'evidence/source-scan.json').read_text())['records'];require(len(s)==len({a['name']for a in s})==1609,'census membership')
require([a['name']for a in s]==(R/'inputs/harness/sets/full.txt').read_text().split(),'ordered set identity')
for a in s:require(sha(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(a['name']+'.nl'))==a['sha256'],'census source changed')
print('PASS:',len(m['sources']),'input snapshots, immutable solver blobs, native binaries/receipts, 2 pinned archives/metadata, 7 archive members, 1609 census byte identities')
