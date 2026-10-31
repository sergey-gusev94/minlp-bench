from pathlib import Path
import json,csv,hashlib,collections
P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-matching')
C=Path('/home/sgusev/work/minlp-campaign/matching-certificate')
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]; inputs={}; details={}
def check(name,condition):
 checks.append({'check':name,'pass':bool(condition)})
 assert condition,name
for s,expected in [('discopt','b80c6f7fe33e52e0f7dd8fc88329c1bf6afbec3d65c642844e23650028a3ba2b'),('scip','87d390866f77f54260c8774a963121a3c631e8216dc1ad77177704e17ec70ae1')]:
 rp=C/s/'decision-root-independent.json';j=json.loads(rp.read_text());ap=P/('generated-'+s)/'analysis.json';a=json.loads(ap.read_text());run=Path(a['run_directory']);cp=run/'instances.csv'
 check(s+' final root receipt',sha(rp)==expected)
 for p in [rp,ap,cp,run/'summary.json',run/'run.json',P/('generated-'+s)/'affected.tex',P/('generated-'+s)/'summary.tex']:
  inputs[str(p)]=sha(p)
 rows=list(csv.DictReader(cp.open())); by={r['instance']:r for r in rows}
 check(s+' CSV unique 1609 names',len(rows)==len(by)==1609)
 check(s+' exact candidate',a['arms']['cand']['sha']==j['candidate'])
 check(s+' root OFF/default agreement',j['accepted_recommendation']==j['numerical_default']=='off' and not j['explicit_default_override'])
 for view in ['full','affected']:
  v=a[view];r=j[view]
  check(s+' '+view+' n',v['instances']==r['n'])
  for arm in ['base','cand']:
   counts={k:n for k,n in v['counts'][arm].items() if n}
   check(s+' '+view+' '+arm+' counts',counts=={k:n for k,n in r['counts'][arm].items() if n})
   check(s+' '+view+' '+arm+' SGM saved metric',v['sgm'][arm]==r['full_ratio'][arm])
  check(s+' '+view+' SGM ratio saved metric',v['sgm_ratio']==r['full_ratio']['ratio'])
  check(s+' '+view+' common n/SGMs/ratio saved metrics',v['both_finished']==r['common_ratio']['n'] and v['both_finished_sgm']['base']==r['common_ratio']['base'] and v['both_finished_sgm']['cand']==r['common_ratio']['cand'] and v['both_finished_sgm_ratio']==r['common_ratio']['ratio'])
  check(s+' '+view+' borderline names',v['borderline_flips']==r['borderline'])
  check(s+' '+view+' severe records',v['large_slowdowns']==r['severe_slowdowns'])
  selected=rows if view=='full' else [by[r['instance']] for r in j['individual_affected_rows']]
  for arm in ['base','cand']:
   counts=dict(collections.Counter(r[arm+'_class'] for r in selected))
   check(s+' '+view+' '+arm+' literal CSV class histogram',counts=={k:n for k,n in v['counts'][arm].items() if n})
  finished={'solved','unverified'}
  gained=sorted(r['instance'] for r in selected if r['base_class'] not in finished and r['cand_class'] in finished)
  lost=sorted(r['instance'] for r in selected if r['base_class'] in finished and r['cand_class'] not in finished)
  check(s+' '+view+' literal CSV gain/loss names',gained==sorted(v['gained']) and lost==sorted(v['lost']))
 for av,rk in [('self_comparison','noise_full'),('self_comparison_affected','noise_affected')]:
  check(s+' '+av+' saved SGM metrics',a[av]['instances']==j[rk]['n'] and a[av]['sgm']['base']==j[rk]['base'] and a[av]['sgm']['cand']==j[rk]['cand'] and a[av]['sgm_ratio']==j[rk]['ratio'])
 q=a['full_limit_comparison_from_summary'];r=j['paired_limit_quality']
 check(s+' every saved standard paired-limit metric',all(r[k]==v for k,v in q.items()))
 check(s+' all nine root rows exactly equal retained CSV',len(j['individual_affected_rows'])==9 and all(by[r['instance']]==r for r in j['individual_affected_rows']))
 receipt_copy=P/'decision-records'/(s+'-matching-certificate.json')
 check(s+' exact copied final receipt',sha(receipt_copy)==sha(rp))
 details[s]={'candidate':j['candidate'],'run':j['run'],'root_receipt_sha256':sha(rp),'csv_sha256':sha(cp),'literal_csv_class_histograms':{arm:dict(collections.Counter(r[arm+'_class'] for r in rows)) for arm in ['base','cand']},'full_ratio':a['full']['sgm_ratio'],'cohort_ratio':a['affected']['sgm_ratio'],'individual_rows':9}
