from pathlib import Path
import json,hashlib,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'bt06-bt09-actual-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/bt06-bt09-actual-integration-20261031';p=N/'work-remaining.json'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
x=json.loads(p.read_text());assert x['current_accepted_input_binding']['path']=='accepted-port-inputs.json';before=h(p);shutil.copy2(p,D/'history/work-remaining-before-reference-fix.json');shutil.copy2(D/'application.json',D/'history/application-before-reference-fix.json')
x['current_accepted_input_binding']['path']='report/data/bt06-bt09-actual-integration-20261031/ROOT-controls/accepted-port-inputs.json';assert h(R/x['current_accepted_input_binding']['path'])==x['current_accepted_input_binding']['sha256'];p.write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((D/'application.json').read_text())
for item in a['new_files']:
 if item['path']==str(p.relative_to(R)):assert item['sha256']==before;item.update(bytes=p.stat().st_size,sha256=h(p))
a.setdefault('follow_up_metadata_bridges',[]).append({'path':str(p.relative_to(R)),'before_sha256':before,'after_sha256':h(p),'scope':'Make accepted-input binding an unambiguous existing repository-relative path. No count or scientific datum changed.'})
for q in [D/'application.json',N/'ROOT-controls/application.json']:q.write_text(json.dumps(a,indent=2)+'\n')
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name);print('Accepted-input metadata reference corrected; exact target hash verified')
