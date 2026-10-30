"""ROOT-owned factual report correction. Preserve the rejected subject verbatim."""
from pathlib import Path
import hashlib,json,shutil,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent
O=R/'report/data/ot02-jc04-followup-integration-b883';N=R/'report/data/ot02-jc04-side-count-correction-r2'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
j=lambda p:json.loads(p.read_bytes())
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
assert sha(O/'publication-inputs.json')=='ceb0965e51466c1c889eea81cedfc237deb34ef39e501eb9be8b13c455054362'
assert not N.exists();N.mkdir(parents=True)
oldleaf=R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex';assert sha(oldleaf)=='d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64'
paths=['report/chapters/shared-scalar-graphs.tex','report/chapters/evidence/current-work-remaining.tex','report/README.md','report/main.pdf']
preimages=[]
for name in paths:
 p=R/name;q=N/'rejected-subject-preimages'/name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);preimages.append({'original':name,'path':q.relative_to(R).as_posix(),'sha256':sha(q),'bytes':q.stat().st_size})
newleaf=R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex'
a='Forty-one upper fixed slacks remain negative;'
b=('Forty-one fixed slacks remain negative: 12 in the lower A family and 29 in the upper B family. '
   'All 12 lower negatives are weak, subthreshold residuals at the saved floating LP query; the upper negatives comprise 24 significant and five weak represented rows. '
   'These signs do not establish an exact feasible-point violation or 41 significant cuts;')
s=oldleaf.read_text();assert s.count(a)==1;newleaf.write_text(s.replace(a,b))
p=R/'report/chapters/shared-scalar-graphs.tex';s=p.read_text()
a='The exact new author\nbody follows'
if a in s:s=s.replace(a,'The publication copy of the new author\nbody, corrected by ROOT as described below, follows',1)
else:
 a='The exact new author\n';assert a in s;s=s.replace(a,'The corrected publication copy of the new author\n',1)
a='\\input{chapters/evidence/jc04-authentic-post-fixed-checkpoint}';assert s.count(a)==1
s=s.replace(a,'\\input{chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected}',1)
marker='\\begingroup\n\\small\n\\setlength{\\emergencystretch}{4em}\n\\raggedright\n% Keep the one short author table together without changing its body.'
assert s.count(marker)==1
erratum=r'''\paragraph{ROOT correction of side counts (A-01).}
The rejected whole-report subject attributed all 41 negative fixed slacks to
upper rows. The exact split is 12 lower A and 29 upper B slacks. All 12 lower
negatives are weak, subthreshold residuals at the floating LP query; the upper
set contains 24 significant and five weak represented rows. ROOT independently
recomputed all 156 fixed slacks from each of the two unchanged native streams.
The corrected publication copy below changes that one attribution. The original
author body, its sealed reports and the rejected report subject remain recoverable
unchanged; this erratum also corrects their earlier upper-only descriptions.
The 13 same-triple significant centered directions, full-family implication
\path{UNKNOWN_NOT_SOLVED}, native centered deferral and existing 8cb OFF
judgment are unchanged. No native solve, source or canonical data changed.
The recount and exact correction history are retained under
\path{data/ot02-jc04-side-count-correction-r2/}.

'''
s=s.replace(marker,erratum+marker,1);p.write_text(s)
p=R/'report/chapters/evidence/current-work-remaining.tex';s=p.read_text();a='data/ot02-jc04-followup-integration-b883/work-remaining.json';assert s.count(a)==1;p.write_text(s.replace(a,'data/ot02-jc04-side-count-correction-r2/work-remaining.json'))
p=R/'report/README.md';s=p.read_text();a='[combined plan](data/ot02-jc04-followup-integration-b883/work-remaining.json)';assert s.count(a)==1;s=s.replace(a,'[current plan](data/ot02-jc04-side-count-correction-r2/work-remaining.json)')
marker='[Budget-star support](chapters/budget-star-support.tex)';assert s.count(marker)==1
note=('The [ROOT side-count correction](data/ot02-jc04-side-count-correction-r2/ROOT-correction.json) '
      'preserves the rejected report and original JC04 author body. The corrected '
      'publication copy reports 12 lower and 29 upper negative fixed slacks, '
      'including weak floating-query residuals. It changes no solver result or '
      'recommendation. The corrected actual report still requires two new full-scope reviews.\n\n')
