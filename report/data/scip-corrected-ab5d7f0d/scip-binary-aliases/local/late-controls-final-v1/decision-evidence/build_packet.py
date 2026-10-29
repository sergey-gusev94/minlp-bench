from pathlib import Path
import json,hashlib,re,shutil
C=Path('/home/sgusev/work/minlp-campaign')
D=Path(__file__).parent
old=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence')
E='data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/late-controls-final-v1/decision-evidence'
P=C/'binary-aliases/scip-corrected-ab5d7f0d'
L=C/'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538/late-controls-final-v1'
jp=P/'decision-delegated-late-controls-final-40809990538-v1.json';j=json.loads(jp.read_text())
c1p=Path(j['loss_assessment']['all_exact_loss_feature_control_progress']['control1']['path']); c1=json.loads(c1p.read_text())
c1ap=Path(j['control1_numerical_context']['path']); c1a=json.loads(c1ap.read_text())
c2p=Path(j['control2_numerical_context']['path']);c2=json.loads(c2p.read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,o):Path(p).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
def tx(s):return r'\path{'+str(s)+'}'
def fmt(x):
 if x is None or x=='':return '---'
 try:return format(float(x),'.10g')
 except (ValueError,TypeError):return str(x).replace('_',r'\_')
def lt(caption,label,columns,head,rows):
 return '\\begingroup\\scriptsize\n\\setlength{\\tabcolsep}{2.3pt}\n\\begin{longtable}{@{}'+columns+'@{}}\n\\caption{'+caption+'}\\label{'+label+'}\\\\\n\\toprule\n'+head+' \\\\\n\\midrule\n\\endfirsthead\n\\toprule\n'+head+' \\\\\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+'\n'.join(' & '.join(r)+' \\\\' for r in rows)+'\n\\end{longtable}\n\\endgroup\n'
files=['summary','cohort','gains','gain-values','losses','actual-cost','new-process','quality-summary','quality','wrong-canaries','error-canaries','warnings']
copy_checks={}
for stem in files:
 src=(old/(stem+'.tex')).read_text();dst=src.replace('tab:scip-aliases-ab5-408099-','tab:scip-aliases-late-controls-40809990538-')
 if stem=='summary':dst=dst.replace('The accepted recommendation agrees with full-protocol OFF because the lost finishes remain unexplained.','The current accepted ON recommendation follows the full protocol after the bounded loss explanation from both later controls; these measurement rows are unchanged.')
 (D/(stem+'.tex')).write_text(dst)
 rows=lambda t:[v for v in t.splitlines() if ' & ' in v and not v.startswith('Instance') and not v.startswith('View')]
 copy_checks[stem]={'source':str(old/(stem+'.tex')),'source_sha256':sha(old/(stem+'.tex')),'data_and_header_rows_identical':rows(src)==rows(dst),'only_changes':'unique successor labels; summary caption additionally states current accepted advice' if stem=='summary' else 'unique successor labels'}
# Exact saved context selection only; no metrics or directional classifications computed here.
inside=c2['quality_context']['inside']['all_feature_adverse_vs_current_control_rows']
outside=c2['quality_context']['outside']['all_feature_adverse_vs_current_control_rows']
residual=j['late_control_quality_counterevidence']['feature_outside_adverse_not_reproduced_by_either']
selected=inside+[v for v in outside if v['feature_quality']['instance'] in residual]
c1joins={v['instance']:v for v in c1a['paired_limit_quality']['all247_feature_adverse_joins']}
quality_rows=[]
for v in selected:
 f=v['feature_quality'];name=f['instance'];oldc=c1joins[name];cq=v['control_quality']
 quality_rows.append({'instance':name,'in_original57':f['in_original_cohort'],'sense':f['sense'],'reference_primal':f['reference_primal'],'reference_dual':f['reference_dual'],'BASE':f['raw']['base'],'FEATURE':f['raw']['cand'],'CONTROL1':oldc['outcomes']['CONTROL1']['raw'],'CONTROL2':(cq['raw']['cand'] if cq is not None else {'objective':v['current_control_csv']['cand_objective'],'bound':v['current_control_csv']['cand_bound'],'csv_context':v['current_control_csv']}),'feature_directions':{'incumbent':f['incumbent_change'],'bound':f['bound_change']},'control1_directions':oldc['control_vs_shared_BASE'],'control2_directions':({'incumbent_change':cq['incumbent_change'],'bound_change':cq['bound_change']} if cq is not None else {'role':'Not in control adverse set; exact saved CSV retained without recomputing directional labels.'})})
