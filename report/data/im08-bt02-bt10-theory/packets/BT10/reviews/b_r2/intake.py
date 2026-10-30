from pathlib import Path
import hashlib,json,subprocess,re
HERE=Path(__file__).resolve().parent;P=HERE.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
TARGET='e5e3fc06e2cb7cd5bc89c886f3d87193c33a65511f78447d7ee87fde67e843c4'
assert sha(P/'review-target.json')==TARGET
t=json.loads((P/'review-target.json').read_text());payload=[]
for e in t['files']:
 f=P/e['path'];b=f.read_bytes();assert len(b)==e['bytes'] and sha(f)==e['sha256'];payload.append(dict(e,preserved=True))
m=json.loads((P/'source-manifest.json').read_text());local=[];native=[];excerpts=[]
for e in m['local_files']:
 f=Path(e['path']);assert sha(f)==e['sha256'] and f.stat().st_size==e['bytes'];local.append(e)
for e in m['native_blobs']:
 b=subprocess.check_output(['git','-C',e['repository'],'show',e['commit']+':'+e['path']]);oid=subprocess.check_output(['git','-C',e['repository'],'rev-parse',e['commit']+':'+e['path']],text=True).strip();assert hashlib.sha256(b).hexdigest()==e['sha256'] and len(b)==e['bytes'] and oid==e['blob_oid'];native.append(e)
 lines=b.decode().splitlines();solver='discopt' if 'discopt' in e['repository'] else 'scip';excerpts.append('\nFILE '+solver+' '+e['commit']+':'+e['path']+'\n'+'\n'.join(f'{i+1}: {lines[i]}' for a,z in e['inspected_ranges'] for i in range(a-1,min(z,len(lines)))))
assert (P/'native-excerpts.txt').read_text()=='\n'.join(excerpts)+'\n'
for e in m['triage_comparisons']:assert e['matches'] and e['expected']==e['observed']==sha(Path(e['path']))
a=json.loads((P/'authority.json').read_text())
for e in a['binding_checks']:assert e['matches'] and e['expected']==e['observed']==sha(Path(e['path']))
old=P/'history/r1';oldtarget=json.loads((old/'review-target.json').read_text())
assert sha(old/'review-target.json')=='ef3f148f795ebb82ed63ffc42234fa8a35c7ced2af9094457cd5357ab30f18ab'
for e in oldtarget['files']:assert sha(old/e['path'])==e['sha256']
for path,h in re.findall(r'- (reviews/[ab]/(?:review.md|receipt.json)): `([a-f0-9]{64})`',(P/'review-history.md').read_text()):assert sha(P/path)==h
result=dict(target_sha256=TARGET,payload=payload,local_sources=len(local),source_bytes=sum(e['bytes'] for e in local),native_blobs=len(native),native_excerpts_match=True,authority_bindings=len(a['binding_checks']),original_payload_preserved=True,old_review_hashes_checked_without_reading_arguments=True)
(HERE/'intake.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='payload'}))
