from pathlib import Path
import json,hashlib,gzip
O=Path(__file__).resolve().parent
P=O/'proposed'
def sha(b):return hashlib.sha256(b).hexdigest()
def check(v,m):
 if not v:raise ValueError(m)
app=json.loads((O/'application-manifest.json').read_text())
for e in app['files']:
 b=(O/e['source']).read_bytes();check(len(b)==e['bytes'] and sha(b)==e['sha256'],e['path'])
actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()};check(actual=={x['path'] for x in app['files']},'application closure')
t=json.loads((P/'report/data/im02-compact-threshold-followup/transport.json').read_text())
restored={}
for e in t['files']:
 b=(P/e['destination']).read_bytes();check(len(b)==e['stored_bytes'] and sha(b)==e['stored_sha256'],'stored '+e['source'])
 raw=gzip.decompress(b) if e['encoding']=='gzip' else b
 check(e['encoding'] in {'gzip','identity'},'encoding');check(len(raw)==e['source_bytes'] and sha(raw)==e['source_sha256'],'raw '+e['source']);restored[e['source']]=raw
check(len(restored)==770,'complete packet count')
cm=json.loads(restored['content-manifest.json']);seal=json.loads(restored['seal.json'])
check(sha(restored['content-manifest.json'])==seal['content_manifest']['sha256'],'source manifest binding')
payloads={x['path'] for x in cm['files']}
closure={x for x in restored if x not in {'content-manifest.json','seal.json'} and not x.startswith('reviews/')}
check(payloads==closure,'source payload closure')
for e in cm['files']:check(len(restored[e['path']])==e['bytes'] and sha(restored[e['path']])==e['sha256'],'source payload '+e['path'])
for e in seal['review_and_history_files']:check(len(restored[e['path']])==e['bytes'] and sha(restored[e['path']])==e['sha256'],'history '+e['path'])
for r in seal['reviews']:
 check(r['decision']=='ACCEPT' and r['whole_final'] and r['manifest_sha256']==sha(restored['content-manifest.json']),'whole review authority')
 for key in ['review','receipt']:check(sha(restored[r[key]['path']])==r[key]['sha256'],'review hash')
leaf=P/'report/chapters/evidence/im02-compact-threshold-followup.tex';check(leaf.read_bytes()==restored['report.tex'],'exact author leaf')
# Check all captured source provenance identities against the preserved capture. No owner program is run.
sm=json.loads(restored['source-manifest.json'])
for e in sm:check(sha(restored[e['path']])==e['sha256'] and len(restored[e['path']])==e['bytes'],'capture '+e['path'])
if (O/'manifest.json').exists():
 m=json.loads((O/'manifest.json').read_text())
 for e in m['files']:
  b=(O/e['path']).read_bytes();check(len(b)==e['bytes'] and sha(b)==e['sha256'],'proposal '+e['path'])
 expected={e['path'] for e in m['files']}
 actual={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file() and str(p.relative_to(O)) not in {'manifest.json','ready.json'}}
 check(expected==actual,'proposal final closure')
 if (O/'ready.json').exists():check(json.loads((O/'ready.json').read_text())['manifest_sha256']==sha((O/'manifest.json').read_bytes()),'ready binding')
print(json.dumps({'status':'PASS','application_files':len(app['files']),'original_packet_files':len(restored),'source_payloads':len(payloads),'captured_origins':len(sm),'original_bytes':sum(map(len,restored.values())),'author_leaf_sha256':sha(leaf.read_bytes()),'original_history':'COMPLETE_LOSSLESS','ready_for_code':False,'actual_report_integration_reviewed':False}))
