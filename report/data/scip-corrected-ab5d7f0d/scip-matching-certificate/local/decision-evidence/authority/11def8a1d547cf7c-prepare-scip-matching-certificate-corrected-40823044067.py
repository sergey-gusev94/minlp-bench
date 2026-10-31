"""External measured matching-certificate OFF report: frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'matching-certificate/scip-corrected-ab5d7f0d';R=P/'root-metrics-40823044067';AR=P/'decision-investigation/40823044067/author-audit';IR=P/'decision-investigation/40823044067/independent-reader';JD=C/'campaign-adjudication/scip-matching-certificate-scip-corrected-ab5d7f0d-40823044067';OUT=C/'scip-baseline-transition/report-preparation/scip-matching-certificate-corrected-40823044067';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40823044067-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-matching-certificate-final-40823044067-publication.json';PUBLICATION=read(PUB)
REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-matching-certificate-40823044067/receipt.json'
assert sha(REG)=='3cdc212e731226ff29e3c1c466ed41b0e105b8a6960e689ade3173fcc41f925c'
assert sha(PUB)=='8cf745d986f9c44c3b3c8adc7a5488d2a09ef09ad65e24caeeb75adb1cf06f31'
assert PUBLICATION['recommendation']=='off' and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='37929a8b834aafa035cf46369ffde9bcf23f89394b7c78260010ca3cc08e8bce' and J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==32 and len(Q['all_weaker_bounds'])==282 and len(Q['all_adverse_rows'])==298
PREFIX='data/scip-corrected-ab5d7f0d/scip-matching-certificate/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-matching-ab5-408230440-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==9
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original NINE',cohort['metrics']),('Matching NINE self',noise['original_cohort']),('Control original NINE',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original nine-case scores. The five solved targets retain nodes and their two changed rounded times worsen. Four limited targets have weaker bounds despite fewer nodes. Feature NINE, matching NINE self and control NINE are separate observations sharing one actual BASE counted once; full self does not replace cohort noise.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
cohortrows=[]
for r in cohort['rows']:
 for arm,label in [('base','BASE'),('cand','Feature')]:cohortrows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_gap']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective'],13),fmt(r[arm+'_bound'],13),fmt(r['ref_primal']) if arm=='base' else '',fmt(r['ref_dual']) if arm=='base' else ''])
(OUT/'cohort.tex').write_text(table('All nine original cases, shown once. Five remain solved/optimal with unchanged node and native scalar tuples; four remain limited with the same incumbents but weaker proof bounds. Missing CSV gaps stay dashes. Hadamard 6 is MAX with feasible primal reference 9 and dual reference 25.', 'cohort',r'@{}p{0.16\textwidth}lrrrrrrr@{}','Instance & Arm/class & Wall (s) & Gap & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',cohortrows).replace('tab:scip-matching-ab5-408230440-cohort','tab:scip-matching-certificate-nine'))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses outside the NINE remain charged. Both BASE proofs exceed 55 seconds and are borderline. Incumbents remain unchanged with open feature proof bounds. Repeated control classes neither erase nor uniquely explain losses or feature costs.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats both loss classes, with different feature candidate nodes and bounds. This descriptive temporal context is not scalar/process/time equality, unique cause, zero overhead, marginal cost, matching-self noise replacement or a loss waiver.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==314 and len(overlap)==16
(OUT/'quality.tex').write_text(table('All 314 directional entries across 298 adverse paired-limit cases: 32 worse incumbents and 282 weaker bounds with 16 overlaps. Four cases are inside the NINE, 294 outside; yes marks membership. Senses come directly from canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions. Proof losses stay separate.', 'quality',r'@{}p{0.20\textwidth}clcrrrrr@{}','Instance & Sense & Kind & In? & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],'yes' if r['in_original_cohort'] else 'no',fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==4 and cq['with_reference']==4
(OUT/'quality-summary.tex').write_text(table('Saved paired-limit summary. All three full means worsen without availability changes. Four limited cohort cases have defined means: final and dual gaps worsen, primal mean is unchanged. Five solved cohort cases contribute no paired-limit rows. New 25k process risk and proof losses remain separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('NINE paired limits',cq['instances'],cq['instances']),('NINE mean final gap',*cq['final_gap']),('NINE mean primal gap',*cq['primal_gap']),('NINE mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==1 and improves[0][0]==path('polygon100')
(OUT/'improvements.tex').write_text(table('The sole favorable paired-limit direction is polygon100\x27s lower bound outside the NINE. It stays beside all adverse rows without feature attribution, a new finish or a target speed claim.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
(OUT/'actual-costs.tex').write_text(table('Both actual uncapped wall increases above five seconds. Neither meets both strict severe conditions; both are normal return-zero and nonkilled. Kriging retains solved scalar/node tuples; truck remains limited at zero nodes without scalars. No cost is attributed or exempted.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current measured matching-certificate recommendation}

\textbf{Recommend OFF for measured 8a6f, agreeing with the protocol default.}
Canonical decision \texttt{37929a8b}, accepted packet \texttt{4c158c9e},
final narrative \texttt{2eb8298d} and independent review \texttt{d0699}
bind run \texttt{40823044067}. Neither numerical branch passes:
there is no completion gain or demonstrated declared-target solving-speed gain,
and full time ratio $1.014838987645328$ exceeds $1.01$ without rounding
into a pass. There is no override or threshold change. All losses,
costs, adverse quality and the new watchdog risk remain explicit.
Actual PR 19 publication \texttt{8cf745d9}, body \texttt{bb3d9729} and
factual reader \texttt{13dd04c3} retain OPEN/unmerged/default
\texttt{FALSE}. Final registry receipt \texttt{3cdc212e} binds the
completed current-version OFF append; this report preparation takes
no remote action.

Candidate \path{8a6f171d5d9fd3671f4cf4ee4d5290156c98b32c} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/matchingcert/enabled=TRUE} and empty BASE options.
Harness \texttt{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \texttt{ec76801e5129}.
The naive window is \path{2026-10-29T09:31:15.605131} to
\path{2026-10-29T10:09:29.501475}, without timezone, affinity,
occupancy, overlap or timing-cause inference.

The exact cached BASE is accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Saved identity checks retain all 1609 BASE records, their original lines
and BASE/reference CSV fields. Actual freeze \texttt{aefbdd9f} and
row-44 acknowledgement \texttt{cf7d1adb} retain their roles. Current own
BASE and corresponding nine-case self rows supply comparison and noise;
old a767/48-worker records and advice remain historical, without
substitution, source bridge or automatic rescore.

\subsection{Full results and all nine declared cases}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$ and limits rise $800\to802$, with
no gains or unverified cases. Each arm retains four wrong flags and
seven errors. Full ratio $1.014838987645328$ and common-796 ratio
$1.041134849527894$ both worsen. Every full-set outcome and elapsed
cost remains primary, including original, normalized and copied work.

The unchanged original NINE selector has SHA256
\path{6a715131383ce0311cfabf6287e1835250f13b9aece99969c5af4539fa45f0d8}.
It is a prospective structural declaration including refusals, not
runtime activation, an outcome-selected subset or a new census. Five
cases solve and four remain limited in both arms. All five solved
native objective/bound and node tuples persist. \path{autocorr_bern25-06}
changes from $35.11$ to $36.47$ seconds and \path{hadamard_5} from
$2.17$ to $2.27$; the other three rounded times are unchanged. Among the five solved cases, no completion, rounded-time or node benefit
appears. The four limited cases visit
fewer nodes while retaining their incumbents and weakening their bounds;
fewer nodes here is not faster completion or better proof progress.

The nine-case ratio is $1.008363999431765$, common-five ratio
$1.0218042801234295$. Matching NINE self ratios are
$0.9963915686492768$ and $0.9906338383993425$; descriptive control NINE
ratios are $1.0060390840519462$ and $1.015730181132265$. These are
separate observations, not interchangeable noise references.
Full self ratios $1.0002244773630575$ and $1.000615502819398$ do not
replace matching NINE self.

\path{hadamard_6} is maximization: incumbent $4$ stays below feasible
primal reference $9$, with dual reference $25$. Its upper bound increases
$95.8839211330186\to105.824561403509$, so it weakens despite nodes
$221\to200$. The other three limited cases are minimization; their
lower bounds become more negative. All four have unchanged incumbents
and weaker proof bounds, not hidden target improvements.

Official SGM uses rounded CSV wall for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise raw-wall costs stay separate. The four limited target cases
contribute defined paired-limit means; these are not null or zero.
The five solved target cases contribute no paired-limit rows.

\subsection{Both charged proof losses and descriptive control}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the NINE.
Their BASE proofs exceed 55 seconds, making both flips borderline;
both actual losses remain charged. Incumbents are unchanged and
feature proof bounds remain open. Current unchanged-source control 1
\texttt{40817702688} repeats both loss classes with different feature
candidate bounds and node counts. This supplies bounded baseline-execution
context, not a unique cause, scalar/process/time equivalence, marginal
feature-cost estimate, zero overhead or an automatic explanation/waiver.
Even allowing that context, both timing branches fail independently.

Self \texttt{40779254550} supplies own BASE and matching noise;
control 1 is descriptive only. Cached BASE counts once: self BASE,
self CAND and control-1 CAND are three fresh baseline observations.
Feature CAND is not a baseline replicate. No control-2 result,
independence, distribution, confidence interval, replacement noise or
automatic historical rescore is assumed.

\subsection{Both elapsed costs and the current new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. Both uncapped costs remain:
\path{kriging_peaks-full050} adds $6.258669055998326$ seconds and
\path{truck} adds $5.17024719086476$. Kriging retains its solved native
scalar/node tuple; truck remains limited at zero nodes without scalars.
Those fields neither explain nor exempt elapsed cost.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE returns normally at
$118.15945666702464$ seconds with zero nodes; feature CAND is killed
at $120.12957387394272$, return $-9$, without final status, scalars or
nodes. Its $1.9701172069180757$-second increase is below the wall gate,
but the process and final-field loss remains real adverse risk.
Both accepted self arms return normally. Other runs or normal 70k
behavior neither explain nor waive this current occurrence.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before four fast presolve rounds and the
21.7-second symmetry-start marker. It is neither an accepted final
point nor an infeasibility certificate. Incomplete normal self stdout
prevents a first-occurrence claim. Initial \texttt{dcabb36d} remains
\texttt{UNRESOLVED}. Separate own disposition \texttt{457244ac},
independent process check \texttt{c6720066}, final raw DATA
\texttt{82f4589b}, independent raw \texttt{92c17079} and ROOT
\texttt{d0e7474d} resolve recorded class/parser/process/provenance
consistency only. They establish no source harmlessness, unique cause,
global correctness or inherited-kill/hold-release waiver. Unknown risk
remains explicit.

\subsection{All adverse quality and the favorable polygon bound}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 32 worse, 601 same and 167 absent
in both. Bounds have one better, 282 worse, 457 same and 60 absent
in both. The 32 incumbent and 282 bound directions overlap on 16 names:
314 directions across 298 adverse cases, four inside the NINE and
294 outside. No parsed incumbent or finite-bound availability changes
occur. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6504277325862584,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.32803605748354775,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5134226013618323.
\end{aligned}
\]
All four paired-limit cohort cases have finite references and incumbents:
\[
\begin{aligned}
\text{Final gap}:&\quad0.7318505049401114\to0.7384221055860484,\\
\text{Primal distance}:&\quad0.19037055612125356\to0.19037055612125356,\\
\text{Dual distance}:&\quad0.7066370533384019\to0.714787416294728.
\end{aligned}
\]
The sole favorable full
paired-limit direction is \path{polygon100}'s lower bound outside the
NINE, retained without feature attribution. Proof losses and watchdog
risk remain separate from the paired-limit definition.

Canonical senses, both references, finite/missing values, raw wall,
node, line, process and gap fields stay in exact retained quality data.
Missing references never default sense; finite zeros and negative or
near-zero values remain distinct from missing data. Reference distances
are descriptive, not new original-point or exact-proof certificates,
and establish no cause.

\subsection{Own matching proof, complete attainer and publication authority}

Only this exact 8a6f/AB5 matching contract applies. The method requires
a complete matching polynomial and an authoritative original signed
full-count row with $K\le r+5$. The sparse cycle-kernel proof then bounds
determinant magnitude or active permutation terms. A complete independently
checked attainer is required before adding the redundant continuous
carrier bound and checked solution. It fixes no binary coordinates,
removes no source rows and grants no infeasibility or bound authority
from a failed partial proposal. Existing mathematical derivations and
source remain unchanged.

Accepted whole-source assessment \texttt{ed891377} and independent
static peer \texttt{e457c72a} explain the bounded literal-source barrier:
the original Hadamard formulations project onto the entire Boolean cube,
since the free carrier can equal the determinant for every Boolean
matrix. Under any fixed literal orientation all $r^2$ literals can be
one; the necessary $K\le r+5$ cap does not follow. Representation
recognition alone cannot repair that false premise. Constructed
certificates with explicit sparse count rows have different admitted
domains. Lower-degree autocorrelation neighbors and \path{hmittelman}
also do not establish the required source structure. These saved
literal-source deductions are not official first-refusal traces,
runtime activation evidence or a global reformulation impossibility.

Complete original/current row, objective, domain and hidden-state
checks precede publication. Both native point checkers precede fresh
original recapture and live rebind, followed by final mode/stop checks.
Only the redundant carrier bound and checked solution are published.
No binary-fixing, main-only or another feature's copy/check policy is
imported. Arbitrary external semantic mutation during completed bound
or storage callbacks is outside the supported static native lifecycle.

Original dimensions are checked before capture: 17/26/37 variables and
2 to 16 rows. Linear rows cap 4096 entries and charge exact arithmetic.
Two million shared work checkpoints, 1024-bit checked rationals,
degree 6, depth 64 and polynomial/cache/node/state caps qualify work.
Cooperative stop polling gives safe refusal, not hard wall-time or a
bound on every allocation, temporary or external callback. Own positive
public subSCIP-depth and mode guards precede Work/Model construction.
Fresh copies have no private provenance marker; reconstructed enabled
depth-zero factories are not universally detected. Registration,
dispatch, setup, capture and refusal cost remain possible. No universal
main-only, runtime-inactivity or zero-overhead claim follows.

No demonstrated new source defect or supported substantial speed
revision is identified in the accepted assessment. No change to count,
resource, order, copy, seed or tolerance policy, extra experiment or
source variant is requested. Exact first refusal, any fresh depth-zero
activity and broad time, quality, watchdog and marginal-cost causes
remain unestablished. This bounded assessment is not a claim that no
conceivable improvement exists.

\subsection{Individual failures, warnings and retained version scope}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the saved checker, references and tolerances, without a fresh
original final-point replay. Five unsupported tanh/vararg reader cases
lack parsed final status/scalars despite return zero. Numerical LPERROR
$-6$ retains node 688/LP 2021 with primal/dual 2295891/2287345 and node
1616/LP 8016 with 2354.342/693.0847, returning 255. LP numbers are
counters, not error codes; no 62 PASS or global bug-free claim follows.

Six literal startup frames match self; the seventh is the current newly
retained 25k rejection. These reject initial candidates before presolving,
not final accepted points or infeasibility certificates. Matching frames
and recorded DATA supply no source cause or new-risk waiver.

Safe direct saved records and frozen official snapshots supply portable
inputs; nested source/raw/proof paths retain original-custody hashes.
Mutable live-ready state is not an input. No source, mathematical proof,
raw classification, calculator, solver or test replay, historical
rescore, new source/noise/cache/freeze/default, merge, combined-feature
speed or new model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External current AB5 matching-certificate OFF saved report','run_id':40823044067,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_override':J['explicit_default_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'record':J},'full':M['full'],'original_NINE':cohort,'matching_NINE_self':noise,'completed_control1_context':ctx,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':q,'cohort_paired_quality':cq,'all 314_directional_entries':entries,'all298_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':Q['all_rows']['polygon100'],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all 11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all 11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'individual_process_resolution':J['individual_process_resolution'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'source_qualification':J['source_qualification'],'bounded_source_assessment':J['source_opportunity_assessment'],'data_acceptance':J['data_acceptance'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[REG,PUB,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'new-process-frame-review.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'peer-supporting-notes-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v2.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'source-review-local-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-matching-certificate-actual-40823044067.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40823044067/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External matching-certificate OFF draft; actual publication and registry bound; preview/portable/independent review pending','run_id':40823044067,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'actual_registry':analysis['actual_registry'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_NINE':cohort,'matching_NINE_self':noise['original_cohort'],'control1_NINE':ctx['current_original_cohort_metrics'],'quality_summary':q,'cohort_paired_quality':cq,'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':9,'cohort_finished':[5,5],'cohort_limits':[4,4],'five_solved_node_and_native_scalar_tuples_match':True,'four_limited_incumbents_same_bounds_weaker':True,'demonstrated_target_solving_speed_gain':False,'five_solved_no_completion_roundedtime_node_gain':True,'four_limited_fewer_nodes_and_weaker_bounds':True,'autocorr_bern25_25_limit_rounded_wall':[60.11,60.10],'hadamard6_sense':'max','hadamard6_primal_dual_refs':[9,25],'costs_over5':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':32,'weaker_bounds':282,'directional_entries':314,'adverse_cases':298,'overlap_names':overlap,'adverse_inside':4,'adverse_outside':294,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_full_quality_means_worsen':True,'cohort_paired_limits':4,'cohort_paired_quality_means_defined':True,'cohort_primal_mean_unchanged':True,'cohort_final_dual_means_worsen':True,'favorable_bound_directions':1,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'navigation_label':{'cohort':'tab:scip-matching-certificate-nine','unique_count':1},'source_contract':J['source_qualification'],'bounded_source_assessment':J['source_opportunity_assessment'],'objective_sense_authority':'Canonical all_rows senses even with missing references; finite zeros and missing remain distinct.','source_original_custody':'Accepted assessments bind nested source/raw/proof paths as original-custody hashes only. No mutable live-ready or production source read/copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/test/solver/calculator replay','Invented runtime activation or first refusal','Imported other-feature main/copy/fixing policy','Invented registry publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 matching-certificate OFF saved report

Canonical decision 37929a8b and accepted packet 4c158c9e provide OFF/default OFF without override for exact 8a6f/AB5, sole matchingcert flag, run 40823044067. Final narrative-v2 and independent d0699 remain authoritative. Actual PR 19 publication 8cf745d9, body bb3d9729, reader 13dd04c3 and final registry 3cdc212e retain OPEN/unmerged/default FALSE. No remote action occurs here.

Full finishes 798→796, no gains, two outside borderline losses, ratio 1.014838987645328 and common-796 ratio 1.041134849527894. Original NINE remains five solved and four limited. No declared-target solving-speed gain is established. The five solved targets retain scalar/node tuples, and their two changed rounded times worsen. Four limited targets retain incumbents and weaken bounds despite fewer nodes; one rounded limited wall decreases by 0.01 second without a new finish or proof improvement. Hadamard 6 is MAX with primal 9 and dual 25. Nine-case self and descriptive control ratios retain separate roles. The exact unique navigation label tab:scip-matching-certificate-nine is preserved on the cohort table.

All 314 directional entries (32 incumbent + 282 bound) cover 298 adverse cases with 16 overlaps, four inside and 294 outside, no availability changes, all three full means worse. The four limited cohort cases have defined gap means: primal unchanged/final and dual worse. The polygon100 favorable bound remains. Two uncapped costs, new 25k watchdog, unchanged initial UNRESOLVED and separate saved-DATA dispositions, all 11 inherited failure identities and seven startup-warning frames remain explicit. Saved consistency is not harmlessness or an automatic waiver.

This method's K≤r+5 full-count kernel plus complete checked attainer authorizes only redundant continuous-carrier bound and checked solution, no binary fixing or source-row removal. Essential original full-cube count premise cannot be supplied by representation recognition alone; this bounded saved-source deduction is not global inactivity or an arbitrary-reformulation theorem. Own point checks, lifecycle, public-depth, exact arithmetic/resource and copy limitations stay qualified. No supported new bug, substantial revision, extra run or shortcut is identified by accepted assessment.

Fourteen preferred outputs preserve all nine rows once, all 314 adverse directions and exact analysis, failures/warnings/cost/process/control tables. Safe portable direct records and frozen snapshots will supplement nested original-custody hashes, not raw/source/live-ready rereads. Preview and bounded independent saved-to-printed review remain pending.

Include prefix: data/scip-corrected-ab5d7f0d/scip-matching-certificate/local/decision-evidence/. No shared edits, raw/source/math/calculator/test/solver replay, recommendation inference or new noise/freeze/master/ledger event.
''')
print(json.dumps({'inputs':len(inputs),'outputs':len(outputs),'checklist':sha(OUT/'checklist.json')},indent=2))
