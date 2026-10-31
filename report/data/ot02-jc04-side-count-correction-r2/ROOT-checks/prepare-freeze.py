from pathlib import Path
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=Path(__file__).parent;P=B/'report-ot02-jc04-combined-b883'
s=(P/'freeze.py').read_text()
s=s.replace("N=R/'report/data/ot02-jc04-followup-integration-b883'", "N=R/'report/data/ot02-jc04-side-count-correction-r2';O=R/'report/data/ot02-jc04-followup-integration-b883'")
s=s.replace("A=B/'ot02-jc04-combined-actual-readback'", "A=B/'jc04-side-correction-targeted-readback-r2'")
s=s.replace("['application.log','context-update.log','full-build-r1.log','topic-report-check.json','topic-report-check.log','current-validation.json','current-validation.log','compiler-inputs.json','validate-current.py','check-staged.py','freeze.py','WHOLE-actual-review-task.txt','review-brief-initial-write-failure.txt']", "['application.log','full-build-r2.log','topic-report-check.log','current-validation.json','current-validation.log','compiler-inputs.json','validate-current.py','check-staged.py','freeze.py','WHOLE-actual-review-task.txt','prepare-validation.py','preserve-rejected-subject.py','rejected-subject-recovery.log','prepare-freeze.py','actual-locations.json','page-text-diff.json','pdf-tool-initial-failure.txt']")
s=s.replace("'scope':'Complete preliminary actual readback outputs and failure/correction history; not either final whole-actual vote.'", "'scope':'Complete new targeted actual correction readback; not either final whole-actual vote. The earlier full87page R1 readback remains immutable history.'")
s=s.replace("'transport_path':(N/'private-originals-transport.json').relative_to(R).as_posix(),'transport_sha256':sha(N/'private-originals-transport.json')", "'transport_path':(O/'private-originals-transport.json').relative_to(R).as_posix(),'transport_sha256':sha(O/'private-originals-transport.json')")
s=s.replace("'other_fixed_gaps':41,", "'other_fixed_gaps':41,'negative_fixed_slacks_lower_A':12,'negative_fixed_slacks_upper_B':29,'lower_weak_residuals':12,'upper_significant':24,'upper_weak':5,")
s=s.replace("'scope':'Exact complete actual combined report for TWO NEW", "'scope':'Corrected R2 exact complete actual combined report. A-01 fixes41total=12lowerA+29upperB with all lower weak; original author/rejected subject/failed reviews preserved. For TWO NEW")
s=s.replace("'Complete preliminary actual readback", "'Complete targeted actual readback")
# Include everything newly owned, including copied failed reviews, correction and recovery maps.
marker="oldstaged=set(git('diff'"
assert s.count(marker)==1
s=s.replace(marker,"owned.update(p.relative_to(R).as_posix() for p in N.rglob('*') if p.is_file())\n"+marker,1)
# Bind original rejected-subject preservation as evidence, without changing its old records.
marker="target=N/'publication-inputs.json';"
extra="manifest['correction']={'finding':'A-01','record':{'path':(N/'ROOT-correction.json').relative_to(R).as_posix(),'sha256':sha(N/'ROOT-correction.json')},'rejected_subject_recovery':{'path':(N/'superseded-subject-recovery.json').relative_to(R).as_posix(),'sha256':sha(N/'superseded-subject-recovery.json')},'failed_prior_votes_preserved':True,'old_B2_superseded_cancel_requested_no_vote':True,'all_source_native_canonical_and_accepted_decisions_unchanged':True}\n"
assert s.count(marker)==1;s=s.replace(marker,extra+marker,1)
s=s.replace("['PASS','PASS_ACTUAL_PDF_SOURCE_READBACK','PASS_TARGETED_ACTUAL_PDF_SOURCE_READBACK']", "['PASS_TARGETED_SCOPE']")
s=s.replace("and not v.get('required_findings',[])", "and all(x.get('status')=='PASS' for x in v.get('required_findings',[])) and not v.get('blocking_findings',[])")
s=s.replace("pdfref=v.get('actual_PDF',v.get('PDF',v.get('subject')))", "pdfref=v.get('actual_pdf',v.get('actual_PDF',v.get('PDF',v.get('subject'))))")
(D/'freeze.py').write_text(s)
# Read-only script syntax qualification only, no execution yet.
compile(s,str(D/'freeze.py'),'exec')
print('Prepared new-namespace R2 freeze; rejected subject remains immutable.')
