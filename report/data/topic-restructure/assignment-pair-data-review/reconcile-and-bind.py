from pathlib import Path
import json,csv,hashlib,collections
P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-assignment')
C=Path('/home/sgusev/work/minlp-campaign/assignment-flow/discopt')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[];inputs={}
def ck(name,value):
 checks.append({'check':name,'pass':bool(value)});assert value,name
rp=C/'decision-root-independent.json';j=json.loads(rp.read_text());ap=P/'generated-discopt/analysis.json';a=json.loads(ap.read_text());run=Path(a['run_directory']);cp=run/'instances.csv';rows=list(csv.DictReader(cp.open()));by={r['instance']:r for r in rows}
ck('Final exact root receipt',sha(rp)=='3cb974fcfca3c739cba5b460dbb5d547e6fa266e44c9c2cebd09a734101127cb')
ck('Exact measured candidate/run/default OFF',j['candidate']==a['arms']['cand']['sha']=='799ba42248d473407090c14c63677e9044035be9' and j['run']=='40604050344' and j['accepted_recommendation']==j['numerical_default']=='off' and not j['explicit_default_override'])
ck('1609 unique CSV names',len(rows)==len(by)==1609)
for k in ['full','affected']:
 v=a[k];r=j[k]
 ck(k+' number',v['instances']==r['n'])
 for arm in ['base','cand']:
  ck(k+' '+arm+' saved counts',{x:y for x,y in v['counts'][arm].items() if y}=={x:y for x,y in r['counts'][arm].items() if y})
  ck(k+' '+arm+' saved SGM',v['sgm'][arm]==r['full_ratio'][arm])
 ck(k+' saved full ratio',v['sgm_ratio']==r['full_ratio']['ratio'])
 ck(k+' saved common statistics',v['both_finished']==r['common_ratio']['n'] and v['both_finished_sgm']['base']==r['common_ratio']['base'] and v['both_finished_sgm']['cand']==r['common_ratio']['cand'] and v['both_finished_sgm_ratio']==r['common_ratio']['ratio'])
 ck(k+' saved gain/loss/borderline/severe lists',v['gained']==r['gains'] and v['lost']==r['losses'] and v['borderline_flips']==r['borderline'] and v['large_slowdowns']==r['severe_slowdowns'])
for arm in ['base','cand']:
 ck(arm+' literal CSV class histogram',dict(collections.Counter(r[arm+'_class'] for r in rows))=={x:y for x,y in a['full']['counts'][arm].items() if y})
ck('All CSV paired class strings unchanged',all(r['base_class']==r['cand_class'] for r in rows))
for k,rk in [('self_comparison','noise_full'),('self_comparison_affected','noise_affected')]:
 v=a[k];r=j[rk];ck(k+' saved metrics',v['instances']==r['n'] and v['sgm']['base']==r['base'] and v['sgm']['cand']==r['cand'] and v['sgm_ratio']==r['ratio'])
ck('Every saved paired-limit metric',all(j['paired_limit_quality'][k]==v for k,v in a['full_limit_comparison_from_summary'].items()))
ad=Path(a['affected_declaration']);ck('Intentional affected declaration exists and is zero bytes',ad.exists() and ad.read_bytes()==b'')
ck('No root individual affected rows',j['individual_affected_rows']==[])
ck('Affected and affected-noise ratios/means all null',a['affected']['instances']==0 and a['self_comparison_affected']['instances']==0 and all(a[k]['sgm_ratio'] is None and a[k]['both_finished_sgm_ratio'] is None and a[k]['sgm']=={'base':None,'cand':None} and a[k]['both_finished_sgm']=={'base':None,'cand':None} for k in ['affected','self_comparison_affected']))
census=C/'census-summary.json';c=json.loads(census.read_text());ck('Saved pre-run census0of69',c['admitted']==0 and c['metadata_candidates']==69)
text=(P/'discopt-assignment-flow.tex').read_text();ck('No affected table, ratio or generated-table input in result',r'\label{tab:discopt-assignment-flow-affected}' not in text and 'affected.tex' not in text and 'Affected SGM' in text and r'\emph{not applicable}' in text)
ck('Only actual feature run in final receipt',j['used_runs']==[40604050344])
for p in [rp,ap,cp,run/'run.json',run/'summary.json',ad,census,P/'generated-discopt/summary.tex',P/'generated-discopt/affected.tex',C/'decision-investigation/facts.md',C/'decision-investigation/evidence-index.json',C/'decision-investigation/classification-independent.md',C/'decision-investigation/classification-independent.json',C/'decision-investigation/raw-quality-audit.json',C/'decision-investigation/context.json',C/'decision-root-metrics-prejudgment.json']:
 inputs[str(p)]=sha(p)
