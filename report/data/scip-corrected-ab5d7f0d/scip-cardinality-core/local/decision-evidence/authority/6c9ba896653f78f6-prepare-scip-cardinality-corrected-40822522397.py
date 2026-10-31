"""External native cardinality OFF report from fixed saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'cardinality-core/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822522397';AR=P/'decision-investigation/40822522397/author-audit';IR=P/'decision-investigation/40822522397/independent-reader';JD=C/'campaign-adjudication/scip-cardinality-core-scip-corrected-ab5d7f0d-40822522397';OUT=C/'scip-baseline-transition/report-preparation/scip-cardinality-corrected-40822522397';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822522397-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
assert sha(JFILE)=='a065efebd331c192bd1ae88e8e82ee898048ce9f660f8d7bed3da99430df6137' and J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==30 and len(Q['all_weaker_bounds'])==287 and len(Q['all_adverse_rows'])==301
PREFIX='data/scip-corrected-ab5d7f0d/scip-cardinality-core/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-cardinality-ab5-408225-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent;CQ=read(CR/'root-paired-limit-quality-v1.json')
views=[('Feature full',M['full']),('Feature original 1',cohort['metrics']),('Frozen AB5 self full',noise['full']),('Frozen self same 1',noise['original_cohort']),('Control 1 full',ctx['full']),('Control 1 same 1',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV feature, accepted self and descriptive control views. Every singleton pair is limited: charged time is 60 seconds and ratio one, with zero common finishes and absent common ratio, not runtime equivalence. A dash is N/A, not zero or one. Matching one-case self remains the noise reference; shared BASE counts once.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
qcase=Q['all_rows']['cardqp_iqp'];cqcase=CQ['all_rows']['cardqp_iqp'];assert qcase['sense']=='min' and qcase['reference_primal']==qcase['reference_dual']=='3760.715066'
(OUT/'cohort.tex').write_text(table(r'The sole declared case, cardqp\_iqp, with its BASE, feature and control records. All are normal nonkilled return-zero native limits, not completion gains. Incumbent 3779.1041301 remains, while feature lower bound weakens and nodes fall. Saved primal and dual references are both 3760.715066. These are three observations of one target, not a new affected cohort or activation count.',
 'cohort',r'@{}p{0.22\textwidth}rrrrr@{}','Observation & Raw wall (s) & Nodes & Incumbent & Lower bound & Final gap',[[label,fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(gap,10)] for label,x,gap in [('Fixed BASE',qcase['raw']['base'],qcase['final_gap']['base']),('Feature CAND',qcase['raw']['cand'],qcase['final_gap']['cand']),('Control 1 CAND',cqcase['raw']['cand'],cqcase['final_gap']['cand'])]]))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside the singleton. Both BASE proofs finish after 55 seconds and are borderline under the protocol. The raw losses, same incumbents, open candidate bounds and changed node progress remain primary; no unique cause or zero-cost inference follows from control repetition.',
 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Completed unchanged-source control 1 also loses these proofs. Its own node/bound values differ from feature CAND. This is descriptive temporal context, not unique cause, identical execution, a target benefit, marginal cost, noise replacement or an OFF override.',
 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense']
  entries.append({'instance':r['instance'],'in_original1':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==317 and len(overlap)==16
(OUT/'quality.tex').write_text(table('All 317 directional entries across 301 adverse paired-limit cases: 30 worse or absent incumbents and 287 weaker bounds with 16 overlaps. The singleton contributes its weaker bound; 300 other cases are outside. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions.',
 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary']
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three means worsen and radar loses a parsed incumbent. No incumbent appears and no finite bound disappears. These aggregate measures do not replace the singleton proof-quality observation or identify causes.',
 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key]),fmt(r['raw']['cand'][key]),fmt(r['reference_primal'])])
assert len(improves)==2
(OUT/'improvements.tex').write_text(table('Both favorable directional observations are outside the singleton. They remain alongside all adverse rows without a feature-cause attribution or a target completion benefit.',
 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
(OUT/'actual-costs.tex').write_text(table('All three actual uncapped wall increases above five seconds, outside the singleton. None meets both strict severe conditions. All are normal, return-zero and nonkilled; the two pedigrees remain optimal with equal unchanged objective/bound, and torsion retains a finite zero incumbent and negative lower bound. Stable classes/nodes provide no cost exemption.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source native cardinality recommendation}

\textbf{Recommend OFF, agreeing with the protocol default.} Canonical
judgment \texttt{a065efeb}, accepted packet \texttt{509f5d43} and
independent review \texttt{ce9a2186} bind this recommendation to
run \texttt{40822522397}. There is no target completion or measured speed
benefit, the target bound weakens, and the full timing guard fails.
This is not an explicit default override or a rejection of the admitted
mathematical theorem. Keep PR 9 open and unmerged, with the measured
branch default \texttt{FALSE}.

Candidate \path{ea20c7a84bc3b41899db7b0f42d5a5b1f1e9f9e8} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/cardinalitycore/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
automatic placement and 16000\,MB with recipe \path{ec76801e5129}.
The window \path{2026-10-29T04:16:46.214396} to
\path{2026-10-29T04:55:02.821625} retains naive metadata strings without
timezone conversion, occupancy, overlap or timing-cause inference.
CPU null requests automatic placement, not observed affinity or isolation.

All 1609 actual BASE objects and original lines and 16090 BASE/reference
CSV strings exactly match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}. There is no fresh BASE.
Identity \texttt{a9da0b3a}, actual freeze \texttt{aefbdd9f} and row-44
acknowledgement \texttt{cf7d1adb} retain distinct roles. Only current
407792 own BASE and matching singleton self supply comparison and noise.
Historical a767/820/48-worker source, qualification and advice remain
unchanged, without current-source speed credit or automatic rescore.

Actual publication \texttt{a4188dbf} records verified PR-body advice OFF,
and registry receipt \texttt{ee73c6d0} binds its corresponding current
entry. Those are retained completed publication records, not a source,
default, tag, solver-run or merge action by this report preparation.

\subsection{Full results and the single declared target}

\input{INCLUDE_PREFIXsummary}

Verified finishes fall $798\to796$, limits rise $800\to802$, with
no unverified case and no gains. Each arm retains four wrong flags and
seven errors. Full shifted time worsens $13.0399475042\to13.2281777347$
seconds, ratio $1.014434891736546$, above the fixed $1.01$ guard.
Common-796 ratio is $1.0400049247762204$, also slower.

The original declaration contains only \path{cardqp_iqp}, hash
\texttt{84ed6cd5}, even if bounded admission refuses it. This is a
prospective structural target, not activation telemetry or a new census.
Both records remain limited, so its charged shifted time is
$60\to60$ seconds and ratio one. Common-finished count is zero and
common ratio is \emph{N/A} (null), not zero or one. Matching one-case
self and descriptive control also have ratio one and common N/A. The
full-self ratios $1.0002244773630575$ and $1.000615502819398$ are
separate and do not replace the singleton calibration. A penalty-only
ratio of one is not evidence of equal runtime, search or proof quality.

Official scoring uses rounded CSV times for finished classes, 60 seconds
for unfinished classes, and a one-second shift removed before ratios.
Precise-wall summary arithmetic remains separate. The one-case result
is primary; no aggregate shortcut turns its limited outcomes into a
measured speed gain.

\input{INCLUDE_PREFIXcohort}

On minimization \path{cardqp_iqp}, actual walls are
$60.08706498495303\to60.09056596504524$ seconds and nodes
$21234\to18191$. Incumbent $3779.1041301$ stays unchanged, while
the lower bound weakens $2102.912679203\to2076.92740397906$ against
saved primal/dual reference $3760.715066$. Final gap worsens
$0.4435420123902873\to0.4504180534649354$.
Control 1 remains limited at rounded 60.10 seconds and 19859 nodes,
with the same incumbent and lower bound $2089.84964501833$.
Its different native progress does not attribute the feature's variation
or erase the target's adverse row.

\subsection{Both actual losses and descriptive control context}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both losses are outside the singleton. Maximization \path{blend480}
changes from optimal at $58.99145361990668$ seconds and 7357 nodes to
limited at $60.05900081596337$ seconds and 6661 nodes, keeping incumbent
$9.2266004024255$ with upper bound $9.685333411986$ against reference
$9.2266$. Minimization \path{fo8} changes from optimal at
$58.48289264505729$ seconds and 65082 nodes to limited at
$60.098789592972025$ seconds and 60184 nodes, keeping incumbent
$22.3818959431557$ with lower bound $19.8068771119941$ against reference
$22.38189652$. Both BASE proofs finish after 55 seconds and are
borderline under the protocol. Both actual proof losses remain counted.

Completed unchanged-source control 1 repeats both losses with its own
different bounds and nodes. That supplies descriptive temporal context,
not a unique cause, identical execution, zero overhead or marginal feature
cost. Even if accepted as a bounded explanation of those cutoff losses,
it would create no target benefit and would not pass the full time guard.
OFF follows under either actual-count or clear-only reading; no loss is
silently removed and no override is justified.

Current runs have distinct roles: feature \texttt{40822522397}, accepted
self \texttt{40779254550} for fixed own BASE and singleton noise, and
control \texttt{40817702688} as descriptive target/loss context.
Cached BASE counts once. Self BASE, self CAND and control-1 CAND are three
fresh baseline observations; feature CAND is not another baseline replicate.
No control-2 result is used or assumed. Control does not replace noise,
change thresholds or automatically rescore another prior decision.

\subsection{Every elapsed cost and current watchdog risk}

\input{INCLUDE_PREFIXactual-costs}

The full uncapped scan has no pair satisfying both
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
The three increases above five seconds remain:
\path{pedigree_sp_top4_350tr} costs $11.248264037072657$ seconds,
\path{pedigree_ex485} $5.861451813951134$ seconds, and
\path{torsion100} $5.05412579118274$ seconds. All are normal nonkilled
return-zero processes. The pedigrees remain optimal with unchanged
objective/bound $-23003.31$ and $-21931.57$ at 960 and 1205 nodes.
Torsion remains limited at one node, keeping finite incumbent zero and
lower bound $-0.794242385662808$. Its parsed solver time rises
$100.26\to105.32$ seconds. Stable classes, scalars or nodes do not
explain or waive measured elapsed costs.

\input{INCLUDE_PREFIXnew-process}

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self kill sets. Fixed BASE was normal at
$118.15945666702464$ seconds, zero nodes and \path{time_limit};
feature CAND is killed at $120.13207312906161$ seconds, return $-9$,
with no final parsed status, scalars or nodes. The elapsed increase is
below five seconds, but the process deterioration and final-field loss
remain real risks with unknown cause. Earlier feature/control occurrences
and recovery on 70k do not offset or waive this current occurrence.

The saved startup point is rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry output. It is not
an accepted final incumbent or infeasibility certificate. Normal self
full stdout is absent, so newly retained is not proof of first occurrence.
Initial mechanical screen \texttt{7c26b867} remains immutable as
\texttt{UNRESOLVED}; author disposition \texttt{113bfe0a} and independent
\texttt{d720ac7d}, followed by final DATA \texttt{8d892753} and
\texttt{34b7cc06}, resolve recorded watchdog/class/parser/provenance
consistency only. They establish no source safety, harmlessness, global
correctness, unique cause or hold-release conclusion. All losses, costs
and quality changes remain charged.

\subsection{Every adverse case and both favorable directions}

\input{INCLUDE_PREFIXquality-summary}

There are 800 paired limits, 757 with finite saved feasible references.
Parsed incumbents fall $633\to632$: one better, 30 worse or absent,
602 same and 167 absent in both. Bounds have one better, 287 worse,
452 same and 60 absent in both. Thirty incumbent and 287 bound entries
overlap on 16 names: 317 directions across 301 adverse cases, including
the singleton's weaker bound and 300 outside cases.

\input{INCLUDE_PREFIXquality}

An incumbent disappears on minimization
\path{radar-2000-10-a-6_lat_7}; none appears and no finite bound
disappears. Missing incumbents remain distinct from finite worsening.
Every original sense, both reference bounds, missing/finite state,
raw process/wall/node/line field and gap is retained in the 800-row
quality record. Missing references never default objective sense;
negative and near-zero finite values remain numbers.

All three full paired-limit means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad 0.6467831871439474\to0.6505772920865285,\\
\text{Primal distance}:&\quad 0.32606638014396383\to0.32812800310540924,\\
\text{Dual distance}:&\quad 0.5105944672215028\to0.5141652036484834.
\end{aligned}
\]
These saved-reference distances are descriptive quality, not independent
original-point or proof certificates. They do not substitute for the
singleton's unchanged incumbent and weaker bound or identify causes.

\input{INCLUDE_PREFIXimprovements}

The favorable outside observations on \path{optmass} and
\path{polygon100} remain explicit, without feature attribution.
They provide no original-target completion benefit and do not offset
or hide the 301 adverse cases.

\subsection{Accepted authority and bounded opportunity assessment}

The admitted theorem solves a complete fixed-cardinality binary quadratic
slice by exact weak-sum decomposition and bounded residual-cover
enumeration. For a complete residual cover, outside interactions vanish;
for each cover assignment the required cheapest outside scores give the
conditional optimum. Exact replay and the native authority checks retain
their reviewed scope. This existing derivation is not changed here.

Publication submits a complete native-checked incumbent and tightens a
justified objective-carrier bound. It does \emph{not} fix individual
binary variables. Original/current ownership, rows, objective, domains,
coefficients, checked/enforced source authority and full native point
checking remain required. Retained fixed/aggregated owners and restricted
native stores can refuse. The native floating-point, inherited numerical
and public-API qualifications remain explicit.

Caps include ten cover vertices, 1024 complete assignments and 20 million
shared operations. Exact-head local qualification records three constructed
activations and a nonactivating \path{cardqp_iqp} control. That local
nonactivation does not identify this official run's first refusal or prove
universal nonexecution in later copies. Complete official admission,
callback and copy traces are unavailable. Another method's main/copy or
attainer/fixing policy is not imported.

Accepted source assessment \texttt{ecfd294a} finds no concrete new source
defect or supported substantial speed revision. Large recorded main
inventories already fail cheap entry guards within that bounded source
assessment, without proving zero registration/dispatch cost or complete
runtime inactivity. No aggregate-counter shortcut, cap raise, order,
copy policy, tolerance, parser probe, variant, extra experiment or new
census is supported. The target's lack of benefit is evidence for OFF,
not a diagnosis of a missing cheap admission or a theorem defect.

\subsection{Inherited diagnostics and final authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

Every inherited wrong/error nonclock tuple and known error signature is
individually matched to accepted frozen self. Reference/tolerance,
unsupported-reader, numerical-LP and public-API limitations remain.
\path{ex7_3_5} retains AB5 value $1.20596419925727$ and 6695 nodes.
The tanh-reader cases and \path{fuzzy}'s vararg failure lack final parsed
status/scalars despite return zero. \path{batchs201210m} retains LPERROR
$-6$, node 688/LP 2021, primal 2295891 and dual 2287345;
\path{wastewater12m2} retains LPERROR $-6$, node 1616/LP 8016,
primal 2354.342 and dual 693.0847. Both return 255; LP numbers are
counters, not error codes. Numerical producer limits remain unresolved,
without a new-failure waiver, 62 PASS or global bug-free claim.

Six startup frames match literal self lines; one newly retained 25k
frame has its own current disposition. Rejected initial candidates are
not final infeasible incumbents or infeasibility proofs. Truncated tails
and scalar DATA do not reconstruct full stdout, callbacks or final
original points.

Final ROOT \texttt{6cbf45a3} binds metrics \texttt{b0e1b6d8}, quality
\texttt{77ba69d2}, all adverse rows \texttt{860bb0bf} and complete
readers additively. Earlier pending-stage text and unresolved screens
remain unchanged history. The accepted OFF preserves valid mathematics,
all measured deficits and favorable observations while requiring no new
source or experiment. No baseline/noise substitution, automatic historical
rescore, combined-feature claim, source/default flip or merge occurs.
Existing queue/runtime authority does not wait for this report or its
layout preview; no source, model, PDF, prose or root-availability gate
is added.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-cardinality-core-final-40822522397-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-cardinality-core-40822522397/receipt.json'
assert sha(PUB)=='a4188dbfb185c0ebbf822679577ff1c7ce557beaef8c0c853bebce92d613b8a7' and sha(REG)=='ee73c6d0c05f94be85cbfb0ebc404a5749400f549cdb309553552d5808a93974'
analysis={'kind':'External first current-AB5 native cardinality accepted-OFF saved report','run_id':40822522397,'source_epoch':M['source_epoch'],'recommendation':'off','numerical_default':'off','explicit_default_override':False,'default_rule_evaluation':J['default_rule_evaluation'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'decision_reason':J['decision_reason'],'used_run_roles':J['used_run_roles']},'actual_publication':{'path':str(PUB),'sha256':sha(PUB),'record':read(PUB)},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},
 'full':M['full'],'original1_cohort':cohort,'primary_singleton_raw_quality':qcase,'matching_frozen_self':noise,'completed_control1_context':ctx,'control_singleton_raw_quality':cqcase,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],
 'paired_quality_summary':Q['summary'],'cohort_quality':Q['declared_cohort'],'outside_quality':Q['outside_cohort'],'all317_directional_entries':entries,'all301_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'both_favorable_directional_rows':{n:Q['all_rows'][n] for n in ['optmass','polygon100']},'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':{n:Q['all_rows'][n] for n in Q['incumbent_disappearances']},'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'mechanical_status':'UNRESOLVED','preserved_unchanged':True},'current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'saved_record':PD},'mathematical_authority':J['mathematical_authority'],'accepted_source_opportunity_assessment':J['source_opportunity_assessment'],'precision_roles':J['precision_roles'],
 'limits':'The singleton is primary; unfinished penalty ratio one/common N/A does not imply equal search or benefit. Checked incumbent plus objective-carrier bound is not individual fixing. Local nonactivation does not locate official first refusal or exclude copies. All deficits remain; self noise and control descriptive roles unchanged; no control 2 outcome, new experiment or historical rescore.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',PUB,REG,CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',CR/'root-paired-limit-quality-v1.json',C/'scheduling-transition/review-scip-ab5-cardinality-core-actual-40822522397.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822522397/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External current-AB5 native cardinality accepted-OFF draft; layout preview and independent saved/printed review pending','run_id':40822522397,'source_epoch':M['source_epoch'],'recommendation':'off','numerical_default':'off','explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_publication':analysis['actual_publication'],'actual_registry':analysis['actual_registry'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original1_metrics':cohort['metrics'],'matching_singleton_self':noise['original_cohort'],'control1_singleton_metrics':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],
 'coverage_checks':{'full':1609,'full_finished':[798,796],'gains':0,'losses':2,'both_losses_borderline':True,'both_losses_outside1':True,'original_cohort':1,'cohort_finished':[0,0],'cohort_ratio':1.0,'cohort_common_count':0,'cohort_common_ratio':None,'target_incumbent_unchanged':True,'target_bound_weaker':True,'target_nodes':[21234,18191],'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'new_warning_frames':1,'actual_over5_costs':3,'strict_severe':0,'new_watchdog_name':'acopf_caseactivsg25k_qcqp','paired_limits':800,'known_refs':757,'worse_or_absent_incumbents':30,'weaker_bounds':287,'directional_entries':317,'distinct_adverse_cases':301,'overlap_names':overlap,'inside_adverse':1,'outside_adverse':300,'all_three_full_quality_means_worsen':True,'lost_incumbent':'radar-2000-10-a-6_lat_7','favorable_directions':2,'control2_outcome':None},
 'source_authority':'Checked complete incumbent and justified objective-carrier bound, never individual binary fixings. Constructed local activations and nonactivating cardqp control do not identify official first refusal or universal copy inactivity. Own source contract only; no aggregate-counter shortcut or extra experiment supported.',
 'objective_sense_authority':'Every quality sense copies canonical all_rows directly; missing feasible references never default sense. Missing and finite values retained.',
 'tex_preflight':{'bare_underscore_issues':issues,'plain_prose_spacing':'Ordinary words/counts separated; exact model/source/version IDs preserved.'},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external report-only compilation; no shared report build'},'peer_review':{'status':'pending'},'findings':[],
 'excluded_actions':['Shared report edits','Raw3218 reclassification','Source/math/proof/census/tests/solver work','Calculator replay','New variant or experiment','Noise/baseline/source/default/merge action','Historical rescore','New scheduling/runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 native cardinality accepted-OFF saved packet

Canonical a065efeb, accepted packet 509f5d43 and independent ce9a2186 bind ea20/AB5, run 40822522397 and PR 9. OFF agrees with the default; no override. Actual verified PR-body publication a4188dbf and registry receipt ee73c6d0 are retained. Branch default remains FALSE and PR open/unmerged.

| Required evidence | Retained scope |
|---|---|
| One original target | cardqp_iqp remains limited; same incumbent, weaker lower bound, nodes 21234→18191; primary individual observation, not an aggregate shortcut |
| Penalty/null roles | One-case SGM 60→60/ratio 1, common count zero/common ratio N/A; matching one-case self/control have the same score roles, not identical progress |
| Full results | 798→796, no gains, two outside borderline proof losses; full ratio 1.014434891736546 exceeds 1.01, common ratio 1.0400049247762204 worse |
| Quality | 30 incumbent + 287 bound entries = 317 directions/301 cases/16 overlaps; one original-case weaker bound and 300 outside cases; all means worse |
| Availability/positive observations | Radar incumbent disappears; optmass incumbent and polygon100 bound improve outside cohort, without cause attribution |
| Costs/process | All three costs above five seconds, no strict severe pair; new 25k watchdog risk, own initial UNRESOLVED and separate recorded-DATA disposition remain |
| Native diagnostics | All eleven inherited failures and seven startup warnings individually retained with accepted-self/current-run qualifications |
| Own source contract | Checked incumbent plus objective-carrier bound, never fixings; local nonactivation not official first refusal or universal copy absence; no source change or extra experiment supported |
| Current references | Self 407792 supplies fixed BASE/singleton noise; control 408177 descriptive only; cached BASE counts once, no control 2 result assumed |

Fourteen preferred outputs retain six summary views, three raw observations of the one target, four loss-arm rows and two precise control comparisons, every 317 quality entry, six quality-summary rows, both favorable directions, twelve wrong and 21 error observations, seven literal warnings, three actual costs, eight process fields across four observations, and exact analysis. All 800 quality rows remain bound. Canonical senses and missing/finite references retained directly.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-cardinality-core/local/decision-evidence/`. TeX/prose preflight applied. A separate external layout preview and independent saved/printed/prose review are pending. No shared report, raw re-audit, source/theory/proof/tests/solver work, calculator replay, new experiment, source/default/noise/merge or remote action occurs.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
