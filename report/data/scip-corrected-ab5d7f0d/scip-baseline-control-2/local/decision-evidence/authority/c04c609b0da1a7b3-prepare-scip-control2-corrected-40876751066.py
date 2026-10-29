"""External corrected SCIP temporal control2 report; saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');O=C/'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-2/40876751066';R=O/'root-metrics';AR=O/'author-audit';IR=O/'independent-reader'
OUT=C/'scip-baseline-transition/report-preparation/scip-control2-corrected-40876751066';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v2.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json'
M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);I=read(R/'root-evidence-index-v1.json');ROOT=read(R/'root-data-audit-receipt-v1.json')
SELF_DIR=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550');SELF_RUN=read(SELF_DIR/'run.json');selfref=M['current_source_bound_self_reference'];contexts=M['descriptive_original_feature_contexts']
assert M['recommendation'] is None and M['source_both_arms']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and M['actual_run_metadata']['arms']['base']['opts']==M['actual_run_metadata']['arms']['cand']['opts']=={}
assert M['actual_fresh_arm_context']['count']==4
assert len(M['finished_flips'])==2 and all(x['direction']=='loss' and x['borderline'] for x in M['finished_flips'])
assert len(Q['all_worse_incumbents'])==33 and len(Q['all_weaker_bounds'])==289 and len(Q['all_adverse_rows'])==304
PREFIX='data/scip-corrected-ab5d7f0d/scip-baseline-control-2/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-control2-ab5-40876751066-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
(OUT/'summary.tex').write_text(table('Official rounded-CSV full-set control and accepted AB5 self-reference scores. Both compare fresh CAND observations with the same fixed actual BASE; the reused BASE counts once. Control evidence does not replace the self noise reference or supply a feature decision.',
 'summary',r'@{}p{0.22\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in [('Control 2 full',M['full']),('Frozen AB5 self full',selfref['full'])]]))
ctxrows=[]
for name,x in contexts.items():
 m=x['current_control_metrics'];s=x['accepted_self_metrics'];ctxrows.append([path(name),str(x['count']),str(m['finished']['base'])+r'$\to$'+str(m['finished']['cand']),fmt(m['sgm_ratio'],13),str(m['both_finished']),fmt(m['both_finished_sgm_ratio'],13),fmt(s['sgm_ratio'],13),fmt(s['both_finished_sgm_ratio'],13)])
(OUT/'contexts.tex').write_text(table('Eight fixed original feature declarations, used only as descriptive contexts. They overlap, cannot be summed and are not an affected or activation cohort for the control. Each matching self ratio uses its own frozen rows. All context finished counts stay unchanged; one-row common views remain individual context. Aliases excludes fuzzy.',
 'contexts',r'@{}p{0.21\textwidth}rlrrrrr@{}','Context & $n$ & Finished & Control ratio & Common $n$ & Common ratio & Self ratio & Self common',ctxrows))
lossrows=[]
for r in M['finished_flips']:
 assert not r['descriptive_contexts']
 for arm,label in [('base','BASE'),('cand','Control CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside all eight descriptive contexts. BASE finishes exceed 55 seconds and are borderline under the fixed protocol. Same incumbents do not erase raw losses, changed node progress or open candidate bounds. Recorded causes remain unknown.',
 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
short={'boolean-lowreach':'B','reflection-rescue':'R','grid-counts':'G','binary-aliases':'A','integer-energy':'E','integer-quadratic':'Q','finite-fibers':'F','potts-elimination':'P'}
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canon=Q['all_rows'][r['instance']];assert canon['sense']==r['sense']
  entries.append({'instance':r['instance'],'descriptive_contexts':r['descriptive_contexts'],'sense':canon['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==322 and len(overlap)==18
(OUT/'quality.tex').write_text(table('All 322 directional entries across 304 adverse paired-limit cases: 33 worse incumbents and 289 weaker bounds, with 18 overlaps. Codes B, R, G, A, E, Q, F and P denote Boolean, reflection, grid, aliases, energy, integer quadratic, fibers and Potts, respectively. Contexts may overlap. A dash means none, not zero effect. Senses copy canonical rows even when references are missing. Reference is feasible primal; complete records retain both references, availability and processes.',
 'quality',r'@{}p{0.17\textwidth}p{0.05\textwidth}clrrrrr@{}','Instance & Ctx. & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),path('+'.join(short[n] for n in r['descriptive_contexts'])) if r['descriptive_contexts'] else '---',r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary']
(OUT/'quality-summary.tex').write_text(table(r'Saved full paired-limit summary. All three means worsen. Incumbents remain 633 with no incumbent or finite-bound availability change. The sole favorable polygon100 lower bound remains beside all adverse rows. Means do not erase individual deficits.',
 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Control CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]]))
wrongrows=[];errorrows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];iswrong=r['base']['class']=='wrong'
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','Control CAND')]:
  x=r[arm];(wrongrows if iswrong else errorrows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table('All four inherited wrong identities in accepted self BASE and both control arms. All are minimization, optimal, nonkilled, return zero and objective equal to bound. Individually matched nonclock tuples remain reference-classified wrong; equal source and counts are no waiver or fresh final-point proof.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrongrows))
(OUT/'error-canaries.tex').write_text(table('All seven inherited errors individually matched to accepted self. All are minimization, nonkilled and lack parsed native status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 with parsed scalars. Missing values remain dashes.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',errorrows))
(OUT/'warnings.tex').write_text(table("All seven retained startup-warning frames: six literal self matches and one newly retained 25k frame. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. The initial candidate is rejected before presolving; no final accepted incumbent or infeasibility certificate is supplied. Normal self full stdout is unavailable, so no retained 25k match does not prove first occurrence.",
 'warnings',r'@{}p{0.24\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',
 [[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']]))
costrows=[]
for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']:
 assert not r['descriptive_contexts'];b=r['raw']['base'];c=r['raw']['cand'];costrows.append([path(r['instance']),fmt(b['wall'],12),fmt(c['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(b['solver_time']),fmt(c['solver_time'])])
(OUT/'actual-costs.tex').write_text(table('Both primary all-class uncapped wall increases above five seconds, outside all eight contexts. Both return normally and remain limited. Truck has zero nodes and no scalars; supplychain has one node and finite incumbent/bound. Neither meets both strict severe conditions. Actual costs and unknown causes remain.',
 'costs',r'@{}p{0.24\textwidth}rrrrrr@{}','Instance & BASE & CAND & Increase (s) & Ratio & BASE & CAND',costrows,r' & \multicolumn{2}{c}{Actual wall (s)} & & & \multicolumn{2}{c}{Native solver (s)}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. Control BASE is the exact reused self BASE. The extra 1.9789095509331673 seconds is below the wall gate, but loss of normal return and final status/nodes remains adverse. No known-kill or harmlessness waiver applies.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Control CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
F_FILE=R/'four-fresh-arm-context-v1.json';F=read(F_FILE);C1_FILE=C/'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688/root-metrics/root-metrics-prejudgment-v1.json';C1=read(C1_FILE);OP_FILE=O/'operator-DATA-acceptance-v1.json';OP=read(OP_FILE)
# All values below are transcribed from the accepted descriptive packet.
extra=table('Saved paired-limit means for the eight descriptive contexts. Display uses six significant digits; exact values stay in analysis. Contexts overlap. Energy has two paired limits but no finite references, so primal/dual means are N/A; integer-quadratic has no paired limits and all its means are N/A. Dashes are missing, not zero.', 'context-quality',r'@{}p{0.21\textwidth}rrrrrrrr@{}','Context & Pairs & Refs & BASE & CAND & BASE & CAND & BASE & CAND',[[path(n),str(x['instances']),str(x['with_reference']),*[fmt(v,6) for k in ['final_gap','primal_gap','dual_gap'] for v in x[k]]] for n,x in Q['descriptive_contexts'].items()],r' & & & \multicolumn{2}{c}{Final gap} & \multicolumn{2}{c}{Primal distance} & \multicolumn{2}{c}{Dual distance}')
a57=contexts['binary-aliases'];extra+=table('All 57 unchanged original aliases-context rows, used descriptively for this empty-option control. Membership is not activation or an affected control cohort and does not determine a feature recommendation. Rounded CSV fields are shown; exact scalars, references and original sense remain in canonical saved records. Fuzzy is outside this declaration.', 'aliases57',r'@{}p{0.23\textwidth}llrrrrrr@{}','Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',[[path(r['instance']),r['base_class'],r['cand_class'],fmt(r['base_time']),fmt(r['cand_time']),fmt(r['base_gap'],6),fmt(r['cand_gap'],6),fmt(r['base_nodes']),fmt(r['cand_nodes'])] for r in a57['current_control_rows']],r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}')
with (OUT/'contexts.tex').open('a') as f:f.write(extra)
polygon=Q['all_rows']['polygon100']
with (OUT/'quality-summary.tex').open('a') as f:f.write(table('The sole favorable paired-limit direction is polygon100 lower bound. It remains beside every adverse row, without cause, feature or baseline-correctness credit.', 'favorable-bound',r'@{}p{0.30\textwidth}crrr@{}','Instance & Sense & BASE lower & CAND lower & Ref. primal',[[path('polygon100'),polygon['sense'],fmt(polygon['raw']['base']['bound'],13),fmt(polygon['raw']['cand']['bound'],13),fmt(polygon['reference_primal'],13)]]))
armnames={'self_BASE':'Self BASE','self_CAND':'Self CAND','control1_CAND':'Control 1 CAND','control2_CAND':'Control 2 CAND'};armcodes={n:'S'+str(i) for i,n in enumerate(F['arm_order'])}
(OUT/'fresh-arms.tex').write_text(table('Four actual fresh AB5 baseline arm observations from three dedicated workflows, all empty-option and matching profile. S0 is the one cached BASE counted once; S1,S2,S3 are fresh CAND arms. This declared self/control series is not every solver execution in the campaign and not four statistically independent samples.', 'fresh-arms',r'@{}p{0.30\textwidth}rrrrrr@{}','Actual fresh arm & Run & Solved & Limit & Wrong & Error & Kills',[[armcodes[a['id']]+' '+armnames[a['id']],str(a['run_id']),str(a['classes']['solved']),str(a['classes']['limit']),str(a['classes']['wrong']),str(a['classes']['error']),str(len(a['every_killed_record']))] for a in F['arms']]))
pairrows=[];paircostrows=[]
for name,p in F['six_chronological_pair_scopes'].items():
 m=p['CSV_metrics_unchanged_cf826'];w=p['uncapped_all1609_raw_wall_comparison'];assert not w['strict_severe'];pair=armcodes[p['earlier_arm']]+r'$\to$'+armcodes[p['later_arm']];pairrows.append([pair,str(m['finished']['base'])+r'$\to$'+str(m['finished']['cand']),fmt(m['sgm_ratio'],13),str(m['both_finished']),fmt(m['both_finished_sgm_ratio'],13),str(len(p['all_class_changes'])),str(len(w['every_increase_over5s'])),'0'])
 for r in w['every_increase_over5s']:
  paircostrows.append([pair,path(r['instance']),r['earlier_class']+r'$\to$'+r['later_class'],fmt(r['earlier_wall'],12),fmt(r['later_wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],10),str(r['raw']['earlier']['killed']).lower()+r'$\to$'+str(r['raw']['later']['killed']).lower()])
(OUT/'pairwise-context.tex').write_text(table('Six explicitly bounded descriptive pairs among four fresh arms. S0/S1 are self BASE/CAND; S2/S3 are control 1/2 CAND. Only S0 to S3 is the primary control-2 comparison. Other pairs are separate saved contexts, not replacement BASE/noise, independent estimates or feature decisions. Common counts and class changes remain pair-specific.', 'six-pairs',r'@{}l l r r r r r r@{}','Pair & Finished & Full ratio & Common $n$ & Common ratio & Class changes & Costs $>5$s & Severe',pairrows)+table('Every uncapped wall increase above five seconds in all six saved pairs. Repeated cases across pairs are different comparison boundaries, so rows/costs must not be summed. No pair has a strict greater-than-two-times plus greater-than-five-seconds slowdown. The kill column preserves process differences; unchanged source or other-arm records do not waive them.', 'six-pair-costs',r'@{}l p{0.20\textwidth}l r r r r p{0.10\textwidth}@{}','Pair & Instance & Class & Earlier (s) & Later (s) & Increase (s) & Ratio & Killed',paircostrows))
feature_meta=[('Boolean feature',40799722530,C/'scip-boolean/scip-corrected-ab5d7f0d/root-metrics-40799722530/root-metrics-prejudgment-v1.json'),('Reflection feature',40801619924,C/'reflection-rescue/scip-corrected-ab5d7f0d/root-metrics-40801619924/root-metrics-prejudgment-v1.json'),('Grid feature',40806296755,C/'scip-grid-counts/scip-corrected-ab5d7f0d/root-metrics-40806296755/root-metrics-prejudgment-v1.json'),('Aliases feature',40809990538,C/'binary-aliases/scip-corrected-ab5d7f0d/root-metrics-40809990538/root-metrics-prejudgment-v1.json'),('Integer-energy feature',40822143774,C/'integer-energy/scip-corrected-ab5d7f0d/root-metrics-40822143774/root-metrics-prejudgment-v1.json'),('Integer-quadratic feature',40823027721,C/'integer-quadratic/scip-corrected-ab5d7f0d/root-metrics-40823027721/root-metrics-prejudgment-v1.json'),('Finite-fibers feature',40822498108,C/'finite-fibers/scip-corrected-ab5d7f0d/root-metrics-40822498108/root-metrics-prejudgment-v1.json'),('Potts feature',40822506191,C/'potts-elimination/scip-corrected-ab5d7f0d/root-metrics-40822506191/root-metrics-prejudgment-v1.json')]
feature_meta[-1]=('Potts feature',40822506191,C/'potts-elimination/scip-corrected-ab5d7f0d/root-metrics-40822506191/root-metrics-prejudgment-v1.json')
timeline=[{'label':'Self BASE and self CAND','run':40779254550,'fresh_baseline_arms':2,'started':SELF_RUN['started'],'finished':SELF_RUN['finished'],'role':'Whole self workflow window; individual arm start/finish not recorded.'},{'label':'Control 1 CAND','run':40817702688,'fresh_baseline_arms':1,'started':C1['actual_run_metadata']['started'],'finished':C1['actual_run_metadata']['finished'],'role':'Fresh baseline CAND with cached self BASE.'}]
for label,run,p in feature_meta:
 x=read(p)['actual_run_metadata'];timeline.append({'label':label,'run':run,'fresh_baseline_arms':0,'started':x['started'],'finished':x['finished'],'role':'Selected descriptive feature workload only; not an exhaustive occupancy trace.'})
a61meta=C/'integer-aggregate-row/scip-corrected-ab5d7f0d/root-metrics-40848954543/root-metrics-prejudgment-v1.json';x=read(a61meta)['actual_run_metadata'];timeline.append({'label':'a61 aggregate revision','run':40848954543,'fresh_baseline_arms':0,'started':x['started'],'finished':x['finished'],'role':'Distinct feature revision measurement, not a fresh baseline replicate.'});x=M['actual_run_metadata'];timeline.append({'label':'Control 2 CAND','run':40876751066,'fresh_baseline_arms':1,'started':x['started'],'finished':x['finished'],'role':'Fourth actual fresh baseline arm; cached BASE counted once.'});timeline.sort(key=lambda r:r['started'])
(OUT/'timeline.tex').write_text(table('Selected actual producing-run windows from saved same-host naive metadata, ordered by those recorded starts rather than submission order. Self contains two arms without separate arm timestamps. Feature rows are selected workload context, not an exhaustive queue/occupancy trace or additional baseline observations. GitHub UTC timestamps are separate and not converted or compared as solver-window timestamps.', 'timeline',r'@{}p{0.23\textwidth}rp{0.24\textwidth}p{0.24\textwidth}r@{}','Producing run & ID & Recorded start & Recorded finish & Fresh arms',[[r['label'],str(r['run']),path(r['started']),path(r['finished']),str(r['fresh_baseline_arms'])] for r in timeline]))
results=r'''\subsection{Corrected SCIP control 2: completed descriptive evidence}

Run \texttt{40876751066} is the second requested corrected-source SCIP
temporal control, logical slot \path{scip-2}. Both sources are
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, with empty options.
Final ROOT DATA \texttt{39b4096f}, author \texttt{28a8214d}, independent
\texttt{4c62d521}, identity \texttt{752eee68} and numerical peer
\texttt{bf476f42} bind its recorded evidence. Operational preservation
\texttt{2f32b2ba} and completed DATA acceptance \texttt{bb456815} retain
separate roles. This is descriptive control evidence, not a feature
ON/OFF judgment, source/default change, new noise reference, cache/freeze
or master/feature-ledger event. No PR or merge is attached.

Harness \texttt{25583189} records full 1609, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \texttt{ec76801e5129}.
The actual producing window is \path{2026-10-29T12:07:23.023211} to
\path{2026-10-29T12:45:36.854266}. These are naive run-metadata strings,
not UTC-converted arm timestamps or evidence of physical affinity,
isolation, workload overlap or a timing cause. Earlier GitHub workflow
UTC start \path{2026-10-29T12:51:24Z} and running observation
\path{2026-10-29T16:15:04.009709+00:00} have distinct operational roles;
submission/workflow clocks do not supply solver execution order or FIFO.

All 1609 BASE objects, original raw lines and 16090 BASE/reference CSV
fields match accepted own BASE \texttt{40779254550}, retaining its naive
measured string \path{2026-10-28T20:51:00.895387}. No fresh BASE is run.
Actual freeze \texttt{aefbdd9f} and row-44 acknowledgement
\texttt{cf7d1adb} remain authoritative. AB5 self remains the only
source/profile-bound noise and cache reference. Old a767/820 or
48-worker observations are neither substituted nor pooled.

\subsection{Four fresh arms and six separate comparison boundaries}

\input{INCLUDE_PREFIXfresh-arms}
\input{INCLUDE_PREFIXtimeline}
\input{INCLUDE_PREFIXpairwise-context}

The declared corrected-source series has four actual fresh arms across
three dedicated workflows: self BASE, self CAND, control-1 CAND and
control-2 CAND. Cached BASE counts once even when copied into many
comparisons. Feature CANDs and the source-transition comparison have
other roles and are not added to this series. The user's four extra
controls remain two Discopt and two SCIP workflows; the mandatory new
self is additional qualification, not a fifth extra control. Discopt's
origin BASE plus D1 and D2 CANDs are three fresh observations.
Administrative recovery \texttt{40655812264} adds zero solver observations.

Only S0 to S3, frozen self BASE to control-2 CAND, is the primary pair.
The six saved pairs retain their own earlier/later counts, common sets,
ratios and uncapped costs; they must not be summed or silently swapped.
The context receipt \texttt{a44b9651} checks metadata, unchanged-calculator
pair derivation and exact scalar/wall comparison. It is not a new full
raw warning/parser audit, quality-direction proof or final-point replay.
Every arm's existing full DATA and current individual process review
retain their own authority.

In S2 to S3, \path{supplychainr1_053050} rises from
$60.54930990305729$ to $78.9427118820604$ seconds: an actual
$18.39340197900311$-second cost, below twice the earlier arm. Both are
normal limited records at one node, with incumbent $5298361.58299343$
and bound $2475093.65643124$; native solver time changes
$60.42\to78.81$. In the primary S0 to S3 pair its earlier wall is instead
$72.85350279300474$, giving $6.08920908905566$ extra seconds. This
boundary difference is explicit; the 60-second unfinished score penalty
neither erases an actual overrun nor makes these two costs contradictory.

No one of the six pairs meets both strict $t_{\rm later}>2t_{\rm earlier}$
and increase above five seconds. Every actual increase above five seconds
still appears. S0 to S1 includes the $51.94920808402821$-second 70k
normal-to-watchdog change; its separate earlier DATA qualification is
retained, not a waiver for control 2. Equal source and selected terminal
values establish neither identical work nor zero overhead, independence,
a distribution, confidence interval, unique cause or marginal feature cost.

\subsection{Primary full results and eight descriptive contexts}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcontexts}

Against the fixed self BASE, verified finishes fall $798\to796$ and
limits rise $800\to802$, with no gains or unverified results. Four wrong
flags and seven errors remain in each arm. Full SGM rises
$13.039947504235268\to13.227323410219793$, ratio $1.0143693757910963$;
common-796 SGM rises $2.1318369435888203\to2.2167304654854245$, ratio
$1.0398217706808717$. These are descriptive outcomes, not a feature
numerical default or a threshold/noise update.

Official scores use rounded CSV walls for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Uncapped wall/process evidence remains separate. Accepted full-self
ratios $1.0002244773630575$ and $1.000615502819398$ keep their frozen
reference role. Control 1 and 2 do not redefine that noise.

The eight unchanged declarations provide descriptive contexts only:
55 Boolean, six reflection, six grid, 57 aliases, six energy, 15
integer-quadratic, 192 fibers and 31 Potts cases. They overlap, are not
a disjoint partition and cannot be summed. There is no affected control
cohort, activation list or outcome-selected subset. Every context retains
its own frozen matching-self rows; full self is not a substitute. All
context finished counts are unchanged. One-row common reflection remains
individual context. Aliases excludes \path{fuzzy}; all its 57 rows are
printed once. The energy context has paired limits but no finite primal
references, while integer-quadratic has no paired limits; missing means
stay N/A, not zero.

\subsection{Both actual proof losses and primary elapsed costs}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXactual-costs}

Both losses are outside all eight contexts. MAX \path{blend480} changes
from BASE optimal at $58.99145361990668$ seconds and 7357 nodes to control
limit at $60.06575307692401$ seconds and 6766 nodes, retaining incumbent
$9.2266004024255$ and open upper bound $9.64136620021135$.
MIN \path{fo8} changes from BASE optimal at $58.48289264505729$ seconds
and 65082 nodes to limit at $60.092939947964624$ seconds and 60504 nodes,
retaining incumbent $22.3818959431557$ and open lower
$19.8777016596537$. Both BASE proofs exceed 55 seconds, so the flips are
borderline; both actual losses and their progress remain charged.

Primary truck wall rises from $99.25464907707646$ to
$105.37313956883736$ seconds, adding $6.11849049176090$.
Supplychain adds $6.08920908905566$ seconds in this same primary pair. Truck has zero nodes and no scalars; supplychain
retains one node and finite scalars. Both return normally and remain
limited. Identical baseline source does not erase any proof, elapsed or
quality deficit and supplies no unique explanation or automatic waiver.

\subsection{Every quality deficit and retained availability}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}

The primary pair has 800 paired limits, 757 with finite saved feasible
references and 633 incumbents in each arm: zero better, 33 worse, 600
same and 167 absent in both. Bounds have one better, 289 worse, 450 same
and 60 absent in both. The 33 incumbent and 289 bound directions overlap
on 18 names: 322 directional entries across 304 adverse cases. No parsed
incumbent or finite-bound availability changes occur. The sole favorable
direction is \path{polygon100}'s lower bound, retained beside all costs
without source or feature attribution. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.650336585461585,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3281687096845785,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5133436878451656.
\end{aligned}
\]
Canonical original senses, both references, finite zero/negative/missing
values, raw walls, nodes, lines and process fields stay in exact saved
quality data. Missing references never default to MIN. Reference
distances are descriptive, not universal proof shortfalls or fresh
original-point certificates. Context labels overlap and do not identify
activation, source cost or causality. No individual deficit is canceled
by a favorable mean or another observation.

\subsection{Control 2's own new watchdog and individual diagnostics}

\input{INCLUDE_PREFIXnew-process}
\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

The current \path{acopf_caseactivsg25k_qcqp} CAND is killed at
$120.13836621795781$ seconds, return $-9$, without final parsed status,
scalars, nodes or solver time. BASE returns normally at
$118.15945666702464$ seconds with zero nodes. Both accepted self arms
return normally. The added $1.9789095509331673$ seconds is below the wall
gate but does not erase the current process/final-field loss. Control 1's
similar occurrence and unchanged source are not an inherited-kill,
harmlessness, cause or release waiver.

The startup candidate is rejected for right-side violation
$0.0361582299280353$ before four fast presolve rounds and the 21.7-second
symmetry marker. It is neither an accepted final incumbent nor an
infeasibility certificate. Initial \texttt{4db5ab41} remains
\texttt{UNRESOLVED}; own current author \texttt{15175c80}, independent
\texttt{117ea202}, final raw \texttt{28a8214d}, independent raw
\texttt{4c62d521} and ROOT \texttt{39b4096f} settle recorded consistency
only. Unknown cause and real process risk remain explicit. Different
70k behavior or another control supplies no waiver.

All four reference-classified wrong identities and seven errors retain
individual accepted-self nonclock tuples/diagnostics. Five unsupported
tanh/vararg reader cases lack final parsed status/scalars despite return
zero. Numerical LPERROR $-6$ retains node 688/LP 2021 with primal/dual
2295891/2287345 and node 1616/LP 8016 with 2354.342/693.0847, returning
255. LP numbers are counters, not error codes. Six retained literal
startup frames match self; the current 25k rejection is separately
qualified. Incomplete normal self stdout prevents a first-occurrence
claim. No flag or warning is a global-correctness certificate, accepted
final point or infeasibility proof.

\subsection{Completed descriptive acceptance and limits}

Preferred metrics-v2 \texttt{2c59fe41} corrects three copied descriptive
fresh-arm fields through additive record \texttt{187a79af}. Actual
calculation already used four arms. Original M-v1 stays preserved;
full/context metrics, quality, walls, source/reference and BASE identity
are unchanged. Completed recorded-DATA roles remain separate from early
preparation and initial screens; there is no pending feature judgment
for this baseline control.

A separately authorized aliases successor uses completed control-2 DATA
in its own feature judgment. This descriptive control report neither
makes nor automatically applies that judgment. Original four requested extra
controls, mandatory corrected self, administrative recovery and historical
source/profile observations keep their distinct counts. No new baseline
event, source/default change, noise/cache refresh, hold release, merge or
experiment is inferred. No raw classification, source, mathematical
proof, test, calculator, solver, live poll, remote or shared-report action
is performed by this saved-value preparation. Safe final records and
immutable snapshots supply portable custody; nested raw/source paths
remain original-custody hash anchors. Actual job progression is separate
from report/PDF completion.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External completed corrected SCIP control2 descriptive saved report','run_id':40876751066,'source_epoch':M['source_epoch'],'logical_slot':'scip-2','recommendation':None,'feature_decision':None,'affected_control_cohort':None,'new_noise_or_freeze':False,'new_master_or_feature_ledger_event':False,'source_both_arms':M['source_both_arms'],'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'full':M['full'],'both_borderline_losses':M['finished_flips'],'descriptive_original_feature_contexts':contexts,'accepted_current_self_reference':selfref,'actual_fresh_arm_context':M['actual_fresh_arm_context'],'four_fresh_arm_pair_context':{'path':str(F_FILE),'sha256':sha(F_FILE),'record':F},'pair_context_independent_receipt':{'path':str(R/'four-fresh-arm-context-receipt-v1.json'),'sha256':sha(R/'four-fresh-arm-context-receipt-v1.json')},'producing_run_timeline':timeline,'paired_quality_summary':q,'descriptive_context_quality':Q['descriptive_contexts'],'all322_directional_entries':entries,'all304_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':polygon,'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'original57_aliases_saved_context':{'path':str(R/'aliases57-control-context-v1.json'),'sha256':sha(R/'aliases57-control-context-v1.json'),'record':read(R/'aliases57-control-context-v1.json')},'incumbent_disappearances':Q['incumbent_disappearances'],'incumbent_appearances':Q['incumbent_appearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_failure_canaries':M['all_wrong_and_error_rows'],'all11_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_literal_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'own_process_resolution':ROOT['individual_process_resolution'],'own_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'final_ROOT_authority':{'path':str(R/'root-data-audit-receipt-v1.json'),'sha256':sha(R/'root-data-audit-receipt-v1.json')},'operator_descriptive_DATA_acceptance':{'path':str(OP_FILE),'sha256':sha(OP_FILE),'record':OP},'preferred_metrics_and_history':{'current':{'path':str(MFILE),'sha256':sha(MFILE)},'retained_v1':{'path':str(R/'root-metrics-prejudgment-v1.json'),'sha256':sha(R/'root-metrics-prejudgment-v1.json')},'metadata_only_correction':{'path':str(R/'fresh-arm-role-prose-clarification-v1.json'),'sha256':sha(R/'fresh-arm-role-prose-clarification-v1.json')}},'precision_roles':'Official CSV scores, uncapped raw walls, exact parsed-scalar sixpair contexts and tolerance/direction paired quality retain separate contracts; no recomputation here.','limits':M['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[AR/'audit-receipt.json',AR/'evidence-index.json',AR/'support-binding.json',Path(__file__),MFILE,QFILE,AFILE,PDFILE,R/'root-data-audit-receipt-v1.json',R/'root-evidence-index-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-original-context-rows-v1.md',R/'aliases57-control-context-v1.json',F_FILE,R/'four-fresh-arm-context-receipt-v1.json',R/'fresh-arm-role-prose-clarification-v1.json',R/'root-metrics-prejudgment-v1.json',R/'peer-metrics-review-v1.json',R/'author-quality-crosscheck-v1.json',R/'metrics-submission-binding-v1.json',AR/'data-audit-receipt-v1.json',AR/'facts.md',IR/'data-receipt-v1.json',IR/'new-kill-individual-review.json',C/'scheduling-transition/review-scip-ab5-control2-actual-40876751066.json',C/'baseline-transition-20261028/epoch-ab5d7f0d/measurement-preservation/scip-baseline-control-2/preservation-40876751066.json',OP_FILE,C1_FILE,C1_FILE.parent/'root-data-audit-receipt-v1.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',C/'baseline-transition-20261028/native-control-submissions/40876751066-running-observation.json',a61meta,*[p for _,_,p in feature_meta],*[Path(x['frozen_declaration']) for x in contexts.values()]]
data_dir=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-2/40876751066');c1_dir=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')
for d in [data_dir,SELF_DIR,c1_dir]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','contexts.tex','losses.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','fresh-arms.tex','timeline.tex','pairwise-context.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for n,l in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',l)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,n))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External completed C2 descriptive draft; portable/layout/single independent saved-to-printed review pending','run_id':40876751066,'source_epoch':M['source_epoch'],'logical_slot':'scip-2','recommendation':None,'numerical_default':None,'feature_decision':None,'new_master_or_feature_ledger_event':False,'affected_control_cohort':None,'new_noise_or_freeze':False,'final_ROOT_authority':analysis['final_ROOT_authority'],'operator_DATA_acceptance':analysis['operator_descriptive_DATA_acceptance'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'all8_descriptive_contexts':contexts,'all8_context_quality':Q['descriptive_contexts'],'coverage_checks':{'primary_full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside8contexts':True,'descriptive_contexts':len(contexts),'contexts_are_not_independent_or_control_affected':True,'all57_aliases_rows_printed_once':True,'primary_costs_over5':2,'primary_strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':33,'weaker_bounds':289,'directional_entries':322,'adverse_cases':304,'overlap_names':overlap,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all3_full_mean_gaps_worsen':True,'sole_favorable_bound':'polygon100','wrong_each':4,'errors_each':7,'individual_failure_identities':11,'warning_frames':7,'own_new25k_unknownrisk_retained':True,'fresh_actual_baseline_arms':4,'dedicated_newsource_workflows':3,'cached_BASE_count':1,'six_separate_saved_pair_boundaries':6,'strict_severe_every_pair':0,'all_pair_wall_costs_retained':True,'no_scalar_pair_comparison_is_new_DATA_or_quality_direction':True,'admin_recovery_extra_measurements':0},'preferred_metadata_correction':analysis['preferred_metrics_and_history'],'paired_data_precision_role':analysis['precision_roles'],'own_process_resolution':ROOT['individual_process_resolution'],'source_original_custody':'Nested raw/source/template paths remain original-custody hashes only. Actual final DATA and current process roles supersede prior preparation, without rewriting old bytes or adding a gate. Mutable live ready/source/raw not read.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['W/source-map/ledger/PR/queue/server edits','Feature recommendation/default','Baseline/source/cache/noise/freeze or automaticrescore event','Raw3218/source/math/test/calculator/solver replay','Sixpair as independence/distribution/cause/marginalfeaturecost proof','New runtime/queue/report/PDF gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Completed corrected SCIP control 2: descriptive saved report

Final ROOT 39b4096f, author 28a8214d, independent 4c62d521, identity 752eee68 and numerical peer bf476f42 bind current recorded DATA. Operational preservation 2f32b2ba and completed DATA acceptance bb456815 are distinct roles. Both sources are AB5 with empty options, harness 255, full 1609, 60 seconds, 24 automatic workers, CPU null, 16000 MB, no fresh BASE and exact own BASE/noise 40779254550. No feature recommendation/default, master/feature ledger, new baseline/noise/cache/freeze or automatic rescore event occurs.

Fifteen preferred files retain primary finishes 798 to 796, no gains, two borderline losses outside all eight contexts, both actual costs without strict severe slowdown, and 322 directions across 304 adverse cases with 18 overlaps. No scalar availability changes occur; all three full means worsen. Polygon100 is the sole favorable bound. The control's own initial UNRESOLVED, current process disposition, warning and final DATA stages retain the new 25k unknown risk. Unchanged source, control 1 or 70k recovery supplies no waiver. All 11 failure identities and seven literal warning frames stay individually qualified.

Eight fixed feature declarations are descriptive contexts, not an affected control cohort or disjoint partition. They overlap and use their own matching self rows. All scores and quality summaries remain, including all 57 aliases rows once. Energy has missing-reference means and integer-quadratic has empty-paired means; N/A stays distinct from zero. No activation or feature decision follows.

The actual corrected-source series has four fresh arms across three dedicated workflows, with cached BASE counted once. Six saved earlier/later pairs retain separate scores, common sets, class changes and every raw cost; no pair meets both strict greater-than-two-times and greater-than-five-added-seconds conditions. Control-1 CAND to control-2 CAND supplychain adds 18.39340197900311 seconds, separately from fixed-BASE to C2 CAND's 6.08920908905566 seconds. This context is not new raw/quality certification, statistical independence, causal apportionment or marginal feature-cost evidence. Workflow UTC and solver-naive timestamps retain separate roles; no FIFO or individual self-arm window is inferred.

Preferred M-v2 corrects copied fresh-arm count/future-role metadata only through 187a79af. Original M-v1 stays preserved; metrics, data, quality, walls and BASE are unchanged. Final descriptive DATA acceptance is complete, without a pending feature judgment or new execution gate. A separately authorized aliases successor uses C2 DATA in its own judgment; this report makes no automatic rescore or extra experiment.

Use prefix data/scip-corrected-ab5d7f0d/scip-baseline-control-2/local/decision-evidence/. Safe portable inputs, matching 11pt A4 preview and one bounded independent saved-to-printed/prose/custody/layout peer remain pending. No raw/source/math/test/calculator/solver/remote/shared action.
''')
print(json.dumps({'inputs':len(inputs),'unique_inputs':len(checklist['input_hash_manifest']),'outputs':len(outputs),'checklist':sha(OUT/'checklist.json')},indent=2))