# The control tables preserve scalar values in saved-context.json; print ten significant digits for width.
label='tab:scip-aliases-late-controls-40809990538-'
control=''
rows=[]
for name in j['positive_target_control2_evidence']:
 for role,ctx in [('Feature',c2),('Control 1',c1),('Control 2',c2)]:
  v=ctx['special_rows'][name];rr=v['feature_raw_candidate'] if role=='Feature' else v['control_raw_candidate']; cr=v['feature'] if role=='Feature' else v['control']
  rows.append([tx(name),role,cr['cand_class'],fmt(rr['wall']),fmt(rr['objective']),fmt(rr['bound']),fmt(rr['nodes'])])
control+=lt('The three clear target gains and both later empty-option controls. All three feature finishes require native search; both controls remain limited. Walls are precise saved measurements, separately from official rounded-CSV scores.',label+'gain-controls','p{0.24\\textwidth}llrrrr','Instance & CAND arm & Class & Wall (s) & Incumbent & Bound & Nodes',rows)
rows=[]
for name in ['blend480','fo8']:
 for role,ctx in [('Feature',c2),('Control 1',c1),('Control 2',c2)]:
  v=ctx['special_rows'][name];rr=v['feature_raw_candidate'] if role=='Feature' else v['control_raw_candidate'];cr=v['feature'] if role=='Feature' else v['control']
  rows.append([tx(name),role,cr['cand_class'],fmt(rr['wall']),fmt(rr['objective']),fmt(rr['bound']),fmt(rr['nodes'])])
control+=lt('Both actual outside-cohort proof losses remain in the feature metrics. Each later control repeats both limited classes, with open bounds. Matching classes do not establish equal nodes, wall times or marginal feature cost.',label+'loss-controls','p{0.18\\textwidth}llrrrr','Instance & CAND arm & Class & Wall (s) & Incumbent & Bound & Nodes',rows)
for field,title in [('objective','incumbents'),('bound','bounds')]:
 rows=[]
 for v in quality_rows:
  rows.append([tx(v['instance']),v['sense'],'yes' if v['in_original57'] else 'no',fmt(v['reference_primal'])]+[fmt(v[k][field]) for k in ['BASE','FEATURE','CONTROL1','CONTROL2']])
 control+=lt('Saved '+title+' for all 13 adverse target cases and the two outside adverse cases not repeated by either control. The complete 247-case adverse table remains primary. Reference is feasible primal; missing remains absent. Exact saved values and each directional classification are retained in saved-context.json.',label+'quality-controls-'+field,'p{0.23\\textwidth}ccrrrrr','Instance & Sense & In 57 & Reference & BASE & Feature & Control 1 & Control 2',rows)
