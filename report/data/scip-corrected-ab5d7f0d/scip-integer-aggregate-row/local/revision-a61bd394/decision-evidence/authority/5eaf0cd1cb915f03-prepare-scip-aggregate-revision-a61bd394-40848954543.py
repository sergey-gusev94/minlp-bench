"""External measured integer-aggregate-row OFF report: frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'integer-aggregate-row/scip-corrected-ab5d7f0d';R=P/'root-metrics-40848954543';AR=P/'decision-investigation/40848954543/author-audit';IR=P/'decision-investigation/40848954543/independent-reader';JD=C/'campaign-adjudication/scip-integer-aggregate-row-scip-corrected-ab5d7f0d-40848954543';OUT=C/'scip-baseline-transition/report-preparation/scip-aggregate-revision-a61bd394-40848954543';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40848954543-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-integer-aggregate-row-final-40848954543-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-integer-aggregate-row-40848954543/receipt.json';PUBLICATION=read(PUB) if PUB.exists() else None;REGISTRY=read(REG) if REG.exists() else None
if PUBLICATION:assert PUBLICATION['recommendation']=='off' and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='5405135ff49dc94d0adda9a2f82329837e3712c2fb7254c15668f221106c0043' and J['recommendation']==J['protocol_default']=='off' and J['explicit_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==34 and len(Q['all_weaker_bounds'])==289 and len(Q['all_adverse_rows'])==306
PREFIX='data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/revision-a61bd394/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-aggregate-a61-40848954543-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==848 and len(cohort['rows'])==848
views=[('Feature full',M['full']),('Feature original 848',cohort['metrics']),('Feature outside 761',cohort['outside_metrics']),('Frozen AB5 self full',noise['full']),('Matching 848 self',noise['original_cohort']),('Control 1 full',ctx['full']),('Control original 848',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV scores. The original 848-name exposure and overhead screen includes refusals; it is not runtime admission or activation. Full, screen and fixed complement remain primary. Only corresponding 848 self rows provide screen noise; control 1 is descriptive and cached BASE counts once.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
(OUT/'cohort.tex').write_text(table('All 848 unchanged original exposure-screen rows, shown once for current a61. Both actual proof losses are inside. Original membership includes refusals and is not an admission or activation list. Rounded official CSV walls and gaps are printed; absent solved gaps stay dashes. Exact scalar/reference/process values remain in saved analysis and ROOT records.', 'cohort',r'@{}p{0.23\textwidth}llrrrrrr@{}','Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',[[path(r['instance']),r['base_class'],r['cand_class'],fmt(r['base_time']),fmt(r['cand_time']),fmt(r['base_gap'],6),fmt(r['cand_gap'],6),fmt(r['base_nodes']),fmt(r['cand_nodes'])] for r in cohort['rows']],r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}'))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses inside the original 848 screen remain charged. Both BASE proofs exceed 55 seconds and are borderline. Incumbents remain unchanged with open feature proof bounds. Repeated control classes neither erase nor uniquely explain losses or feature costs.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats both loss classes with its own bound and node progress. This descriptive temporal context is not scalar/process/time equality, unique cause, zero overhead, marginal cost, matching-self noise replacement or a loss waiver.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==323 and len(overlap)==17
(OUT/'quality.tex').write_text(table('All 323 adverse directional entries across 306 paired-limit cases: 34 worse incumbents and 289 weaker bounds with 17 overlaps. There are 190 adverse cases inside the original exposure screen and 116 outside; yes marks membership. Senses copy canonical rows even with missing references. Reference is saved feasible primal; both references and finite/missing/process distinctions remain in exact data. Proof losses stay separate.', 'quality',r'@{}p{0.20\textwidth}clcrrrrr@{}','Instance & Sense & Kind & In? & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],'yes' if r['in_original_cohort'] else 'no',fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==442 and cq['with_reference']==405
(OUT/'quality-summary.tex').write_text(table('Saved full and original-848 paired-limit means. All three mean gaps worsen in both views. Parsed incumbents stay 633 full and 335 inside the screen; no incumbent or finite-bound availability changes occur. These distances to saved feasible references are descriptive, not fresh original-point proof or cause.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Full known references',q['with_reference'],q['with_reference']),('Full incumbents',*q['incumbents']),('Full mean final gap',*q['final_gap']),('Full mean primal gap',*q['primal_gap']),('Full mean dual gap',*q['dual_gap']),('848 paired limits',cq['instances'],cq['instances']),('848 known references',cq['with_reference'],cq['with_reference']),('848 incumbents',*cq['incumbents']),('848 mean final gap',*cq['final_gap']),('848 mean primal gap',*cq['primal_gap']),('848 mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==1 and improves[0][0]==path('polygon100')
(OUT/'improvements.tex').write_text(table('The sole favorable paired-limit direction is polygon100\x27s lower bound outside the original 848 screen. It stays beside all adverse rows without feature attribution, a new finish or a target speed claim.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
wrongrows=[];errorrows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];iswrong=r['base']['class']=='wrong'
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','Feature CAND')]:
  x=r[arm];(wrongrows if iswrong else errorrows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table('All four inherited wrong identities, individually matched to accepted self. Each is minimization, optimal, nonkilled, return zero and objective equal to bound. These remain wrong under recorded reference/tolerance checks, without fresh final original-point proof.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrongrows))
(OUT/'error-canaries.tex').write_text(table('All seven inherited errors individually matched to accepted self. All are minimization, nonkilled and lack parsed final status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 with parsed scalars. Missing values remain dashes.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',errorrows))
(OUT/'warnings.tex').write_text(table("All seven retained startup-warning frames: six literal self matches and one newly retained 25k frame. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. They reject initial candidates before presolving, not final accepted incumbents or infeasibility certificates. Incomplete normal self stdout prevents a first-occurrence claim.",
 'warnings',r'@{}p{0.24\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',[[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']]))
(OUT/'actual-costs.tex').write_text(table('All four actual uncapped wall increases above five seconds. None meets both strict severe conditions; all are normal return-zero and nonkilled. The two solved cases retain their terminal scalar/node tuples; telecom and truck remain limited at zero nodes without scalars. No cost is attributed or exempted.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
WR=Path('/home/sgusev/worktrees/minlp-campaign-report');OLD=WR/'report/data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence';HISTORY_COMMIT='c06123d22935bda1bd734a978a30c8c1cabae839';GITHUB='https://github.com/sergey-gusev94/minlp-bench/blob/'+HISTORY_COMMIT+'/'
def support_link(rel,label):return r'\href{'+GITHUB+'report/data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence/'+rel+'}{'+label+'}'
history=r'''\subsection{Linked supporting history, without a second current topic}

The prior exact e304/run \texttt{40822514230} OFF judgment
\texttt{ab3fcce4} and accepted packet \texttt{9dbec14e} remain
immutable supporting history. Their complete results, all 300 adverse
cases, two inside-screen losses, three elapsed costs and own watchdog
risk/dispositions are retained in HISTORY_RESULTS, HISTORY_QUALITY
and HISTORY_JUDGMENT. They are not current a61 outcomes and are not
reprinted as a duplicate historical topic chapter. No old data are erased,
rescored or relabeled as new data; old table labels are never reused for
a61 values.

The corrected 41-input source assessment, independent eight-counter
ownership proof \texttt{13c535ca} and additive withdrawal
\texttt{d25f883c} remain linked in HISTORY_ASSESSMENT,
HISTORY_OWNERSHIP and HISTORY_WITHDRAWAL, with exact custody through
HISTORY_MAP. The withdrawn assertion used four current counters and
missed implied categories. No successful legal original-pointer
counterexample or existing correctness bug was claimed. The final
implementation uses all eight original/current ordinary/implied
BINARY/INTEGER counters. Existing reviewed guard mathematics stays
unchanged.

Current a61 has 306 adverse cases and its own DATA/process records.
Both feature runs reuse one fixed BASE, but they are separate source
and execution observations. Their difference is not a controlled estimate
of marginal guard savings, new noise, a cure, a causal regression or
proof against the static work reduction. This is one final mathematical
topic with current a61 results and discussion; prior source and proof
history stays linked support. These links pin report commit
\path{c06123d22935bda1bd734a978a30c8c1cabae839}.
'''
for token,rel,label in [('HISTORY_RESULTS','results.tex','the retained e304 result'),('HISTORY_QUALITY','quality.tex','the full e304 adverse table'),('HISTORY_JUDGMENT','authority/decision-delegated-final-40822514230-v2.json','its exact OFF judgment'),('HISTORY_ASSESSMENT','authority/source-assessment-v2.json','the corrected source assessment'),('HISTORY_OWNERSHIP','authority/eight-counter-ownership-assessment.json','the eight-counter ownership proof'),('HISTORY_WITHDRAWAL','authority/four-counter-proof-withdrawal.json','the proof withdrawal'),('HISTORY_MAP','retained-input-map.json','the retained input map')]:history=history.replace(token,support_link(rel,label))
(OUT/'source-history.tex').write_text(history)
results=r'''\subsection{Current measured a61 revision recommendation}
\label{sec:scip-aggregate-a61-40848954543-results}

\textbf{Recommend OFF for the final implemented a61 revision, agreeing
with the protocol default.} Canonical decision \texttt{5405135f}, accepted
packet \texttt{ae88d2b4}, narrative \texttt{27cbea55} and independent
review \texttt{de5615f1} bind run \texttt{40848954543}. No completion
or measured solving-speed benefit is established. Full ratio
$1.0151909421785694$ exceeds $1.01$, and original-848 ratio
$1.0187366636815565$ does not reach $0.98$. Neither numerical branch
passes, even separating borderline losses from clear flips. No override,
threshold change or rounding into a pass is used. Keep PR 20 open/unmerged
and default \texttt{FALSE}.
ACTUAL_PUBLICATION_PARAGRAPH

Candidate \path{a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/integeraggrow/enabled=TRUE} and empty BASE options.
Harness \texttt{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \texttt{ec76801e5129}.
The naive producing window is \path{2026-10-29T11:28:59.574806} to
\path{2026-10-29T12:07:14.765894}, without timezone conversion,
physical-placement, isolation, overlap or timing-cause inference.

Actual cached BASE is accepted own AB5 self \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
All 1609 BASE objects, original raw lines and 16090 BASE/reference CSV
fields match the accepted frozen reference. Actual freeze
\texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb} retain
their roles. Only matching original-848 self rows supply exposure-screen
noise. Old e304, a767, 48-worker or rejected 820 data never replace
current BASE or noise.

\subsection{Full results and every original exposure-screen row}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Full verified finishes fall $798\to796$, limits rise $800\to802$, with
no gains or unverified cases. Four wrong flags and seven errors remain
in each arm. Full ratio $1.0151909421785694$ and common-796 ratio
$1.0421193258020329$ both worsen. Every full-set outcome and elapsed
cost remains primary, including original, transformed and copied work.

The unchanged original 848-name screen has SHA256
\path{b469677cbc2fb94bfdafe07bc4c052a734964aac16861ae249683a6a3f7a1d83}.
It is an NL-header exposure and overhead screen, including refusals,
not an admission, runtime-activation or guard-use list, new census or
outcome-selected subset. Screen finishes fall $404\to402$; screen
ratio is $1.0187366636815565$, common-402 ratio $1.0471006941966909$.
The fixed 761-case complement also remains primary. No declared
completion or scored speed gain appears.

Matching 848 self ratios are $1.0002817915948545$ and
$1.000697970090987$. Full self ratios $1.0002244773630575$ and
$1.000615502819398$ remain separate and do not replace screen noise.
Official SGM uses rounded CSV wall for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise uncapped walls and process risks remain separate. No current
record traces guard calls, affine-row activation or copied-instance work;
screen membership and terminal counters establish none of those facts.

\subsection{Both charged losses are inside the exposure screen}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} (MAX) and \path{fo8} (MIN) lose proof inside the
original 848 screen. Each BASE proof exceeds 55 seconds, making the
flip borderline; both actual losses remain charged. Incumbents stay
unchanged while current proof bounds remain open and node progress
changes. Completed unchanged-source control 1 \texttt{40817702688}
repeats their loss classes with its own progress. This is descriptive
temporal context, not a unique source cause, identical execution,
marginal guard-cost estimate, harmlessness proof or automatic waiver.

Self \texttt{40779254550} supplies own BASE and matching noise; control 1
is descriptive only. Cached BASE counts once, so self BASE, self CAND
and control-1 CAND are three fresh baseline observations. Feature CAND
is not a baseline replicate. No control-2 outcome, distribution,
independence, confidence interval, replacement noise or automatic prior
decision rescore is used or assumed by this judgment.

\subsection{All four elapsed costs and current process risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All four uncapped costs remain:
\path{telecomsp_nor_sun} adds $7.56099464395084$ seconds,
\path{squfl030-150persp} $7.08087972505018$,
\path{pedigree_ex485} $5.87134573212825$ and \path{truck}
$5.86245487397537$. The first three are inside the exposure screen;
truck is outside. The two solved cases retain terminal scalar/node
tuples; telecom and truck remain limited at zero nodes without scalars.
Matching selected counters neither proves identical execution nor
explains or exempts elapsed cost.

This revision has its \emph{own} new
\path{acopf_caseactivsg25k_qcqp} watchdog against both accepted self arms.
BASE returns normally at $118.15945666702464$ seconds with zero nodes;
a61 CAND is killed at $120.14264968596399$, return $-9$, without final
parsed status, scalars, nodes or solver time. An increase below five
seconds does not remove this real process/final-field loss. The startup
candidate is rejected for right-side linear violation
$0.0361582299280353$ before presolving and the 22.2-second symmetry
marker. It is not an accepted final point or infeasibility certificate.
Incomplete normal self stdout prevents a first-occurrence claim.

Initial \texttt{53e0af5a} remains \texttt{UNRESOLVED}. Current author
\texttt{2607cdfd}, independent \texttt{7908abf5}, final author DATA
\texttt{5881267e}, independent DATA \texttt{49cb7bb6} and ROOT
\texttt{27a0ccfd} settle saved class/parser/checker/reference/scalar/process
consistency only. They grant no source harmlessness, unique cause,
global correctness, fresh original-point proof, inherited-kill or
hold-release waiver. The new kill and unknown cause remain explicit.
Older feature/control events and recovery of the different 70k case
neither cure nor waive the current risk.

\subsection{All adverse quality and the sole favorable direction}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

Across 800 paired limits, 757 have finite saved feasible references.
Incumbents remain 633: zero better, 34 worse, 599 same and 167 absent
in both. Bounds have one better, 289 worse, 450 same and 60 absent
in both. The 34 incumbent and 289 bound directions overlap on 17 names:
323 directions across 306 adverse cases, 190 inside the exposure screen
and 116 outside. No incumbent or finite-bound availability changes occur.
All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6504616391379118,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3280266266677706,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5136439781716038.
\end{aligned}
\]
The original 848 screen has 442 paired limits, 405 finite references and
335 incumbents in each arm. Its three means also worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6424146242654252\to0.6472156500051376,\\
\text{Primal distance}:&\quad0.3594208764810608\to0.36239315682131656,\\
\text{Dual distance}:&\quad0.48722935453503186\to0.49071935715960074.
\end{aligned}
\]
The sole favorable direction is \path{polygon100}'s lower bound outside
the screen, retained without feature attribution. Proof losses and the
watchdog remain separate from paired-limit quality. Canonical senses,
both references, finite/missing fields, raw walls, nodes, process and
gaps stay in exact saved data. Missing references never default sense;
finite zero and negative values remain distinct from missing. Distances
to saved references are descriptive, not new original-point or universal
proof certificates, and establish no cause.

\subsection{Implemented guard and retained mathematical authority}

The method derives an affine consequence from an eligible current global
nonlinear row, retaining its nonlinear source, other ranged sides and
surrounding model owners. Exact stored-coefficient rank-one/proportional
structure gives an integral aggregate on BINARY/INTEGER coordinates and
an exact univariate integer interval. This is a consequence, not a claim
that every aggregate integer is attainable. The method publishes no
optimizer fixing, own incumbent or scalar objective bound. It needs
neither an attaining point nor an additional strong-dual gate. Existing
mathematics and approved report guard proof remain unchanged.

The implemented revision checks \emph{all eight} original and current
ordinary and implied BINARY and INTEGER counters. The check follows
setting \path{ran=true} and the result to \path{SCIP_DIDNOTFIND}, before
Budget construction, original mapping, current-array snapshot and parsing. Under the reviewed legal
same-SCIP active-variable ownership premise, all-eight zero excludes
every parser-eligible integer leaf in either space. Continuous leaves
refuse and variable-free derivation refuses at $n=0$. At most eight
constant-time queries therefore avoid unproductive $O(M\log M)$ mapping,
$O(N)$ snapshot and recursive work on this sufficient class.

BINARY/INTEGER vartypes retain integrality with a WEAK implied annotation,
even when their regular counters are zero. Original and implied
partitions cannot be omitted; CONTINUOUS implied-integral variables
remain ineligible. The first guarded call remains DIDNOTFIND, a repeated
call DIDNOTRUN, and init resets state on a new transformation. No admitted
row, source retention, cap, ordering, tolerance, default or copied-instance
policy changes. This is an implemented reviewed work reduction, not an
unimplemented proposal or diagnosed repair of an existing wrong result.
Current terminal records measure neither predicate use nor marginal
elapsed savings.

Exact-head qualification retains 23 groups in each of Release and Debug:
19 inherited committed groups, three new committed callback/WEAK-category
regressions and one inherited external cancellation-marker group. The
120-row exact-grid check is rerun; no fresh historical 9826000-point oracle
or sanitizer campaign is claimed. Three constructed ON targets per mode
add affine rows and finish at objective/bound $8,17,-18$. Four explicitly
disabled OFF quartets per mode retain native LP/root/status/scalar/node
observations: six ON and 32 OFF runs total. These selected checks supply
no representative timing, official activation or global correctness claim.

Source assessment \texttt{f238394f} and independent peer \texttt{fa8cccf7}
find no concrete new defect or supported substantial further revision.
Existing limits remain 128 variables per row, 10000 polynomial terms,
depth 64, accepted arithmetic up to 2048 bits and one million charged
operations per transformed problem. Stop polling every 256 charged steps
and before publication is cooperative, not a preemptive time guarantee.
Exact mode refuses and OFF returns before model inspection. Ordinary
copied instances retain existing eligibility; no universal main-only,
callback-free point-evaluator or zero-overhead policy is imported.

No new source variant, cap, order, copy, tolerance, cohort change, probe,
census, test, solve or rerun is justified by this accepted result. This
is a bounded assessment, not a claim that every future improvement is
impossible. Elapsed, quality, loss and watchdog causes remain unknown.

\input{INCLUDE_PREFIXsource-history}

\subsection{Individual failures, warnings and final evidence scope}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four reference-classified wrong identities and seven error signatures
individually match accepted self nonclock tuples and diagnostics. Five
unsupported tanh/vararg reader cases lack final parsed status/scalars
despite return zero. Numerical LPERROR $-6$ retains node 688/LP 2021 with
primal/dual 2295891/2287345 and node 1616/LP 8016 with 2354.342/693.0847,
returning 255. LP numbers are counters, not error codes. Six literal
startup frames match self; the seventh is the current newly retained
25k rejection. No frame is an accepted final incumbent or infeasibility
certificate. These qualifications do not certify or repair inherited
results, identify source cause or grant a new-risk waiver.

The preferred ROOT note \texttt{26a40013} fixes one historical filename
through additive clarification \texttt{da6ac353}; original note and all
metrics remain unchanged. Current final DATA roles are distinct from
earlier preparation wording. Safe immutable saved records and snapshots
supply portable inputs; nested raw/source/proof paths retain original
custody. Mutable operational ready is not an input. No source, proof,
raw classification, calculator, solver or test replay, historical rescore,
new source/noise/cache/freeze/default, merge, combined-feature gain or
new model/runtime gate follows from this report preparation.
'''.replace('INCLUDE_PREFIX',PREFIX)
if PUBLICATION:pubparagraph=r'Actual PR 20 publication \texttt{'+sha(PUB)[:8]+r'}, body \texttt{'+PUBLICATION['body']['sha256'][:8]+r'} and factual reader \texttt{'+PUBLICATION['factual_reader']['sha256'][:8]+r'} retain OPEN/unmerged/default FALSE.'
else:pubparagraph='Actual current-result PR publication remains pending; no publication is invented.'
if REGISTRY:pubparagraph+=r' Final registry receipt \texttt{'+sha(REG)[:8]+r'} binds the current revision OFF append.'
else:pubparagraph+=' Actual final registry remains pending.'
results=results.replace('ACTUAL_PUBLICATION_PARAGRAPH',pubparagraph+' This preparation takes no remote action.')
(OUT/'results.tex').write_text(results)
proofroot=OLD/'reviewed-method-addition';proofrefs=[{'path':str(proofroot/n),'sha256':sha(proofroot/n),'role':'Existing approved method/guard bytes; retained unchanged, no reproof.'} for n in ['method-addition.tex','report-packet-receipt.json','reviews/report-sol-v2.json','reviews/report-independent.json']]
historyrefs={'pinned_report_commit':HISTORY_COMMIT,'organization':J['prior_source_history']['report_organization'],'original_history':J['prior_source_history'],'old_support_paths':{'results':str(OLD/'results.tex'),'all300_adverse_table':str(OLD/'quality.tex'),'input_map':str(OLD/'retained-input-map.json'),'evidence_index':str(OLD/'evidence-index.json')},'old_support_hashes':{str(OLD/n):sha(OLD/n) for n in ['results.tex','quality.tex','retained-input-map.json','evidence-index.json']},'old_table_labels_not_reused':True,'old_full_chapter_rendered_in_current_main':False,'prior_duplicate_chapter_intake_superseded_by_accepted_organization':True}
analysis={'kind':'External final current a61 aggregate revision OFF saved report','run_id':40848954543,'candidate':M['candidate'],'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['protocol_default'],'explicit_override':J['explicit_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'record':J},'full':M['full'],'original848_exposure':cohort,'matching848_self':noise,'completed_control1_context':ctx,'both_inside848_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':q,'exposure_paired_quality':cq,'all323_directional_entries':entries,'all306_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':Q['all_rows']['polygon100'],'all800_exact_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_failure_canaries':M['all_wrong_and_error_rows'],'all11_failures_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'current_new_process_risk':J['current_new_process_risk'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematics_and_expected_speedup'],'source_qualification':J['source_qualification'],'implemented_guard_qualification':J['implemented_revision_qualification'],'bounded_source_result_assessment':J['bounded_source_result_assessment'],'unchanged_report_proof_refs':proofrefs,'linked_supporting_history':historyrefs,'preferred_prose':J['preferred_prose'],'data_acceptance':{'final_ROOT':{'path':str(R/'root-data-audit-receipt-v1.json'),'sha256':sha(R/'root-data-audit-receipt-v1.json')},'final_author':J['current_new_process_risk']['final_raw_DATA'],'final_independent':J['current_new_process_risk']['independent_current_inputs'][1],'scope':'Completed recorded-DATA only; initial UNRESOLVED, current risk and old preparation remain distinct, not a new gate or global/source harmlessness claim.'},'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION} if PUBLICATION else {'status':'PENDING actual publication'},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':REGISTRY} if REGISTRY else {'status':'PENDING actual registry'},'limits':J['limits_and_actions']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',AR/'support-binding.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v2.md',R/'history-filename-prose-clarification-v1.json',R/'root-adverse-quality-v1.md',R/'root-original-cohort-rows-v1.md',R/'root-evidence-index-v1.json',R/'prior-e304-source-history-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'baseline-transition-20261028/epoch-ab5d7f0d/measurement-preservation/scip-integer-aggregate-row/preservation-40848954543.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list']),proofroot/'reviews/report-sol-v2.json',proofroot/'reviews/report-independent.json']
if PUBLICATION:inputs.extend([PUB,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path'])])
if REGISTRY:inputs.append(REG)
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40848954543/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','source-history.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength|href)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External final a61 OFF draft; actual authority/portable/preview/single independent review closure pending','run_id':40848954543,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['protocol_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'actual_registry':analysis['actual_registry'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'new_table_label_prefix':'tab:scip-aggregate-a61-40848954543-','new_section_label':'sec:scip-aggregate-a61-40848954543-results','old_label_aliasing':False,'organization':historyrefs,'unchanged_reviewed_guard_proof_refs':proofrefs,'full':M['full'],'original848_exposure':cohort,'matching848_self':noise['original_cohort'],'control1_848_context':ctx['current_original_cohort_metrics'],'quality_summary':q,'exposure_quality_summary':cq,'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'inside848_borderline_losses':['blend480','fo8'],'exposure_count':848,'exposure_finished':[404,402],'exposure_role':'Unchanged original header exposure/overhead screen including refusals, not admissions/activation/guard-use telemetry','complement_count':761,'all848_rows_retained_once':True,'costs_over5':4,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':34,'weaker_bounds':289,'directional_entries':323,'adverse_cases':306,'overlap_names':overlap,'adverse_inside':190,'adverse_outside':116,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_full_and848_mean_gaps_worsen':True,'favorable_bound':'polygon100 outside848','wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','old_e304_as_current_outcomes':False,'old300_as_linked_support_only':True,'control2_outcomes_used':False},'own_guard_contract':J['mathematics_and_expected_speedup'],'current_implemented_qualification':J['implemented_revision_qualification'],'source_result_assessment':J['bounded_source_result_assessment'],'objective_sense_authority':'Canonical all_rows senses, including missing references; finite zero and missing values remain distinct.','source_original_custody':'Nested raw/source/proof and old supporting-history paths retain exact original-custody hashes/immutable repo links; no mutable ready or production source read/copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['OldE/W/source-map/ledger edits','Duplicated old full topic chapter or old label alias to new values','Raw3218/source/math/proof/test/solver/calculator replay','New default/threshold/source/run/census/queue/remote action','Causal old-versus-new shortcut timing/cure claim','Invented publication/registry','Noise/cache/freeze refresh or automatic rescore']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Final current a61 aggregate revision OFF report

Canonical decision 5405135f and accepted packet ae88d2b4 provide OFF/default OFF without override for exact a61/AB5 run 40848954543. The eight-counter refusal is implemented, reviewed, qualified and measured. Actual final PR/registry authority is bound when available, without remote action.

Fifteen preferred outputs retain the full current record: finishes 798 to 796, no gains, full ratio 1.0151909421785694 and common ratio 1.0421193258020329; original 848 exposure finishes 404 to 402, ratio 1.0187366636815565 and common ratio 1.0471006941966909. All 848 rows are printed once. Both borderline losses are inside the screen. Four uncapped costs remain, with no strict severe slowdown. There are 323 adverse directions across 306 cases, with 17 overlaps, 190 cases inside and 116 outside. All full/screen gap means worsen without availability changes. Polygon100 is the sole favorable direction outside. The original screen includes refusals and is not admissions or activation. Only matching 848 self rows provide screen noise.

Current 25k initial 53e0 and current 2607/7908 dispositions plus final 5881/49cb/ROOT27a0 settle recorded consistency only. Unknown cause and real risk remain. Old process/control events and 70k recovery supply no waiver or cure. All 11 failure identities and seven warnings remain individually qualified; no global correctness or original final-point replay is claimed.

The retained method adds an affine integer consequence and keeps its nonlinear source/other sides. It supplies no optimizer fixing or own incumbent and needs no attainer or extra strong-dual gate. All eight original/current ordinary/implied BINARY/INTEGER counters are tested after ran/result and before maps/snapshots/parsing. Typed BINARY/INTEGER with WEAK annotation remains integral; CONTINUOUS implied integrality is ineligible. Existing code/math and approved report guard proofs stay unchanged. Accepted source assessment finds no further supported substantial revision or extra source/run.

The latest accepted organization supersedes the earlier intake's duplicate historical chapter plan: one current mathematical topic with a61 results/discussion. Old e304 OFF, its 300 adverse cases and own risk, corrected 41-input source assessment, 13c535 ownership proof and d25f withdrawal stay linked immutable support at pinned report commit c06123d2. No old full chapter is rendered, old data are unchanged and old labels never alias a61 values. Existing mapped results remains the interface; no dedicated provenance or conflicting source-status file is produced here.

Use prefix data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/revision-a61bd394/decision-evidence/ and unique table prefix tab:scip-aggregate-a61-40848954543-. Safe portable inputs, matching A4 preview and one bounded saved-to-printed/prose/authority/custody/layout peer remain pending. No source/raw/math/test/solver/calculator replay or W/remote action.
''')
print(json.dumps({'inputs':len(inputs),'outputs':len(outputs),'checklist':sha(OUT/'checklist.json'),'publication_bound':bool(PUBLICATION),'registry_bound':bool(REGISTRY)},indent=2))
