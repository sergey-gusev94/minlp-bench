from pathlib import Path
import hashlib,json,shutil
p=Path(__file__).resolve().parents[2];out=Path(__file__).resolve().parent
raw=(p/'core-manifest.json').read_bytes();expected='0d38c9fa9997e31b9bd1fc8026378aa03438f7c88733d4e03cbdfacbd489e9d7';assert hashlib.sha256(raw).hexdigest()==expected
m=json.loads(raw);rec=[]
for x in m['files']:
 b=(p/x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'];rec.append(x['path'])
orig=[]
for r in json.loads((p/'inputs/origins.json').read_text()):
 b=(p/r['copy']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
 if 'git_blob' in r:
  oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert oid==r['git_blob']
  label=r['copy'].split('/')[2];tree=(p/'inputs/source'/f'{label}-tree.txt').read_text();path=r['original'].split(':',1)[1]
  assert ('blob '+oid+'\t'+path+'\n') in tree
 orig.append(r)
for name in ['exact_profiles.py','price_screen.py']:
 shutil.copyfile(p/'checks'/name,out/name)
r={'status':'PASS','core_manifest_sha256':expected,'core_records_verified':len(rec),'original_records_verified':len(orig),'git_blobs_verified':sum('git_blob' in r for r in orig),'verified_paths':rec}
(out/'input-verification.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items() if k!='verified_paths'}))
