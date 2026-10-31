"""Independent immutable Git and physical-original identity check; no imports of source."""
from pathlib import Path
import hashlib,json,subprocess
R=Path(__file__).resolve().parent;P=R.parents[1]
rows=[]
for r in json.loads((P/'inputs/origins.json').read_text()):
 if 'git_blob' not in r:continue
 origin=r['original'];repo,tail=origin.split('@',1);rev,path=tail.split(':',1)
 blob=subprocess.check_output(['git','-C',repo,'rev-parse',rev+':'+path]).decode().strip()
 data=subprocess.check_output(['git','-C',repo,'show',rev+':'+path])
 assert blob==r['git_blob'] and hashlib.sha256(data).hexdigest()==r['sha256'] and data==(P/r['copy']).read_bytes()
 rows.append(dict(original=origin,git_blob=blob,sha256=r['sha256'],bytes=len(data),pass_=True))
extra=json.loads((P/'inputs/additional-origins.json').read_text())
for r in extra:
 data=(P/r['copy']).read_bytes();assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256']
(R/'source-authentication.json').write_text(json.dumps(dict(immutable_git_files=rows,supplementary_originals=len(extra),all_pass=True),indent=2)+'\n')
print('Independent complete immutable Git comparison PASS:',len(rows),'blobs;',len(extra),'supplementary originals')
