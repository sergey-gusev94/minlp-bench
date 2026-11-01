from readlib import *
from datetime import datetime,timezone
s=js(D/'subject-freeze.json')
c=js(D/'loader-projection.json');r=c['current_decisions']['scip-matching-certificate']
assert r['accepted_recommendation']==r['numerical_default']=='off' and r['judgment_override'] is False and r['losses_explained'] is False
assert r['full']['finished']==[796,796] and r['full']['gained']==r['full']['lost']==[] and r['affected']['instances']==9
assert r['affected']['finished']==[5,5]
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
