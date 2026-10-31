from pathlib import Path
import json,hashlib,collections
B=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=R/'report/data/three-component-ot02-ot04-jc04-b883';J=R/'report/data/jc04-authentic-post-fixed-b883';I=R/'report/data/ot02-results-41097288193-b883';load=lambda p:json.loads(p.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
a=load(A/'objects.json');j=load(J/'objects.json');p=load(A/'physical-files.json')['files'];q=load(J/'physical-recovery-map.json')['files'];valid={**a,**j}
for e in [e for e in p+q if 'object'in e]:assert e['object']==e['sha256'] and valid[e['object']]['bytes']==e['bytes'] and valid[e['object']]['sha256']==e['sha256']
rec=load(I/'support/pinned-input-recovery.json');supp=[]
for e in rec:
 s=e['recovery']
 if 'copy'in s:
  z=(I/s['copy']).read_bytes();assert len(z)==e['bytes'] and sha(z)==e['sha256'];supp.append(e)
 else:assert s['inherited_object']==e['sha256'] and a[e['sha256']]['bytes']==e['bytes']
om=load(I/'support/explicit-inherited-omissions.json');oi={(e['root'],e['path']):e for e in om};prefix='/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-ot02-source-r2/';closed=[]
for e in rec:
 if e['source'].startswith(prefix):
  t=('OT02',e['source'][len(prefix):])
  if t in oi:assert e['sha256']==oi[t]['sha256'] and e['bytes']==oi[t]['bytes'];closed.append(e)
# All source private map paths and rejected history were authenticated by the independent binding/composition passes.
result={'prior_physical':len(p),'post_physical':len(q),'post_roots':dict(collections.Counter(x['root'] for x in q)),'P_bytes':sum(x['bytes'] for x in q if x['root']=='P'),'pinned_inputs':len(rec),'pinned_copies':len(supp),'pinned_inherited':len(rec)-len(supp),'old_omissions':len(om),'pinned_omissions_closed':len(closed),'new_omission_copies':sum('copy'in x['recovery'] for x in closed),'supplement_distinct':len({x['sha256'] for x in closed if 'copy'in x['recovery']}),'supplement_bytes':sum(x['bytes'] for x in closed if 'copy'in x['recovery'])}
assert len(om)==1844 and len(closed)==1844 and result['new_omission_copies']==1842 and result['P_bytes']==819945853
(B/'custody-extra-results.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',result)
