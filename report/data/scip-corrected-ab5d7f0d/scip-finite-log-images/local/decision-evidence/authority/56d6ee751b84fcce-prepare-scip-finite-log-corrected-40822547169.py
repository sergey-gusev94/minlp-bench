"""External native finite-log OFF report; transcribe frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'finite-log-images/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822547169';AR=P/'decision-investigation/40822547169/author-audit';IR=P/'decision-investigation/40822547169/independent-reader';JD=C/'campaign-adjudication/scip-finite-log-images-scip-corrected-ab5d7f0d-40822547169';OUT=C/'scip-baseline-transition/report-preparation/scip-finite-log-corrected-40822547169';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822547169-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-finite-log-images-final-40822547169-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-finite-log-images-40822547169/receipt.json';PUBLICATION=read(PUB)
assert sha(PUB)=='a52f197e4178331c8ec62eb3bae9b32f5799e6e5ae94dbfa710f3baf99df3025' and sha(REG)=='0e4fce0fb72c9b01538817190cb2fe29bd1abc886b31689c6301585381d5c162'
assert sha(JFILE)=='594aa1eb3aa9117a937044112f0156176ae4b785ec935379f2344ab938b71afa' and J['recommendation']==J['protocol_default']=='off' and J['explicit_override'] is False
assert J['full_result']==M['full'] and J['original_native_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==31 and len(Q['all_weaker_bounds'])==282 and len(Q['all_adverse_rows'])==298
PREFIX='data/scip-corrected-ab5d7f0d/scip-finite-log-images/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-finitelog-ab5-408225471-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==5 and len(cohort['rows'])==5
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original FIVE',cohort['metrics']),('Matching FIVE self',noise['original_cohort']),('Control original FIVE',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original five-case scores. Matching FIVE self and control are separate observations, despite equal ratios. All views share the fixed actual BASE, counted once; full self does not replace the matching cohort noise.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
cohortrows=[]
for r in cohort['rows']:
 assert all(r['base_'+k]==r['cand_'+k] for k in ['class','status','objective','bound','nodes'])
 for arm,label in [('base','BASE'),('cand','Feature')]:
  cohortrows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective']),fmt(r[arm+'_bound']),fmt(r['ref_primal']) if arm=='base' else '',fmt(r['ref_dual']) if arm=='base' else ''])
(OUT/'cohort.tex').write_text(table('All original FIVE cases, SHA256 b418a691..., shown once with class, rounded wall, nodes, native scalars and both references. Every native status is optimal and every BASE/CAND semantic and node tuple matches; only nsig30r changes rounded wall, 0.36 to 0.41 seconds. Equal native scalars are not exact agreement with external references or activation telemetry.', 'cohort',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Arm/class & Wall (s) & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',cohortrows))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside the five-case declaration. Both BASE proofs finish after 55 seconds and are borderline under the protocol. The losses, same incumbents, open candidate bounds and changed node progress remain primary; control repetition neither erases nor attributes them.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Completed unchanged-source control 1 also loses these proofs, with different candidate nodes and bounds. This is descriptive temporal context, not unique cause, identical execution, marginal feature cost, matching-self noise replacement or an OFF override.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort']
  entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==313 and len(overlap)==15
(OUT/'quality.tex').write_text(table('All 313 directional entries across 298 adverse paired-limit cases: 31 worse incumbents and 282 weaker bounds with 15 overlaps. All are outside the original FIVE. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three full means worsen, with no parsed incumbent or finite-bound availability changes. All five declared cases solve, so there are zero cohort paired-limit rows and its three paired-limit means remain N/A/null, not zero. The new 25k process loss remains separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('FIVE paired limits',cq['instances'],cq['instances']),('FIVE mean final gap',*cq['final_gap']),('FIVE mean primal gap',*cq['primal_gap']),('FIVE mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==2
(OUT/'improvements.tex').write_text(table('Both favorable quality directions outside the five-case declaration remain alongside all adverse rows, without feature attribution or a target completion benefit. Optmass keeps lower bound -0.127940926784736 while improving its incumbent; polygon100 improves its lower bound.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
(OUT/'actual-costs.tex').write_text(table('Both actual uncapped wall increases above five seconds. Neither meets both strict severe conditions. Telecomsp and truck both remain limited, normal return-zero, nonkilled, without incumbent/bound and at zero nodes. No source/cost exemption follows.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source native finite-log recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default.}
Canonical decision \texttt{594aa1eb}, accepted packet \texttt{5a8d3ffd}
and independent review \texttt{1288c1e6} bind run \texttt{40822547169}.
The five-case declaration has no new finish or node reduction, its time
ratio exceeds one, and the full ratio exceeds the $1.01$ guard. Neither
numerical branch passes, irrespective of separate borderline-loss
handling. There is no override. Keep PR 11 open and unmerged, with the
measured default \texttt{FALSE}. Actual publication \texttt{a52f197e},
registry \texttt{0e4fce0f} and independent factual reader \texttt{da2a90a3}
retain the completed final advice. Their records leave source, default
and merge state unchanged; this report preparation takes no remote action.

Candidate \path{18376ef338b945ed5240dfa8a4185d43ae37322c} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/finitelog/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The naive recorded window is \path{2026-10-29T06:15:02.598750} to
\path{2026-10-29T06:53:16.354326}, without timezone, occupancy, affinity,
overlap or timing-cause inference.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That own BASE and matching self supply the current
comparison and noise references. Old a767, rejected 820 and 48-worker
records stay historical, without substitution or automatic rescore.
The intermediate 820 native package was never server-measured; this
report invents no historical native measurement for it.

\subsection{Full results and the original native FIVE}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$, limits rise $800\to802$, with no
gains or unverified cases. Four wrong flags and seven errors remain in
each arm. Full shifted time worsens $13.0399475042\to13.2236599676$
seconds, ratio $1.014088435811233$; common-796 ratio
$1.0390365120129794$ is also worse. All 1609 outcomes and costs remain
primary, including any original, normalized or copied activity.

The original native declaration contains five cases, SHA256
\path{b418a6919fff51e3522527ae2a3317a775becca1324e983434fe2c9862f8855f}.
It screens compact log-only models with a nonlinear declared integer or
binary variable; grammar, type, positive-box and image checks can still
refuse. It is a prospective structural declaration, not runtime admission,
a new census or an outcome-selected subset. It is distinct from the
original \emph{EMPTY} Discopt declaration.

All five retain the same objective, bound, optimal status and node count.
Only \path{cvxnonsep_nsig30r} changes rounded wall, $0.36\to0.41$ seconds.
The five-case SGM is $0.23691764438274232\to0.24588175381131241$ seconds;
its full and common-five ratio is $1.0378363943805236$. Matching FIVE
self and control-1 ratios are each $1.046499888482468$, retained as
separate observations. Their equal arithmetic does not establish noise,
inactivity, zero overhead or a feature-cost estimate. Full self ratios
$1.0002244773630575$ and $1.000615502819398$ do not replace matching
five-case calibration. Native scalar agreement across arms does not mean
exact agreement with saved external references, which remain printed.

Official metrics use rounded CSV walls for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise raw-wall summaries remain separate. No declared case is paired
limited, so all three cohort paired-limit means are N/A/null, not zero;
this does not make its nonempty time cohort N/A.

\subsection{Both proof losses and descriptive control context}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both losses lie outside the FIVE. For maximization \path{blend480},
BASE proves optimal after 7357 nodes. CAND stops limited at 6607 nodes,
keeping incumbent $9.2266004024255$ with upper bound $9.69524830608887$.
For minimization \path{fo8}, BASE proves optimal after 65082 nodes;
CAND stops limited at 61376 nodes, keeping incumbent $22.3818959431557$
with lower bound $20.1689661061305$. The tables retain both precise-wall
observations. Both BASE proofs exceed 55 seconds and are borderline under
the protocol; both raw losses remain charged and explained only within
available evidence.

Completed unchanged-source control 1 \texttt{40817702688} also loses
both proofs, with different nodes and bounds: blend480 has 6766 nodes
and upper bound $9.64136620021135$; fo8 has 60352 nodes and lower bound
$19.8549499776868$. This descriptive temporal context does not identify
unique cause, identical execution, marginal feature cost or zero overhead.
It neither erases losses nor repairs the failed full guard and absence
of a measured target benefit.

Self \texttt{40779254550} supplies fixed own BASE and matching noise;
control 1 is descriptive only. Cached BASE counts once, so self BASE,
self CAND and control-1 CAND remain three fresh baseline observations.
Feature CAND is not another baseline replicate. No control-2 outcome,
statistical independence, confidence interval, distribution, replacement
noise estimate or automatic prior-decision rescore is assumed.

\subsection{Actual elapsed costs and the new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. Both uncapped costs remain: \path{telecomsp_nor_sun}
adds $6.21164409699850$ seconds and \path{truck} adds $5.01277480111458$
seconds. Both remain limited without scalars, at zero nodes, normal
return zero and nonkilled. These fields do not explain or exempt elapsed cost.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. Fixed BASE is normal at
$118.15945666702464$ seconds and zero nodes; feature CAND is killed at
$120.12877274607308$ seconds, return $-9$, without final status,
scalars or nodes. The $1.96931607904844$-second increase is below the
wall gate but the process/final-field loss remains a real risk. Prior
feature/control occurrences and normal return on the different 70k case,
which self CAND killed, neither offset it nor identify its cause.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry output. It is not
an accepted final incumbent or an infeasibility certificate. Incomplete
normal-self stdout prevents a first-occurrence claim. Initial screen
\texttt{d39b7c7e} remains \texttt{UNRESOLVED}; separate own author
\texttt{15fa50d7}, independent \texttt{922edec2} dispositions and final
recorded-DATA receipts resolve saved watchdog/class/parser/provenance
consistency only. They grant no source-safety, harmlessness, global
correctness, known-kill or hold-release waiver. Cause remains unknown.

\subsection{All adverse quality and both favorable directions}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: one better, 31 worse, 601 same and 167 absent
in both. Bounds have one better, 282 worse, 457 same and 60 absent
in both. The 31 incumbent and 282 bound directions overlap on 15 names:
313 directions across 298 adverse cases, all outside the FIVE. There
are no parsed incumbent or finite-bound availability changes in these
pairs; 25k's process loss stays separate. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6500870265442252,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3281031365488121,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5133347530124184.
\end{aligned}
\]
Outside the cohort, \path{optmass} improves its minimization incumbent
$-0.0000810263769054036\to-0.000486170972984758$ at unchanged lower
bound $-0.127940926784736$, and \path{polygon100} improves its lower
bound $-42.8970465295387\to-42.8705848271764$. Neither is attributed
to the feature or counted as a new finish. Every canonical sense, both
references, missing/finite value, process, raw wall/node/line field and
gap remains in the paired-limit quality record. Missing references never default sense; zeros and
negative or near-zero finite values remain numbers. These descriptive
reference distances are not new original-point or exact proof certificates.

\subsection{Own graph contract and bounded source assessment}

Only the exact 1837/AB5 finite-log contract applies. A primitive integer
aggregate and complete finite image link the original affine log argument
to one-hot selectors. The retained log equality and outward table enclose
its true graph; independent-box minimum at least one makes the added
graph total even for an unused owner. Unsupported children are checked
under zero multipliers. All original rows and the objective remain.
This is a redundant extension; native SCIP retains incumbent and bound
authority. It does not optimize/fix an attainer or install an independent
attaining bound. No main-only, strong-dual, exact-mode, solution-check
callback or other feature's fixing/publication policy is imported.
The reviewed contract assumes a static mathematical problem during
publication; arbitrary callbacks that change its feasible set or objective
are outside that scope. Existing mathematics and source stay unchanged.

Accepted static assessment \texttt{9c5552d4} and independent peer
\texttt{b8acb4db} inspect the 439-line owning producer and its header.
The current variable and constraint caps of 128 precede planning.
There is no all-original-constraint map to remove. Eligible binary/integer
expression leaves need not be active; an active-category counter shortcut
cannot be imported as an admission-preserving refusal. Planning retains
2048 charged source visits, depth 64, eight groups, 16 coordinates,
width at most 16, at most 32 image values and accepted rational lengths
at most 8192 bits. Source/image/series work polls stop; a started group
adds at most 33 variables and five constraints and a valid prefix may
remain. Cooperative polls and bounded inner operations are not a
preemptive wall-time guarantee or rollback transactionality.

Exact-source qualification and both whole-source reviews remain accepted.
Eighteen unit groups pass in each build mode, two constructed Release
activations establish selected mechanisms, and four omitted-option OFF
groups verify selected unchanged nonclock and LP behavior. Enabled nvs09
has no activation before its local node limit; that is neither an optimality
nor first-refusal certificate. These local records are not official
admission/refusal/copy telemetry or a full solver/corpus guarantee.
No concrete bug, supported substantial revision or demonstrated missed
cheap guard is established. Timing, missing target benefit, quality,
loss and watchdog causes remain unknown. No speculative cap/order/copy/
tolerance variant or extra test, solve or census is supported.

Historical-ready snapshot \texttt{efb8bda9} and role sidecar
\texttt{a1fbaea6} preserve earlier preparation metadata. They are not a
request to read or rehash mutable live ready state. Nested source/raw
references retain accepted original-custody hashes; only safe direct
saved inputs are copied into this external portable packet.

\subsection{Individual failures, warnings and solver-specific context}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the saved checker/reference/tolerance contract, without a new
original final-point replay. Five unsupported tanh/vararg reader cases
lack parsed final status/scalars despite return zero. Numerical LPERROR
$-6$ retains node 688/LP 2021 with primal/dual 2295891/2287345 and
node 1616/LP 8016 with 2354.342/693.0847, returning 255. LP numbers
are counters, not error codes. There is no 62 PASS or global bug-free
claim. Six literal startup frames match self; the seventh is this run's
newly retained 25k rejection frame, separately disposed, not a final
published point or certificate.

The finite-log mathematical topic keeps solver-specific results together.
Separately accepted Discopt OFF \texttt{4f6f45be}/run \texttt{40777038152}
is unchanged: original EMPTY, the sole clear finish also in unchanged-source
controls, and 39 adverse cases with three elapsed costs. Its 874 source,
406160 BASE and controls never provide native BASE, cohort, noise or
activation. This is qualitative discussion, with no pooled score, shared
cause, source equivalence or automatic rescore.

The current native OFF is a recommendation only. No source, proof,
calculator, raw-classification or solver work is replayed here, and no
historical rescore, new source or noise, cache or freeze change, branch-default change,
merge, combined-feature speed or new report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External accepted native finite-log OFF saved report','run_id':40822547169,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':J['explicit_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},'fixed_protocol_application':J['fixed_protocol_application'],'full':M['full'],'original_FIVE':cohort,'matching_frozen_self':noise,'completed_control1_context':ctx,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all313_directional_entries':entries,'all298_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_rows':{n:Q['all_rows'][n] for n in ['optmass','polygon100']},'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'separate_current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematics_and_expected_speedup'],'bounded_source_assessment':J['bounded_source_investigation'],'code_activation_evidence':J['code_activation_evidence'],'joint_topic_context':J['joint_mathematical_topic_context'],'data_acceptance':J['complete_DATA'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits_and_actions']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',JD/'operational-ready-historical-snapshot-v1.json',JD/'operational-ready-snapshot-role-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-finite-log-images-actual-40822547169.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list']),C/'finite-log/discopt/decision-delegated-final-40777038152-v1.json',C/'campaign-adjudication/discopt-finite-log-40777038152/accepted-final-packet-v1.json']
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822547169/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External native finite-log OFF draft; actual publication bound; preview/portable custody/independent review pending','run_id':40822547169,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_FIVE':cohort,'matching_FIVE_self':noise['original_cohort'],'control1_FIVE':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':2,'original_cohort_count':5,'cohort_finished':[5,5],'all5_semantic_and_node_tuples_unchanged':True,'cohort_rounded_time_changes':['cvxnonsep_nsig30r'],'costs_over5':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':31,'weaker_bounds':282,'directional_entries':313,'adverse_cases':298,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'cohort_paired_limits':0,'cohort_paired_quality_means':None,'favorable_directions':2,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'own_source_contract':J['mathematics_and_expected_speedup'],'resource_qualification':J['bounded_source_investigation'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted source assessment and peer bind nested source/raw proof inputs as original-custody hash anchors only. Immutable historical-ready efb8 and role a1fb copied, never live ready.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Variant/extra experiment','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text("""# Native finite-log accepted OFF report

