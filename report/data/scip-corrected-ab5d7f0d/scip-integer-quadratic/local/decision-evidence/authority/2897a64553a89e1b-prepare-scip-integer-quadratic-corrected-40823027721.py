"""External current integer-quadratic ON override; frozen saved-record transcription."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'integer-quadratic/scip-corrected-ab5d7f0d';R=P/'root-metrics-40823027721';AR=P/'decision-investigation/40823027721/author-audit';IR=P/'decision-investigation/40823027721/independent-reader';JD=C/'campaign-adjudication/scip-integer-quadratic-scip-corrected-ab5d7f0d-40823027721';OUT=C/'scip-baseline-transition/report-preparation/scip-integer-quadratic-corrected-40823027721';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40823027721-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json');BCFILE=Path(J['prospective_benefit_context']['path']);CCFILE=Path(J['outside_class_control_context']['path']);BC=read(BCFILE);CC=read(CCFILE)
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-integer-quadratic-final-40823027721-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-on-integer-quadratic-40823027721/receipt.json';PUBLICATION=read(PUB)
assert sha(PUB)=='b4751da7c21f78b3ec955861cf963eeaf8416b49676b9fb5429d875a08f74edd' and sha(REG)=='eb7ae07b7ef03a8f9ab9fc9e8fdc3617b1d5aa79ba2bb26da7b38ae47997726e'
assert PUBLICATION['recommendation']=='on' and PUBLICATION['numerical_default']=='off' and PUBLICATION['explicit_default_override'] is True and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='7b44209d8808a93ca999b94d8275c518ca4f1be0cf4d85ff9a8d44afee786d59' and J['recommendation']=='on' and J['numerical_default']=='off' and J['explicit_default_override'] is True
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==33 and len(Q['all_weaker_bounds'])==289 and len(Q['all_adverse_rows'])==304
assert CC['outside_rows']==1594 and CC['candidate_class_differences']==[]
PREFIX='data/scip-corrected-ab5d7f0d/scip-integer-quadratic/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-iq-ab5-408230277-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent;CONTROL_COHORT={r['instance']:r for r in ctx['current_original_cohort_rows']}
assert cohort['selector']['count']==15 and len(cohort['rows'])==15 and len(BC['positive_to_zero_nodes'])==9 and len(BC['already_zero_nodes'])==2 and len(BC['remaining_positive_nodes'])==4
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original FIFTEEN',cohort['metrics']),('Matching FIFTEEN self',noise['original_cohort']),('Control original FIFTEEN',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original fifteen-case scores. Full feature ratio exceeds the fixed 1.01 guard; ON is an explicit judgment override, not a numerical pass. Matching fifteen-case self and control are separate observations sharing one fixed actual BASE, counted once. No full-library net time win is established.', 'summary',r'@{}p{0.25\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
cohortrows=[]
for r in cohort['rows']:
 n=r['instance'];ctrl=CONTROL_COHORT[n];assert r['base_class']==r['cand_class']=='solved' and r['base_status']==r['cand_status']=='optimal'
 cohortrows.append([path(n),'solved',fmt(r['base_time']),fmt(r['cand_time']),fmt(ctrl['cand_time']),fmt(r['base_gap']),fmt(r['cand_gap']),fmt(r['base_nodes']),fmt(r['cand_nodes']),fmt(ctrl['cand_nodes'])])
(OUT/'cohort.tex').write_text(table('All fifteen prospective cases, SHA256 8c9301f4..., shown once with both arms and descriptive control. Both current arms are solved/optimal; printed gaps retain literal missing CSV fields as dashes, not invented zeros. Nine positive BASE node counts become zero, two were already zero and four stay positive. This is not universal activation or all-zero-node evidence. Native scalar/reference rows remain exact in analysis and frozen CSV; nvs11 differs slightly and is qualified in text.', 'cohort',r'@{}p{0.17\textwidth}lrrrrrrrr@{}','Instance & Class (both) & BASE & Feature & Control & BASE & Feature & BASE & Feature & Control',cohortrows,r' & & \multicolumn{3}{c}{Rounded time (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{3}{c}{Nodes}'))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses outside the fifteen-case cohort remain charged. Both BASE proofs exceed 55 seconds and are borderline. Unchanged incumbents and open feature bounds remain; the accepted bounded control explanation neither erases losses nor identifies a unique cause.', 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats both loss classes. Fo8 also matches its candidate bound and nodes; blend480 differs. All 1594 outside-cohort CAND classes match control in the separately retained class-only join. None of this establishes scalar/process/time equality, cause, zero overhead or a loss waiver.', 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==322 and len(overlap)==18 and all(r['incumbent_change']!='better' and r['bound_change']!='better' for r in Q['all_rows'].values())
(OUT/'quality.tex').write_text(table('All 322 directional entries across 304 adverse paired-limit cases: 33 worse incumbents and 289 weaker bounds with 18 overlaps. All are outside the fifteen cases. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions. The two solved-to-limit losses remain separate.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. No directional quality improves, all three full means worsen and no incumbent or finite-bound availability changes occur. All fifteen declared cases solve in both arms, so their paired-limit mean gaps remain N/A/null, not zero. The proof losses and new 25k process risk remain separate counterevidence to ON.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('FIFTEEN paired limits',cq['instances'],cq['instances']),('FIFTEEN mean final gap',*cq['final_gap']),('FIFTEEN mean primal gap',*cq['primal_gap']),('FIFTEEN mean dual gap',*cq['dual_gap'])]]))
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
(OUT/'actual-costs.tex').write_text(table('All five actual uncapped wall increases above five seconds. None meets both strict severe conditions; all are normal return-zero and nonkilled. Kriging, squfl and pedigree retain solved scalar/node tuples; truck and telecomsp remain limited at zero nodes without scalars. No cost is attributed or exempted.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source integer-quadratic judgment override}

\textbf{Recommend ON by explicit override; the strict protocol default is OFF.}
Canonical decision \texttt{7b44209d}, accepted packet \texttt{e8ef63d0}
and independent review \texttt{7e151ad8} bind run \texttt{40823027721}.
The full ratio $1.0101338957715873$ is \emph{strictly above} the unchanged
$1.01$ threshold by $0.0001338957715873$, or
$0.01338957715873$ percentage points. It is not rounded into a pass.
The accepted judgment weighs the material prospective fifteen-case
benefit against that guard miss and all counterevidence. It is a
source-specific exception, not a threshold change or automatic promotion
of old ON advice. \textbf{A full-library net time win is not established.}
Keep PR 3 open/unmerged and the measured default \texttt{FALSE}.
Actual publication \texttt{b4751da7}, registry \texttt{eb7ae07b} and
independent factual reader \texttt{3b82a42c} retain ON as an explicit
override of numerical OFF. Source, default and open/unmerged state stay
unchanged; this report preparation takes no remote action.

Candidate \path{848168cec8078789386ca6741e0134217fcef0d0} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/integerquadratic/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The naive window is \path{2026-10-29T08:12:44.292439} to
\path{2026-10-29T08:50:57.758305}, without timezone, affinity, occupancy,
overlap or timing-cause inference.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That BASE and matching self supply the current
comparison and noise references. Old a767/820 measurements, source
qualifications and advice stay historical, without substitution or rescore.

\subsection{Full counterevidence and all fifteen prospective cases}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Full verified finishes fall $798\to796$, limits rise $800\to802$, with
no new finishes or unverified cases. Four wrong flags and seven errors
remain in each arm. Both actual losses are outside the original cohort
and borderline; clear-net zero does not erase actual net minus two.
The full time guard fails, and common-796 ratio $1.028005045310299$
also worsens. All full-set outcomes and elapsed/quality/process costs
remain primary, including original, normalized and copied activity.

The unchanged original FIFTEEN, SHA256
\path{8c9301f43640f4600f2ab89b3e291196f73d53cfd274728bfd3bdd1bcf96cc13},
retains all declared seed, resource and publication refusals. It is a
prospective structural cohort, not runtime admission, a new census or
an outcome-selected subset. All fifteen still solve. Their rounded time
sum falls from $23.10$ to $0.62$ seconds, a descriptive $22.48$-second
saving; current control sums to $24.61$ seconds. This is a sum of case
observations, not parallel elapsed duration, marginal integration cost
or a full-library net saving. The cohort/common-fifteen ratio is
$0.058221617982342544$, compared with matching fifteen-case self
$1.0004405673695942$ and descriptive control $1.0369789789297308$.
Full self ratios $1.0002244773630575$ and $1.000615502819398$ do not
replace matching cohort noise.

Nine positive BASE node counts become zero; \path{st_miqp1} and
\path{st_test6} were already zero. Four remain positive:
\path{nvs03}, \path{nvs15}, \path{st_testgr1} and \path{st_testph4}.
This is not an all-fifteen activation or zero-node claim. In particular,
\path{nvs24} falls from $11.48$ seconds and 986 nodes to $0.06$
seconds and zero nodes, while control retains $12.38$ seconds/986 nodes.
\path{nvs23} falls from $5.42$ seconds/343 nodes to $0.06$ seconds/zero,
while control retains $5.72$ seconds/343 nodes. These multi-second cases,
not only subsecond ratios, support the accepted positive judgment.

Nvs11's BASE objective/bound $-431.000000000003$ differs slightly
from feature $-431$, against saved primal/dual $-431$. Both remain
accepted by the recorded tolerance; there is no universal identical-point
or bit-identical scalar claim. All native scalar/reference fields remain
in the exact saved cohort records and CSV. Official SGM uses rounded
CSV time for solved/unverified classes, 60 seconds otherwise, and a
one-second shift removed before ratios. Precise raw-wall summaries stay
separate. All fifteen solve in both arms and contribute no paired-limit
rows, so their paired-limit mean gaps are N/A/null, not zero.

\subsection{Both charged losses and the bounded control explanation}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the fifteen
cases, with BASE proof times after 55 seconds. They remain borderline,
actual charged losses with unchanged incumbents and open candidate
bounds. Current unchanged-source control 1 \texttt{40817702688} repeats
both loss classes. Fo8 also matches candidate bound and nodes; blend480's
progress differs and stays adverse.

The current class-only join \texttt{aa7325e2} finds all 1594 outside
CAND classes equal to the corresponding control CAND classes, including
these two loss classes. The accepted judgment treats this as an adequate
\emph{bounded baseline-execution explanation} for the loss condition.
It is not scalar, process, time or source-execution equality, a unique
cause, zero overhead, marginal feature-cost estimate or loss erasure.
No loss metric is adjusted and self remains the only noise reference.

The separate control full ratio $1.0137072547810155$ and repeated
loss classes provide limited context for the judgment about the small
full-guard miss. They neither change $1.01$ nor turn the feature ratio
into a numerical pass. The substantial prospective family benefit
motivates the explicit exception; outside timing and quality deficits
and the new watchdog remain unresolved, real counterevidence.

Self \texttt{40779254550} supplies own BASE and matching noise;
control 1 is descriptive only. Cached BASE counts once, so self BASE,
self CAND and control-1 CAND remain three fresh baseline observations.
Feature CAND is not another baseline replicate. No control-2 result,
distribution, independence, confidence interval, replacement noise or
automatic old-decision rescore is assumed.

\subsection{All five elapsed costs and the new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All five uncapped costs remain:
\path{kriging_peaks-full050} adds $7.41555319307372$ seconds,
\path{truck} adds $5.66605549398810$, \path{telecomsp_nor_sun}
adds $5.52560334396549$, \path{squfl025-030} adds $5.26503821415827$
and \path{pedigree_ex485} adds $5.16958334413357$ seconds. Kriging,
squfl and pedigree retain solved scalar/node tuples; truck and telecomsp
stay limited at zero nodes without scalars. Such equality does not
explain or exempt elapsed cost. It is not subtracted from a cohort sum
to claim a net full-library win.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE is normal at
$118.15945666702464$ seconds and zero nodes; feature CAND is killed
at $120.14059558906592$ seconds, return $-9$, without final status,
scalars or nodes. The $1.981138922041282$-second increase is below the
wall gate, but the process/final-field loss remains real risk. Other
measurements and the normal different 70k case do not waive or explain it.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry; it is neither an
accepted final incumbent nor an infeasibility certificate. Incomplete
normal-self stdout prevents a first-occurrence claim. Initial screen
\texttt{8d279566} stays \texttt{UNRESOLVED}; separate own author
\texttt{7da746ff}, independent \texttt{c0bf52f9} dispositions and final
recorded-DATA receipts resolve saved parser/class/process/provenance
consistency only. No source-harmlessness, known-kill, global correctness
or hold-release waiver follows. The cause stays unknown.

\subsection{All adverse paired-limit quality}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 33 worse, 600 same and 167 absent
in both. Bounds have zero better, 289 worse, 451 same and 60 absent
in both. The 33 incumbent and 289 bound directions overlap on 18 names:
322 directions across 304 adverse cases, all outside the fifteen.
No parsed incumbent or finite-bound availability changes occur and no
paired-limit direction improves. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6505823860046296,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.32798042081613316,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5135750087939156.
\end{aligned}
\]
The two proof losses and the watchdog process risk remain separate
from this paired-limit definition. Every canonical sense, both references,
missing/finite value, raw wall/node/line field, process and gap remains
in the paired-limit quality record. Missing references never default
sense; finite zeros and negative or near-zero numbers remain distinct
from missing values. Reference distances describe achieved quality,
not new original-point or exact proof certificates, and identify no cause.

\subsection{Own exact proof, numerical witness and publication contract}

Only the exact 848168/AB5 integer-quadratic contract applies. Complete
rational positive-definite LDL sphere enumeration starts from an exactly
feasible adjacent-cell seed and excludes every strict improvement under
all finite source sides. No seed, partial search, unsupported scope or
resource exhaustion authorizes fixing. Existing mathematical derivations
and source stay unchanged.

The exact proof and the numerical witness have distinct obligations.
Callback-free raw ORIGINAL and CURRENT AST plus linear replay visits
\emph{all operands}, including children canceled by zero multipliers or
power zero. Finite-arithmetic, depth/work and scalar-feasibility checks
qualify that witness; they are not native bit-identical evaluation or
an exact-real claim about every native arithmetic path. Full original/live
containment, boxes, types and positive objective proportionality precede
exactly representable \emph{integer-only} fixings. The carrier is not
fixed; no rounded objective bound or incumbent is submitted. Strong-dual
and static stock-handler assumptions remain. No other feature's native
solution-callback guard is imported.

Accepted assessment \texttt{1f311bb5} retains copied-plugin provenance
and public sub-SCIP-depth guards that refuse ordinary copied proof work
before capture/search. A fresh independently registered depth-zero auxiliary
factory is not universally detected; known affine LP rows fail positive
definiteness before enumeration, but registration, capture and refusal
cost can remain. There is no universal main-only, copy-inactivity or
zero-overhead claim. Original size limits of 11 variables and 24 rows
precede source capture; proof/replay checkpoints and bit/node limits
are cooperative per-attempt controls, not total wall-time bounds.
Linear replay entries and coordinate lookups are charged.

Current exact-source qualification has 30 unit groups in each build mode,
selected exact-option nvs18/nvs23/nvs24 activations and repeated OFF
groups. These support selected mechanism/correctness evidence, not all
fifteen official activations, complete callback traces or timing causation.
No concrete bug or supported substantial further revision is established;
no speculative source/order/cap/seed/copy/tolerance variant or extra
trace run follows. Exact marginal integration cost and outside deficit
causes remain unknown.

\subsection{Active DATA receipt and individual diagnostic limits}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

Author raw DATA \texttt{c0c7a63c} and ACTIVE independent v2
\texttt{05c03721}, with role addendum \texttt{aaecf622}, bind the
native fifteen-case record. Independent v1 \texttt{903abb99} is preserved
metadata history: it had an erroneous five/five cohort label and an
irrelevant Discopt flag, and is not active complete DATA. V2 corrects
only receipt prose; underlying raw/class/quality/process calculations
are unchanged. No earlier author DATA receipt depended on v1. The
frozen metrics, paired-limit quality data and receipt roles remain unchanged.

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the saved checker, references and tolerances, without a new original
final-point replay. Five unsupported tanh/vararg reader cases lack final
parsed status/scalars despite return zero. Numerical LPERROR $-6$ retains
node 688/LP 2021 with primal/dual 2295891/2287345 and node 1616/LP 8016
with 2354.342/693.0847, returning 255. LP numbers are counters, not error
codes; no 62 PASS or global bug-free conclusion follows.

Six literal startup frames match self; the seventh is the current newly
retained 25k rejection. They are rejected initial candidates before
presolving, not final published points or infeasibility certificates.
Matching old frames and bounded final DATA do not waive errors, process
risk or unknown cause.

The accepted ON remains a conspicuous judgment override of strict OFF,
not proof of full-library net speed improvement or harmlessness. Safe
direct saved records and frozen official snapshots supply portable
inputs; nested source/raw/proof paths retain original-custody hashes.
Mutable live-ready state is not an input. No source, proof, calculator,
raw-classification, solver or test replay, historical rescore, new source
or noise, cache/freeze/default change, merge, combined-feature speed or
new report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External accepted current integer-quadratic ON override saved report','run_id':40823027721,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_default_override':J['explicit_default_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'decision_reason':J['decision_reason'],'used_run_roles':J['used_run_roles']},'default_rule_evaluation':J['default_rule_evaluation'],'judgment_override':J['override'],'full':M['full'],'original_FIFTEEN':cohort,'prospective_benefit_context':{'path':str(BCFILE),'sha256':sha(BCFILE),'record':BC},'matching_frozen_self':noise,'completed_control1_context':ctx,'outside_class_only_context':{'path':str(CCFILE),'sha256':sha(CCFILE),'record':CC},'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all322_directional_entries':entries,'all304_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_directions':[],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'separate_current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematical_authority'],'bounded_source_assessment':J['source_opportunity_assessment'],'data_acceptance_ACTIVE_v2':J['data_acceptance'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,BCFILE,CCFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v2.json',AR/'independent-receipt-role-addendum-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'protocol-read-v1.md',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-integer-quadratic-actual-40823027721.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40823027721/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External native integer-quadratic ON override draft; actual publication bound; preview/portable custody/independent review pending','run_id':40823027721,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_default_override':True,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_FIFTEEN':cohort,'matching_FIFTEEN_self':noise['original_cohort'],'control1_FIFTEEN':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':15,'cohort_finished':[15,15],'positive_to_zero_nodes':BC['positive_to_zero_nodes'],'already_zero_nodes':BC['already_zero_nodes'],'remaining_positive_nodes':BC['remaining_positive_nodes'],'cohort_time_sums':[BC['rounded_BASE_sum_seconds'],BC['rounded_CAND_sum_seconds']],'cohort_control_time_sum':BC['rounded_control_CAND_sum_seconds'],'cohort_time_saving':BC['rounded_saving_seconds'],'nvs11_scalar_difference_retained':True,'outside_control_class_rows':1594,'outside_control_class_differences':[],'class_only_not_scalar_process_time_equivalence':True,'full_guard_pass':False,'threshold_unchanged':True,'full_ratio':'1.0101338957715873','threshold':'1.01','excess_ratio':'0.0001338957715873','excess_percentage_points':'0.01338957715873','full_library_net_time_win_established':False,'costs_over5':5,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':33,'weaker_bounds':289,'directional_entries':322,'adverse_cases':304,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'cohort_paired_limits':0,'cohort_paired_quality_means':None,'favorable_directions':0,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','active_independent_raw_receipt':'v2','v1_receipt_role':'Preserved metadata-only error, inactive complete DATA','control2_outcomes':None},'own_source_contract':J['mathematical_authority'],'resource_qualification':J['source_opportunity_assessment'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted source assessment/peer bind nested source/raw/proof references as original-custody hash anchors only. No mutable live-ready input is read or copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Variant/extra experiment','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Native integer-quadratic accepted ON override

Accepted decision 7b44209d, packet e8ef63d0 and peer 7e151ad8 supply current ON by explicit judgment override. Strict numerical default is OFF: full ratio 1.0101338957715873 exceeds unchanged 1.01 by 0.0001338957715873, or 0.01338957715873 percentage points. No rounding pass, adjusted threshold or full-library net time win is claimed. Candidate 848168/AB5, PR 3, default FALSE and unmerged. Actual publication b4751da7, registry eb7ae07b, reader 3b82a42c and exact body retain numerical OFF plus explicit ON override, with source/default/open/unmerged state unchanged. No new remote action occurs here.

All fifteen prospective cases remain. Recorded rounded time sum falls from 23.10 to .62 seconds, saving 22.48; control sums to 24.61. Cohort/common ratio .058221617982342544 compares with matching self 1.0004405673695942 and control 1.0369789789297308. Nine positive node counts become zero, two were already zero and four remain positive. Nvs11's small finite scalar difference is retained, without identical-point or all-activation claims. Sums are descriptive, not parallel duration or marginal/full-library net gains.

Full finishes fall from 798 to 796 with no gains and two outside borderline losses; common ratio 1.028005045310299 worsens. Accepted loss explanation is bounded current baseline-execution context: control repeats both classes and all 1594 outside classes match, fo8 also matching bound/nodes while blend480 differs. This is not scalar/process/time equivalence, cause, zero overhead, noise replacement or loss erasure. All five costs, 304 adverse cases and new 25k watchdog remain. Quality has 322 directions (33 incumbent + 289 bound), 18 overlaps, all outside; no availability changes or favorable direction and all three full means worsen.

Initial 8d279566 stays UNRESOLVED; own current dispositions and final bounded DATA remain separate. ACTIVE independent v2 05c03721 and role aaecf622 govern fifteen native rows. V1's erroneous cohort/Discopt labels are preserved metadata history, not active complete DATA; underlying calculations are unchanged. All 11 inherited failures and seven warnings retain their individual limits.

Own complete exact LDL proof is distinct from callback-free all-operand original/current AST plus linear numerical witness replay. Only exactly representable integer coordinates are fixed; carrier, incumbent and rounded bound publication are not imported. Native bit identity is not claimed. Ordinary copied/depth proof guards do not eliminate fresh-factory registration/capture/refusal costs. No concrete defect or supported substantial revision or extra run is established. Existing source/math stay unchanged.

Thirteen preferred outputs retain six full/cohort summaries, all fifteen class/time/gap/node/control rows once, all loss/control comparisons, all 322 quality directions, full and null cohort quality means, diagnostics/warnings/cost/process tables and exact analysis. Source-bound self 407792 remains own BASE/noise; control 408177 is descriptive and control 2 absent. Safe direct records and frozen snapshots are copied; nested source/raw/proof paths remain original-custody hashes.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-integer-quadratic/local/decision-evidence/`. Matching 11pt A4 preview, safe portable input map and final narrow authority rebind are pending; the primary saved/printed review remains unchanged. No shared edits, source/raw/math/calculator/solver/test replay or remote action.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