(D/'control-context.tex').write_text(control)
context={'kind':'Saved context selections for current aliases late-controls advice; no metric or classification recomputation','feature_run':40809990538,'control1_run':40817702688,'control2_run':40876751066,'shared_BASE_and_noise_run':40779254550,'original57_count':57,'all13_target_adverse_plus_two_outside_unrepeated':quality_rows,'gain_and_loss_context':{name:{'feature':c2['special_rows'][name],'control1':c1['special_rows'][name],'control2':c2['special_rows'][name]} for name in [*j['positive_target_control2_evidence'],'blend480','fo8']},'outside_class_join':j['loss_assessment']['outside_CANDclass_join'],'late_quality_counterevidence':j['late_control_quality_counterevidence'],'loss_assessment':j['loss_assessment'],'precision':'Printed context tables use ten significant digits; all original copied table row bytes stay unchanged and exact context values are retained here. No raw records were reread.'}
dump(D/'saved-context.json',context)
# Preserve already reviewed quantitative/provenance prose; replace obsolete judgment-only assertions.
s=(old/'results.tex').read_text();a=s.index('The measured branch default remains off')
s=r'''\subsection{Current corrected-source aliases recommendation}
\label{sec:scip-aliases-late-controls-40809990538-results}

\textbf{Recommend ON, agreeing with the full protocol default after the bounded loss explanation from both later controls.}
Canonical delegated successor \texttt{4db15bb5} and accepted packet
\texttt{b6f777b1} retain the same candidate, original run
\texttt{40809990538}, metrics and all adverse outcomes.
The unchanged threshold branch has raw net $+1$ and full ratio
$1.0040672034614975\leq1.01$. The successor also explicitly accepts
both later empty-option AB5 controls as a bounded baseline-level
explanation for the two cutoff proof losses. With that loss-condition
judgment, the full default is ON; this is not a default override.
Neither control erases a feature loss, identifies a unique cause or
rules out marginal feature cost. Slower full/common scores, every
quality deficit, the telecom cost and the new watchdog risk remain
counterevidence weighed by this recommendation.

The original accepted OFF decision \texttt{d9746931}/\texttt{9b41ece7}
and reviewed control-1-only draft \texttt{048f4341} remain immutable
linked supporting history. They are not rewritten, rescored or printed
as a second historical result chapter. The genuinely later audited
controls change the accepted loss interpretation, not the measured
source or values. The present section is the single current result.

'''+s[a:]
s=s.replace('data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence',E)
s=s.replace('No new control is included\nor assumed by this judgment.','Both later source-specific empty-option controls are used only as descriptive context and as the explicitly bounded loss explanation below. The frozen self and actual BASE remain unchanged.')
s=s.replace('Both unexplained proof losses, the slower\nfull/common scores, new watchdog risk, telecom cost and 247 adverse cases\nremain primary; the broad quality deficits reinforce OFF.','Both actual proof losses, the slower full/common scores, new watchdog risk, telecom cost and 247 adverse cases remain primary counterevidence. The accepted successor weighs them against the three target completions and cohort benefit after accepting the bounded loss explanation from both later controls.')
start=s.index('The full-policy OFF is a recommendation only.')
s=s[:start]+r'''The current full-policy ON is advice only. Actual PR publication
\texttt{f76971ef} retains the same source, branch default off and open,
unmerged PR 6. It records no source, baseline, noise, server or merge
change. Actual registry receipt \texttt{5a1be830} retains this distinct
same-run advice event; topics, comparisons and measurements are unchanged. No other feature or Discopt advice is automatically
rescored, and no combined-feature result is claimed.
'''
needle='\\subsection{Actual telecom cost and new watchdog identity}'
new=r'''\subsection{Both later controls and the limits of the loss explanation}

Control 1 is \texttt{40817702688}; control 2 is
\texttt{40876751066}. Both use empty options and AB5 in both arms,
with the same actual frozen BASE \texttt{40779254550}. They are later
descriptive baseline executions, not feature-off reruns of the
\texttt{2bae58d1} source. Self BASE, self CAND, control-1 CAND and
control-2 CAND are four fresh baseline arms across three dedicated
workflows; cached BASE is counted once. The feature CAND is not a
baseline replicate. Neither control refreshes noise, supplies a new
freeze or establishes an independent sampling distribution.

Every one of the 1552 outside-cohort candidate classes agrees between
the feature and each control. However, 475 control-1 and 482 control-2
nonclock tuples differ, and every precise wall differs in each join.
Thus class equality is narrower than scalar, node, process or time
identity. Both controls repeat both actual cutoff losses, while both
leave all three target gains limited. The judgment accepts only that
bounded baseline-level explanation; source scope and class equality
provide no universal copied-instance exclusion, overhead exemption or
unique-cause proof.

\input{'''+E+r'''/control-context}

All 13 adverse target cases remain visible in the control tables and
complete adverse table. Ten have an adverse case in each control;
the three Selby incumbent deficits occur in neither control. Outside
57, 229 feature adverse cases overlap control 1, 231 overlap control 2
and 228 overlap both. \path{acopf_case6468rte_qcqp} and
\path{hydroenergy3} repeat in neither control; three earlier
control-1-only absences (\path{flay06m},
\path{kriging_peaks-red200}, \path{sssd15-06persp}) do appear in
control 2. The radar deficit repeats in control 1 but not control 2.
These set overlaps do not explain the individual scalar deficits or
remove any of the 247 adverse feature cases.

The common-796 feature ratio $1.0247184591259775$ is about 2.47\%
slower. No full-library timing gain is established. Control 2's
\path{telecomsp_nor_sun} wall of $103.962293705903$ seconds does not
erase the feature's $5.33644600515254$-second cost. Control 2 also has
its own new 25k watchdog process risk, retained through its initial
unresolved screen, separate dispositions and final DATA review.
That later observation does not waive the feature's unknown risk or
prove a common cause. No marginal feature-cost estimate follows.

'''
s=s.replace(needle,new+needle)
(D/'results.tex').write_text(s)
# The frozen original analysis is historical measurement custody, not the current advice view.
shutil.copyfile(old/'analysis.json',D/'original-reviewed-analysis.json')
analysis={'kind':'Current aliases late-controls saved-data view; no metric recomputation','run':40809990538,'candidate':j['candidate'],'baseline':j['baseline'],'accepted_recommendation':j['accepted_recommendation'],'full_protocol_default':j['numerical_default'],'explicit_default_override':j['explicit_default_override'],'threshold_only_outcome':'on','loss_condition_satisfied_for_this_judgment':True,'original_measurement_analysis':{'file':'original-reviewed-analysis.json','sha256':sha(D/'original-reviewed-analysis.json'),'role':'Unchanged reviewed values; original OFF advice fields are historical.'},'canonical_current_judgment':{'path':str(jp),'sha256':sha(jp)},'full':j['full'],'prospective_cohort':j['prospective_cohort'],'used_runs':j['used_runs'],'used_run_roles':j['used_run_roles'],'loss_assessment':j['loss_assessment'],'counterevidence':j['late_control_quality_counterevidence'],'context_file':'saved-context.json','reused_table_checks':copy_checks,'limits':['No source/math/raw/classification/calculator/solver/test replay.','The original feature measurement, all 57 cohort rows and 247 adverse cases remain unchanged.','Current ON changes advice only after genuinely later audited controls; no rescore or noise replacement.']}
dump(D/'analysis.json',analysis)
# Snapshot safe saved documentation and existing report data only; never chase raw/source references.
paths=[jp,L/'accepted-final-packet-v1.json',L/'judgment-narrative-v1.md',L/'review-independent-v1.json',L/'review-independent-v1.md',c1p,c1ap,c2p,old/'analysis.json',old/'results.tex',old/'retained-input-map.json',old/'evidence-index.json']+[old/(x+'.tex') for x in files]
for v in j['history_preservation'].values():
 if isinstance(v,dict) and 'path' in v:paths.append(Path(v['path']))
