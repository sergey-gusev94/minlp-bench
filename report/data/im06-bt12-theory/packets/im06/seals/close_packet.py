from pathlib import Path
import hashlib,json,datetime
root=Path(__file__).resolve().parents[1]
seal=root/'seals/payload-r2.json'
expected='c2a644527d643e5e18aa106d138ace1b91d7c49bc15262422a2c642fb5a26ee9'
if hashlib.sha256(seal.read_bytes()).hexdigest()!=expected:raise ValueError('manifest changed')
payload=json.loads(seal.read_text())
for item in payload['files']:
 data=(root/item['path']).read_bytes()
 if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError(item['path'])
reviews=[]
for name in ('a','b'):
 folder=root/'reviews'/name;receipt=json.loads((folder/'receipt.json').read_text())
 if receipt['manifest_sha256']!=expected or receipt['blocking_findings'] or receipt['ready_for_code'] or receipt['ready_for_implementation']:raise ValueError('review decision mismatch '+name)
 if hashlib.sha256((folder/'review.md').read_bytes()).hexdigest() != (receipt['review_sha256'] if name=='a' else next(x['sha256'] for x in receipt['artifacts'] if x['path']==f'reviews/{name}/review.md')):raise ValueError('review hash '+name)
 if name=='b':
  for item in receipt['artifacts']:
   data=(root/item['path']).read_bytes()
   if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError(item['path'])
 reviews.append(dict(directory='reviews/'+name,identity=receipt['reviewer'],receipt_sha256=hashlib.sha256((folder/'receipt.json').read_bytes()).hexdigest(),decision=receipt['decision'],blocking_findings=[]))
review_files=[]
for p in sorted((root/'reviews').rglob('*')):
 if p.is_file():
  data=p.read_bytes();review_files.append(dict(path=p.relative_to(root).as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
review_manifest=root/'seals/final-review-manifest.json'
if review_manifest.exists() or (root/'closure.json').exists():raise ValueError('closure already exists')
review_manifest.write_text(json.dumps(dict(payload_manifest_sha256=expected,files=review_files),indent=2)+'\n')
closure=dict(topic='IM06',title='Nonsteady growth-chain projections',recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),payload_manifest='seals/payload-r2.json',payload_manifest_sha256=expected,payload_files_verified=len(payload['files']),review_manifest='seals/final-review-manifest.json',review_manifest_sha256=hashlib.sha256(review_manifest.read_bytes()).hexdigest(),reviews=reviews,mathematical_acceptance='two independent final whole-packet reviews accepted bounded theorem/source-audit development and deferral',native_qualification=False,actual_report_publication=False,data_acceptance=False,speed_judgment='unknown; no native experiment or completed-solve speed result',ready_for_code=False,ready_for_implementation=False,deliverables=['development.md','report-theory.tex','checks/tex-03/build-preview.pdf','check_packet.py','inputs-manifest.json'],native_sources={'discopt':'8740242d1688072bd9b444cc106a5b2370ccad86','scip':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'},completed_evidence='complete official NL audits; exact two-pass derivation; outward polynomial root projections; strict implicit original feasibility; 227 author root receipts and independent 192-bit reviewer corroboration; local six-page TeX build/readback; preserved failures and adverse evidence',bounded_deferral='No exact-input historical NL binding or immutable native post-presolve readback. Hold both code releases; ROOT actual report integration/build/readback/reviews and separate release remain required.',next_evidence_gate='Separately authorized immutable Discopt8740242d Chakra readback on sealed NL bytes with post-presolve bounds, root gap, activation and total admission/inference cost plus process/build/dependency identity. Require distinct difficult-source benefit before SCIP port; stop if native bounds already match or no credible completed-solve payoff.',scope='assigned topic directory only; no shared report or ROOT metadata writes, native edits/imports/builds/runs, PR, dispatch/watch, merge, default/baseline/tag changes',preservation='prior checker/acquisition/layout failures, old seal and changed metadata/checker versions remain in payload; review outputs disjoint and intact',final_command=['python3','seals/close_packet.py'])
(root/'closure.json').write_text(json.dumps(closure,indent=2)+'\n')
print(json.dumps(dict(payload_sha256=expected,review_files=len(review_files),closure_sha256=hashlib.sha256((root/'closure.json').read_bytes()).hexdigest(),accepted_reviews=2,ready_for_code=False),indent=2))