control=Path('/home/sgusev/work/minlp-campaign/baseline-diagnostic-root-independent.json')
control_j=json.loads(control.read_text()); control_lee=next(r for r in control_j['losses'] if r['instance']=='crudeoil_lee2_09')
check('distinct descriptive control Lee2 node tuple',control_j['run']==40555497107 and control_lee['cand_nodes']=='145.0')
inputs[str(control)]=sha(control)
wp=C/'discopt'/'count-domain-witness-review.json'
check('exact reviewed count-domain witness record',sha(wp)=='7978150dcc1223aba5c42379f778a2b31d7b705a2f0f26f6a685f5c8e3617b51')
for p in [wp,C/'discopt'/'count-domain-witness-review.md',C/'discopt'/'decision-investigation.md',C/'discopt'/'decision-review-independent.md',C/'discopt'/'decision-opportunity-assessment.md',C/'scip'/'decision-investigation.md',C/'scip'/'decision-investigation-receipt.json',C/'scip'/'decision-audit'/'source-losses.md',C/'scip'/'decision-audit'/'source-losses-receipt.json']:
 inputs[str(p)]=sha(p)
for s in ['discopt','scip']:
 path=P/(s+'-matching-certificate.tex');text=path.read_text()
 for r in json.loads((C/s/'decision-root-independent.json').read_text())['individual_affected_rows']:
  expected=r'\path{'+r['instance']+'} & '+r['base_class']+' & '+r['base_time']+r' $\to$ '+r['cand_time']+' & '+r['base_nodes'].removesuffix('.0')+r' $\to$ '+r['cand_nodes'].removesuffix('.0')+r' \\'
  check(s+' printed table '+r['instance'],expected in text)
check('topic result label appears only in native draft',r'\label{tab:topic-results-matching-certificate}' not in (P/'discopt-matching-certificate.tex').read_text() and (P/'scip-matching-certificate.tex').read_text().count(r'\label{tab:topic-results-matching-certificate}')==1 and r'\label{tab:topic-results-matching-certificate}' not in (P/'matching-certificate-discussion.tex').read_text())
receipt={'status':'PASS','role':'External draft author; bounded independent saved-calculator/root/CSV-transcription reconciliation, not raw audit or assembled proof approval.','scope':['Exact final root hashes/candidates and OFF/default agreement','Saved standard calculator full/cohort/common/self metrics matched directly to root without SGM recomputation','Literal CSV class histograms, gain/loss strings and all nine rows matched saved records; no numerical raw reclassification','Saved paired-limit summary fields matched directly','All eighteen printed class/time/node table rows transcribed exactly','Count-domain reviewed record binding; source note transcription only'],'not_performed':['raw JSONL reading or 3218-record replay','source inspection or feature review','new metric formula/arithmetic recomputation','solver, test, build or server run','shared report edits'],'checks':checks,'details':details,'inputs':inputs}
(P/'saved-record-reconciliation.json').write_text(json.dumps(receipt,indent=2)+'\n')
md='''# Matching-pair saved-record reconciliation\n\nPASS. The final Discopt and SCIP root receipts are bound to `b80c6f7f...` and `87d39086...`. Both recommendations are OFF and agree with their numerical defaults. All saved full, cohort, common-finished and original self-comparison SGM fields match the reviewed calculator output exactly. All paired-limit summary fields match the final root records.\n\nLiteral retained CSV class strings reproduce the saved class counts and gain/loss names. Each of the nine root rows per solver is byte-for-value equal to its CSV row; all eighteen printed class/time/node rows are transcribed exactly. The topic comparison label occurs only in the SCIP result.\n\nThis author performed a bounded saved-record reconciliation, not a new raw-record audit, metric-formula calculation, source review or independent assembled-proof approval. No raw JSONL, solver, test, server action or shared report edit was performed. The JSON companion lists every check and input hash.\n\nThe shared source-domain deduction is bound to the existing reviewed witness JSON `7978150dcc1223aba5c42379f778a2b31d7b705a2f0f26f6a685f5c8e3617b51`. Its reuse in an authored paragraph does not turn the prior witness review into review of this new assembled text.\n'''
(P/'saved-record-reconciliation.md').write_text(md)
outputs={str(p):sha(p) for p in [P/'discopt-matching-certificate.tex',P/'scip-matching-certificate.tex',P/'matching-certificate-discussion.tex',P/'saved-record-reconciliation.json',P/'saved-record-reconciliation.md',P/'write-drafts.py',P/'reconcile-and-bind.py']}
manifest={'role':'Author drafts only; independent assembled review remains separate','current_topic':'matching-certificate','expected_campaign_state_after_pair':{'current_feature_recommendations':24,'on':16,'off':8},'source_math_unchanged':True,'files':outputs,'root_receipt_copies':{str(p):sha(p) for p in sorted((P/'decision-records').glob('*.json'))},'input_hashes':inputs,'publication':'Both PR19s open/unmerged; runtime switches off','assumptions':['The owner retains complete full/affected/quality tables in provenance appendices; result drafts additionally retain all nine individual cases per solver','The shared count-domain nonentailment proof appears once, in shared discussion','The SCIP result alone owns tab:topic-results-matching-certificate','Current results lead; existing implementation/proof/provenance remain unchanged','No dense optimum, first-refusal, global inactivity, zero-overhead, noise or unique-cause conclusion']}
(P/'author-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('PASS',len(checks),'checks')
for p in [P/'discopt-matching-certificate.tex',P/'scip-matching-certificate.tex',P/'matching-certificate-discussion.tex',P/'saved-record-reconciliation.json',P/'saved-record-reconciliation.md',P/'author-manifest.json']:
 print(sha(p),p.name)