s=s.replace(marker,note+marker,1);p.write_text(s)
plan=j(O/'work-remaining.json');plan['JC04_side_count_correction']={'finding':'A-01','lower_A_negative':12,'upper_B_negative':29,'total_negative':41,'lower_weak':12,'upper_significant':24,'upper_weak':5,'no_new_measurement_or_source_change':True}
f=next(f for f in plan['families'] if f['family']=='JC04');f.setdefault('report_followups',[]).append({'path':newleaf.relative_to(R).as_posix(),'sha256':sha(newleaf),'role':'ROOT-corrected active publication copy; original author leaf remains immutable historical evidence'})
dump(N/'work-remaining.json',plan)
for name in ['recount.py','recount.log','side-slack-recount.json','old-b2-cancellation.json','apply-correction.py']:
 shutil.copyfile(D/name,N/name)
reviewfiles=[]
for role in ['a','b']:
 src=B/'final-actual-reviews-ot02-jc04-b883'/role;receipt=j(src/'receipt.json');assert receipt['verdict']=='FAIL' and not receipt['full_scope']
 for p in sorted(src.rglob('*')):
  if not p.is_file():continue
  q=N/'rejected-reviews'/role/p.relative_to(src);q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);reviewfiles.append({'review':role,'original':str(p),'path':q.relative_to(R).as_posix(),'bytes':q.stat().st_size,'sha256':sha(q)})
dump(N/'rejected-reviews-transport.json',{'scope':'Both complete failed R1 output packets; neither is a full-scope PASS. Superseded B2 cancellation is separately retained and supplies no vote.','files':reviewfiles})
out={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'kind':'ROOT_FACTUAL_REPORT_CORRECTION','finding':'A-01','status':'CORRECTED_PENDING_TWO_NEW_FULL_SCOPE_WHOLE_ACTUAL_REVIEWS','rejected_subject':{'path':(O/'publication-inputs.json').relative_to(R).as_posix(),'sha256':sha(O/'publication-inputs.json')},'preimages':preimages,'original_author_leaf':{'path':oldleaf.relative_to(R).as_posix(),'sha256':sha(oldleaf)},'active_corrected_leaf':{'path':newleaf.relative_to(R).as_posix(),'sha256':sha(newleaf)},'changed_claim':'41 total negative fixed slacks: 12 lower A (all weak), 29 upper B (24 significant, five weak).','recount':'side-slack-recount.json','all_5625_original_private_files_preserved':True,'source_native_canonical_data_changed':False,'new_theory_topic_port_or_measurement':False,'official_DATA_acceptance':False,'ROOT_performance_judgment':False,'code_release':False,'actual_report_integration_reviewed':False,'publication':False,'merge':False,'baseline_tag_default_change':False}
dump(N/'ROOT-correction.json',out)
(N/'README.md').write_text('ROOT corrects finding A-01 in the active publication copy: 41 negative fixed slacks comprise 12 lower A and 29 upper B slacks. All lower residuals are weak at the floating query; the upper split is 24 significant and five weak. This is a report correction, with no source, native run, canonical-data, recommendation or admission change.\n\nThe original sealed author leaf and every private-proposal original remain unchanged. The active corrected leaf differs by one sentence attribution only. The owner chapter carries an explicit erratum. Rejected-subject preimages and both complete failed reviews are preserved, with no verdict transfer. The rejected subject remains an immutable dated record; use the new publication-inputs.json when frozen. Both fresh complete whole-actual reviews and ROOT publication remain required. The canceled old-subject B2 is not a vote.\n\nThe earlier combined custody namespace still preserves the original private proposals and recovery tools. Its original owner-postimage and publication-subject identities describe the rejected state. ROOT-correction.json and the new superseded-subject recovery map distinguish those bytes from the corrected current source. Saved scientific/native programs are not custody tools. No official OT02 DATA, performance/admission judgment or new code release is granted here.\n')
owned=set(j(B/'report-ot02-jc04-combined-b883/publication-paths.json'))
owned.add(newleaf.relative_to(R).as_posix());owned.update(p.relative_to(R).as_posix() for p in N.rglob('*') if p.is_file());dump(D/'publication-paths.json',sorted(owned))
assert sha(oldleaf)==out['original_author_leaf']['sha256'];assert sha(O/'publication-inputs.json')==out['rejected_subject']['sha256']
print(json.dumps({'status':out['status'],'new_active_leaf':str(newleaf),'preserved_review_files':len(reviewfiles),'preserved_preimages':len(preimages),'owned_paths':len(owned)},indent=2))
