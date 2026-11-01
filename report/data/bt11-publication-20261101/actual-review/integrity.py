from reader import *
import re,difflib
proposal=F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report'
checks=[]
def bound(p,exp,purpose):
 d=read(p,purpose);actual={'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()};ok=all(actual[k]==exp[k] for k in ['bytes','sha256'] if k in exp);checks.append({'path':str(p),'expected':exp,'actual':actual,'match':ok});return d
m=js(proposal/'MANIFEST.json');assert hashlib.sha256((proposal/'MANIFEST.json').read_bytes()).hexdigest()=='a49a35bff32d0d1ff94987ccdf4d9a91904b42808abc4005b610c8447f928959'
for x in m['files']:bound(proposal/x['path'],{k:x[k] for k in ['bytes','sha256']},'BT11 complete proposal manifest payload')
seal=js(proposal/'seal.json');print('SEAL KEYS',list(seal))
g=js(proposal/'input-dependency-graph-v1.json');print('GRAPH',len(g['bound_files']),len(g['edges']))
for x in g['pins']+g['bound_files']:bound(Path(x['path']),x,'BT11 exact dependency graph, identity only')
a=js(proposal/'APPLICATION.json');applied=js(P/'bt11-report-application-01/applied.json');prepared=js(P/'bt11-report-application-01/prepared.json')
cm=[]
for x in a['create_only_payloads']:
 d=bound(Path(x['source']['path']),x['source'],'141 exact application payload');rel=x['target'];post=P/'bt11-report-application-01/postimages'/rel
 z=bound(post,x['source'],'retained initial actual create');assert prepared[rel]['before'] is None;assert prepared[rel]['after']['sha256']==x['source']['sha256'];assert applied[rel]==x['source']['sha256']
 live=read(R/rel,'actual141 create readback');cm.append({'target':rel,'payload_sha256':x['source']['sha256'],'initial_exact':d==z,'live_exact':d==live,'successor_authorized':rel=='report/chapters/bt11-current-endpoint-contract.tex'})
for group in ['old_report_guards','science_guards']:
 print('GUARD SHAPE',group,str(a[group])[:600])
for rel,x in js(P/'final-main-build-05/source-bindings.json').items():bound(R/rel,x,'complete actual build source binding')
for p in sorted(P.glob('review-*/MANIFEST.json')):
 if p.parent==O:continue
 mm=js(p,'prior accepted review manifest identity');ss=p.parent/'SEAL.json'
 if not ss.exists():ss=p.parent/'seal.json'
 if ss.exists():read(ss,'prior accepted review seal identity')
 entries=mm.get('files',mm.get('payloads',{}));n=0
 if isinstance(entries,dict):
  for rel,x in entries.items():
   if isinstance(x,dict) and 'sha256' in x:bound(p.parent/rel,x,'prior accepted review exact payload');n+=1
 else:
  for x in entries:
   if isinstance(x,dict) and 'sha256' in x:bound(p.parent/x['path'],x,'prior accepted review exact payload');n+=1
 print('PRIOR',p.parent.name,'payloads',n,'keys',list(mm)[:8])
pro=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))
originals=[]
for rel,h in pro['files'].items():
 d=read(R/rel,'476 protected originals');originals.append({'path':rel,'exact':hashlib.sha256(d).hexdigest()==h})
put('before-originals476.json',originals)
put('bound-integrity.json',{'checks':checks,'failures':[x for x in checks if not x['match']],'application141':cm,'originals476exact':all(x['exact'] for x in originals)})
for name in ['review-matching16-01/loader-projection.json','review-matching16-01/scientific-status-preservation.json','review-matching16-01/reuse-bindings.json','review-matching16-01/inherited-incidents-and-limits.json']:
 v=js(P/name,'exact prior scope reuse');print('REUSE SHAPE',name,list(v)[:12]);put('reuse-snapshots/'+name.replace('/','--'),v)
print('FAILURES',len([x for x in checks if not x['match']]),'created',len(cm),'live exceptions',[x for x in cm if not x['live_exact']])
