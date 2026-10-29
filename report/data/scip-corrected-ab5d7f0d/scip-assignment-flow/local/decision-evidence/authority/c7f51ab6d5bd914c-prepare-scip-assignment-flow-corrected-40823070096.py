"""External measured assignment-flow OFF report: frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'assignment-flow/scip-corrected-ab5d7f0d';R=P/'root-metrics-40823070096';AR=P/'decision-investigation/40823070096/author-audit';IR=P/'decision-investigation/40823070096/independent-reader';JD=C/'campaign-adjudication/scip-assignment-flow-scip-corrected-ab5d7f0d-40823070096';OUT=C/'scip-baseline-transition/report-preparation/scip-assignment-flow-corrected-40823070096';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40823070096-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-assignment-flow-final-40823070096-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-assignment-flow-40823070096/receipt.json';PUBLICATION=read(PUB) if PUB.exists() else None;REGISTRY=read(REG) if REG.exists() else None
if PUBLICATION:assert sha(PUB)=='763a42c89127150e89855928190ac20afcf8700f0c242988dfc042a636317661'
if REGISTRY:assert sha(REG)=='6f88edb9913cf13655f7ad3b50a0b11180a160512941c02590d754299b870cd8'
if PUBLICATION:assert PUBLICATION['recommendation']=='off' and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='f4a667ab1dc23ab61320a2a0dcea15cb2ac9a7472fb6c0e906c84c67e0afdb2c' and J['recommendation']==J['protocol_default']=='off' and J['explicit_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==31 and len(Q['all_weaker_bounds'])==288 and len(Q['all_adverse_rows'])==302
PREFIX='data/scip-corrected-ab5d7f0d/scip-assignment-flow/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-assignment-ab5-408230700-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==0 and cohort['rows']==[]
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full-set scores. All 1609 cases remain primary. No completion gain occurs; feature full and common ratios worsen. Frozen self supplies own BASE/noise and control 1 is descriptive temporal context. Their shared cached BASE is counted once.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
emptyviews=[('Feature original declaration',cohort['metrics']),('Matching declared self',noise['original_cohort']),('Control declared context',ctx['current_original_cohort_metrics'])]
for _,x in emptyviews:assert x['instances']==0 and x['sgm_ratio'] is None and x['both_finished_sgm_ratio'] is None and all(v is None for v in x['sgm'].values())
(OUT/'cohort.tex').write_text(table('The original declaration is EMPTY (SHA256 e3b0c442...). All affected and affected-common feature/self/control scores are N/A/null, never zero or one. There are no declared case rows. Empty metadata and the older 63-model recognition census do not establish official nonactivation or whole-solve inactivity.', 'empty',r'@{}p{0.35\textwidth}rllll@{}','View & $n$ & BASE SGM & CAND SGM & Ratio & Common ratio',[[name,str(x['instances']),'N/A','N/A','N/A','N/A'] for name,x in emptyviews]))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses outside the empty declaration remain charged. Both BASE proofs exceed 55 seconds and are borderline. Incumbents remain unchanged with open feature proof bounds. Repeated control classes neither erase nor uniquely explain losses or feature costs.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats both loss classes with its own bound and node progress. This descriptive temporal context is not scalar/process/time equality, unique cause, zero overhead, marginal cost, matching-self noise replacement or a loss waiver.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==319 and len(overlap)==17
(OUT/'quality.tex').write_text(table('All 319 directional entries across 302 adverse paired-limit cases: 31 worse incumbent outcomes and 288 weaker bounds with 17 overlaps, all outside the empty declaration. Senses come directly from canonical rows even with missing references. Reference is feasible primal. Radar has a missing CAND incumbent but finite zero lower bound; dashes and zero remain distinct. Both references and process details remain in exact records.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three means worsen. Incumbents fall 633 to 632 through one radar disappearance; no finite bound disappears. The empty declaration has no paired-limit rows and all affected means remain N/A/null, not zero. Proof losses and new watchdog remain separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('Declared paired limits',cq['instances'],cq['instances']),('Affected mean final gap',*cq['final_gap']),('Affected mean primal gap',*cq['primal_gap']),('Affected mean dual gap',*cq['dual_gap'])]]))
radar=Q['all_rows']['radar-2000-10-a-6_lat_7'];assert radar['sense']=='min' and radar['raw']['cand']['objective'] is None and radar['raw']['cand']['bound']==0.0
(OUT/'availability.tex').write_text(table('Radar availability and bound change, MIN with feasible primal reference 2639 and dual reference 2638.999998. The incumbent disappears. The CAND lower bound is finite ZERO, not missing; both returns are normal, nonkilled and time-limited, at one node. These two adverse directions are already included in the 302-case union.', 'availability',r'@{}p{0.25\textwidth}rr@{}','Field & BASE & Feature CAND',[[label,fmt(radar['raw']['base'][key],13),fmt(radar['raw']['cand'][key],13)] for label,key in [('Actual wall (s)','wall'),('Nodes','nodes'),('Incumbent','objective'),('Lower bound','bound')]]+[[label,fmt(radar[key]['base'],13),fmt(radar[key]['cand'],13)] for label,key in [('Final gap','final_gap'),('Primal-reference distance','primal_gap'),('Dual-reference distance','dual_gap')]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==2 and {r[0] for r in improves}=={path('optmass'),path('polygon100')}
(OUT/'improvements.tex').write_text(table('Both favorable paired-limit directions remain: optmass incumbent and polygon100 lower bound. They stay beside all adverse rows without feature attribution, a new finish or a target speed claim.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
(OUT/'actual-costs.tex').write_text(table('Both actual uncapped wall increases above five seconds. Neither meets both strict severe conditions; both are normal return-zero and nonkilled. Both remain limited at zero nodes without scalars. No cost is attributed or exempted.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current measured assignment-flow recommendation}

\textbf{Recommend OFF for measured 3d2b, agreeing with the protocol default.}
Canonical decision \texttt{f4a667ab}, accepted packet \texttt{3e1669f4},
narrative \texttt{63f8411d} and independent review \texttt{ce1839d5}
bind run \texttt{40823070096}. No completion gain or measured speed
benefit is established. Full ratio $1.014579222414257$ exceeds $1.01$,
does not reach $0.98$, and the original affected ratio is N/A.
Neither numerical branch passes, even separating borderline losses
from clear flips. There is no override or threshold change. Keep
PR 13 open/unmerged and the source default \texttt{FALSE}.
ACTUAL_PUBLICATION_PARAGRAPH

Candidate \path{3d2bfa9824bdc76a2117b50c673908171dd5300d} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/assignmentflow/enabled=TRUE} and empty BASE options.
Harness \texttt{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \texttt{ec76801e5129}.
The naive window is \path{2026-10-29T10:10:29.759259} to
\path{2026-10-29T10:48:43.965692}, without timezone, affinity,
occupancy, overlap or timing-cause inference.

The cached BASE is accepted own BASE \texttt{40779254550}, measured at
\path{2026-10-28T20:51:00.895387}; no fresh BASE is run. Saved checks
retain exact BASE objects, original lines and BASE/reference CSV fields.
Actual freeze \texttt{aefbdd9f} and row-44 acknowledgement
\texttt{cf7d1adb} retain their roles. Own BASE and current source-bound
self supply comparison and noise references. Historical a767/48-worker
records, prior advice and the unmeasured intermediate 820 feature
qualification remain separate, without source substitution or rescore.

\subsection{Full results and the empty original declaration}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$, limits rise $800\to802$, with no
gains or unverified cases. Each arm retains four wrong flags and seven
errors. Full ratio $1.014579222414257$ and common-796 ratio
$1.0404084502215938$ both worsen. All 1609 cases remain primary,
including original, normalized and copied work.

The original declaration is EMPTY, SHA256
\path{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}.
Feature, matching-self and control affected and affected-common means
and ratios are all N/A/null, not zero, one or a full-1609 declaration.
There are no declared case rows or meaningful affected timing aggregate.
The older 63-model zero-admission source census is structural history,
not current activation telemetry, a new census, official first refusal
or proof of whole-solve inactivity. Constructed local activations
qualify a nonempty supported class, not an official measured gain.

Frozen full-self ratios $1.0002244773630575$ and
$1.000615502819398$ remain full-set context; they cannot replace an
empty affected noise ratio with a number. Official SGM uses rounded
CSV wall for solved/unverified classes, 60 seconds otherwise, and a
one-second shift removed before ratios. Precise raw-wall costs and
availability changes remain separate.

\subsection{Both proof losses and descriptive control}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the empty
declaration. BASE proofs exceed 55 seconds, so both flips are
borderline; both actual losses remain charged. Incumbents are unchanged,
feature bounds stay open and node progress changes. Unchanged-source
control 1 \texttt{40817702688} repeats the loss classes with its own
progress. That is bounded descriptive context, not a unique cause,
scalar/process/time equivalence, marginal feature-cost estimate,
zero overhead or an automatic loss/cost waiver.

Self \texttt{40779254550} supplies own BASE and source-bound noise;
control 1 is descriptive only. Cached BASE counts once: self BASE,
self CAND and control-1 CAND are three fresh baseline observations.
Feature CAND is not another baseline replicate. No control-2 result,
independence, distribution, confidence interval, replacement noise or
automatic historical rescore is assumed.

\subsection{Both elapsed costs and the new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All uncapped increases above five seconds remain:
\path{telecomsp_nor_sun} adds $5.12098393402994$ seconds and
\path{truck} adds $5.01331451791339$. Both remain normal return-zero,
nonkilled and limited, at zero nodes without scalars. These fields
do not explain or exempt their actual elapsed costs.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE returns normally at
$118.15945666702464$ seconds with zero nodes. Feature CAND is killed
at $120.12388458405621$, return $-9$, without final status, scalars or
nodes. Its $1.9644279170315713$-second increase is below the wall gate,
but process and final-field loss remains real adverse risk. Both self
arms return normally. Other feature/control occurrences and recovery
of a different kill neither explain nor waive this case.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before four fast presolve rounds and the
21.5-second symmetry-start marker. It is not an accepted final point
or infeasibility certificate. Incomplete normal self stdout prevents
a first-occurrence claim. Initial \texttt{db2a8b37} remains
\texttt{UNRESOLVED}. Separate own disposition \texttt{4ad9341e},
independent disposition \texttt{5841ea1f}, final raw DATA
\texttt{ee1539c0}, independent raw \texttt{7b66bd19} and ROOT
\texttt{d712} establish saved class/parser/process/provenance consistency
only. They establish no harmlessness, unique cause, global correctness,
inherited-kill or hold-release waiver. Unknown risk remains explicit.

\subsection{All adverse quality, radar availability and favorable directions}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXavailability}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents fall $633\to632$: one better, 31 worse, 601 same and 167
absent in both. Bounds have one better, 288 worse, 451 same and 60 absent
in both. The 31 incumbent and 288 bound directions overlap on 17 names:
319 directions across 302 adverse cases, all outside the empty
declaration. Of the 31 worse incumbent outcomes, one is a disappearance;
it is an availability loss, not a finite-value comparison. No incumbent
appears and no finite bound disappears. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6505319755484793,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3283282189439527,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5141420025287572.
\end{aligned}
\]

\path{radar-2000-10-a-6_lat_7} is minimization with feasible primal
reference $2639$ and dual reference $2638.999998$. Its reported incumbent
$17885.8804402674$ disappears. Its lower bound changes from
$1334.79232539396$ to \emph{finite zero}, not to a missing bound.
Both arms return normally at one node and native time limit. Final,
primal and dual reference gaps all become one. This case already
contributes both directions to the union; it is not counted twice
as two adverse cases. Cause remains unknown.

The improved \path{optmass} incumbent and \path{polygon100} lower bound
stay visible without feature attribution. Both proof losses and the
watchdog remain separate from the paired-limit definition. Canonical
senses, both references, finite/missing values, raw walls, nodes,
lines, process and gap fields stay in exact saved quality data.
Missing references never default sense; finite zero, negative values
and missing values remain distinct. Reference distances are descriptive,
not new original-point or exact-proof certificates, and establish no cause.

\subsection{Own flow proposal, exact prices and native point checks}

Only this exact 3d2b/AB5 assignment-flow contract applies. Disjoint
unweighted one-hot rows assign each item to one allowed group. Complete
uniform positive group cliques produce discrete convex count costs;
signed unary costs and missing choices remain. An integral flow is a
proposal, not proof authority. Independent exact item/group prices
certify a global lower bound attained by a complete feasible assignment.
Flow status, shortest paths and residual history are not trusted as
a certificate. Source reconstruction separately accounts for native
binary unary costs and reconstructs the free continuous epigraph.
Existing mathematical derivations and source remain unchanged.

Every source operand is checked before zero products or powers can
erase it. Complete original/current ownership, mapped variables,
types, domains, objective, rows and hidden-state authority bind the
certificate. Full original and current native feasibility checks are
real callbacks. Fresh original capture and current binding, metadata,
objective, strong-dual, static-publication and stop checks follow
those callbacks before authorized fixings. Assignment columns and
the reconstructed epigraph may then be fixed; no custom scalar objective
bound is submitted. No callback-free replay, matching-certificate
carrier-bound-only contract, universal main-only or another method's
copy policy is imported.

Accepted source assessment \texttt{bf7b81ba} and independent static
peer \texttt{bedaf2c4} retain 4 to 256 original variables, 3 to 65
original constraints, at most 64 items and 128 groups. Parsing has
depth 64 and 100000 expression visits per capture pass; a shared flow
budget limits residual-edge visits to 5000000. Checked integer
intermediates stay within absolute $2^{45}$, permitting exact accepted
integer points in binary64. These are work/arithmetic bounds, not
preemptive wall-time guarantees. Copying is enabled and inherited
settings or normalized descendants may cause attempts. No universal
main-only or public subSCIP-depth restriction follows. Main-source
refusal does not measure setup, copied attempts or whole-solve overhead.

Local exact-head qualification retains 12 committed groups in both
Release and Debug. Fresh Release-only native qualification has three
constructed ON targets with objective/bound $-15,-11,-55$ and zero
nodes, plus five omitted-option OFF quartets. These selected checks
establish supported local behavior, not official activity, full Debug
native parity, new UBSan coverage or a current corpus speed benefit.

\subsection{Separate unimplemented two-counter early refusal}

The recognizer requires exactly one original variable of CONTINUOUS
vartype, but allocates/clears an original-variable pair matrix first.
After the existing 256-original-variable cap, a safe earlier refusal
would test whether the \emph{sum} of \path{SCIPgetNOrigContVars(scip)}
and \path{SCIPgetNOrigContImplVars(scip)} differs from one. Both count
partitions are necessary: this method does not require an impltype-NONE
carrier. Testing only the ordinary continuous count would import the
wrong rule from another method.

The avoided pair storage is at most 512\,KiB. This observation is
\emph{unimplemented and unmeasured} in 3d2b; matched incidence, actual
cost and material speed benefit are unknown. It neither explains the
proof losses, radar availability change or watchdog nor establishes
zero overhead. No substantial supported revision, source variant,
implementation or extra experiment is requested by the accepted
assessment. It grants no revised-code speed credit or report/queue gate,
and is not a claim that no future justified improvement can exist.

\subsection{Individual failures, warnings and retained scope}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under saved checker/reference tolerances, without a fresh original
final-point replay. Five unsupported tanh/vararg reader cases lack
parsed final status/scalars despite return zero. Numerical LPERROR
$-6$ retains node 688/LP 2021 with primal/dual 2295891/2287345 and node
1616/LP 8016 with 2354.342/693.0847, returning 255. LP numbers are
counters, not error codes; no 62 PASS or global bug-free claim follows.

Six literal startup frames match self; the seventh is the current newly
retained 25k rejection. These reject initial candidates before presolving,
not final accepted points or infeasibility certificates. Matching frames
and saved DATA provide no unique source cause or new-risk waiver.

Safe direct saved records and frozen official snapshots supply portable
inputs; nested source/raw/proof paths retain original-custody hashes.
Mutable live-ready state is not an input. No source, mathematical proof,
raw classification, calculator, solver or test replay, historical rescore,
new source/noise/cache/freeze/default, merge, combined-feature speed or
new model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
if PUBLICATION:
 pubparagraph=r'Actual PR 13 publication \texttt{'+sha(PUB)[:8]+r'}, body \texttt{'+PUBLICATION['body']['sha256'][:8]+r'} and factual reader \texttt{'+PUBLICATION['factual_reader']['sha256'][:8]+r'} retain OPEN/unmerged/default FALSE.'
else:pubparagraph='Actual current-result PR publication remains pending; no publication is invented.'
if REGISTRY:pubparagraph+=r' Final registry receipt \texttt{'+sha(REG)[:8]+r'} binds the current-version OFF append.'
else:pubparagraph+=' The actual final registry receipt remains pending.'
results=results.replace('ACTUAL_PUBLICATION_PARAGRAPH',pubparagraph+' This report preparation takes no remote action.')
rootreceipt=R/'root-data-audit-receipt-v1.json';results=results.replace(r'\texttt{d712}',r'\texttt{'+sha(rootreceipt)[:8]+'}')
(OUT/'results.tex').write_text(results)
analysis={'kind':'External current AB5 assignment-flow OFF saved report','run_id':40823070096,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['protocol_default'],'explicit_override':J['explicit_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'record':J},'full':M['full'],'original_EMPTY':cohort,'matching_EMPTY_self':noise,'completed_control1_context':ctx,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':q,'cohort_paired_quality':cq,'all319_directional_entries':entries,'all302_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'radar_missing_incumbent_finite_zero_bound':radar,'favorable_rows':{n:Q['all_rows'][n] for n in ['optmass','polygon100']},'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'current_new_process_risk':J['current_new_process_risk'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematics_and_publication_authority':J['mathematics_and_expected_speedup'],'source_qualification':J['source_qualification'],'bounded_source_assessment':J['bounded_source_investigation'],'code_activation_evidence':J['code_activation_evidence'],'data_acceptance':{'preserved_prejudgment_M_metadata':M['final_raw_DATA'],'stage_role':'Earlier pending metadata preserved verbatim; completed accepted final raw, independent raw and ROOT recorded-DATA receipts supply the current role. No new data gate.','current_final_raw':J['current_new_process_risk']['final_raw_DATA'],'current_independent_raw':J['current_new_process_risk']['independent_current_inputs'][1],'current_ROOT':{'path':str(rootreceipt),'sha256':sha(rootreceipt)},'limits':'Saved checker/parser/reference/scalar/process consistency only, not source harmlessness, fresh original final-point proof, unique cause, global correctness or a watchdog/hold-release waiver.'},'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION} if PUBLICATION else {'status':'PENDING actual publication'},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':REGISTRY} if REGISTRY else {'status':'PENDING actual registry'},'limits':J['limits_and_actions']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'peer-supporting-notes-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-assignment-flow-actual-40823070096.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
if PUBLICATION:inputs.extend([PUB,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path'])])
if REGISTRY:inputs.append(REG)
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40823070096/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','availability.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External assignment-flow OFF preparation; actual authority/preview/portable/independent review closure pending','run_id':40823070096,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['protocol_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'actual_registry':analysis['actual_registry'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_EMPTY':cohort,'matching_EMPTY_self':noise['original_cohort'],'control1_EMPTY':ctx['current_original_cohort_metrics'],'quality_summary':q,'cohort_paired_quality':cq,'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':0,'cohort_ratios_and_means':None,'all_feature_self_control_cohort_common_ratios_null':True,'old63_recognition_is_not_runtime_inactivity':True,'costs_over5':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'incumbents':[633,632],'worse_incumbents':31,'weaker_bounds':288,'directional_entries':319,'adverse_cases':302,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_appearances':[],'incumbent_disappearances':['radar-2000-10-a-6_lat_7'],'radar_incumbent':[17885.8804402674,None],'radar_lower_bound':[1334.79232539396,0.0],'radar_sense':'min','radar_refs':[2639,2638.999998],'finite_bound_disappearances':[],'all_three_full_quality_means_worsen':True,'favorable_directions':['optmass incumbent','polygon100 bound'],'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'navigation_labels':{'old_topic_label':'tab:topic-results-assignment-flow','role':'Owner preserves shared topic result table label separately; no old leaf-specific case table label exists.','old_provenance_target':'app:scip-assignment-flow','new_empty_table_label':'tab:scip-assignment-ab5-408230700-empty'},'source_contract':J['mathematics_and_expected_speedup'],'bounded_source_assessment':J['bounded_source_investigation'],'two_counter_unimplemented_opportunity':{'predicate':'SCIPgetNOrigContVars(scip)+SCIPgetNOrigContImplVars(scip)!=1','after_original_variable_cap':256,'avoided_pair_storage_bytes_at_most':524288,'implemented':False,'measured':False,'incidence_elapsed_materiality':'unknown','source_or_extra_run_requested':False,'revised_code_speed_credit':False},'objective_sense_authority':'All canonical all_rows senses, including missing references; finite zero and missing remain distinct.','source_original_custody':'Accepted assessments bind nested source/raw/proof paths as original-custody hashes only; no mutable live-ready or production source read/copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/test/solver/calculator replay','Implementing two-counter shortcut or revised-source credit','Invented runtime activation or first refusal','Imported callback-free, matching-bound or main-only policy','Invented PR publication/registry','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 assignment-flow OFF saved report

Canonical f4a667ab and accepted 3e1669f4 provide OFF/default OFF without override for exact 3d2b/AB5, sole assignmentflow flag, run 40823070096. Actual PR publication and registry are bound when available, without invention or remote action.

All 1609 cases remain primary: 798 to 796 finishes, no gains, two outside borderline losses, full ratio 1.014579222414257 and common-796 ratio 1.0404084502215938. The original declaration is EMPTY. Every affected, affected-common and matching self/control subgroup timing mean or ratio is N/A/null. Older 63-model recognition is not current activation or whole-solve inactivity. There are no declared case rows.

All 319 directional entries (31 worse incumbent outcomes and 288 weaker bounds) span 302 adverse cases with 17 overlaps, all outside. Incumbents fall 633 to 632: radar-2000-10-a-6_lat_7 loses its incumbent, while its lower bound changes from 1334.79232539396 to finite zero, not missing. MIN references are 2639 and 2638.999998. No finite bound disappears; all three full gap means worsen. Optmass incumbent and polygon100 bound improvements remain. All losses, both costs, initial UNRESOLVED/separate saved-DATA process resolution, new 25k risk, 11 failure identities and seven warnings remain explicit.

Own flow proposal plus independent exact prices and full original/live native callbacks, fresh binding and strong-dual/static/stop checks precede authorized assignment/epigraph fixings. No callback-free replay, matching-bound-only policy or universal main-only restriction is imported. Existing mathematics and code remain unchanged.

The safe early predicate is the SUM of ordinary and implied-continuous original counts differing from one, after the 256-original-variable cap. Both partitions are necessary. At most 512 KiB pair storage can be avoided. This remains unimplemented and unmeasured, with unknown matched incidence, elapsed cost and materiality, no revised-source benefit or implementation/run request, and no new publication/queue gate.

Fifteen preferred outputs preserve full results, EMPTY metadata, all 319 quality directions, radar availability and finite zero, both favorable directions, loss/control/cost/process/failure/warning tables and exact analysis. Navigation tab:topic-results-assignment-flow and app:scip-assignment-flow remain owner-preserved external targets; the new empty table label is unique. Portable custody, matching 11pt A4 preview and one bounded independent saved-to-printed check are pending.

Include prefix: data/scip-corrected-ab5d7f0d/scip-assignment-flow/local/decision-evidence/. No shared edits, raw/source/math/calculator/test/solver replay, recommendation inference, new source/noise/freeze/master/ledger event or remote action.
''')
print(json.dumps({'inputs':len(inputs),'outputs':len(outputs),'checklist':sha(OUT/'checklist.json'),'publication_bound':bool(PUBLICATION),'registry_bound':bool(REGISTRY)},indent=2))