Accepted decision 594aa1eb, packet 5a8d3ffd and peer 1288c1e6 supply the current OFF, agreeing with protocol OFF without override. Source 1837/AB5, PR 11, default FALSE and unmerged. Actual publication a52f197e, registry 0e4fce0f, factual reader da2a90a3 and exact body are retained, without another remote action.

The original native FIVE b418 is distinct from Discopt EMPTY. All five solve with identical objective/bound/status/node tuples; only nsig30r changes rounded time from .36 to .41. Full finishes fall from 798 to 796, with no gains, ratio 1.014088435811233 and common ratio 1.0390365120129794. FIVE ratio/common ratio is 1.0378363943805236; matching self and control separately each give 1.046499888482468. Five-case time metrics exist; zero paired-limit cases imply null paired-quality means. Both outside borderline proof losses, both actual costs, new 25k risk and all 298 adverse cases remain: 313 directions (31 incumbent + 282 bound), 15 overlaps, all outside. No availability changes occur and all three full mean gaps worsen. Favorable optmass incumbent and polygon bound directions remain. All 11 inherited failure identities and seven startup frames retain individual qualifications; initial UNRESOLVED and separate final DATA stages remain distinct.

The own redundant exact finite-image/outward-log graph retains original rows/objective and native incumbent/bound authority, without attainer, fixing, main-only or callback imports. Current caps of 128 precede planning; there is no original map and inactive integer/binary expression leaves are eligible. An active-counter shortcut cannot be imported. The 439-line static assessment and independent peer found no concrete bug or supported substantial revision. Polls and started groups are not wall-time or rollback guarantees. Official admission/copy activity and the causes of all observed deficits remain unknown. No variant or extra experiment follows.

Fourteen preferred outputs retain six full/FIVE feature/self/control summary views, all five cohort rows once, both loss/control comparisons, all 313 quality directions, quality means, improvements, native failures, warnings, process risk, actual costs and exact analysis. Self 407792 remains BASE/noise; control 408177 is descriptive only and control 2 absent. Discopt EMPTY/OFF 4f6 is separate qualitative context, never pooled. Immutable historical-ready efb8 and role a1fb are retained; nested source/raw paths remain hash custody only.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-finite-log-images/local/decision-evidence/`. Safe portable copies, matching 11pt A4 preview and independent saved/printed review are pending. No shared report edits or source/raw/calculator/solver/remote replay.
""")
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
