from pathlib import Path
import json,hashlib,math,re
C=Path('/home/sgusev/work/minlp-campaign')
P=C/'count-frontier/scip-corrected-ab5d7f0d'
R=P/'root-metrics-40909287519'
A=P/'decision-investigation/40909287519/author-audit'
D=Path(__file__).parent/'scip-count-frontier-corrected-40909287519'
D.mkdir(exist_ok=True)
MP=R/'root-metrics-prejudgment-v1.json';QP=R/'root-paired-limit-quality-v1.json';AP=A/'audit-data.json';PP=A/'process-warning-disposition-v1.json'
load=lambda p:json.loads(p.read_text())
M,Q,AU,PD=map(load,[MP,QP,AP,PP])
input_paths=[MP,QP,AP,PP]
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-frontier-ab5-40909287519-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
def write(name,*args,**kwargs):(D/name).write_text(table(*args,**kwargs))
co=M['original_cohort'];noise=M['current_source_bound_self_noise'];c1=M['completed_control1_context'];c2=M['completed_control2_context']
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',c1['full']),('Control 2 full',c2['full']),('Feature original TEN',co['metrics']),('Matching TEN self',noise['original_cohort']),('Control 1 original TEN',c1['current_original_cohort_metrics']),('Control 2 original TEN',c2['current_original_cohort_metrics'])]
write('summary.tex','Official rounded-CSV full and original ten-case scores. Feature, matching self and both completed controls are distinct observations sharing one cached BASE counted once. The TEN remains nine finished and one limited, with ratios one in each comparison; full-self noise does not replace matching-TEN noise. This table makes no recommendation.','summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views])
rows=[]
for r in co['rows']:
 for arm,label in [('base','BASE'),('cand','Feature')]:rows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_gap']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective'],13),fmt(r[arm+'_bound'],13),fmt(r['ref_primal']) if arm=='base' else '',fmt(r['ref_dual']) if arm=='base' else ''])
write('cohort.tex','All ten original cases, shown once with both arms. Nine remain solved with the same native scalars, nodes and rounded CSV times. The limited cardqp case retains its incumbent but has a weaker bound and fewer nodes. Missing CSV gaps remain dashes; membership is prospective scope, not runtime activation.','cohort',r'@{}p{0.16\textwidth}lrrrrrrr@{}','Instance & Arm/class & Time (s) & Gap & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',rows)
losses=M['finished_flips'];rows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature')]:
  x=r['raw'][arm];ref=r['reference'];rows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
write('losses.tex','Both actual proof losses lie outside the TEN and remain charged. Each BASE proof exceeds 55 seconds and is borderline under the fixed rule. The feature retains each incumbent but ends with an open proof bound. Walls are precise saved values, separate from official rounded-CSV scores.','losses',r'@{}p{0.17\textwidth}p{0.21\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',rows)
controls=[]
for ctx in [c1,c2]:
 cp=Path(ctx['snapshot']['path']);input_paths.append(cp);controls.append(load(cp))
