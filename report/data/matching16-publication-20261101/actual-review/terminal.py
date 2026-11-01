from readlib import *
from datetime import datetime,timezone
s=js(D/'subject-freeze.json');assert js(O/'matching16-subject-01.json')==s and js(O/'matching16-owned.json')==js(D/'owned-freeze.json')
for rel,e in s['files'].items():
 p=R/rel;b=read(p);assert len(b)==e['bytes'] and sha(b)==e['sha256'] and not any(q.is_symlink() for q in [p,*p.parents]),rel
for tree,head in [(R,'f55f89498ced00543a18a14d003f2bc0f87df3c6'),(H,'255831890a6a446257916e8f9e2df039976a9456')]:
 for n,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','-z']),('index',['diff','--cached','--name-only','-z'])]:
  q=run('terminal-'+tree.name+'-'+n,['git','-C',tree,*args]);assert q.returncode==0
  if n=='head':assert q.stdout.strip().decode()==head
  else:assert q.stdout==(D/('commands/initial-'+tree.name+'-'+n+'/stdout')).read_bytes()
protect=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))
for rel,h in protect['files'].items():assert sha(read(R/rel))==h
q=run('terminal-protected-index',['git','-C',R,'diff','--cached','--name-only','-z','--',*protect['files']]);assert q.returncode==0 and not q.stdout
c=js(D/'loader-projection.json');r=c['current_decisions']['scip-matching-certificate']
assert r['accepted_recommendation']==r['numerical_default']=='off' and r['judgment_override'] is False and r['losses_explained'] is False
assert r['full']['finished']=={'base':796,'cand':796} and r['full']['gained']==r['full']['lost']==[] and r['affected']['instances']==9
assert r['affected']['finished']=={'base':5,'cand':5}
save('scientific-status-preservation.json',{'source':'Retained actual loader projection; no scientific recomputation','feature':r['feature'],'run':r['run'],'candidate':r['candidate'],'baseline':r['baseline'],'accepted_recommendation':r['accepted_recommendation'],'numerical_default':r['numerical_default'],'judgment_override':r['judgment_override'],'losses_explained':r['losses_explained'],'full_finished':r['full']['finished'],'cohort_finished':r['affected']['finished'],'cohort_instances':r['affected']['instances'],'gained':r['full']['gained'],'lost':r['full']['lost'],'harm_rule':'75 endpoint names/78directions,765 raw positive costs, raw5.135697482852265/7.312720799120143 versus roundedCSV5.14/7.31; extra junkturn CAND watchdog and finite-bound loss remain material despite unchanged chargedlimit. No explanation/waiver.'})
# Terminal rehash of all observed external inputs. No new external input records after this point.
records=[json.loads(l) for l in (D/'input-reads.jsonl').read_text().splitlines()];unique={}
for e in records:
 if not Path(e['path']).is_relative_to(D):
  if e['path'] in unique:assert unique[e['path']]['sha256']==e['sha256'],('changed-during-review',e['path'])
  unique[e['path']]=e
for p,e in unique.items():
 b=Path(p).read_bytes();assert sha(b)==e['sha256'] and len(b)==e['bytes'],p
save('INPUT_MANIFEST.json',{'schema':1,'observed_read_records':len(records),'external_unique_paths':len(unique),'files':unique,'all_external_inputs_rehashed_terminal':True,'internal_evidence_reads':'Recorded separately in input-reads.jsonl; exhaustive output manifest binds all retained private artifacts.'})
save('terminal-guards.json',{'UTC':datetime.now(timezone.utc).isoformat(),'R_HEAD':s['HEAD'],'R_subject_files_unchanged':88,'R_index_empty':True,'R_status_unchanged':True,'protected_exact_unstaged':476,'H_HEAD':'255831890a6a446257916e8f9e2df039976a9456','H_clean':True,'inherited_GIT_overrides_removed':True,'GIT_OPTIONAL_LOCKS':0,'external_unique_paths_rehashed':len(unique),'reviewer_R_mutations':0,'reviewer_deletions':0,'cleanup_freed_bytes':0,'all_writer_outputs_confined_to':str(D),'parent_retains_exclusive_R_ownership':True})
print(json.dumps({'terminal':'PASS','external_inputs_rehashed':len(unique),'subject_files':88,'protected':476,'H_clean':True}))
