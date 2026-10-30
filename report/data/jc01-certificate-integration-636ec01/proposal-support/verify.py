"""Read-only JC01 proposal document and custody verifier; no saved code imports."""
from pathlib import Path
import hashlib,json,gzip,re
P=Path(__file__).resolve().parent
EXCLUDED={'manifest.json','ready.json','verification.json'}
def hd(b):return hashlib.sha256(b).hexdigest()
def sha(p):return hd(p.read_bytes())
def load(p):return json.loads(p.read_text())
manifest=load(P/'manifest.json');assert manifest['controls_self_excluded']==sorted(EXCLUDED)
listed={e['path']:e for e in manifest['files']};actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}-EXCLUDED;assert set(listed)==actual
for n,e in listed.items():assert sha(P/n)==e['sha256'] and (P/n).stat().st_size==e['bytes'],n
app=load(P/'application-manifest.json');assert len(app['files'])==101 and app['all_files_new'] is True
apaths={e['path'] for e in app['files']};assert len(apaths)==101;assert apaths=={str(f.relative_to(P/'proposed')) for f in (P/'proposed').rglob('*') if f.is_file()}
for e in app['files']:
 assert e['action']=='ADD' and e['preimage'] is None;assert sha(P/e['source'])==e['sha256'] and (P/e['source']).stat().st_size==e['bytes'];assert e['source']=='proposed/'+e['path']
transport=load(P/'proposed/report/data/jc01-cardinality-anchors/transport.json');assert transport['complete_original_file_count']==97;original={}
for e in transport['files']:
 data=(P/'proposed'/e['published_path']).read_bytes();assert hd(data)==e['stored_sha256'] and len(data)==e['stored_bytes'];data=gzip.decompress(data) if e['transport']=='gzip' else data;assert hd(data)==e['source_sha256'] and len(data)==e['source_bytes'];assert e['original_path'] not in original;original[e['original_path']]=data
assert len(original)==97 and sum(map(len,original.values()))==2199612
content=json.loads(original['FINAL-CONTENT.json']);assert hd(original['FINAL-CONTENT.json'])=='ba6396e77c071169417293990709c1e257c0c48a33c6e1202ac09559bccabc19';assert len(content['files'])==52
for e in content['files']:assert hd(original[e['path']])==e['sha256'] and len(original[e['path']])==e['bytes']
seal=json.loads(original['SEAL.json']);assert hd(original['SEAL.json'])=='3c2a7a7121314f948cf2ea8da02a3f93469a7796977c60f535fbe3a9c71cfc7f';assert set(original)-{e['path'] for e in seal['files']}=={'SEAL.json','SHA256SUMS'};assert len(seal['files'])==95
for e in seal['files']:assert hd(original[e['path']])==e['sha256'] and len(original[e['path']])==e['bytes']
sums={}
for line in original['SHA256SUMS'].decode().splitlines():
 h,n=line.split('  ',1);assert re.fullmatch('[0-9a-f]{64}',h);assert n not in sums;sums[n]=h;assert hd(original[n])==h
assert set(sums)==set(original)-{'SHA256SUMS'}
assert seal['ready_for_code'] is False and seal['report_integration_pending'] is True
for e in seal['fresh_whole_final_reviews']:
 assert e['result']=='pass' and e['target_sha256']==hd(original['FINAL-CONTENT.json']);assert hd(original[e['receipt']])==e['sha256'];j=json.loads(original[e['receipt']]);assert j['result']=='pass' and j['ready_for_code'] is False
# Reconstruct the old failed scientific snapshot from explicit preimages plus unchanged files.
old=json.loads(original['reviews/round1-before/FINAL-CONTENT.json']);assert len(old['files'])==51
for e in old['files']:
 n='reviews/round1-before/'+e['path'];data=original.get(n,original.get(e['path']));assert data is not None and hd(data)==e['sha256'] and len(data)==e['bytes'],e['path']
inputs=json.loads(original['input-manifest.json']);authorities=load(P/'authority-verification.json')['entries'];assert len(inputs)==len(authorities)==40
for e,a in zip(inputs,authorities):
 assert e['authority']==a['authority']
 if 'file' in e:assert hd(original[e['file']])==e['sha256']==a['sha256']
 else:assert e.get('unavailable') and a['status']=='EXPLICITLY_UNAVAILABLE'
leaf=P/'proposed/report/chapters/evidence/jc01-cardinality-anchors.tex';assert leaf.read_bytes()==original['report-ready.tex'];assert sha(leaf)=='98532a097d80a93ad1fb776f6af32d037e5ec43fde170d9656b1d54449550033'
wrapper=(P/'proposed/report/chapters/jc01-cardinality-anchors.tex').read_text();assert wrapper.count('\\input{chapters/evidence/jc01-cardinality-anchors}')==1;assert '\\footnotesize' in wrapper and 'jcOneDisplayHelper' not in wrapper
context=load(P/'proposal-context.json')
for e in context['captured_report']:assert sha(P/e['captured_path'])==e['sha256'] and (P/e['captured_path']).stat().st_size==e['bytes']
readback=load(P/'readback.json');assert readback['pages']==8 and readback['all_pages_visually_inspected']==list(range(1,9));assert sha(P/readback['component'])==readback['sha256'];assert sha(leaf)==readback['source_leaf_sha256'];log=(P/'preview/build/standalone.log').read_text();assert not any(s in log for s in ['Overfull','undefined','multiply defined','LaTeX Warning:','! ']);text=(P/'preview/full-text.txt').read_text();assert len([p for p in text.split('\f') if p.strip()])==8 and '??' not in text
for n in range(1,10):assert '(JC'+str(n)+')' in text
for e in readback['rendered_pages']:assert sha(P/e['file'])==e['sha256']
ready_checked=False
if (P/'ready.json').exists():
 ready=load(P/'ready.json');assert ready['manifest_sha256']==sha(P/'manifest.json');assert ready['application_manifest_sha256']==sha(P/'application-manifest.json');assert ready['verification_sha256']==sha(P/'verification.json');assert ready['ready_for_code'] is False and ready['actual_report_integration_reviewed'] is False;assert ready['application_files']==101 and ready['all_original_packet_files']==97;assert load(P/'verification.json')['status']=='PASS';ready_checked=True
print(json.dumps({'status':'PASS','payload_files':len(listed),'application_files':101,'all_original_packet_files':97,'scientific_bindings':52,'old_failed_scientific_bindings':51,'original_available_authorities':39,'explicit_unavailable_authorities':1,'both_fresh_whole_review_bindings':'PASS','exact_author_leaf_sha256':sha(leaf),'component_pages':8,'ready_control_checked':ready_checked,'scope':'Read-only custody/document verification only; no science/native program/import, build, solve, shared write or release.'},indent=2))
