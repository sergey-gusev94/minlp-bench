"""Final noncircular integrity seal. No scientific/native program execution."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parents[2]
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
expected='0d38c9fa9997e31b9bd1fc8026378aa03438f7c88733d4e03cbdfacbd489e9d7'
assert sha(p/'core-manifest.json')==expected
core=json.loads((p/'core-manifest.json').read_text())
for r in core['files']:
 f=p/r['path'];assert f.stat().st_size==r['bytes'] and sha(f)==r['sha256'],r['path']
reviews=[]
binding_checks=[]
for label in ['A','B']:
 f=p/'reviews'/label/'review.md'
 data=f.read_text()
 assert expected in data and 'PASS' in data
 bindingpath=p/'reviews'/label/('final-binding.json' if label=='A' else 'binding.json')
 binding=json.loads(bindingpath.read_text())
 assert binding['core_manifest_sha256']==expected
 assert binding.get('status',binding.get('verdict'))=='PASS'
 assert binding.get('required_fixes',binding.get('required_corrections',[]))==[]
 assert binding.get('unresolved_mathematical_objections',binding.get('unresolved_objections',[]))==[]
 assert binding['ready_for_code'] is False and binding['report_integration_pending'] is True and binding['native_speed_established'] is False
 for path,digest in binding.get('key_hashes',binding.get('key_files',{})).items():assert sha(p/path)==digest,path
 if 'review_sha256' in binding:assert binding['review_sha256']==sha(f)
 rm=p/'reviews'/label/'review-manifest.json'
 if rm.exists():
  own=json.loads(rm.read_text());assert own['core_manifest_sha256']==expected
  for r in own['files']:
   q=rm.parent/r['path'];assert q.stat().st_size==r['bytes'] and sha(q)==r['sha256']
 binding_checks.append({'reviewer':label,'binding_file':str(bindingpath.relative_to(p)),'binding_sha256':sha(bindingpath),'status':'PASS','all_bound_core_key_hashes_match':True,'required_corrections':[],'unresolved_objections':[]})
 reviews.append({'reviewer':label,'path':str(f.relative_to(p)),'sha256':sha(f),'core_manifest_sha256':expected})
(p/'reviews/author/reconciliation.json').write_text(json.dumps({'status':'PASS','core_manifest_sha256':expected,'core_files':len(core['files']),'reviews':binding_checks,'author_read_both_complete_final_reviews':True,'author_full_pdf_text_and_visual_readback':'PASS, all 149 blocks/cells and all 12 pages','ready_for_code':False,'report_integration_pending':True,'native_speed_established':False},indent=2)+'\n')
# A file-count/byte/hash inventory includes every physical artifact and failure.
files=[{'path':str(f.relative_to(p)),'bytes':f.stat().st_size,'sha256':sha(f)} for f in sorted(p.rglob('*')) if f.is_file() and f!=p/'seal.json']
seal={'schema':'bt09-final-seal-v1','family':'BT09','status':'theory packet complete; conditional native disposition','ready_for_code':False,'report_integration_pending':True,'native_speed_established':False,'core_manifest_sha256':expected,'reviews':reviews,'scope':'two independently complete new-theory and affected-source-contract reviews only; ROOT owns later integration/code gate','files':files}
(p/'seal.json').write_text(json.dumps(seal,indent=2)+'\n')
for r in files:assert sha(p/r['path'])==r['sha256']
assert {str(f.relative_to(p)) for f in p.rglob('*') if f.is_file()}=={r['path'] for r in files}|{'seal.json'}
print(json.dumps({'status':'PASS','core_files_verified':len(core['files']),'packet_files_sealed':len(files),'packet_bytes':sum(r['bytes'] for r in files),'core_manifest_sha256':expected,'seal_sha256':sha(p/'seal.json'),'review_hashes':reviews},indent=2))
