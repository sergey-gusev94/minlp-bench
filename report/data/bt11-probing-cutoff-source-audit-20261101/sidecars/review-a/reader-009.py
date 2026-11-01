from pathlib import Path
import json,hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
for r in json.loads((A/'input-bindings.json').read_text())['references']:
 if '/ROOT-bt11-contract-review-' in r['path'] and '/review-b/' in r['path']:print('FILE',r['path']);print(Path(r['path']).read_text())
src=json.loads((A/'source-bindings.json').read_text())['files'];rootbind=json.loads(Path(json.loads((A/'input-bindings.json').read_text())['references'][2]['path']).read_text())['files'];assert len(src)==len(rootbind)==18
for r,t in zip(src,rootbind):
 for key in ['source_path','revision','blob','sha256','bytes']:assert r[key]==t[key]
 b=(A/'sources'/Path(r['source_path']).name).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'];assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==r['blob']
print('18 captured complete source bytes match both authenticated tables and Git blob hashes')
sem=json.loads((A/'semantic-bindings.json').read_text())
for i,r in enumerate(sem['exact_selected_ranges']):
 b=(A/'sources'/r['source']).read_bytes().splitlines(keepends=True);lo,hi=r['lines'];x=b''.join(b[lo-1:hi]);assert len(x)==r['excerpt_bytes'] and hashlib.sha256(x).hexdigest()==r['excerpt_sha256'],r
 print(i,r['source'],lo,hi,r['reader'])
print('All',len(sem['exact_selected_ranges']),'selected ranges authenticate')