rows=[]
for r in losses:
 name=r['instance']
 for label,rr in [('Feature',r)]+[(f'Control {i+1}',next(v for v in cm['finished_flips'] if v['instance']==name)) for i,cm in enumerate(controls)]:
  x=rr['raw']['cand'];rows.append([path(name) if label=='Feature' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound'])])
write('control-losses.tex','Both completed empty-option controls repeat both outside-cohort loss classes. Exact candidate nodes, bounds and wall times remain different observations; repeated classes establish neither a unique cause nor equal execution, zero marginal feature cost or a loss waiver.','control-losses',r'@{}p{0.17\textwidth}p{0.23\textwidth}rrrr@{}','Instance & CAND observation/status & Wall (s) & Nodes & Incumbent & Bound',rows)
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']]
  entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference':r['reference_primal'],'base':r['raw']['base'][value],'cand':r['raw']['cand'][value],'base_gap':r[gap]['base'],'cand_gap':r[gap]['cand']})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
write('quality.tex','All 317 directional entries across 303 adverse paired-limit cases: 30 worse incumbents and 287 weaker bounds, with 14 overlapping cases. One case is inside the TEN and 302 are outside. Senses copy canonical quality rows even when a reference is absent. Reference is feasible primal. A dash remains missing; finite zero is retained. Exact saved records retain both references, processes and finite/missing fields.','quality',r'@{}p{0.17\textwidth}clcrrrrr@{}','Instance & Sense & Kind & In? & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],'yes' if r['in_original_cohort'] else 'no',fmt(r['reference']),fmt(r['base']),fmt(r['cand']),fmt(r['base_gap'],6),fmt(r['cand_gap'],6)] for r in entries])
q=Q['summary'];t=Q['declared_cohort'];o=Q['outside_cohort'];rows=[]
for title,v in [('Full',q),('TEN',t),('Outside TEN',o)]:
 for label,b,c in [('Paired limits',v['instances'],v['instances']),('Known references',v['with_reference'],v['with_reference']),('Incumbents',*v['incumbents']),('Mean final gap',*v['final_gap']),('Mean primal gap',*v['primal_gap']),('Mean dual gap',*v['dual_gap'])]:rows.append([title+' '+label,fmt(b,12),fmt(c,12)])
write('quality-summary.tex','Saved paired-limit summaries. All three full means worsen. The TEN has one paired limit: its final and dual-reference gaps worsen while its incumbent and primal-reference gap stay unchanged. A finite bound disappears outside the TEN; no incumbent appears or disappears. Proof losses and new watchdog risk remain separate.','quality-summary',r'@{}p{0.48\textwidth}rr@{}','Quantity & BASE & Feature CAND',rows)
r=Q['all_rows']['qspp_0_14_0_1_10_1'];rows=[['Objective sense',r['sense'],r['sense']],['Feasible primal reference',fmt(r['reference_primal']),fmt(r['reference_primal'])],['Saved dual reference',fmt(r['reference_dual']),fmt(r['reference_dual'])],['Incumbent',fmt(r['raw']['base']['objective'],13),fmt(r['raw']['cand']['objective'],13)],['Bound',fmt(r['raw']['base']['bound'],15),fmt(r['raw']['cand']['bound'],15)],['Nodes',fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])],['Final gap',fmt(r['final_gap']['base'],15),fmt(r['final_gap']['cand'],15)],['Primal-reference gap',fmt(r['primal_gap']['base'],15),fmt(r['primal_gap']['cand'],15)],['Dual-reference gap',fmt(r['dual_gap']['base'],15),fmt(r['dual_gap']['cand'],15)]]
write('availability.tex',r'The sole finite-bound disappearance, on qspp\_0\_14\_0\_1\_10\_1 outside the TEN. The candidate bound is missing, not finite zero; the incumbent remains 1426. The case remains in all adverse quality and availability counts.','availability',r'@{}p{0.42\textwidth}rr@{}','Field & BASE & Feature CAND',rows)
wrong=[];errors=[]
for r in AU['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];out=wrong if r['base']['class']=='wrong' else errors
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','Feature CAND')]:
  x=r[arm];out.append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
write('wrong-canaries.tex','All four inherited wrong identities individually match accepted AB5 self scalar/node/status/return/kill tuples. Each is minimization, optimal, nonkilled and return zero, with objective equal to bound. They remain wrong under the recorded checker; saved scalar DATA does not reconstruct final original points.','wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrong)
write('error-canaries.tex','All seven inherited errors individually match accepted AB5 self. All are minimization, nonkilled and lack final status/nodes. Four tanh-reader cases and the vararg-reader case return zero without success. The two numerical LP errors return 255 with parsed scalars; LP 2021/node 688 and LP 8016/node 1616 are counters, not return codes.','errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',errors)
write('warnings.tex',"All seven retained startup-warning frames: six literal self matches and the separately reviewed new 25k frame. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. They reject an initial candidate before presolving, not an accepted final incumbent or infeasibility certificate. Incomplete normal self stdout prevents a first-occurrence claim.",'warnings',r'@{}p{0.24\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',[[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']])
write('actual-costs.tex','All three uncapped wall increases above five seconds, each outside the TEN. None meets both strict severe conditions. All return normally and are nonkilled. The two solved cases retain their scalar/node tuples; telecom remains limited at zero nodes without scalars. Costs remain real without a causal attribution.','costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['base_wall'],12),fmt(r['cand_wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}')
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def value(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
write('new-process.tex',r'Four saved observations on acopf\_caseactivsg25k\_qcqp: both accepted self arms, current BASE and current feature CAND. The current new watchdog identity loses normal return and final fields despite an elapsed increase below five seconds. The immutable initial UNRESOLVED screen, separate process dispositions and final recorded-DATA consistency remain distinct stages; none waives the unknown process risk.','process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[value(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields])
# Output only a custody summary on stdout; the combined-packet owner owns all manifests.
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps({'helper':{'path':str(Path(__file__)),'sha256':sha(Path(__file__))},'inputs':{str(p):sha(p) for p in input_paths},'outputs':{p.name:sha(p) for p in sorted(D.glob('*.tex')) if p.name!='results.tex'},'tex_table_count':len([p for p in D.glob('*.tex') if p.name!='results.tex']),'directional_rows':len(entries),'adverse_cases':len(Q['all_adverse_rows']),'limits':'Saved-record transcription only; no recommendation, raw/source/math/calculator/test/solver replay.'},indent=2))
