"""External measured binary-count-forest OFF report: frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'binary-count-forest/scip-corrected-ab5d7f0d';R=P/'root-metrics-40823035585';AR=P/'decision-investigation/40823035585/author-audit';IR=P/'decision-investigation/40823035585/independent-reader';JD=C/'campaign-adjudication/scip-binary-count-forest-scip-corrected-ab5d7f0d-40823035585';OUT=C/'scip-baseline-transition/report-preparation/scip-binary-count-forest-corrected-40823035585';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40823035585-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-binary-count-forest-final-40823035585-publication.json';PUBLICATION=read(PUB)
REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-binary-count-forest-40823035585/receipt.json'
assert sha(REG)=='6903ca2a90a4ad697e3e034e13f10cefa3c11d34e59e8bb433be2738d59d244d'
assert sha(PUB)=='35482a10cb03fbef75e564fd08b315129e3ad3cc71ef2e75c80c506c7e173771'
assert PUBLICATION['recommendation']=='off' and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='a7273ca834c805c547fbc696266f977ec2e1799bfbe9c220218e7047728898b8' and J['recommendation']==J['protocol_default']=='off' and J['explicit_override'] is False
assert J['full_result']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==34 and len(Q['all_weaker_bounds'])==296 and len(Q['all_adverse_rows'])==314
PREFIX='data/scip-corrected-ab5d7f0d/scip-binary-count-forest/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-countforest-ab5-408230355-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==4 and {r['instance'] for r in cohort['rows']}=={'st_miqp1','st_test1','st_test5','st_test6'}
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original FOUR',cohort['metrics']),('Matching FOUR self',noise['original_cohort']),('Control original FOUR',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original four-case scores. The measured version has no new finish, target time gain or node reduction; full ratio exceeds 1.01. Feature FOUR, matching FOUR self and control FOUR ratios each equal one as separate observations. All views share one fixed actual BASE, counted once; full self does not replace cohort noise.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
cohortrows=[]
for r in cohort['rows']:
 assert r['base_nodes']==r['cand_nodes']=='0.0' and r['base_time']==r['cand_time']=='0.03'
 for arm,label in [('base','BASE'),('cand','Feature')]:cohortrows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_gap']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective'],13),fmt(r[arm+'_bound'],13),fmt(r['ref_primal']) if arm=='base' else '',fmt(r['ref_dual']) if arm=='base' else ''])
(OUT/'cohort.tex').write_text(table(r'All four original cases, SHA256 b35372c7..., shown once. Both native statuses are optimal, all rounded times 0.03 seconds and all nodes zero. Literal missing CSV gaps stay dashes. st\_test1 objective/bound changes from zero to -1e-9: accepted native tolerance/carrier behavior, not an exact mathematical gain or producer-installed bound. The other three scalar tuples match BASE.', 'cohort',r'@{}p{0.16\textwidth}lrrrrrrr@{}','Instance & Arm/class & Wall (s) & Gap & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',cohortrows))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses outside the FOUR remain charged. Both BASE proofs exceed 55 seconds and are borderline. Incumbents remain unchanged with open feature proof bounds. Repeated control classes neither erase nor uniquely explain losses or feature costs.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats both loss classes, with different feature candidate nodes and bounds. This descriptive temporal context is not scalar/process/time equality, unique cause, zero overhead, marginal cost, matching-self noise replacement or a loss waiver.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==330 and len(overlap)==16
(OUT/'quality.tex').write_text(table('All 330 directional entries across 314 adverse paired-limit cases: 34 worse incumbents and 296 weaker bounds with 16 overlaps. All are outside the FOUR. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions. The two proof losses remain separate.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three full means worsen, without incumbent or finite-bound availability changes. The FOUR solve in both arms and have no paired-limit rows, so their gap means remain N/A/null, not zero. New 25k process risk and proof losses remain separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('FOUR paired limits',cq['instances'],cq['instances']),('FOUR mean final gap',*cq['final_gap']),('FOUR mean primal gap',*cq['primal_gap']),('FOUR mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==1 and improves[0][0]==path('polygon100')
(OUT/'improvements.tex').write_text(table('The sole favorable paired-limit direction is polygon100\x27s lower bound outside the FOUR. It stays beside all adverse rows without feature attribution, a new finish or a target speed claim.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
(OUT/'actual-costs.tex').write_text(table('All three actual uncapped wall increases above five seconds. None meets both strict severe conditions; all are normal return-zero and nonkilled. Kriging and pedigree retain solved scalar/node tuples; truck remains limited at zero nodes without scalars. No cost is attributed or exempted.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current measured binary-count-forest recommendation}

\textbf{Recommend OFF for the measured b2f version, agreeing with the protocol default.}
Canonical decision \texttt{a7273ca8}, accepted packet \texttt{5ff3f98d}
and independent review \texttt{f526766c} bind run \texttt{40823035585}.
The original four cases show no completion, rounded-time or node gain.
The full ratio exceeds $1.01$, both actual proof losses remain and
paired-limit quality worsens. Neither numerical branch passes; there
is no override. Keep PR 17 open/unmerged and the measured default
\texttt{FALSE}. Actual publication \texttt{35482a10} and independent
factual reader \texttt{db37b77b} retain the completed current-version
advice without a source, default or merge change. Final registry
receipt \texttt{6903ca2a} retains the completed current b2f OFF append.
This report preparation takes no remote action. This is a
judgment on the measured version, not a declaration that all development
of the topic is complete.

Candidate \path{b2f13cdfa5f47a6656823b17965effc309f2e13c} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/binarycountforest/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The naive window is \path{2026-10-29T08:51:57.759184} to
\path{2026-10-29T09:30:13.701146}, without timezone, affinity, occupancy,
overlap or timing-cause inference.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That BASE and matching self supply the current
comparison and noise references. Old a767/48-worker records and old
advice remain history, without substitution or rescore; the intervening
820 native package was never server-measured.

\subsection{Full results and all four cases without measured benefit}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$, limits rise $800\to802$, with no
gains or unverified cases. Four wrong flags and seven errors remain
in each arm. Full time ratio $1.0159419123416271$ exceeds $1.01$;
common-796 ratio $1.0442209999458971$ is also worse. Every full-set
outcome and elapsed cost remains primary, including original, normalized
and copied activity.

The unchanged original FOUR contains \path{st_miqp1}, \path{st_test1},
\path{st_test5} and \path{st_test6}, with selector SHA256
\path{b35372c7b4e4b2448d22ab2ea3b3fceecf3a4e209edffea1bb3e7981d5bb1dcf}.
It is a prospective structural declaration including refusals, not a
name check in the implementation, runtime admission, a new census or
an outcome-selected subset. All four remain solved/optimal at rounded
$0.03$ seconds and zero nodes in both arms. The cohort/common-four
ratio is one, as are matching FOUR self and control ratios, retained
as separate observations. There is no measured completion, rounded-time
or node benefit. Full self ratios $1.0002244773630575$ and
$1.000615502819398$ do not replace matching four-case noise.

\path{st_test1} has strict mathematical cube optimum zero, with saved
primal and dual references zero. BASE native objective/bound zero becomes
feature native $-10^{-9}$. This finite difference is accepted under the
recorded native/reference tolerance contract. Binary-only fixing leaves
the continuous carrier to ordinary SCIP, and the producer installs no
scalar objective bound. It is not an exact objective gain, a bound installed by the producer or a current wrong-answer claim. The other three reported
objective/bound tuples equal BASE; there is no all-four identical-point
or scalar claim.

Official SGM uses rounded CSV wall for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise raw-wall costs remain separate. The four solved cases contribute
no paired-limit rows, so their three paired-limit gap means are N/A/null,
not zero. Their nonempty time cohort remains numerical.

\subsection{Both charged proof losses and descriptive control}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the FOUR.
Their BASE proof times exceed 55 seconds, making the flips borderline;
both actual losses remain charged. Incumbents are unchanged but feature
bounds remain open with changed node progress. Current unchanged-source
control 1 \texttt{40817702688} repeats the loss classes, with different
candidate nodes and bounds. This is descriptive temporal context, not
scalar/process/time equality, a unique cause, marginal feature cost,
zero overhead or an automatic source-cost/loss waiver. The full timing
guard fails and no declared-cohort benefit supplies either default branch.

Self \texttt{40779254550} supplies own BASE and matching noise; control 1
is descriptive only. Cached BASE counts once, so self BASE, self CAND
and control-1 CAND are three fresh baseline observations. Feature CAND
is not another baseline replicate. No control-2 result, distribution,
independence, confidence interval, replacement noise or automatic
old-decision rescore is assumed. Older 2cf and old 48-worker control
records do not explain the current deficits.

\subsection{All three elapsed costs and the current new process risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All three uncapped costs remain:
\path{kriging_peaks-full050} adds $7.36744064115919$ seconds,
\path{truck} adds $5.86740233586170$ and \path{pedigree_ex485}
adds $5.731558974832296$ seconds. Kriging and pedigree retain solved
scalar/node tuples; truck remains limited at zero nodes without scalars.
Those fields neither explain nor exempt elapsed cost.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE is normal at
$118.15945666702464$ seconds and zero nodes; feature CAND is killed
at $120.13384847692214$ seconds, return $-9$, without final status,
scalars or nodes. Its $1.9743918098974973$-second increase is below
the wall gate, but its process/final-field loss remains real adverse
risk. Prior occurrences and the normal different 70k case neither erase
nor explain it or supply an inherited-kill waiver.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before four fast presolve rounds and the
21.6-second symmetry-start marker. It is neither an accepted final
point nor an infeasibility certificate. Incomplete normal self stdout
prevents a first-occurrence claim. Initial \texttt{2a6fdd11} remains
\texttt{UNRESOLVED}; separate own author \texttt{0e2d4cfd}, independent
\texttt{06ffb63a}, final raw \texttt{c524e423}, independent raw
\texttt{04abcb4e} and ROOT \texttt{03f86c31} receipts resolve saved
class/parser/process/provenance consistency only. They establish no
source harmlessness, unique cause, global correctness or hold-release
waiver. Unknown risk remains explicit.

\subsection{All adverse quality and the favorable polygon bound}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 34 worse, 599 same and 167 absent
in both. Bounds have one better, 296 worse, 443 same and 60 absent
in both. The 34 incumbent and 296 bound directions overlap on 16 names:
330 directions across 314 adverse cases, all outside the FOUR. No
parsed incumbent or finite-bound availability changes occur. All three
full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6506112553527429,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3282244254749004,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5136674198443794.
\end{aligned}
\]
The sole favorable direction is \path{polygon100}'s lower bound and
stays visible without feature attribution. Both proof losses and the
watchdog process risk remain outside this paired-limit definition and
are retained separately. Every canonical sense, both references,
missing/finite value, raw wall/node/line field, process and gap stays
in the paired-limit quality record. Missing references never default
sense; finite zeros and negative or near-zero values remain distinct
from missing data. Reference distances are descriptive, not new original point or exact proof certificates, and identify no cause.

\subsection{Own full-cube proof and complete rounded witness}

Only this exact b2f/AB5 binary-count-forest contract applies. Exact
rational count identities and quotient-forest messages optimize the
\emph{complete Boolean cube}; traceback selects the cheapest unary
prefix within each verified interaction type. The cube relaxes original
row restrictions. Its optimum becomes a full-model optimum only when
a complete original/current attainer is valid under all ownership,
objective-order and domain conditions. An invalid relaxed winner causes
refusal before any fixing, not infeasibility or a partial reduction.
Historical unique-invalid-cube examples are method limitations, not a
new corrected-core census; constrained optimization is a different method.
Existing mathematical derivations and source remain unchanged.

Complete exact witnesses reconstruct the source and live models,
including their continuous objective carrier. Bounded binary64 replay visits \emph{every raw
operand}, including zero-weighted and canceled children, and checks finite
arithmetic, rounded bounds and raw original/current row feasibility
\emph{without expression or feasibility callbacks}. Exact cube proof and
rounded numerical point admission remain separate obligations. Only
binary coordinates are fixed; the carrier stays native and no scalar
objective bound is installed. No native \path{SCIPcheckSol}, main-only
restriction or another feature's copy/point-check policy is imported.
Round-zero, strong-dual, static explicit-row/domain and objective-order
conditions remain. There is no universal callback-safety, native bit identity or exact-real solver guarantee.

Accepted whole-source assessment \texttt{d92fe8cb} and independent
static peer \texttt{af25553c} retain one to 128 binary/integer $[0,1]$
coordinates, one original free ordinary continuous carrier, at most
24 original/live rows, at most eight compressed types with a forest
quotient, and the singleton-type ordinary interaction-forest route.
Bounds of 262144 charged operations, accepted 4096-bit arithmetic,
8400 polynomial terms and depth 64 qualify work. Original size caps
precede source capture, without an all-original large map; stop polling
is not preemptive wall-time protection. No runtime first-refusal, copy
activity or exact marginal cost is established by these observations.

Local qualification has 22 committed groups plus one focused retained domain marker group in Debug and Release. Native qualification is
Release-only: three selected ON activations and five omitted-option
OFF quartets, 23 native invocations. These are selected mechanism/off
checks, not full Debug native parity, new UBSan coverage, all-four
benchmark activation or a global correctness/speed guarantee.

\subsection{Separate unimplemented no-carrier opportunity}

The source assessment identifies a safe constant-time early refusal
when \path{SCIPgetNOrigContVars(scip)==0}. The wrapper requires an
original ordinary continuous, nonimplied free objective carrier, so zero
ordinary original continuous variables rules it out. The measured code
currently checks missing carrier after original-row capture; an early
screen could avoid some bounded rejection work without changing admissions.
It is \emph{unimplemented and unmeasured} in b2f. No revised-code
benefit, corrected timing or source-version substitution is claimed.

Separate retained materiality review \texttt{3c5067b9} and peer
\texttt{e3a98a2f} concern this possible path, not a new performance
judgment. Their bounded historical-input sample does not establish
eligible capture timing or incidence; it is not a new corrected-core
census or global nonexecution proof. Caps do not prove zero overhead
or universally negligible cost. The original result stays OFF, while
any implementation and parent materiality decision remain separate.
This report does not declare the topic's development complete or make
source, publication or unrelated queue work wait for that assessment.
The observation does not repair an invalid relaxed winner, explain
carrier tolerance, the new watchdog or timing deficits.

\subsection{Individual failures, warnings and retained version scope}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the saved checker, references and tolerances, without a new original
final-point replay. Five unsupported tanh/vararg reader cases lack final
parsed status/scalars despite return zero. Numerical LPERROR $-6$ retains
node 688/LP 2021 with primal/dual 2295891/2287345 and node 1616/LP 8016
with 2354.342/693.0847, returning 255. LP numbers are counters, not error
codes; no 62 PASS or global bug-free claim follows.

Six literal startup frames match self; the seventh is the current newly
retained 25k rejection. They reject initial candidates before presolving,
not final accepted points or infeasibility certificates. Matching old
frames and recorded DATA settle no source cause or new-risk waiver.
The held c890 witness-admission correction was unmeasured, with no wrong
optimum/status demonstrated by its ordinary reproducer; no held-source
benchmark is invented.

This packet preserves the current b2f measured OFF and all counterevidence.
Safe direct saved records and frozen official snapshots supply portable
inputs; nested source/raw/proof paths retain original-custody hashes.
Mutable live-ready state is not an input. No source, proof, raw-classification,
calculator, solver or test replay, historical rescore, new source/noise,
cache/freeze/default change, merge, combined-feature speed or new
report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
# The declaration is copied verbatim from the canonical selector, avoiding a prose-only hash transcription.
results=results.replace('b35372c7b4e4b2448d22ab2ea3b3fceecf3a4e209edffea1bb3e7981d5bb1dcf',cohort['selector']['sha256'])
(OUT/'results.tex').write_text(results)
MATFILE=JD/'source-materiality-review-v1.json';MATPEER=JD/'source-materiality-static-peer-v1.json'
opportunity={'status':'UNIMPLEMENTED and UNMEASURED in current b2f','original_counter_predicate':'SCIPgetNOrigContVars(scip)==0','safe_refusal_source':J['bounded_source_investigation']['bounded_work_observation'],'separate_saved_materiality_review':{'path':str(MATFILE),'sha256':sha(MATFILE)},'separate_saved_materiality_peer':{'path':str(MATPEER),'sha256':sha(MATPEER)},'revised_code_or_speed_credit':False,'topic_development_complete_claim':False,'new_publication_or_queue_gate':False,'scope':'Current measured OFF is unchanged; any implementation/materiality decision remains separate. No new source or census/timing evidence is generated here.'}
analysis={'kind':'External measured current binary-count-forest OFF saved report','run_id':40823035585,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':J['explicit_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},'fixed_protocol_application':J['fixed_protocol_application'],'measured_version':M['candidate'],'separate_unimplemented_opportunity':opportunity,'full':M['full'],'original_FOUR':cohort,'native_tolerance_distinction':J['native_tolerance_distinction'],'matching_frozen_self':noise,'completed_control1_context':ctx,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all330_directional_entries':entries,'all314_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':Q['all_rows']['polygon100'],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'current_new_process_risk':J['current_new_process_risk'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematics_and_expected_speedup'],'bounded_source_assessment':J['bounded_source_investigation'],'code_activation_evidence':J['code_activation_evidence'],'data_acceptance':J['complete_DATA'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits_and_actions']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'new-kill-individual-review.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'peer-supporting-notes-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',MATFILE,JD/'source-materiality-review-v1.md',MATPEER,CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-binary-count-forest-actual-40823035585.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40823035585/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External measured binary-count-forest OFF draft; actual PR publication and registry bound; preview/portable custody/independent review pending','run_id':40823035585,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':False,'measured_version':M['candidate'],'topic_development_complete_claim':False,'separate_unimplemented_opportunity':opportunity,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_FOUR':cohort,'matching_FOUR_self':noise['original_cohort'],'control1_FOUR':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':4,'cohort_finished':[4,4],'all_target_rounded_time':[.03,.03],'all_target_nodes':[0,0],'all_cohort_time_ratios':1,'measured_time_node_completion_gain':False,'st_test1_native_values':[0,-1e-9],'st_test1_not_exact_gain_or_installed_bound':True,'other_three_native_tuples_match':True,'costs_over5':3,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':34,'weaker_bounds':296,'directional_entries':330,'adverse_cases':314,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'cohort_paired_limits':0,'cohort_paired_quality_means':None,'favorable_bound_directions':1,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'own_source_contract':J['mathematics_and_expected_speedup'],'resource_qualification':J['bounded_source_investigation'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted source/materiality assessments and peers bind nested source/raw/proof/input references as original-custody hash anchors only. No mutable live-ready or production source is read or copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Implementing or measuring no-carrier proposal','Invented revised-code or topic-complete claim','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Measured binary-count-forest OFF report

Accepted decision a7273ca8, packet 5ff3f98d and peer f526766c supply OFF for measured b2f/AB5, agreeing with protocol OFF without override. PR 17 stays open/unmerged/default FALSE. Actual PR publication 35482a10, body 1875d54f and factual reader db37b77b are retained. Final registry receipt 6903ca2a is bound and retains the completed current b2f OFF append. This report packet does not declare topic development complete.

All four prospective cases still solve at rounded .03 seconds and zero nodes in both arms; cohort/self/control ratios are separately one. There is no measured time, node or completion gain. St_test1 native objective/bound changes from zero to -1e-9, a recorded tolerance/carrier distinction, not exact objective gain, all-four identical-point evidence or producer-installed bound. Other three native scalar tuples match. Full finishes fall from 798 to 796 with no gains, ratio 1.0159419123416271 and common ratio 1.0442209999458971. Both outside borderline losses remain charged and control repetition is descriptive only.

All 314 adverse cases are outside the FOUR: 330 directions (34 incumbent +296 bound), 16 overlaps, no availability changes and all three full means worse. The sole favorable polygon100 bound remains. All three wall costs, new 25k watchdog, initial UNRESOLVED and separate recorded-DATA dispositions, 11 inherited failure identities and seven warning frames remain qualified. Bounded saved consistency does not establish cause, harmlessness or an inherited-kill waiver.

Own full-cube DP proof plus complete exact and rounded raw original/current all-operand witness precedes binary-only fixings. No callbacks or native SCIPcheckSol are imported; the carrier stays native and no scalar bound is installed. Invalid relaxed winner refuses before fixing, not infeasibility or partial reduction. Original/source/copy/resource limits retain their own scope. Existing source and mathematics stay unchanged.

The safe O(1) no-original-continuous-carrier refusal is explicitly unimplemented and unmeasured in b2f. Separate saved parent materiality records are context, not revised-code performance evidence, a topic-complete claim or source/publication/queue gate. Unknown incidence/cost and no global inactivity claim remain. No implementation, probe or run occurs here.

Fourteen preferred outputs retain six full/FOUR summaries, all four native scalar/reference comparisons once, all loss/control rows, all 330 quality directions, null cohort paired means, polygon improvement, diagnostics/warnings/cost/process tables and exact analysis. Self 407792 remains own BASE/noise, control 408177 descriptive and control 2 absent. Safe direct saved records and frozen snapshots supply portable inputs; nested source/raw/proof references remain original custody only.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-binary-count-forest/local/decision-evidence/`. Matching 11pt A4 preview, safe portable map and final independent review closure are pending; actual publication and registry are bound. No shared edits, source/raw/math/calculator/solver/test replay or remote action.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
