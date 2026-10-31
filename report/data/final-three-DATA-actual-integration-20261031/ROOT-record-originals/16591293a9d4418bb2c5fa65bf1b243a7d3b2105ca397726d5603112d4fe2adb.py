from pathlib import Path
import json,hashlib,copy,datetime,re,shutil
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031');B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
P=O/'render/component-v1';data=O/'proposal/report/data/final-three-jc10-dc05-dc09-20261031'
page_notes=[
'JC10 wrapper: checkpoint, holds, no authority upgrade and history limits legible; body begins.',
'JC10 alternatives 1–4: wrapped source identifiers and all counts visible.',
'JC10 alternative 5 and definitions: full quartic restrictions, transport quantities and tag (1).',
'JC10 matrix projection and affine certificates: matrix glyphs, signs and tags (2)–(4) legible.',
'JC10 loss, scalar staircase and membership: zero masses, finite-dual proof and tags (5)–(6).',
'JC10 export and full constructed original model: tags (7)–(8), exact gap and baseline limits.',
'JC10 separate solver gates, ownership and first improvement dispositions.',
'JC10 remaining improvements, complete evidence and historical retention qualification.',
'DC05 wrapper: history losses, no generated values and closed native gates; body begins.',
'DC05 original model: full product, equality charts, original cone/row and curvature premises.',
'DC05 query and separate SOC/LMI: literal formula (1), KKT constants and strict centers.',
'DC05 LMI proof and inexact acceleration: literal relations (2)–(4), no line clipping.',
'DC05 restart, convex residual conversion and independent per-block ridge budgets; (5)–(6).',
'DC05 mode locality, expanded bag DP, every query/bit/replay cost and original-point export.',
'DC05 independent Discopt/SCIP source/consumer/payoff evidence; improvement dispositions.',
'DC05 retention disclosure and complete original model-map appendage begins.',
'DC05 complete model-map remainder, omitted OSiL defaults, all generated-value limits and exact bounded results.',
'DC09 wrapper: wrong-prefix negative, missing history, failed PDF and all separate flow contracts.',
'DC09 source limits and exact directed model: binary openings, real flows and literal complete parse.',
'DC09 signed messages, fixed-layout motif projection and common-minimum lower alphabets.',
'DC09 residue/path recurrences and full/FREE tables: signed terms and phase symbols legible.',
'DC09 fixed-gate TU scale, affordable-minimum inverse, reserve, every-probe lower and final ratio.',
'DC09 paid complexity and separate zero-minimum/zero-balance compact-motif regime; inventory map begins.',
'DC09 exact original inventory map, both hardness boundaries and stronger exact baselines.',
'DC09 independent source/consumer/payoff gates and original versus transformed acceptance.',
'DC09 owner/invalidation, exact export/refusal and all bounded evidence/improvement dispositions.',
'DC09 final dispositions, specialization scope, closed native gates and ROOT handoff.',
'Following chapter 83: ordinary references, explicit body hyperlinks, section/equation 83.1 restored.',
'Appendix A: section and equation A.1 restored; no body counter/helper leakage observed.'
]
pages=(P/'component-layout.txt').read_text().split('\f');assert len(pages)==30 and not pages[-1].strip()
log=(P/'component.log').read_text();assert 'Overfull' not in log and 'Warning' not in log and 'Missing character' not in log
records=[]
for i,note in enumerate(page_notes,1):
 img=P/('page-'+str(i).zfill(2)+'.png');t=pages[i-1]
 (P/('page-'+str(i).zfill(2)+'.txt')).write_text(t)
 records.append({'page':i,'text_sha256':hashlib.sha256(t.encode()).hexdigest(),'image_sha256':sha(img),'personally_text_read':True,'personally_image_viewed':True,'note':note,'required_layout_finding':False})