stage=j['readiness_stage_provenance'];oldp=Path(stage['prebound_declaration']['file']);newp=Path(stage['approved_live_before_dispatch']['file']);old=json.loads(oldp.read_text());new=json.loads(newp.read_text());added={k:new[k] for k in new if k not in old};changed=[k for k in old if k not in new or old[k]!=new[k]]
ck('Exactly three additive publication fields',not changed and added=={'declaration':'/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-assignment-flow/declaration','existing_pr_requires_head_and_body_update':False,'publication_status':'prepared'})
for key in ['prebound_declaration','approved_live_before_dispatch','completed_live_at_audit']:
 src=Path(stage[key]['file']);dst=P/'readiness-stage-records'/src.name
 ck(key+' exact source and copied bytes',sha(src)==stage[key]['sha256']==sha(dst));inputs[str(src)]=sha(src)
ex=C/'publication-ready-history/coordinator-explanation.json';ck('Coordinator explanation copied exactly',sha(ex)==sha(P/'readiness-stage-records'/ex.name));inputs[str(ex)]=sha(ex)
ck('Root acceptance copied exactly',sha(rp)==sha(P/'decision-records/discopt-assignment-flow.json'))
ck('Correct adverse union and disappearing-bound distinction in saved root',j['paired_limit_quality']['all_adverse_union_count']==57 and len(j['paired_limit_quality']['adverse_incumbent_rows'])==6 and len(j['paired_limit_quality']['adverse_bound_rows'])==51)
# This is a saved-note discrepancy, not a raw/statistical or source finding.
findings=[{'status':'Avoided in authored result; final root values used','issue':'Assigned facts.md describes waterund32 as losing a bound, while root records a finite lower bound becoming0. The disappearing bound is gams02.','scope':'No classification, formula or recommendation changes; owner notified. Exact adverse original-CSV rows will be retained by the report owner.'}]
receipt={'status':'PASS for bounded saved-calculator/root/CSV reconciliation','role':'External result/discussion author, not independent assembled-proof approval','checks':checks,'inputs':inputs,'findings':findings,'not_performed':['raw JSONL reading or3218record reclassification','new SGM/gap arithmetic or formula calculation','source review or solver/test/build/server run','shared report edits'],'output_scope':['Final Discopt OFF result only','Provisional shared contracts discussion; native performance remains pending','Empty affected metrics shown N/A; no affected table','Byte-exact old/approved/completed readiness snapshots and three-field roles']}
(P/'saved-record-reconciliation.json').write_text(json.dumps(receipt,indent=2)+'\n')
(P/'saved-record-reconciliation.md').write_text('''# Discopt assignment-flow saved-record reconciliation\n\nPASS within the stated scope. Saved calculator full/common/self SGMs, counts and quality fields equal the final root receipt3cb974fc exactly. Literal CSV class strings reproduce the saved class counts and are unchanged on all1609pairs. No raw reclassification or new SGM/gap computation was performed.\n\nThe zero-byte affected declaration and saved0of69census are intentional. All affected and same-cohort-noise SGM fields are null; no affected table or fabricated ratio is authored.\n\nThe archived c4 prebound and approved37prepared entries differ only by three additive publication fields. All old fields remain equal. Copies of old, prepared and completed snapshots and the coordinator explanation are byte-exact. Roles are preserved without an all-bytes-unchanged or source/measurement-invalidity claim.\n\nA note-only discrepancy was reported to the owner: facts.md calls waterund32 a disappearing bound, but the final root retains a finite lower bound becoming0. gams02 is the disappearing bound. The authored result repeats neither erroneous availability claim and uses the exact root quality counts; the source note remains a separately hash-bound input. No raw/statistical/source defect is inferred.\n\nThe JSON companion binds inputs and checks. Native performance and the joint evidence discussion remain pending. This is an author reconciliation, not independent approval of newly assembled prose or mathematics.\n''')
outputs=[P/'discopt-assignment-flow.tex',P/'assignment-flow-discussion-provisional.tex',P/'readiness-stage-provenance.json',P/'readiness-stage-provenance.tex',P/'saved-record-reconciliation.json',P/'saved-record-reconciliation.md',P/'write-drafts.py',P/'reconcile-and-bind.py']
manifest={'role':'External author drafts only','topic':'assignment-flow','discopt_final_recommendation':'off','discopt_numerical_default':'off','native_result':'PENDING; no native outcome or joint dataset inferred','affected_scope':'Deliberately empty0of69, means/noise null/N/A, no affected table','files':{str(p):sha(p) for p in outputs},'exact_copies':{str(p):sha(p) for d in ['decision-records','readiness-stage-records'] for p in sorted((P/d).glob('*.json'))},'inputs':inputs,'source_math_unchanged':True,'assumptions':['Full adverse57originalCSVrows will be added by owner to provenance','Current shared-contract opening retained; provisional native-pending paragraph must be finalized only after its explicit root decision','No optional activity, cost or elapsed mechanism inferred from an empty original-source census'],'known_note_discrepancy':findings}
(P/'author-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('PASS',len(checks),'checks')
for p in [P/'discopt-assignment-flow.tex',P/'assignment-flow-discussion-provisional.tex',P/'readiness-stage-provenance.tex',P/'saved-record-reconciliation.json',P/'author-manifest.json']:
 print(sha(p),p.name)
