"""External measured resource-band OFF report: frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'resource-band/scip-corrected-ab5d7f0d';R=P/'root-metrics-40823078294';AR=P/'decision-investigation/40823078294/author-audit';IR=P/'decision-investigation/40823078294/independent-reader';JD=C/'campaign-adjudication/scip-resource-band-scip-corrected-ab5d7f0d-40823078294';OUT=C/'scip-baseline-transition/report-preparation/scip-resource-band-corrected-40823078294';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40823078294-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-resource-band-final-40823078294-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-resource-band-40823078294/receipt.json';PUBLICATION=read(PUB) if PUB.exists() else None;REGISTRY=read(REG) if REG.exists() else None
if PUBLICATION:assert PUBLICATION['recommendation']=='off' and PUBLICATION['branch_default'] is False and PUBLICATION['actual_state']=='open' and PUBLICATION['merged_at'] is None
assert sha(JFILE)=='399e0ff932212185b45b41e9d2ef4785df444cbe355f21b0ff76829362de4130' and J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==29 and len(Q['all_weaker_bounds'])==287 and len(Q['all_adverse_rows'])==301
PREFIX='data/scip-corrected-ab5d7f0d/scip-resource-band/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-resource-ab5-408230782-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==0 and cohort['rows']==[]
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full-set scores. All 1609 cases remain primary. No completion gain occurs; feature full and common ratios worsen. Frozen self supplies own BASE/noise and control 1 is descriptive temporal context. Their shared cached BASE is counted once.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
emptyviews=[('Feature original declaration',cohort['metrics']),('Matching declared self',noise['original_cohort']),('Control declared context',ctx['current_original_cohort_metrics'])]
for _,x in emptyviews:assert x['instances']==0 and x['sgm_ratio'] is None and x['both_finished_sgm_ratio'] is None and all(v is None for v in x['sgm'].values())
(OUT/'cohort.tex').write_text(table('The original declaration is EMPTY (SHA256 e3b0c442...). All affected and affected-common feature/self/control scores are N/A/null, never zero or one. There are no declared case rows. Empty metadata and the historical original-source census do not establish official nonactivation or whole-solve inactivity.', 'empty',r'@{}p{0.35\textwidth}rllll@{}','View & $n$ & BASE SGM & CAND SGM & Ratio & Common ratio',[[name,str(x['instances']),'N/A','N/A','N/A','N/A'] for name,x in emptyviews]))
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
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==316 and len(overlap)==15
(OUT/'quality.tex').write_text(table('All 316 directional entries across 301 adverse paired-limit cases: 29 worse incumbents and 287 weaker bounds with 15 overlaps, all outside the empty declaration. Senses copy canonical rows even with missing references. Reference is feasible primal; both references and all finite/missing/process distinctions remain in exact records. Proof losses stay separate.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three means worsen. Incumbents remain 633, with no incumbent or finite-bound availability changes. The empty declaration has no paired-limit rows and all affected means remain N/A/null, not zero. Proof losses and new watchdog remain separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('Declared paired limits',cq['instances'],cq['instances']),('Affected mean final gap',*cq['final_gap']),('Affected mean primal gap',*cq['primal_gap']),('Affected mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==1 and improves[0][0]==path('polygon100')
(OUT/'improvements.tex').write_text(table('The sole favorable paired-limit direction is polygon100 lower bound. It stays beside all adverse rows without feature attribution, a new finish or a target speed claim.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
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
results=r'''\subsection{Current measured resource-band recommendation}

\textbf{Recommend OFF for measured c72f, agreeing with the protocol default.}
Canonical decision \texttt{399e0ff9}, accepted packet \texttt{862ea924},
narrative \texttt{3b6536a5} and independent review \texttt{8bf8193a}
bind run \texttt{40823078294}. There is no completion gain or measured
speed benefit. Full ratio $1.0146824436612805$ exceeds $1.01$ without
rounding into a pass; the affected-speed branch is N/A. Neither
numerical branch passes, even separating borderline losses from clear
flips. There is no override or threshold change. Keep PR 16 open/unmerged
and the source default \texttt{FALSE}.
ACTUAL_PUBLICATION_PARAGRAPH

Candidate \path{c72ff8c16cedd9732163101e80eabb1bf10ca013} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/resourceband/enabled=TRUE} and empty BASE options.
Harness \texttt{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \texttt{ec76801e5129}.
The naive window is \path{2026-10-29T10:49:44.534663} to
\path{2026-10-29T11:27:58.688394}, without timezone, affinity,
occupancy, overlap or timing-cause inference.

The cached BASE is accepted own AB5 BASE \texttt{40779254550}, measured
at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run. Saved
checks retain exact BASE objects, original lines and BASE/reference
CSV fields. Actual freeze \texttt{aefbdd9f} and row-44 acknowledgement
\texttt{cf7d1adb} retain their roles. This own BASE and AB5 self supply
the current comparison and only source-bound noise reference.

\subsection{Full results and the empty original declaration}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$, limits rise $800\to802$, with no
gains or unverified cases. Each arm retains four wrong flags and seven
errors. Full ratio $1.0146824436612805$ and common-796 ratio
$1.0406970737210983$ both worsen. Every full-set outcome and actual
elapsed cost remains primary, including original, normalized and copied work.

The original declaration is EMPTY, SHA256
\path{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}.
All feature, matching-self and control \emph{affected and affected-common}
means and ratios are N/A/null, not zero, one or a full-1609 declaration.
The full common-finished metrics above remain defined. There are no
declared case rows or meaningful affected timing aggregate. The older
source census screened 448 header-compatible models, parsed 447,
captured two full sources and accepted no certificate, with one
unsupported tanh reader case. This is historical source reachability,
not zero capture, a new AB5 census, official first-refusal telemetry or
proof of whole-solve inactivity. Constructed local activations qualify
a supported class, not an official measured gain.

Full AB5 self ratios $1.0002244773630575$ and $1.000615502819398$
remain full-set context; they do not turn empty affected noise into a
number. Official SGM uses rounded CSV wall for solved/unverified
classes, 60 seconds otherwise, and a one-second shift removed before
ratios. Precise uncapped walls remain separate.

\subsection{Both proof losses and descriptive control}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the empty
declaration. BASE proof times exceed 55 seconds, so both flips are
borderline; both actual losses remain charged. Incumbents are unchanged,
feature bounds stay open and node progress changes. Unchanged-source
control 1 \texttt{40817702688} repeats the loss classes with its own
progress. That is bounded descriptive context, not a unique cause,
scalar/process/time equivalence, marginal feature-cost estimate,
zero overhead or an automatic loss/cost waiver. Both time branches
fail independently of any bounded loss-context judgment.

Own AB5 self \texttt{40779254550} supplies BASE/noise; control 1 is
descriptive only. Cached BASE counts once: self BASE, self CAND and
control-1 CAND are three fresh baseline observations. Feature CAND is
not another baseline replicate. No control-2 result, independence,
distribution, confidence interval, replacement noise or automatic
historical rescore is assumed.

\subsection{Historical first-24-worker result is a different source epoch}

Historical native resource run \texttt{40616061160} measured
\path{5b026aa999f5fec5029928487342f79e13831bbc} against its own freshly
measured a767 BASE, with null BASE reuse. It was the first 24-worker
resource comparison. Its own BASE, historical noise qualifications,
measurements and advice remain immutable. Shared harness, worker count,
recipe or host does not bridge that a767 source to AB5 BASE or noise.
It is not a current AB5 replicate or a replacement current self.
The old 48-worker records and the unmeasured intermediate feature
qualification likewise retain historical roles, without substitution
or rescore. No cross-source count or speed difference is credited here.

\subsection{Both elapsed costs and the new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. Both uncapped increases above five seconds remain:
\path{telecomsp_nor_sun} adds $8.32351885805838$ seconds and
\path{truck} adds $7.28632443980314$. Both remain normal return-zero,
nonkilled and limited, at zero nodes without scalars. These fields
do not explain or exempt their actual elapsed costs.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE returns normally at
$118.15945666702464$ seconds with zero nodes. Feature CAND is killed
at $120.13967597996816$, return $-9$, without final status, scalars or
nodes. Its $1.9802193129435182$-second increase is below the wall gate,
but process and final-field loss remains real adverse risk. Both self
arms return normally. Other feature/control occurrences and a different
case returning normally neither explain nor waive this occurrence.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before four fast presolve rounds and the
22.2-second symmetry-start marker. It is not an accepted final point
or infeasibility certificate. Incomplete normal self stdout prevents
a first-occurrence claim. Initial \texttt{f6440d15} remains
\texttt{UNRESOLVED}. Separate own disposition \texttt{80d86c30},
independent disposition \texttt{422d4931}, final raw DATA
\texttt{a5ea2031}, independent raw \texttt{e19a4a2e} and ROOT
\texttt{996dc794} establish saved class/parser/process/provenance
consistency only. They establish no harmlessness, unique cause, global
correctness, inherited-kill or hold-release waiver. Unknown risk remains explicit.

The saved 25k original dimensions exceed this method's entry cap,
excluding direct original-main source proof work. This bounded source
exclusion does not identify eligible copied or auxiliary attempts,
measure setup/refusal costs, establish zero whole-solve overhead or
explain the process change. There is no universal copied-instance exclusion.

\subsection{All adverse quality and the favorable polygon bound}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 29 worse, 604 same and 167 absent
in both. Bounds have one better, 287 worse, 452 same and 60 absent
in both. The 29 incumbent and 287 bound directions overlap on 15 names:
316 directions across 301 adverse cases, all outside the empty
declaration. No incumbent or finite-bound availability changes occur.
All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.650340237879642,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3280049321563517,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5133468244565569.
\end{aligned}
\]
The sole favorable paired-limit direction is \path{polygon100}'s lower
bound, retained without feature attribution. Both proof losses and
the watchdog stay separate from the paired-limit definition.

Canonical senses, both references, finite/missing values, raw walls,
nodes, lines, process and gap fields stay in exact saved quality data.
Missing references never default sense; finite zero, negative values
and missing values remain distinct. Reference distances are descriptive,
not new original-point or exact-proof certificates, and establish no cause.

\subsection{Own complete resource relaxation and attaining witness}

Only this exact c72f/AB5 resource-band contract applies. Equal-weight
cheapest-fee prefixes and dense mixed-radix structure give consecutive
resource ordinals for a containing capacity relaxation. Exact carry-fee
extrema bound the complete objective difference. Inclusive thresholds
and separately clipped endpoints retain \emph{all minimizing resources},
including boundary optima and zero-edge ties. The proof assumes neither
fee convexity nor ordinary unimodality. Existing mathematical derivations
and source remain unchanged.

At most one local residue-based contraction is used, only when the current
window has more than three vertices. At most three canonical candidate
points are evaluated; a final window wider than three vertices refuses.
Otherwise, all retained canonical ordinals are decoded and compared exactly. A canonical prefix can miss
a tied point satisfying an extra original row and safely refuse. That
is a witness limitation, not infeasibility or an arbitrary constrained
reformulation theorem. A complete original/live attaining point is
required before whole-model fixing; a partial relaxation or failed
proposal grants no publication authority.

The complete original/live source, objectives, domains, ownership and
hidden restrictions must agree. Independent raw AST replay visits
\emph{every child}, including zero-scaled children, with accepted integer
intermediates bounded by $2^{40}$. Both epigraph roots must evaluate to
zero before fixing all mapped binary coordinates and the exact integer
carrier. Native expression or solution callbacks supply no proof
authority. SCIP retains final result and offset ownership. No matching
carrier-bound-only, callback-based witness policy or universal main-only
restriction is imported; no partial result or infeasibility is published.

Accepted whole-source assessment \texttt{25f82aea} and independent static
peer \texttt{54fb70b3} retain original size caps of 3 to 33 variables
and 2 to 64 rows, equal current totals and mode/handler gates before
bounded allocation. Linear entries are individually charged. Shared
200000 checkpoints, depth 64, integral $2^{40}$ arithmetic, at most
four capacity directions, at most one contraction and at most three
final candidates qualify attempts. Fixed-size lookups are bounded by dimensions. These
cooperative per-attempt limits are not hard wall-time or total parent/copy
CPU bounds.

This implementation has no explicit public subSCIP-depth guard or
private copy marker, and no requirement that the continuous carrier
have impltype NONE. Fresh copies and copied enable settings can permit
eligible auxiliary attempts. Entry/proof guards still apply. No
universal main-only, runtime-inactivity or zero setup/copy/refusal-cost
claim follows. Strong-dual permission also refuses reoptimization.
Exact-head qualification and both whole source/math PASS reviews remain
bound to c72f/AB5, without a new test, native-debug parity, official
activation or global correctness claim.

The earlier \emph{unmeasured} 842 raw-witness admission/publication gap
was repaired before the historical measured 5b026 version and remains
corrected in the byte-identical AB5 feature patch. It is a scope and
publication correction, not a demonstrated wrong optimum or wrong
status on that earlier source. Its exact evidence stays historical.
Current data establish no missing recognition, incorrect contraction,
concrete bug or supported substantial speed revision. No new cap,
order, copy, candidate, tolerance, arithmetic variant, source change
or extra experiment is requested. Exact activation, eligible auxiliary
work, elapsed/quality/watchdog causes and marginal costs remain unknown.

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
and saved DATA supply no unique source cause or new-risk waiver.

Safe direct saved records and frozen official snapshots supply portable
inputs; nested source/raw/proof paths retain original-custody hashes.
Mutable live-ready state is not an input. No source, mathematical proof,
raw classification, calculator, solver or test replay, historical rescore,
new source/noise/cache/freeze/default, merge, combined-feature speed or
new model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
if PUBLICATION:pubparagraph=r'Actual PR 16 publication \texttt{'+sha(PUB)[:8]+r'}, body \texttt{'+PUBLICATION['body']['sha256'][:8]+r'} and factual reader \texttt{'+PUBLICATION['factual_reader']['sha256'][:8]+r'} retain OPEN/unmerged/default FALSE.'
else:pubparagraph='Actual current-result PR publication remains pending; no publication is invented.'
if REGISTRY:pubparagraph+=r' Final registry receipt \texttt{'+sha(REG)[:8]+r'} binds the current-version OFF append.'
else:pubparagraph+=' The actual final registry receipt remains pending.'
results=results.replace('ACTUAL_PUBLICATION_PARAGRAPH',pubparagraph+' This report preparation takes no remote action.')
(OUT/'results.tex').write_text(results)
analysis={'kind':'External current AB5 resource-band OFF saved report','run_id':40823078294,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_override':J['explicit_default_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'record':J},'full':M['full'],'original_EMPTY':cohort,'matching_EMPTY_self':noise,'completed_control1_context':ctx,'historical_40616061160_role':J['used_run_roles']['40616061160'],'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':q,'cohort_paired_quality':cq,'all316_directional_entries':entries,'all301_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':Q['all_rows']['polygon100'],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'individual_process_resolution':J['individual_process_resolution'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'source_qualification':J['source_qualification'],'bounded_source_assessment':J['source_opportunity_assessment'],'historical_unmeasured_witness_correction':J['historical_admission_correction'],'data_acceptance':J['data_acceptance'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION} if PUBLICATION else {'status':'PENDING actual publication'},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':REGISTRY} if REGISTRY else {'status':'PENDING actual registry'},'limits':J['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'new-kill-individual-review.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'peer-supporting-notes-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'source-review-local-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-resource-band-actual-40823078294.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
if PUBLICATION:inputs.extend([PUB,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path'])])
if REGISTRY:inputs.append(REG)
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40823078294/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External resource-band OFF preparation; actual authority/preview/portable/single independent review closure pending','run_id':40823078294,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'actual_registry':analysis['actual_registry'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_EMPTY':cohort,'matching_EMPTY_self':noise['original_cohort'],'control1_EMPTY':ctx['current_original_cohort_metrics'],'quality_summary':q,'cohort_paired_quality':cq,'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':0,'affected_and_affected_common_feature_self_control_metrics':None,'full_common_finished_ratio_defined':True,'historical_census_is_not_runtime_inactivity':True,'historical_40616061160_source':'a767, fresh own BASE, first resource comparison with 24 workers; no AB5 source/noise bridge','costs_over5':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'incumbents':[633,633],'worse_incumbents':29,'weaker_bounds':287,'directional_entries':316,'adverse_cases':301,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_appearances':[],'incumbent_disappearances':[],'finite_bound_disappearances':[],'all_three_full_quality_means_worsen':True,'favorable_directions':['polygon100 bound'],'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'navigation_labels':{'old_topic_label':'tab:topic-results-resource-band','role':'Owner preserves shared topic result table label separately; no old leaf-specific case table label exists.','old_provenance_target':'app:scip-resource-band','new_empty_table_label':'tab:scip-resource-ab5-408230782-empty'},'source_contract':{'proof_authority':'All minimizing resource ordinals of capacity relaxation, at most one local residue contraction when needed and at most three canonical candidates; complete original/live attainer required, a tied feasible point may be missed and safely refused.','publication':'Complete original/live raw AST all-child replay before fixing all mapped binary columns and exact integer carrier; native callbacks are not proof authority. SCIP retains result/offset. No partial proposal/infeasibility publication.','policy_scope':'No explicit depth/private-copy guard or continuous-carrier impltype-NONE requirement; no imported main-only or matching-bound policy.','historical_unmeasured_842':J['historical_admission_correction']},'bounded_source_assessment':J['source_opportunity_assessment'],'objective_sense_authority':'Canonical all_rows senses even with missing references; finite zero and missing remain distinct.','source_original_custody':'Accepted assessments bind nested source/raw/proof paths as original-custody hashes only; no mutable live-ready or production source read/copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/test/solver/calculator replay','Invented runtime activation, first refusal or main/copy exclusion','Wrong-optimum/status claim from historical unmeasured 842 correction','Invented PR publication/registry','Source/noise bridge or rescore from a767 first 24-worker history','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 resource-band OFF saved report

Canonical 399e0ff9, accepted 862ea924, narrative 3b6536a5 and peer 8bf8193a provide OFF/default OFF without override for exact c72f/AB5, sole resourceband flag, run 40823078294. Actual PR publication and registry are bound when available, without invention or remote action.

All 1609 cases remain primary: 798 to 796 finishes, no gains, two outside borderline losses, full ratio 1.0146824436612805 and defined common-796 ratio 1.0406970737210983. Original EMPTY affected and affected-common feature/self/control metrics remain N/A/null. The historical 448-screened/447-parsed/two-captured/zero-accepted/one-reader source census is not runtime inactivity or a new AB5 census. Historical resource run 40616061160 measured a767 with its own fresh BASE at the first 24-worker resource profile; shared profile does not bridge source or noise to AB5. Current BASE/noise is accepted own AB5 self 40779254550 only.

All 316 directional entries (29 incumbent and 287 bound) span 301 adverse cases with 15 overlaps, all outside. No incumbent or finite-bound availability changes occur and all three full means worsen. The polygon100 favorable bound remains. Both proof losses and both costs remain; current 25k watchdog has its own unchanged initial UNRESOLVED and separate saved-DATA disposition, not an inherited waiver. All 11 failure identities and seven startup-warning frames remain explicit.

Own proof preserves all minimizing resources; at most one local residue contraction is used when needed, and at most three canonical points are evaluated. A tied feasible point may be missed and safely refused. Complete original/live and raw AST all-child checks precede fixing all mapped binary columns plus exact integer carrier. Native callbacks are not proof authority; no partial proposal or infeasibility is published. No explicit depth/private-copy guard, carrier impltype-NONE requirement, universal main-only policy or zero overhead is invented. Entry/resource caps and direct-original 25k exclusion do not explain whole-solve costs or copies.

The unmeasured 842 witness-admission/publication correction was repaired before historical measured 5b026 and remains in the byte-identical AB5 feature patch. It is not a demonstrated wrong optimum/status. No source defect, supported substantial revision, new source variant or extra experiment is established or requested by the accepted source assessment. Unknown activation and timing/quality/process/marginal costs remain.

Fourteen preferred outputs preserve full results, EMPTY metadata, all 316 directions, the favorable bound, loss/control/cost/process/failure/warning tables and exact analysis. External navigation tab:topic-results-resource-band and app:scip-resource-band remains owner-preserved; the new EMPTY table label is unique. Portable custody, matching 11pt A4 preview and one bounded independent saved-to-printed check are pending.

Include prefix: data/scip-corrected-ab5d7f0d/scip-resource-band/local/decision-evidence/. No shared edits, raw/source/math/calculator/test/solver replay, recommendation inference, new source/noise/freeze/master/ledger event or remote action.
''')
print(json.dumps({'inputs':len(inputs),'outputs':len(outputs),'checklist':sha(OUT/'checklist.json'),'publication_bound':bool(PUBLICATION),'registry_bound':bool(REGISTRY)},indent=2))
