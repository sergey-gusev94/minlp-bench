from pathlib import Path
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=Path(__file__).parent;P=B/'report-ot02-jc04-combined-b883'
s=(P/'validate-current.py').read_text().replace("N=R/'report/data/ot02-jc04-followup-integration-b883';C=", "N=R/'report/data/ot02-jc04-side-count-correction-r2';O=R/'report/data/ot02-jc04-followup-integration-b883';C=")
s=s.replace("transport=j(N/'private-originals-transport.json')", "transport=j(O/'private-originals-transport.json')")
s=s.replace("app=j(N/'ROOT-application.json')", "app=j(O/'ROOT-application.json')")
s=s.replace(" p=R/x['path'];ok(p.stat().st_size==x['postimage']['bytes'] and sha(p)==x['postimage']['sha256'],'exact owner postimage '+x['path']);ok(p.read_bytes().startswith(old(x['path'])),'full published owner prefix '+x['path'])", " p=R/x['path'];q=N/'rejected-subject-preimages'/x['path'] if x['path']=='report/chapters/shared-scalar-graphs.tex' else p\n ok(q.stat().st_size==x['postimage']['bytes'] and sha(q)==x['postimage']['sha256'],'exact original owner postimage preserved '+x['path']);ok(p.read_bytes().startswith(old(x['path'])),'full published owner prefix '+x['path'])")
s=s.replace(" d=N/(role+'-private-controls')", " d=O/(role+'-private-controls')")
s=s.replace("for x in ['ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint.tex']:ok(R/", "for x in ['ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint-corrected.tex']:ok(R/")
s=s.replace("'ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint.tex']:ok('report/", "'ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint-corrected.tex']:ok('report/")
marker="log=(R/'report/main.log').read_text();"
assert s.count(marker)==1
extra="""# Original author bytes remain archival; exactly one attribution changes in active copy.
a=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex').read_text();b=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex').read_text()
left='Forty-one upper fixed slacks remain negative;'
right=('Forty-one fixed slacks remain negative: 12 in the lower A family and 29 in the upper B family. '
       'All 12 lower negatives are weak, subthreshold residuals at the saved floating LP query; the upper negatives comprise 24 significant and five weak represented rows. '
       'These signs do not establish an exact feasible-point violation or 41 significant cuts;')
ok(a.count(left)==1 and a.replace(left,right)==b,'one exact attribution replacement')
ok(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex' not in graph,'uncorrected original is archival only')
ok(not any(left in p.read_text() for p in graph),'false upper-only claim absent from active source')
cor=j(N/'ROOT-correction.json');ok(not any(cor[k] for k in ['source_native_canonical_data_changed','official_DATA_acceptance','ROOT_performance_judgment','code_release','actual_report_integration_reviewed','publication','merge','baseline_tag_default_change']),'correction grants no new authority')
ok(sha(O/'publication-inputs.json')==cor['rejected_subject']['sha256'],'rejected subject manifest immutable')
recount=j(N/'side-slack-recount.json');ok((recount['lower_A_negative'],recount['upper_B_negative'],recount['total_negative'],recount['upper_significant'],recount['upper_weak'])==(12,29,41,24,5),'exact recount and significance split')
for x in cor['preimages']:ok(sha(R/x['path'])==x['sha256'],'rejected subject exact preimage '+x['original'])
for x in j(N/'rejected-reviews-transport.json')['files']:ok(sha(R/x['path'])==x['sha256'],'complete failed review byte preservation '+x['review']+'/'+x['path'])
"""
s=s.replace(marker,extra+'\n'+marker,1)
(D/'validate-current.py').write_text(s)
s=(P/'check-staged.py').read_text();(D/'check-staged.py').write_text(s)
print('Prepared adapted validation and staged checker; no original tool overwritten.')
