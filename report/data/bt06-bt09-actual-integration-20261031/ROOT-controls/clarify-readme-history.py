from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'bt06-bt09-actual-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/bt06-bt09-actual-integration-20261031';p=R/'report/README.md'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
old='''mathematical packets. The current 27-family draft adds OT04, qualified OT02
implementation evidence and the complete centered JC04 diagnostic. It still
requires its own actual-report gate. Native and experimental gates remain
separate.'''
new='''mathematical packets. A subsequent 27-family draft added OT04, qualified OT02
implementation evidence and the complete centered JC04 diagnostic. Its pending
actual-gate statement describes that earlier capture. The current inventory and
later actual gates above govern subsequent adoptions. Native and experimental
gates remain separate.'''
t=p.read_text();assert t.count(old)==1
save=D/'history/README-before-history-clarification.md';shutil.copy2(p,save)
a=json.loads((D/'application.json').read_text());shutil.copy2(D/'application.json',D/'history/application-before-readme-history-clarification.json')
before=h(p);p.write_text(t.replace(old,new));after=h(p)
for x in a['changes']:
 if x['path']=='report/README.md':assert x['after_sha256']==before;x['after_sha256']=after;x['scope']+=' Clarify earlier27-family draft/pending-gate language as dated history.'
a['follow_up_display_context_bridges']=[{'path':'report/README.md','before_sha256':before,'after_sha256':after,'scope':'Earlier27-family draft and pending-gate wording marked as historical, preserving its count and content rather than reclassifying old science.'}]
for q in [D/'application.json',N/'ROOT-controls/application.json']:q.write_text(json.dumps(a,indent=2)+'\n')
shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name)
print('README historical capture clarified; no scientific/PDF source change')