readback={'status':'PASS_COMPONENT_PRESENTATION_ONLY','scope':'All private component pages; existing mathematical votes reused; actual integrated report review remains false','PDF_sha256':sha(P/'component.pdf'),'preamble_origin':'current report/main.tex bytes before begin-document; exact current preamble/ot05-calibration.tex','preamble_sha256':hashlib.sha256((R/'report/main.tex').read_text().split('\\begin{document}',1)[0].encode()).hexdigest(),'pages':records,'overfull_boxes':0,'missing_glyph_warnings':0,'reference_or_duplicate_destination_warnings':0,'following_chapter_section_equation':'83 / 83.1 / 83.1','appendix_section_equation':'A / A.1 / A.1','body_changes':False,'actual_report_integration_reviewed':False,'new_mathematical_SOURCE_DATA_native_speed_vote':False,'preparation_loss_disclosed':'incidents.md'}
dump(O/'validation/component-readback.json',readback)
# Reused votes with full portable custody locators, no new proof vote.
families={
'jc10':{'packet':'selected-conic-common-law-hulls','body_sha256':'846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49','reviews':['reviews/math/review.md','reviews/contract/review.md'],'receipts':['reviews/math/verdict.json','reviews/contract/review-verification.json'],'candidate':'review-target.json','saved_results':'checks/results.json','source_evidence':'originals/index.json','stage':'infrastructure','assessment':'Compressed quadratic contact transport has the same projection as full pair-disaggregated perspectives. The zero-inclusive scalar staircase supplies exact optimal transport potentials without an auxiliary LP under the stated scalar premises. Constructed gap 3/23 is strength, not speed. Four other targets remain conditional within-family alternatives. Compare existing coupled perspectives, JC02/JC03/JC04/IM02 and default convex mechanisms before any new native port.'},
'dc05':{'packet':'certified-local-response-tables','body_sha256':'2aa82d12c780f6f16c77636c3c0ba65be24b54ff6d8d4fc42980769baf9b717b','reviews':['reviews/A/review.md','reviews/B/review.md'],'receipts':['reviews/A/final-binding.json','reviews/B/final-binding.json'],'candidate':'content-manifest.json','saved_results':'results.json','source_evidence':'inputs/source-index.json','model_map':['model-map.md','model-map.json'],'stage':'conditional','assessment':'Original-feasible responses and whole-original-domain lower tables retain complete equality charts, physical metrics, strict centers, all-mode curvature/conditioning and independent block schedules. Affine/SOC/LMI engines have separate premises. Pay every query, QP, repair, response radius, rational bit, output, DP and replay cost. Prefer direct convex/QP/LP solves and simple original-point-checked reuse; small direct examples and ungenerated random realizations do not qualify native payoff.'},
'dc09':{'packet':'fixed-charge-flow-approximation-compiler','body_sha256':'fce2e6e81e47bc568746a1355a079693d09edf3070c51670d197b52ab862b396','reviews':['reviews/A/review.md','reviews/B/review.md'],'receipts':['reviews/A/review.json','reviews/B/review.json'],'candidate':'candidate-manifest.json','saved_results':'results/exact-results.json','source_evidence':'results/source-evidence.json','model_map':['inputs/models.json'],'stage':'conditional','assessment':'Actual directed TTSP intervals retain exact binary openings, real original flows/conservation, mixed zero/common minima, signed balances and paid residue/path alphabets. General motifs have exact fixed-layout recovery; compact motif FPTAS here requires zero minima and zero internal balances. Numerical accuracy and parameter-dependent exponents/hardness boundaries remain. Minimum-lot inventory is one mapped specialization. Strong exact path/min-cost-flow/lot-sizing/MILP/decomposition baselines precede a native port.'}}
index=json.loads((O/'custody/index.json').read_text());mapped={(e['root'],e['path']):e for e in index['entries']}
def locator(root,path):
 e=mapped[root,path];return {'index':'custody/index.json','root':root,'path':path,'sha256':e['sha256'],'bytes':e['bytes']}
evidence={}
for f,x in families.items():
 subjects=['development.md','report-ready.tex',x['candidate'],x['saved_results'],x['source_evidence']]+x['reviews']+x['receipts']+x.get('model_map',[])
 evidence[f]={'body_sha256':x['body_sha256'],'complete_packet_root':'packet-'+f,'complete_intake_root':'intake-'+f,'subjects':[locator('packet-'+f,p) for p in subjects],'intake_receipt':locator('intake-'+f,'receipt.json'),'intake_limits':locator('intake-'+f,'integration-limits.md'),'ready_for_code':False,'native_speed_established':False,'native_ports':{'discopt':'DEFERRED','scip':'DEFERRED'},'actual_report_integration_reviewed':False}
dump(data/'evidence-navigation.json',evidence)
# Only three UNAPPLIED replacements against the actual current families[] rows.
wpath=R/'report/data/four-family-correction-actual-integration-20261031/work-remaining.json';work=json.loads(wpath.read_text());replacements=[]
for f,x in families.items():
 positions=[i for i,row in enumerate(work['families']) if row['family']==f.upper()];assert len(positions)==1;i=positions[0];old=work['families'][i];new=copy.deepcopy(old)
 new.update(full_report_theory_packet=True,ports={'discopt':'reviewed_family_without_accepted_measurement','scip':'reviewed_family_without_accepted_measurement'},chapter='report/chapters/'+f+'-final-evidence.tex',report_leaf={'path':'report/chapters/evidence/'+f+'-complete-body.tex','sha256':x['body_sha256']},evidence='report/data/final-three-jc10-dc05-dc09-20261031/',ready_for_code=False,native_speed_established=False,source_cost_dispositions={'discopt':'DEFERRED','scip':'DEFERRED'},stage=x['stage'],effort_first_solver='XL',assessment=x['assessment'],report_integration_pending=True)
 replacements.append({'status':'UNAPPLIED_GUIDANCE_REQUIRES_ROOT_COMPOSITION','family':f.upper(),'array_index':i,'selector':{'family':f.upper()},'expected_current_row':old,'proposed_row_if_ROOT_adopts':new,'pending_flag_semantics':'Capture-time proposal flag; only ROOT actual gate can record adoption.'})