for key in ['control2_final_DATA','control2_original57_context']:
 v=j[key]
 if isinstance(v,dict) and 'path' in v:paths.append(Path(v['path']))
pub=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-binary-aliases-late-controls-final-40809990538-publication.json'
if pub.exists():
 paths.append(pub);pv=json.loads(pub.read_text())
 for k in ['body','manifest','factual_reader','actual_readback']:
  if k in pv and 'path' in pv[k]:paths.append(Path(pv[k]['path']))
reg=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-late-controls-on-aliases-40809990538/receipt.json'
if reg.exists():paths.append(reg)
inputs=[];(D/'portable-inputs').mkdir(exist_ok=True)
for p in dict.fromkeys(paths):
 if not p.exists():raise FileNotFoundError(p)
 h=sha(p);name=h+'-'+p.name;dest=D/'portable-inputs'/name
 if not dest.exists():shutil.copyfile(p,dest)
 inputs.append({'original_path':str(p),'sha256':h,'portable_path':'portable-inputs/'+name,'role':'reviewed original table' if p.parent==old and p.suffix=='.tex' else 'saved decision/control/authority or original custody anchor'})
dump(D/'retained-input-map.json',{'kind':'Safe portable documentation and reviewed-table snapshots; no raw/source replay','inputs':inputs,'raw_and_source_roles':'Original frozen retained-input-map and evidence-index are custody anchors only; their raw/source paths are not reread or recopied.','source_status_owner':'/root/local_environment/energy_certificate_check','include_prefix':E,'historical_OFF_immutable':True})
dump(D/'checklist.json',{'kind':'Bounded successor producer check; independent peer pending','current_advice':'on','full_default':'on','override':False,'original_metrics_and_row_bodies_unchanged':all(v['data_and_header_rows_identical'] for v in copy_checks.values()),'copied_numeric_tables':len(files),'all13_target_adverse_context_rows':len(inside),'additional_outside_unrepeated_rows':len(selected)-len(inside),'source_raw_math_calculator_tests_replayed':False,'input_count':len(inputs),'actual_publication':{'path':str(pub),'sha256':sha(pub)},'registry_status':'actual retained' if reg.exists() else 'not yet supplied; no registry publication claimed','peer_review':'pending','copy_checks':copy_checks})
(D/'checklist.md').write_text('Current aliases late-controls successor: ON, full default ON, no override.\n\nThe original twelve quantitative table bodies are unchanged. Only successor labels and the summary advice caption change. All 57 cohort rows and 257 adverse directions across 247 cases remain printed. New saved-context tables retain the three gains, both losses, all 13 adverse target cases and both outside adverse cases not repeated by either control.\n\nInputs are safe portable documentation/table snapshots. Raw/source paths inside custody anchors are not traversed. No source, math, raw, classification, calculator, test or solver replay occurs. One bounded saved-to-printed/status/custody/layout peer is pending.\n')
