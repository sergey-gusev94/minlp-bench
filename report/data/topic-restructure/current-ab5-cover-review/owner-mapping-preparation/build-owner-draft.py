#!/usr/bin/env python3
"""Draft one saved corrected-source record outside the report worktree only."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, subprocess
C=Path('/home/sgusev/work/minlp-campaign')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=C/'topic-restructure/owner-integration-native-cover-ab5-off'
PARENT='e367f9a94bf77426a016c26c02293f74f1ffe07f'
EPOCH='scip-corrected-ab5d7f0d';TOPIC='finite-energy-cover';FEATURE='scip-'+TOPIC
RUN='40822562687';SELF='40779254550';CONTROL='40817702688'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
D='report/data/'+EPOCH+'/'+FEATURE+'/local/decision-evidence'
inputs={};proposed_copies={}
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]=sha(b);return json.loads(b)
def old(path):
 b=subprocess.check_output(['git','show',PARENT+':'+path],cwd=W)
 inputs['git:'+PARENT+':'+path]=sha(b)
 return b
def write(name,obj): (O/name).write_text(json.dumps(obj,indent=2)+'\n')
def pointer(p):
 p=Path(p);return {'path':str(p),'sha256':sha(p.read_bytes())}
def portable(ref,alias):
 target=D+'/'+alias
 proposed_copies[target]={'source':ref['path'],'sha256':ref['sha256'],'status':'Proposed owner-copy destination; this task did not write it.'}
 return target
def pref(ref,alias): return {'path':portable(ref,alias),'sha256':ref['sha256']}
cp=C/TOPIC/EPOCH/('decision-delegated-final-'+RUN+'-v1.json')
ap=C/'campaign-adjudication'/(FEATURE+'-'+EPOCH+'-'+RUN)/'accepted-final-packet-v1.json'
d=read(cp);a=read(ap)
assert inputs[str(cp)]=='7a85addcdf6cdcc8fd00d100145311e6e953a97d5dc92142daafc28b552e0632'
assert inputs[str(ap)]=='fc082b3743c2c4f858f32bde1ad2cf6f6414ce49f4f2bcac335de510be45ecb0'
assert a['accepted_recommendation']==d['recommendation']=='off'
assert a['candidate']==d['candidate']=='ac66093de8a602f8b10c4b92c9cb5a937a3c06a2'
assert a['baseline']==d['baseline']==AB5
assert a['used_runs']==[40822562687,40779254550,40817702688]
assert d['original_cohort']['selector']['count']==2
assert d['original_cohort']['selector']['names']==['ball_mk2_10','ball_mk2_30']
q=d['paired_limit_quality'];Q=read(d['complete_DATA']['quality']['path'])
assert inputs[d['complete_DATA']['quality']['path']]==d['complete_DATA']['quality']['sha256']
p=d['actual_current_process_evidence']
assert p['initial_mechanical_result']=='PASS with empty findings'
assert p['current_kill_counts']==[5,5] and p['current_new_kill_names']==[]
assert p['unmatched_retained_startup_frames']==[]
reason=(
 'Keep exact ac66 corrected-AB5 finite-energy-cover OFF, agreeing with the numerical default. '
 'Both original targets, ball_mk2_10 and ball_mk2_30, reduce one node to zero while retaining objective/bound 0 and rounded time 0.03 seconds. Preserve these individual structural benefits, not a measured timing gain; the valid two-case and common-two ratios are 1. '
 'Full finished count falls 798 to 795 with no gains. Pedigree_ex485 is an unexplained clear proof loss: BASE wall 53.43337897094898 seconds is below 55, while feature CAND returns a normal time limit at 60.12481708498672 seconds with 1,190 nodes and open bound -22177.7891944129, retaining incumbent -21931.57. '
 'Current unchanged-source control1 solves pedigree at 57.26 rounded seconds and 1,205 nodes; it does not reproduce this clear loss. Pinned original size excludes direct heavy cover capture, but that neither measures pre-cap or copied costs nor explains or waives the loss. '
 'Blend480 and fo8 remain separate actual borderline losses. Full ratio 1.0143639217964362 exceeds 1.01 and common-795 ratio 1.0397080046654208 deteriorates. '
 'Retain all four actual elapsed costs above five seconds and all 301 adverse paired-limit cases (31 worse incumbents, 283 weaker bounds, 13 overlaps; 314 adverse directions), all outside the original two. All three full mean gaps worsen; the two targets have no paired-limit rows, so their paired-limit means are null. Optmass and polygon100 improvements remain descriptive positives. '
 'Current process evidence starts PASS with empty findings: the same five known kill names remain individually reviewed, there are no new kills or unmatched retained startup frames, and both 25k and 70k return normally. This is bounded saved-record consistency, not a global safety claim or a waiver from matching counts. Do not transfer another feature\'s UNRESOLVED or new-25k state. '
 'Own AB5 self 40779254550 supplies the sole cached BASE and matching two-case/full noise; control1 is descriptive and no control2 outcome is assumed. '
 'The complete exact cover and finite exactly round-tripped attainer require original/current polynomial and objective-order equivalence plus BOTH original and current native point checks before submission or strong-dual fixing. No callback-free or main-only policy is imported. '
 'The held a86 witness-scope correction was unmeasured and demonstrated no wrong mathematical optimum/status. A static four-original-counter refusal opportunity has no demonstrated material cost saving, does not address the binary-rich pedigree loss and supports no source change or extra experiment. '
 'Preferred facts-v2 correct only 25 to 24 retained native-tail replays; primary/raw evidence already recorded 24. Original facts, metrics, quality and ROOT records remain immutable. No override is justified.'
)
meta=d['actual_run_metadata'];noise=d['current_source_bound_self_noise']
r={
 'feature':FEATURE,'solver':'scip','display_name':'Complete finite energy covers',
 'chapter_label':'ch:'+FEATURE,'chapter':'report/topics/'+TOPIC+'.tex',
 'source_epoch':EPOCH,'recommendation_status':'current corrected AB5',
 'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,
 'judgment_author':d['judgment_author'],
 'judgment_authority':'Accepted delegated final after complete saved DATA, independent numerical/source review and independent narrow judgment review.',
 'judgment_reason':reason,'merged':False,'branch_switch_default':'off',
 'baseline':d['baseline'],'candidate':d['candidate'],
 'candidate_options':{a['cand_opts'].split('=',1)[0]:a['cand_opts'].split('=',1)[1]},
 'run':RUN,'runs':[str(v) for v in a['used_runs']],'feature_runs':[RUN],
 'current_baseline_self_runs':[SELF],'used_run_roles':a['used_run_roles'],
 'full':d['full_result'],'affected':d['original_cohort']['metrics'],
 'self_comparison_full':noise['full'],'self_comparison_affected':noise['original_cohort'],
 'limits':q['summary'],'paired_limit_quality':q['summary'],
 'affected_aggregate_meaningful':True,
 'declared_cohort_role':'Retain original TWO ball_mk2_10/ball_mk2_30. Both remain solved with objective/bound 0 and rounded 0.03 seconds, while each drops from one node to zero. Timing/common ratios 1 are defined for this distinct two-case cohort and remain visible; present both individual structural benefits without a rounded timing-gain or material aggregate-benefit claim. Historical census is not corrected-source runtime activation or zero outside cost. No paired-limit rows fall in the two targets, so only their paired-limit gap means are null.',
 'artifacts':'report/data/'+EPOCH+'/'+FEATURE+'/'+RUN,
 'root_receipt':portable({'path':str(cp),'sha256':inputs[str(cp)]},cp.name),
 'root_receipt_sha256':inputs[str(cp)],
 'accepted_packet':portable({'path':str(ap),'sha256':inputs[str(ap)]},ap.name),
 'accepted_packet_sha256':inputs[str(ap)],
 'execution_profile':{k:meta[k] for k in ('bench_commit','workers','cpus','results_recipe')},
 'base_reused_from':meta['base_reused_from'],
 'raw_review':portable(a['packet']['full_raw'],'author-final-data-receipt.json'),
 'quality_evidence':portable(a['packet']['quality'],'root-paired-limit-quality-v1.json'),
 'adverse_retention':{
  'worse_incumbents':31,'weaker_bounds':283,'overlap':13,'directional_union':301,
  'directional_entries':314,'inside_original_cohort':0,'outside_original_cohort':301,
  'all_actual_wall_increases_over5_seconds':4,'strict_more_than2x_and_more_than5_seconds':0,
  'lost_parsed_incumbents':Q['incumbent_disappearances'],
  'gained_parsed_incumbents':Q['incumbent_appearances'],
  'lost_finite_bounds':Q['finite_bound_disappearances'],
  'all_adverse_names':[z['instance'] for z in Q['all_adverse_rows']],
  'complete_paired_limit_rows':{**pref(a['packet']['quality'],'root-paired-limit-quality-v1.json'),'rows':800,'with_reference':757},
  'complete_readable_tables':pref(a['packet']['all_adverse_rows'],'root-adverse-quality-v1.md'),
  'scope':'All 800 paired limits, 314 adverse directions and 301 adverse cases remain primary. All adverse cases lie outside the original two; that supplies no causal exemption. All three full mean gaps worsen; the two-case paired-limit means are null because no such rows exist. Parsed paired-limit availability is unchanged, separately from the three solved-to-limit losses. Optmass and polygon100 are descriptive positives, not causal or original-point proofs.'
 },
 'prior_measured_source_record_retained':True,
 'completed_control1_context':d['completed_control1'],
 'default_gate_assessment':d['fixed_protocol_application'],
 'loss_assessment':{
  'actual_losses':d['full_result']['lost'],'all_outside_original_cohort':True,
  'clear_losses':['pedigree_ex485'],'borderline_losses':['blend480','fo8'],
  'clear_loss_not_reproduced_by_current_control':True,
  'all_finish_flip_rows':d['all_actual_finish_flips'],
  'clear_loss_investigation':d['clear_loss_investigation'],
  'scope':'The clear pedigree loss remains unexplained. Current control solves it; original size refusal does not measure pre-cap/copied costs, establish inactivity or waive it. Old-source/profile Lee-loss context is separate.'
 },
 'actual_current_process_evidence':d['actual_current_process_evidence'],
 'publication_authority':d['mathematics_and_expected_speedup'],
 'bounded_source_investigation':d['bounded_source_investigation'],
 'preferred_facts':pref(a['packet']['preferred_facts'],'facts-v2.md'),
 'facts_prose_correction':pref(a['packet']['facts_prose_correction'],'facts-prose-correction-v2.json'),
 'facts_correction_scope':d['facts_correction_scope'],
}
write('master-record-draft.json',r)
fields=['date','solver','kind','name','pr','commit','baseline','runs','outcome','chapter','note']
row={
 'date':a['accepted_utc'][:10],'solver':'scip','kind':'feature','name':TOPIC,'pr':a['pr'],
 'commit':r['candidate'],'baseline':AB5,'runs':' '.join(r['runs']),'outcome':'off',
 'chapter':r['chapter'].removeprefix('report/'),
 'note':'Current AB5 finite-energy-cover OFF agrees with default; prior source record remains immutable. Both ball targets retain 0.03s/zero objective-bound and improve 1 to 0 nodes: structural benefit, no timing gain. Full 798 to 795 has no gains; clear pedigree proof loss is not reproduced by current control, with two separate borderline losses. Retain four elapsed costs, 314 adverse directions/301 quality cases and two scalar positives. Current process audit is initial PASS/empty findings, same five known kills, no new kill or unmatched frames; 25k/70k normal. Own original AND current native point checks precede submission/fix; no callback-free or main-only import. Preferred facts-v2 corrects only 25 to 24 retained tail replays. Static four-counter work opportunity has no established material gain or rerun. Own self 40779254550/noise, descriptive control1/no control2; PR12 open, unmerged/default off.'
}
with (O/'ledger-row-draft.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerow(row)
base=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
ledger=list(csv.DictReader(io.StringIO(old('report/decisions.csv').decode())))
tm=json.loads(old('report/data/campaign-execution/topic-map.json'))
assert len(base)==51 and len(ledger)==59
prior=[z for z in base if z['feature']==FEATURE]
assert len(prior)==1 and prior[0]['candidate']=='ca411b9e6de604987a26d475722998e64a11ca29' and prior[0]['run']=='40590313958'
mainids={f['id'] for t in tm['topics'] if t.get('document')=='main' for f in t['features']}
combined=base+[r];latest_raw={z['feature']:z for z in combined};latest={k:v for k,v in latest_raw.items() if k in mainids}
counts={k:sum(z['accepted_recommendation']==k for z in latest.values()) for k in ('on','off')}
assert (len(combined),len(ledger)+1,len(latest),counts)==(52,60,42,{'on':13,'off':29})
ab5=[z for z in combined if z.get('source_epoch')==EPOCH]
assert len(ab5)==14 and sum(z['accepted_recommendation']=='on' for z in ab5)==4 and sum(z['accepted_recommendation']=='off' for z in ab5)==10
historical=[z for z in latest.values() if z['solver']=='scip' and z.get('source_epoch')!=EPOCH]
assert len(historical)==6 and sum(z['accepted_recommendation']=='on' for z in historical)==1 and sum(z['accepted_recommendation']=='off' for z in historical)==5
mapping={
 'scope':'External saved-record draft/mapping only. No report worktree edits, raw classification, statistical recalculation, implementation/math inspection, tests, solver runs, remote actions or decision changes.',
 'parent_commit':PARENT,'parent_master_records':51,'parent_ledger_rows':59,
 'after_append':{'master_records':52,'ledger_rows':60,'latest_main_document_features':42,'latest_main_on':13,'latest_main_off':29,'latest_before_document_filter':len(latest_raw),
  'main_document_filter':'Filter topic-map document==main membership: exclude archived functional-repair OFF; retain measured e304 aggregate OFF despite separate a61 performance pending.',
  'current_AB5_measured':{'count':14,'on':4,'off':10},
  'historical_source_native_topics_awaiting_current_AB5_repeat':{'count':6,'on':1,'off':5},
  'main_document_solver_counts':{'discopt':sum(z['solver']=='discopt' for z in latest.values()),'scip':sum(z['solver']=='scip' for z in latest.values())},
  'not_campaign_complete':'All 42 main features have measured advice; six native topics retain old-source advice pending AB5 repeats and the a61 revision comparison remains separate.'},
 'field_mapping':{
  'full':'canonical.full_result',
  'affected':'canonical.original_cohort.metrics: original TWO ball targets, both ratio/common ratio 1, individual structural 1-to-0 node reductions with identical rounded time/objective/bound',
  'self_comparison_full':'canonical.current_source_bound_self_noise.full',
  'self_comparison_affected':'canonical.current_source_bound_self_noise.original_cohort',
  'control':'canonical.completed_control1: descriptive; current control solves pedigree, so it does not reproduce the clear loss',
  'limits_and_paired_limit_quality':'canonical.paired_limit_quality.summary: full 800 paired limits',
  'affected_aggregate_meaningful':'true: the distinct two-case cohort has defined timing/common ratios 1. Keep them visible with the individual structural benefits and no rounded timing-gain/material-impact claim. The two-case paired-limit means alone are null.',
  'process':'canonical.actual_current_process_evidence: initial PASS with empty findings, same five known kills, no new kills or unmatched frames, normal 25k/70k. Never clone prior features UNRESOLVED/new25k risk.',
  'publication':'canonical.mathematics_and_expected_speedup.publication: original/current polynomial and objective-order equivalence, exactly finite round-tripped attainer, BOTH original and current native point checks before incumbent submission or strong-dual fixing. No callback-free/main-only policy import.',
  'opportunity':'canonical.bounded_source_investigation: safe original-four counter refusal observation is unimplemented, not a demonstrated material revision and not an explanation for cap-excluded binary-rich pedigree.',
  'facts':'canonical.preferred_facts/facts_prose_correction: preferred prose changes 25 to 24 native-tail replays only; primary/raw already recorded 24, old facts/M/Q/ROOT stay immutable.'},
 'measured_and_current_source':{'master_candidate':r['candidate'],'ledger_commit':r['candidate'],'source_map_candidate':r['candidate'],'master_run':RUN,'source_revision_performance_pending':False},
 'history':{'append_only':True,'prior_measured_source_record_retained':True,'old_candidate':prior[0]['candidate'],'old_run':prior[0]['run'],'old_baseline':prior[0]['baseline'],'old_outcome':prior[0]['accepted_recommendation'],'held_a86_role':a['used_run_roles']['held_a86'],'scope':'Preserve exact old master and ledger prefix. Old-source/profile/control evidence supplies no current clear-loss waiver or noise credit; held a86 was unmeasured and demonstrated no wrong optimum/status.'},
 'used_runs':[str(z) for z in a['used_runs']],'used_run_roles':a['used_run_roles'],
 'own_AB5_BASE_and_noise':{'self':SELF,'control1':CONTROL,'control_role':'Control is descriptive, cached BASE counts once, no fresh base/control2 outcome/historical-source noise or rescore.'},
 'publication_status':'Owner/coordinator handles final current advice publication receipts. This task did not inspect or assert final PR-body/registry completion; advice does not change source/default/merge state.',
 'proposed_portable_file_copies':proposed_copies,
 'owner_boundary':'Owner handles final portable paths, source/method header, publication receipts, inclusion/provenance, views and artifact indexes. Leave topic-map unchanged. Append one master object and only one CSV data row, retaining old records and omitting the draft CSV header.',
 'input_sha256':inputs,
}
write('owner-integration-mapping.json',mapping)
(O/'README.md').write_text('''Append the one object in `master-record-draft.json` and only the data row from `ledger-row-draft.csv`. Leave the prior native cover record and ledger row unchanged. Proposed portable paths are not claims that files were copied into the report.\n\nParent is e367f9a94bf77426a016c26c02293f74f1ffe07f. Current measured source is `ac66093de8a602f8b10c4b92c9cb5a937a3c06a2`, run 40822562687, corrected AB5. Use own self 40779254550 and descriptive control1 40817702688; no control2 result is used. OFF agrees with the numerical default.\n\nBoth original ball targets have objective/bound 0 and rounded 0.03 seconds, while nodes improve 1 to 0. Preserve individual structural benefit, not a timing gain. Two-case timing/common ratios 1 are defined and stay visible; they show no rounded timing gain or material aggregate benefit. Only the cohort's paired-limit means are null because both targets solve.\n\nPedigree_ex485 is a clear loss that current control solves, not a reproduced or waived loss. Preserve all three full proof losses, four elapsed costs, 314 adverse directions / 301 quality cases and the optmass/polygon100 positives. Current process audit is PASS with empty findings, the same five known kill names, no new kill or unmatched retained frame, and normal 25k/70k returns. Do not import another feature's UNRESOLVED/new-watchdog state; individual current kill reviews still have limits.\n\nOwn complete-cover attainment and BOTH original/current native point checks precede submission or any strong-dual fixing. Do not replace them with a callback-free or main-only policy. Held a86 was an unmeasured witness-scope correction without demonstrated wrong mathematical optimum/status. The static four-original-counter refusal opportunity has no measured material benefit and does not address pedigree; no implementation or rerun is requested.\n\nPreferred facts-v2 correct only 25 to 24 retained native-tail replays; primary/raw already recorded 24. Preserve the earlier facts, metrics, quality and ROOT records unchanged.\n\nAfter the append: 52 master records, 60 ledger rows, 42 latest main features (13 ON / 29 OFF), 43 including archive. Fourteen current AB5 records are 4 ON / 10 OFF; six native main topics retain old-source advice pending AB5 repeats (1 ON / 5 OFF), with the a61 revision comparison separate. This is not campaign completion.\n''')
files=['master-record-draft.json','ledger-row-draft.csv','owner-integration-mapping.json','README.md','build-owner-draft.py']
write('bundle-manifest.json',{'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'EXTERNAL owner-integration drafts only; no W changes','parent_commit':PARENT,'files':{name:pointer(O/name) for name in files},'records':1,'ledger_data_rows':1})
print(json.dumps({'record':pointer(O/'master-record-draft.json'),'ledger':pointer(O/'ledger-row-draft.csv'),'mapping':pointer(O/'owner-integration-mapping.json'),'bundle':pointer(O/'bundle-manifest.json'),'counts':mapping['after_append']},indent=2))
