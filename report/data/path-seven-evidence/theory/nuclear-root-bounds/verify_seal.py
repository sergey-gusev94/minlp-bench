"""Verify frozen review target, source byte hashes, two independent whole-review bindings, flags."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
target=P/'review-target.json'
T=json.loads(target.read_text())
for name,digest in T['files'].items():assert sha(P/name)==digest,name
for r in json.loads((P/'source-manifest.json').read_text())['files']:assert sha(P/r['path'])==r['sha256'],r['path']
if '--target-only' in sys.argv:
 print('PASS: identical frozen target and captured input/source bytes',sha(target));raise SystemExit
seal=json.loads((P/'seal.json').read_text());assert seal['target_sha256']==sha(target)
assert seal['ready_for_code'] is False and seal['native_speed_established'] is False
assert seal['production']=='NOT STARTED' and seal['measurements']=='NOT STARTED'
for name,digest in seal.get('review_history',{}).items():assert sha(P/name)==digest,name
reviews=[]
for name,digest in seal['reviews'].items():
 assert sha(P/name)==digest,name
 r=json.loads((P/name).read_text());assert r['target_sha256']==sha(target) and r['verdict']=='PASS'
 assert r['entire_final_packet_review'] is True and r['development_author'] is False
 reviews.append(r)
assert len(reviews)>=2 and len({r['reviewer_identity'] for r in reviews})>=2
assert any(r['model']=='gpt-6.1-sol' for r in reviews)
print('PASS: sealed OT02 packet; two independent whole reviews; ready_for_code=false',sha(target))
