"""External corrected SCIP temporal control1 report; saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');O=C/'supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688';R=O/'root-metrics';AR=O/'author-audit';IR=O/'independent-reader'
OUT=C/'scip-baseline-transition/report-preparation/scip-control1-corrected-40817702688';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json'
M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);I=read(R/'root-evidence-index-v1.json');ROOT=read(R/'root-data-audit-receipt-v1.json')
SELF_DIR=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550');SELF_RUN=read(SELF_DIR/'run.json');selfref=M['current_source_bound_self_reference'];contexts=M['descriptive_original_feature_contexts']
assert M['recommendation'] is None and M['source_both_arms']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and M['actual_run_metadata']['arms']['base']['opts']==M['actual_run_metadata']['arms']['cand']['opts']=={}
assert M['actual_fresh_arm_context']['count']==3 and M['actual_fresh_arm_context']['control2_actual_run_or_outcomes'] is None
assert len(M['finished_flips'])==2 and all(x['direction']=='loss' and x['borderline'] for x in M['finished_flips'])
assert len(Q['all_worse_incumbents'])==30 and len(Q['all_weaker_bounds'])==281 and len(Q['all_adverse_rows'])==296
PREFIX='data/scip-corrected-ab5d7f0d/scip-baseline-control-1/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-control1-ab5-408177-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
(OUT/'summary.tex').write_text(table('Official rounded-CSV full-set control and accepted AB5 self-reference scores. Both compare fresh CAND observations with the same fixed actual BASE; the reused BASE counts once. Control evidence does not replace the self noise reference or supply a feature decision.',
 'summary',r'@{}p{0.22\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in [('Control 1 full',M['full']),('Frozen AB5 self full',selfref['full'])]]))
ctxrows=[]
for name,x in contexts.items():
 m=x['current_control_metrics'];s=x['accepted_self_metrics'];ctxrows.append([path(name),str(x['count']),str(m['finished']['base'])+r'$\to$'+str(m['finished']['cand']),fmt(m['sgm_ratio'],13),str(m['both_finished']),fmt(m['both_finished_sgm_ratio'],13),fmt(s['sgm_ratio'],13),fmt(s['both_finished_sgm_ratio'],13)])
(OUT/'contexts.tex').write_text(table('Four original feature declarations, used only as descriptive control contexts. They overlap, cannot be summed, and are not a control affected or activation cohort. Each matching self ratio uses its own exact frozen rows, separately from full self. No context finish changes here; aliases excludes fuzzy.',
 'contexts',r'@{}p{0.22\textwidth}rlrrrrr@{}','Context & $n$ & Finished & Control ratio & Common $n$ & Common ratio & Self ratio & Self common',ctxrows))
lossrows=[]
for r in M['finished_flips']:
 assert not r['descriptive_contexts']
 for arm,label in [('base','BASE'),('cand','Control CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside all four descriptive contexts. BASE finishes exceed 55 seconds and are borderline under the fixed protocol. Same incumbents do not erase raw losses, changed node progress or open candidate bounds. Recorded causes remain unknown.',
 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
short={'boolean-lowreach':'B','reflection-rescue':'R','grid-counts':'G','binary-aliases':'A'}
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canon=Q['all_rows'][r['instance']];assert canon['sense']==r['sense']
  entries.append({'instance':r['instance'],'descriptive_contexts':r['descriptive_contexts'],'sense':canon['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==311 and len(overlap)==15
(OUT/'quality.tex').write_text(table('All 311 directional entries across 296 adverse paired-limit cases: 30 worse or absent incumbents and 281 weaker bounds, with 15 overlaps. Context labels B/R/G/A mean Boolean/reflection/grid/aliases and may overlap; a dash means none, not zero effect. Senses copy canonical rows even when references are missing. Reference is feasible primal; complete records retain both references, availability and processes.',
 'quality',r'@{}p{0.21\textwidth}cclrrrrr@{}','Instance & Context & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),'+'.join(short[n] for n in r['descriptive_contexts']) or '---',r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary']
(OUT/'quality-summary.tex').write_text(table(r'Saved full paired-limit summary. All three means worsen; a parsed incumbent disappears on radar-2000-10-a-6\_lat\_7. No incumbent appears and no finite bound appears or disappears. Aggregate means do not erase individual deficits.',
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
 [[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_initial_warning_frames']]))
costrows=[]
for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']:
 assert not r['descriptive_contexts'];b=r['raw']['base'];c=r['raw']['cand'];costrows.append([path(r['instance']),fmt(b['wall'],12),fmt(c['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(b['solver_time']),fmt(c['solver_time'])])
(OUT/'actual-costs.tex').write_text(table('Both all-class uncapped wall increases above five seconds, outside all four contexts. Each is a normal return-zero, nonkilled native limit with no incumbent/bound and zero nodes. Neither satisfies both strict severe conditions; the actual costs remain. Cause and marginal timing contributions are unknown.',
 'costs',r'@{}p{0.27\textwidth}rrrrrr@{}','Instance & BASE (s) & CAND (s) & Increase (s) & Ratio & BASE solver (s) & CAND solver (s)',costrows))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. Control BASE is the exact reused self BASE. The extra 1.973927617 seconds is below the wall gate, but loss of normal return and final status/nodes remains adverse. No known-kill or harmlessness waiver applies.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Control CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
# A producing-run window is not an observed individual-arm start/finish.
armrows=[]
for r in M['actual_fresh_arm_context']['arms']:
 counts=r['classes'];armrows.append([r['arm'].replace('accepted407792 BASE','Accepted self BASE').replace('accepted407792 selfCAND','Accepted self CAND').replace('control1 408177 CAND','Control 1 CAND'),str(counts['solved']),str(counts['limit']),str(counts['wrong']),str(counts['error']),str(len(r['killed_names']))])
(OUT/'fresh-arms.tex').write_text(table('Exactly three actual fresh corrected-baseline arm observations, with empty options and AB5 throughout. The fixed self BASE is counted once despite copies in later comparisons. These are descriptive observations, not independent samples. Control 2 has no included run or outcome.',
 'fresh-arms',r'@{}p{0.44\textwidth}rrrrr@{}','Actual fresh observation & Solved & Limit & Wrong & Error & Kills',armrows))
feature_meta=[('Boolean feature',40799722530,C/'scip-boolean/scip-corrected-ab5d7f0d/root-metrics-40799722530/root-metrics-prejudgment-v1.json'),('Reflection feature',40801619924,C/'reflection-rescue/scip-corrected-ab5d7f0d/root-metrics-40801619924/root-metrics-prejudgment-v1.json'),('Grid feature',40806296755,C/'scip-grid-counts/scip-corrected-ab5d7f0d/root-metrics-40806296755/root-metrics-prejudgment-v1.json'),('Aliases feature',40809990538,C/'binary-aliases/scip-corrected-ab5d7f0d/root-metrics-40809990538/root-metrics-prejudgment-v1.json')]
timeline=[{'label':'Self BASE and self CAND','run':40779254550,'fresh_baseline_arms':2,'started':SELF_RUN['started'],'finished':SELF_RUN['finished'],'role':'Shared producing-run window only; no separate per-arm execution timestamps.'}]
for label,run,p in feature_meta:
 x=read(p)['actual_run_metadata'];timeline.append({'label':label,'run':run,'fresh_baseline_arms':0,'started':x['started'],'finished':x['finished'],'role':'Intervening feature CAND; reused BASE adds no fresh baseline observation.'})
x=M['actual_run_metadata'];timeline.append({'label':'Baseline control 1 CAND','run':40817702688,'fresh_baseline_arms':1,'started':x['started'],'finished':x['finished'],'role':'One fresh baseline CAND; cached self BASE counted once.'})
(OUT/'timeline.tex').write_text(table('Recorded producing-run windows for the self, intervening first four features and control 1. Timestamps are naive metadata strings, preserved without timezone or occupancy inference. The self window contains two fresh baseline arms; their individual start/finish times are not recorded. Feature rows add no fresh baseline arm, and reused BASE copies are not repeats. This is descriptive chronology, not causal or scheduling authorization.',
 'timeline',r'@{}p{0.25\textwidth}rp{0.24\textwidth}p{0.24\textwidth}r@{}','Producing run & ID & Recorded start & Recorded finish & Fresh baseline arms',
 [[r['label'],str(r['run']),path(r['started']),path(r['finished']),str(r['fresh_baseline_arms'])] for r in timeline]))
results=r'''\subsection{Corrected SCIP control 1: descriptive temporal evidence}

Run \texttt{40817702688} is one baseline-only temporal control in the
existing logical slot \path{scip-1}. Both recorded sources are
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, with empty options.
It supplies descriptive evidence, not a feature ON/OFF judgment, new noise
reference, source/default decision, baseline freeze or additional
master/decision-ledger event. No PR is attached and no merge occurs.

Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
automatic placement and 16000\,MB with recipe \path{ec76801e5129}.
The recorded window is \path{2026-10-29T01:00:41.212810} to
\path{2026-10-29T01:38:53.900790}. These are naive metadata strings,
without timezone conversion, occupancy, overlap or timing-cause inference.
CPU null requests automatic placement, not measured affinity or isolation.
Operator boundary records retain separate scheduling provenance; this
report does not poll, authorize or release any queue or runtime tier.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields exactly match accepted own BASE from
\texttt{40779254550}. Reuse retains its naive measured string
\path{2026-10-28T20:51:00.895387}; no fresh BASE is run here.
Independent identity \texttt{ad8b2bb2}, actual freeze \texttt{aefbdd9f}
and row-44 acknowledgement \texttt{cf7d1adb} remain authoritative.
Old a767/820 data, 48-worker controls and historical noise supply no
current-source substitute. The source, baseline and accepted self/cache
reference remain unchanged.

\subsection{Three fresh arms and producing-run windows}

\input{INCLUDE_PREFIXfresh-arms}
\input{INCLUDE_PREFIXtimeline}

There are exactly three fresh AB5 baseline observations: accepted self
BASE, accepted self CAND and control-1 CAND. Cached BASE copies in feature
and control comparisons count once. The self's producing-run window
contains two arms; it supplies no individual-arm start or finish times.
The four feature windows are retained only as intervening chronology,
not extra baseline observations or independent controls. A future
control-2 CAND would be a fourth fresh observation; its run and outcomes
remain null in this packet and are neither included nor assumed.

These records do not establish independence, a distribution, confidence
interval or unique hardware, load, placement or backend cause. Each fresh
CAND is compared with the one fixed BASE. This control replaces neither
BASE nor noise and automatically rescores no previous feature decision.

\subsection{Full results and fixed descriptive contexts}

\input{INCLUDE_PREFIXsummary}

Verified finishes fall $798\to796$ and limits rise $800\to802$.
Both arms retain four wrong flags, seven errors and no unverified case.
There are no gains and two actual borderline proof losses. Full shifted
time worsens $13.0399475042\to13.2186893870$ seconds, ratio
$1.0137072547810155$; common-796 time worsens
$2.1318369436\to2.2127857740$ seconds, ratio $1.0379713986314822$.
Identical source does not erase those losses or costs.

Official scores use rounded CSV time for finished results, 60 seconds
for unfinished results and a one-second shift removed before ratios.
Precise-wall summary arithmetic is separate. Accepted self full ratio
$1.0002244773630575$ and common-798 ratio $1.000615502819398$ remain
the protocol reference; the control does not redefine noise or thresholds.

\input{INCLUDE_PREFIXcontexts}

The four original feature declarations---55 Boolean, six reflection,
six grid and 57 aliases cases---provide descriptive control contexts
only. They are overlapping labels, not a control affected or activation
cohort or disjoint partition. All 1609 cases remain primary; the context
counts must not be summed. Aliases excludes \path{fuzzy}. Each matching
self ratio uses the same exact frozen names, not the full-self ratio.
Completion counts in every context remain unchanged, including the
single common reflection case, whose ratio of one is one-row context.
No activation or retrospective feature conclusion follows.

\subsection{Both proof losses, with their own control records}

\input{INCLUDE_PREFIXlosses}

Both losses lie outside all four contexts. Maximization
\path{blend480} changes from optimal at $58.99145361990668$ seconds
and 7357 nodes to limited at $60.05487443995662$ seconds and 6766 nodes.
The incumbent remains $9.2266004024255$, but the candidate upper bound
is $9.64136620021135$ against feasible reference $9.2266$.
Minimization \path{fo8} changes from optimal at $58.48289264505729$
seconds and 65082 nodes to limited at $60.101637843996286$ seconds and
60352 nodes. Its incumbent remains $22.3818959431557$ but the candidate
lower bound is $19.8549499776868$, against reference $22.38189652$.

Each BASE proof finishes after 55 seconds and is borderline under the
fixed protocol. Both actual losses remain in the raw $798\to796$ count.
The same names were lost in the preceding aliases comparison, but its
node/bound records differ. That observation establishes neither a unique
shared mechanism nor marginal aliases cost, inactivity or a retrospective
feature judgment. This control keeps its own values and unknown causes;
no feature result substitutes for them.

\subsection{All actual wall costs and new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}

Every uncapped wall pair is checked without class or context filtering.
No pair satisfies both $t_{\rm CAND}>2t_{\rm BASE}$ and
$t_{\rm CAND}-t_{\rm BASE}>5$ seconds. The two increases above five
seconds are outside all four contexts: \path{telecomsp_nor_sun} costs
an additional $5.62927952199243$ seconds and \path{truck} an additional
$5.21549997804687$ seconds. Both are normal zero-return limits with
zero nodes and missing incumbent/bound. Stable parsed values and ratios
below two give no exemption or source/timing-cause explanation.

A separate new watchdog identity relative to both accepted self arms
occurs on \path{acopf_caseactivsg25k_qcqp}:

\input{INCLUDE_PREFIXnew-process}

The fixed BASE returned normally at $118.15945666702464$ seconds,
zero nodes and parsed solver time $115.31$ seconds. Control CAND is
killed with return $-9$ at $120.1333842840977$ seconds, lacking final
parsed status, scalars and nodes. Its extra $1.97392761707306$ seconds
is below the strict wall gate, but the process deterioration and final-field
availability loss remain real. Accepted self CAND was normal at
$117.86227165278979$ seconds. This is not waived as an inherited kill.

The saved tail shows a 328044-variable, 365035-row continuous original
model and an initial candidate rejected for right-side linear violation
$0.0361582299280353$, followed by presolving and symmetry computation.
The rejection precedes presolving, rather than describing a final accepted
incumbent or an infeasibility certificate. The frame is newly retained
for this case; normal self full stdout is absent, so it is not proof that
the message first occurred here.

The initial primary \texttt{f82c7096} remains immutable as an
\texttt{UNRESOLVED} mechanical new-process/warning screen. Separate
control-specific author disposition \texttt{fa55370c} and independent
\texttt{2a60bf0d} review this run's own saved tail. Final DATA
\texttt{84f92132} and independent \texttt{06c4} bind the additive
resolution without rewriting that initial screen. Recorded harness-255
watchdog/parser rules reconcile the kill, absent final fields and limited
class. No new recorded wrong/error, parser or provenance contradiction
is established. Recorded consistency is not source safety, harmlessness,
release of a source-anomaly/performance hold or an explanation of cause.
The earlier aliases occurrence supplies context, not a waiver, identical
execution proof or evidence that optional source could never contribute.

Total kills change $5\to6$. All five actual BASE kill names persist
and 25k is added. This control returns a normal limit on 70k, which
accepted self CAND had killed. The changed identities must remain explicit;
70k recovery does not offset 25k risk. Processes change $1602\to1601$
return-zero, $5\to6$ return-$-9$ kills, with two return-255 errors in
each arm. Summed process walls remain descriptive aggregate work, not
parallel campaign duration or independent repeated observations.

\subsection{Every quality deficit and the lost radar incumbent}

\input{INCLUDE_PREFIXquality-summary}

There are 800 paired limits, 757 with finite saved feasible references.
Parsed incumbents fall $633\to632$: one better, 30 worse or absent,
602 same and 167 missing in both. Bounds have one better, 281 worse,
458 same and 60 absent in both. Thirty incumbent and 281 bound entries
have 15 overlapping names: 311 directions across 296 adverse cases.
No parsed incumbent appears and no finite bound appears or disappears.

All three aggregate gap means worsen: final gap
$0.6467831871439474\to0.6500664609280381$, primal distance
$0.32606638014396383\to0.3278534670586466$ and dual distance
$0.5105944672215028\to0.5139230639537425$. Distances to saved
feasible references are descriptive, not independent proof deficits.

\input{INCLUDE_PREFIXquality}

On minimization \path{radar-2000-10-a-6_lat_7}, incumbent
$17885.8804402674$ disappears and the lower bound weakens
$1334.79232539396\to0$. Both arms return normal limits at one node;
references are primal $2639$ and dual $2638.999998$. This is an actual
availability loss, not merely finite numeric worsening, and it contributes
both incumbent and bound directions. Unchanged source and wrong/error
classes do not erase it.

All 800 complete quality rows and 296 adverse cases retain original sense,
both reference bounds, scalar/process/wall/node/line fields, gaps and
availability. Missing reference primals never default objective sense;
for example missing-reference maximization cases remain maximization.
Negative or near-zero finite values remain numbers. Context labels can
overlap and provide no cost, quality or correctness exemption. Causes
remain unknown; neither the control nor its context tags automatically
rescores old feature evidence.

\subsection{Inherited failures, literal warnings and DATA authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

Four wrong identities and seven errors are individually matched against
accepted frozen AB5 self nonclock tuples and known signatures. The four
reference-classified flags remain wrong, without fresh final original-point
reconstruction. \path{ex7_3_5} retains value $1.20596419925727$ and
6695 nodes. Existing reference/tolerance qualifications remain explicit.
The four tanh-reader failures and \path{fuzzy}'s vararg failure have no
parsed final status or scalars despite return zero.
\path{batchs201210m} retains LPERROR $-6$, node 688/LP 2021, parsed
primal 2295891 and dual 2287345. \path{wastewater12m2} retains LPERROR
$-6$, node 1616/LP 8016, primal 2354.342 and dual 693.0847. Both return
255. LP numbers are counters, not error codes. Numerical producer and
bounded public-API limits remain unresolved; no new-failure waiver,
62 PASS or global bug-free claim follows.

\input{INCLUDE_PREFIXwarnings}

Six retained startup frames literally match self; the seventh is the
separately reviewed new 25k frame. Initial-candidate rejection does not
supply a final infeasible incumbent or infeasibility proof. Truncated tails
and scalar checks do not reconstruct full stdout, callbacks or original
final points.

Final ROOT receipt \texttt{2b6a5cda} and note peer \texttt{b42f}
bind metrics \texttt{ae2b03de}, quality \texttt{125f51ea}, all adverse
rows \texttt{b40d8535} and index \texttt{7cadfcf5}. Author facts
\texttt{a6cd4d75}, index \texttt{2f98a77c} and supporting receipt
\texttt{eb3086f3}, with independent support \texttt{4403}, preserve
that saved-record contract. The immutable numerical snapshot's earlier
pending-DATA stage text is not rewritten; later final receipts establish
its additive DATA acceptance. This report repeats no 3218-record raw
audit, source/proof/census/test work, solver run or calculator computation.

No feature recommendation, new source/noise/cache freeze, master or
feature-decision-ledger event, operator release or automatic decision
rescore is created. Current AB5 source and accepted 407792 self remain
authoritative. Future feature packets may cite this labeled temporal
context under the protocol; no unique cause, distribution, confidence
interval, zero-overhead or harmlessness conclusion is supplied. Queue
policy and runtime work continue under their existing authority, with
no new report, PDF, prose or root-availability gate.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External corrected-AB5 SCIP control1 final descriptive saved DATA report','run_id':40817702688,'source_epoch':M['source_epoch'],'logical_slot':'scip-1','recommendation':None,'feature_decision':False,'affected_control_cohort':None,'new_noise_or_freeze':False,'new_master_or_feature_ledger_event':False,
 'source_both_arms':M['source_both_arms'],'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'full':M['full'],'both_borderline_losses':M['finished_flips'],'descriptive_original_feature_contexts':contexts,
 'accepted_current_self_reference':selfref,'actual_fresh_arm_context':M['actual_fresh_arm_context'],'producing_run_timeline':timeline,'future_control2_run_or_outcomes':None,
 'paired_quality_summary':Q['summary'],'descriptive_context_quality':Q['descriptive_contexts'],'all311_directional_entries':entries,'all296_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,
 'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_disappearances':{n:Q['all_rows'][n] for n in Q['incumbent_disappearances']},'incumbent_appearances':Q['incumbent_appearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_literal_warning_frames':PD['retained_initial_warning_frames'],
 'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'mechanical_status':'UNRESOLVED','preserved_unchanged':True},'separate_new_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'saved_record':PD},'final_ROOT_authority':{'path':str(R/'root-data-audit-receipt-v1.json'),'sha256':sha(R/'root-data-audit-receipt-v1.json'),'record':ROOT},
 'precision_roles':'Official rounded CSV shifted-time arithmetic remains separate from precise-wall summary scores. Existing self407792 noise and ownBASE remain unchanged.',
 'limits':'Descriptive temporal evidence only. Three actual fresh AB5 arms; cached BASE counted once and control 2 absent. No independence, distribution, unique cause, marginal cost, global correctness, harmlessness, hold release, feature default or automatic rescore inference.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,IR/'process-warning-disposition-v1.json',AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'classification-reader.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',IR/'supporting-receipt-v1.json',AR/'descriptive-contexts-v1.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',R/'metrics-submission-binding-v1.json',R/'peer-note-review-v1.json',
 C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json']
inputs.extend(p for _,_,p in feature_meta)
# Bind existing operator artifacts without rechecking or granting scheduling authority.
BIND=read(R/'metrics-submission-binding-v1.json');inputs.extend(Path(BIND['recorded_operator_boundary'][k]) for k in ['preflight_path']);inputs.extend([Path(BIND['actual_submission']['path']),Path(BIND['actual_submission']['workflow_observation_path'])])
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40817702688/run.json')];assert len(data_paths)==1
for d in [data_paths[0],SELF_DIR]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
for x in contexts.values():inputs.append(Path(x['frozen_declaration']))
outputs=[OUT/n for n in ['results.tex','summary.tex','contexts.tex','losses.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','fresh-arms.tex','timeline.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checks={'full':1609,'full_finished':[798,796],'gains':0,'losses':2,'borderline_losses':2,'losses_outside_all4_contexts':True,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'historical_matched_warning_frames':6,'new_warning_frames':1,'new_watchdog_name':'acopf_caseactivsg25k_qcqp','actual_over5_costs':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_or_absent_incumbents':30,'weaker_bounds':281,'directional_entries':311,'distinct_adverse_cases':296,'overlap_names':overlap,'incumbents':[633,632],'lost_incumbent_names':Q['incumbent_disappearances'],'no_incumbent_appearance_or_finite_bound_availability_change':True,'all_three_quality_means_worsen':True,'context_counts':[55,6,6,57],'context_roles':'descriptive overlapping only, no affected control cohort','actual_fresh_baseline_arms':3,'shared_BASE_count':1,'control2_actual_run_or_outcomes':None}
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External descriptive control1 saved-record draft; independent saved/printed review pending','run_id':40817702688,'source_epoch':M['source_epoch'],'logical_slot':'scip-1','recommendation':None,'feature_decision':False,'affected_control_cohort':None,'new_noise_freeze_master_or_ledger_event':False,
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'contexts':contexts,'quality_summary':Q['summary'],'coverage_checks':checks,'fresh_arm_roles':M['actual_fresh_arm_context'],
 'objective_sense_authority':'Every quality sense copies canonical all_rows directly; missing feasible references never default to MIN. Missing values remain absent.',
 'initial_final_DATA_roles':analysis['initial_screen'],'separate_process_resolution':{'path':str(PDFILE),'sha256':sha(PDFILE),'independent_sha256':sha(IR/'process-warning-disposition-v1.json')},'saved_consistency_limits':'No harmlessness/global correctness/hold release/timingcause or automatic feature rescore inference. Both control-specific proof losses and all costs/quality/process risks remain primary.',
 'timeline_scope':'Six producing-run windows only, naive timestamps. Self window contains two fresh baseline arms without per-arm timestamps; four intervening feature windows add no baseline arm; control1 adds one. Future control2 null.',
 'tex_preflight':{'bare_underscore_issues':issues,'prose_spacing':'Ordinary words/counts separated; exact model/source/version names preserved.'},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'peer_review':{'status':'pending'},'findings':[],
 'excluded_actions':['Feature ON/OFF judgment','New noise/cache/freeze/master/feature-ledger event','Automatic rescore','Raw 3218 classification','Source/math/proof/census/tests/solves','Calculator replay','Shared report/PDF edits','Remote/queue/operator release/default/merge action']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Corrected SCIP control 1 descriptive saved packet

Run 40817702688 uses AB5/AB5, empty options, harness 255, full 1609, 60 seconds, 24 workers, CPU null, 16000 MB and no fresh BASE. Accepted own BASE and noise remain 40779254550. This is descriptive temporal evidence in existing slot scip-1, with no feature ON/OFF judgment, affected control cohort, new noise/freeze/master/feature-ledger event, operator release or automatic rescore.

| Required evidence | Retained scope |
|---|---|
| Full results | 798→796, no gains, two outside-all-context borderline proof losses; ratios 1.0137072547810155/common 1.0379713986314822 |
| Contexts | Original 55/6/6/57 feature lists used as overlapping descriptive labels only; unchanged finishes and own matching self ratios; not summed or called affected |
| Raw proof losses | blend480 MAX and fo8 MIN, all four arm tuples, same incumbents/open bounds/changed nodes; own control values, not substituted aliases records |
| Quality | 30 worse or absent incumbents + 281 weaker bounds = 311 directions across 296 names, 15 overlaps; all three gap means worsen |
| Availability | Radar incumbent disappears; 633→632 parsed incumbents; no appearance or finite-bound change; 25k separately loses normal return/status/nodes |
| Actual costs | Both telecom and truck increases above five seconds, no strict severe pair; no cause or stable-class exemption |
| New process | 25k new versus both self arms; control-specific disposition fa55/2a60; six self-matched warnings plus one newly retained frame |
| DATA lineage | Initial f82c UNRESOLVED preserved; final 84f9/06c4 and support eb30/4403 qualify recorded consistency only, not harmlessness, source safety or hold release |
| Native failures | All four wrong and seven error identities individually matched to self, with retained exact warnings and existing limitations |
| Three fresh arms | Self BASE, self CAND and control 1 CAND; cached BASE counted once, future control 2 null; recorded producing-run windows, not per-arm schedules or independent samples |

Fourteen preferred outputs retain two summary views, four descriptive context rows, four raw loss-arm rows, all 311 directional quality entries, six quality-summary rows, twelve wrong and 21 error observations, seven literal warning frames, both actual costs, eight process fields over four observations, three actual fresh-arm rows, six producing-run timeline rows and exact saved analysis. All 800 canonical quality rows remain bound. Canonical objective senses and missing/finite references are preserved directly.

The final ROOT receipt binds immutable M/Q snapshots and final raw/independent DATA additively. Older pending-stage text and initial unresolved screens remain historical. No source, data classification or performance formula is replayed. Descriptive control contexts do not automatically alter prior feature decisions, source/noise/cache state, thresholds or scheduling authority.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-baseline-control-1/local/decision-evidence/`. New TeX underscores and ordinary prose spacing checked before freeze. Independent saved/printed review is pending. No shared report edit, raw re-audit, source/math/test/solver work, calculator replay or PDF build occurred.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