dump(data/'family-row-replacements-UNAPPLIED.json',{'status':'UNAPPLIED','target_current_snapshot':'report/data/four-family-correction-actual-integration-20261031/work-remaining.json','expected_snapshot_sha256':sha(wpath),'target_array':'families','old_candidate_registry_not_targeted':True,'replacements':replacements,'other_42_records_and_order_unchanged':True,'global_counts_or_decisions_mutated':False})
conditional={'only_if_all_three_ROOT_adopted':True,'inventory_families':45,'completed_report_theory_packets':45,'remaining_family_theory_source_packets':0,'conditional_first_port_slots':90,'accepted_measured_ports':7,'qualified_investigations':0,'other_reviewed_slots':83,'unreviewed_slots':0,'discopt':[4,0,41,0],'scip':[3,0,42,0],'meaning':'Conditional slots, not ready PRs, duration or speed forecast. Seven admissions unchanged. ROOT composes actual counts.'}
dump(data/'conditional-count-guidance.json',conditional)
# Payloads eligible for report data; outer controls remain separate and acyclic.
for name,src in [('body-bindings.json',O/'controls/body-bindings.json'),('checkpoint-preflight.json',O/'controls/preflight.json'),('component-readback.json',O/'validation/component-readback.json'),('reconstruction-receipt.json',O/'validation/reconstruction.json')]:shutil.copyfile(src,data/name)
(data/'CUSTODY.md').write_text('''All complete surviving packets, intakes, original tasks and selected ROOT/current-report/protected input bytes are losslessly indexed under custody/index.json. Each regular entry lists full SHA256 and ordered content-addressed part locators. Empty files have no parts. Paths are relative to named reconstruction roots; original absolute paths are metadata. Complete source/notes/model originals, prior candidates, failed PDFs, exact check results and both final reviews with all surviving preparation are included. No archived payload is to be run or imported. Source identities authenticate frozen bytes, not current native admission. See evidence-navigation.json for principal subjects.

The fresh metadata-only reconstruction validates all indexed bytes and supplied metadata and exact closure. It is not scientific replay. Modes, nanosecond mtimes, paths/types, symlink targets and known aliases are the supplied fields. No uid/gid/ACL/original-inode or unknown-alias promise is made. Historical missing originals remain missing. The custody index excludes its enclosing controls; output-manifest.json then SEAL.json authenticate them in that order.
''')
main=R/'report/main.tex';insert=''.join('\\include{chapters/'+f+'-final-evidence}\n' for f in families)+'\n'
assert main.read_text().count('\\appendix\n')==1
patch='--- a/report/main.tex\n+++ b/report/main.tex\n@@ -99,6 +99,10 @@\n \\include{chapters/dc07-certified-scenario-grouping-completion}\n \\include{chapters/scip-correction-results-41167673425}\n \n'+''.join('+'+x+'\n' for x in insert.rstrip('\n').splitlines())+'+\n \\appendix\n \\include{chapters/coverage-appendix}\n \\include{chapters/baseline-correctness}\n'
# Give exact insertion rather than a line-number-dependent executable patch.
(O/'proposal/includes-before-appendix.tex').write_text(insert)
(O/'proposal/main-includes-UNAPPLIED.patch').write_text(patch)
ops=[]
for p in sorted((O/'proposal/report').rglob('*')):
 if p.is_file():ops.append({'operation':'add_new_file_only','source':str(p.relative_to(O)),'target':str(p.relative_to(O/'proposal')),'bytes':p.stat().st_size,'sha256':sha(p),'require_target_absent':True})
for p in sorted((O/'custody').rglob('*')):
 if p.is_file():ops.append({'operation':'add_new_file_only','source':str(p.relative_to(O)),'target':'report/data/final-three-jc10-dc05-dc09-20261031/'+str(p.relative_to(O)),'bytes':p.stat().st_size,'sha256':sha(p),'require_target_absent':True})
pre=json.loads((O/'controls/preflight.json').read_text())
app={'status':'UNAPPLIED_PRIVATE_PROPOSAL_REQUIRES_EXPLICIT_ROOT_COMPOSITION','expected_HEAD':pre['HEAD'],'stale_guards':pre['bindings'],'expected_main_tex_sha256':sha(main),'source_bindings_sha256':pre['actual_source_binding_sha256'],'reject_automatic_stale_application':True,'operations':ops,'main_edit':{'target':'report/main.tex','unique_anchor':'\\appendix\n','operation':'insert_exact_bytes_immediately_before_anchor','source':'proposal/includes-before-appendix.tex','sha256':sha(O/'proposal/includes-before-appendix.tex'),'exact_existing_includes_preserved':True},'family_rows_guidance':'report/data/final-three-jc10-dc05-dc09-20261031/family-row-replacements-UNAPPLIED.json','no_global_summary_or_decision_write':True,'ROOT_owns_actual_counts_application_build_changed_affected_review_publication':True,'ready_for_code':False,'actual_report_integration_reviewed':False,'SCIP_official_DATA_accepted':False,'both_feature_holds':True}
assert len({x['target'] for x in ops})==len(ops)
for x in ops:assert not (R/x['target']).exists(),x['target']
dump(O/'application-UNAPPLIED.json',app)
print(json.dumps({'proposed_new_files':len(ops),'component_pages':29,'row_replacements':3,'status':'UNAPPLIED','custody_files':len([e for e in index['entries'] if e['type']=='file'])}))
