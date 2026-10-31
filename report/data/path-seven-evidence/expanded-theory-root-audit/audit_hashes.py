from pathlib import Path
import hashlib,json,re,datetime
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory')
OUT=Path('/home/sgusev/work/minlp-theory-speed-20261030/expanded-theory-root-audit')
SPECS=[('OT02','nuclear-root-bounds','review-target.json','target_sha256',['reviews/review-a.json','reviews/review-b.json']),('IM02','onehot-transport-monge','content-manifest.json','content_manifest_sha256',['reviews/a/review.json','reviews/b/review.json']),('IM04','curvature-allocation','content-manifest.json','content_manifest_sha256',['reviews/review-a.json','reviews/review-b.json']),('IM10','onoff-star-certificate','subject-hashes.json',None,['reviews/whole-review-a.json','reviews/whole-review-b.json']),('BT05','coupled-pq-repair','payload-manifest.json','payload_manifest_sha256',['reviews/reviewer-a/round2/receipt.json','reviews/reviewer-b/round2/receipt.json']),('JC04','shared-scalar-graphs','content-manifest.json','content_manifest_sha256',['reviews/final-a/final-receipt.json','reviews/final-b/final-receipt.json']),('DC08','onoff-resource-approximation','content-manifest.json','content_manifest_sha256',['reviews/reviewer-a/receipt.json','reviews/reviewer-b/receipt.json'])]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
results=[]
for topic,name,mpath,field,rpaths in SPECS:
 root=BASE/name; seal=json.loads((root/'seal.json').read_text()); manifest=json.loads((root/mpath).read_text()); mh=sha(root/mpath)
 expected=seal[field] if field else seal['subject_manifest']['sha256']
 assert expected==mh,(topic,'manifest hash')
 checked={}; faults=[]
 def check(path,h,size=None):
  p=Path(path)
  assert not p.is_absolute() and '..' not in p.parts,(topic,path,'noncanonical')
  p=root/p
  if not p.is_file():faults.append({'path':path,'reason':'missing'});return
  actual=sha(p)
  if actual!=h:faults.append({'path':path,'reason':'hash mismatch','expected':h,'actual':actual})
  if size is not None and p.stat().st_size!=size:faults.append({'path':path,'reason':'size mismatch'})
  checked[path]=actual
 files=manifest['files']
 if isinstance(files,dict):
  for p,h in files.items():check(p,h)
 else:
  for ref in files:check(ref['path'],ref['sha256'],ref.get('bytes'))
 def explicit_refs(d):
  if isinstance(d,list):
   for x in d:explicit_refs(x)
  elif isinstance(d,dict):
   if isinstance(d.get('path'),str) and re.fullmatch('[0-9a-f]{64}',str(d.get('sha256',''))):
    check(d['path'],d['sha256'],d.get('bytes'))
   for k,v in d.items():
    if isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):
     if ('/' in k or '.' in k) and (root/k).is_file():check(k,v)
     if k.endswith('_sha256'):
      stem=k[:-7]; cp=d.get(stem,d.get(stem+'_path'))
      if isinstance(cp,str) and not Path(cp).is_absolute() and (root/cp).is_file():check(cp,v)
    explicit_refs(v)
 explicit_refs(seal)
 scalar_roles={
  'OT02':{'acceptance_manifest_sha256':'acceptance-manifest.json','report_ready_tex_sha256':'report-ready.tex','source_manifest_sha256':'source-manifest.json','standalone_pdf_sha256':'standalone.pdf'},
  'IM04':{'validation_log_sha256':'seal-validation.log'},
  'BT05':{'correction_response_sha256':'review-responses.md','source_manifest_sha256':'source-manifest.json'},
  'JC04':{'source_manifest_sha256':'source-manifest.json'},
  'DC08':{'source_manifest_sha256':'inputs/source-manifest.json','development_sha256':'development.md','report_tex_sha256':'report.tex','report_pdf_sha256':'results/report-wrapper.pdf'}
 }
 for key,path in scalar_roles.get(topic,{}).items():check(path,seal[key])
 review_summary=[]
 for rp in rpaths:
  d=json.loads((root/rp).read_text())
  assert mh in json.dumps(d),(topic,rp,'no final manifest binding')
  v=d.get('verdict',d.get('decision',d.get('final_decision',d.get('status'))))
  if isinstance(v,str):v=v.upper()
  assert v in ['PASS','ACCEPT','PASS_WITH_EXPLICIT_NATIVE_SOURCE_COST_DEFERRAL'],(topic,rp,v)
  assert rp in checked,(topic,rp,'review not seal-bound')
  rdy=d.get('ready_for_code')
  assert rdy is not True,(topic,rp,'review code gate')
  review_summary.append({'path':rp,'sha256':sha(root/rp),'verdict':v,'reviewer':d.get('reviewer_identity',d.get('reviewer',d.get('identity'))),'model':d.get('model'), 'final_manifest_bound':True,'ready_for_code':rdy})
 assert not faults,(topic,faults)
 results.append({'topic':topic,'root':str(root),'seal_sha256':sha(root/'seal.json'),'manifest':mpath,'manifest_sha256':mh,'payload_files':len(files),'seal_and_payload_bound_paths_verified':len(checked),'all_payload_and_explicit_seal_references':'PASS','reviews':review_summary,'verified_paths':checked})
summary={'schema':1,'reviewer':'/root/seven_theory_readiness','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Read-only independent hash audit of complete final content manifests, all explicit seal references and both final review receipts. No frozen checker, build or solver execution. This program only reads packet bytes and writes its own audit directory.','topics':results}
(OUT/'integrity.json').write_text(json.dumps(summary,indent=2)+'\n')
for r in results:print(r['topic'],r['payload_files'],'payload files;',r['seal_and_payload_bound_paths_verified'],'unique bound paths; reviews',','.join(x['verdict'] for x in r['reviews']))
