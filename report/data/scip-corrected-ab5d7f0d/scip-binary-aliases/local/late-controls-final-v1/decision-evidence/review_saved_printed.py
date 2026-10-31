from pathlib import Path
import json,hashlib,re,datetime
D=Path(__file__).parent
checks=[]
def check(name,condition):
 checks.append({'name':name,'pass':bool(condition)})
 if not condition:raise AssertionError(name)
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def f(v):
 if v is None or v=='':return '---'
 return format(float(v),'.10g')
def row(vals):return ' & '.join(vals)+r' \\'
m=load(D/'retained-input-map.json'); byorig={v['original_path']:v for v in m['inputs']}
def portable(original):return D/byorig[str(original)]['portable_path']
for i,v in enumerate(m['inputs']):
 check('portable SHA '+str(i),h(D/v['portable_path'])==v['sha256'])
 check('safe snapshot '+str(i),not any(t in v['original_path'] for t in ['/downloads/','/src/','/ready/']))
C=Path('/home/sgusev/work/minlp-campaign')
J=C/'binary-aliases/scip-corrected-ab5d7f0d/decision-delegated-late-controls-final-40809990538-v1.json'
j=load(portable(J));check('canonical judgment SHA',h(portable(J))=='4db15bb51f08c045cebfde3849c66d822b2e97ae8bf8ff6e73f7900b4a53b1f7')
a=load(portable(C/'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538/late-controls-final-v1/accepted-final-packet-v1.json'))
for k,v in [('numerical_default','on'),('accepted_recommendation','on'),('explicit_default_override',False),('run',40809990538),('candidate','2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9'),('baseline','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 check('canonical J '+k,j[k]==v);check('accepted packet '+k,a[k]==v)
old=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence')
stems=['summary','cohort','gains','gain-values','losses','actual-cost','new-process','quality-summary','quality','wrong-canaries','error-canaries','warnings']
for stem in stems:
 b=portable(old/(stem+'.tex')).read_text();got=(D/(stem+'.tex')).read_text();expected=b.replace('tab:scip-aliases-ab5-408099-','tab:scip-aliases-late-controls-40809990538-')
 if stem=='summary':expected=expected.replace('The accepted recommendation agrees with full-protocol OFF because the lost finishes remain unexplained.','The current accepted ON recommendation follows the full protocol after the bounded loss explanation from both later controls; these measurement rows are unchanged.')
 check('exact allowed transformations '+stem,got==expected)
for stem,n in [('cohort',57),('gains',3),('gain-values',3),('losses',2),('quality',257)]:
 rows=[v for v in (D/(stem+'.tex')).read_text().splitlines() if v.startswith(r'\path{')]
 check('printed row count '+stem,len(rows)==n)
 if stem=='quality':check('quality union 247',len(set(re.findall(r'\\path\{([^}]+)\}', '\n'.join(rows))))==247)
check('original analysis unchanged',h(D/'original-reviewed-analysis.json')==h(portable(old/'analysis.json')))
c1=load(portable(j['loss_assessment']['all_exact_loss_feature_control_progress']['control1']['path']))
c1audit=load(portable(j['control1_numerical_context']['path']))
c2=load(portable(j['control2_numerical_context']['path']))
sc=load(D/'saved-context.json');ct=(D/'control-context.tex').read_text()
inside=c2['quality_context']['inside']['all_feature_adverse_vs_current_control_rows'];outside=c2['quality_context']['outside']['all_feature_adverse_vs_current_control_rows']
check('canonical thirteen inside cases',len(inside)==13)
residual=j['late_control_quality_counterevidence']['feature_outside_adverse_not_reproduced_by_either'];check('canonical residual two names',residual==['acopf_case6468rte_qcqp','hydroenergy3'])
expected=inside+[v for v in outside if v['feature_quality']['instance'] in residual]
saved={v['instance']:v for v in sc['all13_target_adverse_plus_two_outside_unrepeated']}
c1rows={v['instance']:v for v in c1audit['paired_limit_quality']['all247_feature_adverse_joins']}
check('context fifteen unique cases',len(saved)==15 and len(sc['all13_target_adverse_plus_two_outside_unrepeated'])==15)
check('context exact selected names',set(saved)=={v['feature_quality']['instance'] for v in expected})
for v in expected:
 q=v['feature_quality'];n=q['instance'];s=saved[n];c1r=c1rows[n]['outcomes']['CONTROL1']['raw'];c2r=v['current_control_csv'];cq=v['control_quality']
 for k in ['sense','reference_primal','reference_dual']:check(n+' saved '+k,s[k]==q[k])
 check(n+' membership',s['in_original57']==q['in_original_cohort'])
 check(n+' BASE exact',s['BASE']==q['raw']['base']);check(n+' FEATURE exact',s['FEATURE']==q['raw']['cand']);check(n+' C1 exact',s['CONTROL1']==c1r)
 if cq is not None:check(n+' C2 exact',s['CONTROL2']==cq['raw']['cand'])
 else:
  check(n+' C2 preserved non-adverse CSV',s['CONTROL2']['csv_context']==c2r)
  check(n+' C2 no invented directions',s['control2_directions']=={'role':'Not in control adverse set; exact saved CSV retained without recomputing directional labels.'})
 for field in ['objective','bound']:
  c2val=cq['raw']['cand'][field] if cq is not None else c2r['cand_'+field]
  vals=[r'\path{'+n+'}',q['sense'],'yes' if q['in_original_cohort'] else 'no',f(q['reference_primal']),f(q['raw']['base'][field]),f(q['raw']['cand'][field]),f(c1r[field]),f(c2val)]
  check(n+' printed '+field,row(vals) in ct)
for names in [list(j['positive_target_control2_evidence']),['blend480','fo8']]:
 for n in names:
  for role,ctx in [('Feature',c2),('Control 1',c1),('Control 2',c2)]:
   v=ctx['special_rows'][n];r=v['feature_raw_candidate'] if role=='Feature' else v['control_raw_candidate'];csv=v['feature'] if role=='Feature' else v['control']
   vals=[r'\path{'+n+'}',role,csv['cand_class'],f(r['wall']),f(r['objective']),f(r['bound']),f(r['nodes'])]
   check(n+' printed '+role,row(vals) in ct)
for n,nodes in [('chimera_k64maxcut-01',1099),('chimera_k64maxcut-02',1116),('ising2_5-300_5555',20)]:
 check(n+' positive search nodes',c2['special_rows'][n]['feature_raw_candidate']['nodes']==nodes)
 for control in [c1,c2]:check(n+' control limited '+str(control['control_run']),control['special_rows'][n]['control']['cand_class']=='limit')
for n in ['blend480','fo8']:
 for control in [c1,c2]:check(n+' repeated class '+str(control['control_run']),control['special_rows'][n]['control']['cand_class']=='limit')
for k in ['outside_class_join','late_quality_counterevidence','loss_assessment']:
 source={'outside_class_join':j['loss_assessment']['outside_CANDclass_join'],'late_quality_counterevidence':j['late_control_quality_counterevidence'],'loss_assessment':j['loss_assessment']}[k]
 check('saved canonical '+k,sc[k]==source)
res=(D/'results.tex').read_text()
for needle in ['Recommend ON, agreeing with the full protocol default','this is not a default override','d9746931','9b41ece7','048f4341','1.0247184591259775','5.33644600515254','475','482','unknown risk','No full-library timing gain is established','both accepted self kill sets','Ordinary copies remain eligible','5a1be830','f76971ef']:
 check('prose retained '+needle,needle in res)
for needle in ['Both actual proof losses','three Selby incumbent deficits occur in neither control','No marginal feature-cost estimate follows','not feature-off reruns','cached BASE is counted once']:
 check('bounded context '+needle,needle in res)
for needle in ['Both actual proof losses remain unexplained','The full-policy OFF is a recommendation only','No current supplementary control result is used or assumed']:
 check('obsolete current assertion absent '+needle,needle not in res)
check('no reserved source-status authored',not (D/'source-status.tex').exists())
check('no separate provenance authored',not (D/'provenance.tex').exists())
alltex='\n'.join(p.read_text() for p in D.glob('*.tex'));labels=re.findall(r'\\label\{([^}]+)\}',alltex)
check('unique successor labels',len(labels)==len(set(labels)))
check('all labels successor namespace',all('scip-aliases-late-controls-40809990538-' in v for v in labels))
pubp=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-binary-aliases-late-controls-final-40809990538-publication.json';pub=load(portable(pubp))
regp=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-late-controls-on-aliases-40809990538/receipt.json';reg=load(portable(regp))
check('PUB final SHA',h(portable(pubp))=='f76971ef688a193ef03cee2fc218a62658f31c5aa66423f072a240d9e118e053')
check('REG final SHA',h(portable(regp))=='5a1be830f10afa87e82de15ec3ce00ee29da292b63a233eadeabbf8f37e98caf')
check('PUB actual open unmerged default off',pub['verified_open_unmerged'] and pub['branch_default'] is False)
for k,v in [('recommendation','on'),('numerical_default','on'),('explicit_default_override',False)]:check('PUB '+k,pub[k]==v)
check('REG same advice source and run',reg['candidate']==j['candidate'] and reg['baseline']==j['baseline'] and reg['run_id']==j['run'])
check('REG preserved OFF history',reg['original_OFF_canonical_body_publication_and_live_prefix_unchanged'] is True)
preview=(D/'preview-tree/preview.tex').read_text();log=(D/'preview-tree/preview.log').read_text()
check('11pt A4 preview',r'\documentclass[11pt,a4paper]' in preview and 'margin=2.5cm' in preview)
check('no overfull', 'Overfull' not in log)
check('no unresolved reference/longtable warnings',not any(n in log for n in ['undefined','Rerun to get','Table widths have changed','Label(s) may have changed']))
check('14-page preview','(14 pages,' in log)
# This copied-caption underfull is a non-blocking pre-existing presentation observation.
outputs={p.name:h(p) for p in sorted(D.glob('*.tex'))}
outputs.update({n:h(D/n) for n in ['analysis.json','saved-context.json','original-reviewed-analysis.json','retained-input-map.json','preview-tree/preview.tex','preview-tree/preview.pdf','preview-tree/preview.log']})
review={'kind':'Independent bounded saved-to-printed late-controls aliases report review','reviewer':'/root/local_environment/baseline_data/late_aliases_packet/saved_printed_peer','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'result':'PASS','blocking_findings':[],'check_count':len(checks),'checks':checks,'input_manifest_sha256':h(D/'retained-input-map.json'),'portable_input_count':len(m['inputs']),'output_hashes':outputs,'canonical_current_judgment_sha256':h(portable(J)),'actual_publication_sha256':h(portable(pubp)),'registry_sha256':h(portable(regp)),'scope':['Exact allowed transformations for twelve reviewed numeric tables; original row bodies unchanged.','Saved control JSON to context JSON and formatted printed joins; no metric or directional recomputation.','Current ON/defaultON/nooverride, immutable earlier OFF history, bounded loss explanation and adverse evidence.','Safe portable input hashes and actual publication/registry roles.','11pt A4 14-page preview log; page5 image visually inspected for new control tables.'],'not_reviewed':['No solver/source/math/raw3218/classification/calculator/test replay.','No new causal, noise-distribution or independent-sample assessment.'],'presentation_observation':'One copied actual-cost caption has an underfull hbox (badness1189); no overfull or reference/longtable warning. Page5 control tables remain readable; no finding requiring data/prose change.'}
(D/'review-independent-v1.json').write_text(json.dumps(review,indent=2)+'\n')
(D/'review-independent-v1.md').write_text('# Independent saved-to-printed review\n\nPASS. '+str(len(checks))+' bounded checks passed over '+str(len(m['inputs']))+' safe portable inputs. The twelve copied quantitative table bodies are unchanged apart from successor labels and the summary advice caption. All 57 cohort rows and 257 adverse directions across 247 cases remain. The new control joins print the three gains, both actual losses, all 13 adverse target cases and both outside adverse cases not repeated by either control.\n\nThe accepted successor is ON, full default ON, no override. The previous OFF decision remains linked immutable history. Both later controls supply only the explicitly bounded loss explanation; full/common slowdown, all quality deficits, telecom cost and unknown 25k process risk remain. The final publication f76971ef and registry 5a1be830 bind the unchanged source/run, open and unmerged PR, branch default off.\n\nThe matching 11pt A4 preview has 14 pages, no overfull or unresolved reference/longtable warning. I inspected page 5, which contains the new control tables. One copied actual-cost caption retains an underfull hbox (badness 1189); this is non-blocking. Exact bound file hashes and individual checks are in review-independent-v1.json.\n\nThis is a report-only saved-value, status, custody and layout review. It does not repeat source or mathematical review, raw classification, calculator metrics, tests or solver runs, and makes no new causal or noise claim.\n')
print('PASS',len(checks),'checks',len(m['inputs']),'inputs')
print('JSON',h(D/'review-independent-v1.json'))
print('MD',h(D/'review-independent-v1.md'))
