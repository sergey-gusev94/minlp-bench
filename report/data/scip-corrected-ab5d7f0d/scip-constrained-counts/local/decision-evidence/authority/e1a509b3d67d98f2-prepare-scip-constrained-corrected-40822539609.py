"""External native constrained-counts OFF report from fixed saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'constrained-counts/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822539609';AR=P/'decision-investigation/40822539609/author-audit';IR=P/'decision-investigation/40822539609/independent-reader';JD=C/'campaign-adjudication/scip-constrained-counts-scip-corrected-ab5d7f0d-40822539609';OUT=C/'scip-baseline-transition/report-preparation/scip-constrained-corrected-40822539609';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822539609-v2.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
assert sha(JFILE)=='0c0bf5c6d66f5878e5c8e6c9d993830916cb39d1da087ab0b266c23bf21512f7' and J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==32 and len(Q['all_weaker_bounds'])==284 and len(Q['all_adverse_rows'])==301
PREFIX='data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-constrained-ab5-408225396-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==0 and not cohort['rows']
(OUT/'summary.tex').write_text(table('Official rounded-CSV full-set feature, accepted self and descriptive control scores. These share one fixed actual BASE, counted once. The original empty-cohort metrics remain absent and are shown separately; full self is not a numeric replacement for empty affected noise.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in [('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full'])]]))
(OUT/'cohort.tex').write_text(table('The original prospective declaration is EMPTY (zero names, SHA256 e3b0c442...). There are no instance rows. For feature, matching self and descriptive control alike, every cohort mean and ratio is N/A/null, shown as a dash; no empty subset is assigned zero or one. The zeros below are membership counts only.',
 'empty',r'@{}p{0.27\textwidth}rrrrr@{}','View & Count & BASE SGM & CAND SGM & Cohort ratio & Common ratio',[[name,str(x['instances']),fmt(x['sgm']['base']),fmt(x['sgm']['cand']),fmt(x['sgm_ratio']),fmt(x['both_finished_sgm_ratio'])] for name,x in [('Feature original EMPTY',cohort['metrics']),('Self original EMPTY',noise['original_cohort']),('Control original EMPTY',ctx['current_original_cohort_metrics'])]]))
losses=M['finished_flips'];assert len(losses)==2 and all(r['direction']=='loss' and r['borderline'] and not r['in_original_cohort'] for r in losses)
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside the original empty declaration. Both BASE proofs finish after 55 seconds and are borderline under the protocol. The raw losses, same incumbents, open candidate bounds and changed node progress remain primary; no unique cause or zero-cost inference follows from control repetition.',
 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Completed unchanged-source control 1 also loses these proofs. Its node counts differ; the fo8 bound differs while the blend480 upper bound matches. This is descriptive temporal context, not unique cause, identical execution, a declared-cohort benefit, marginal cost, noise replacement or an OFF override.',
 'control-losses',r'@{}p{0.13\textwidth}rrrrrrr@{}','Loss & Feature & Control & Feature & Control & Feature & Control & Incumbent',[[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses],r' & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound} &'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense']
  entries.append({'instance':r['instance'],'in_original_empty':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==316 and len(overlap)==15
(OUT/'quality.tex').write_text(table('All 316 directional entries across 301 adverse paired-limit cases: 32 worse incumbents and 284 weaker bounds with 15 overlaps. All are outside the original empty declaration and remain primary. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions.',
 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary']
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three means worsen. No parsed incumbent or finite-bound availability changes occur in these pairs; the new 25k process separately loses normal return/final status/nodes. These quality means identify no cause.',
 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key]),fmt(r['raw']['cand'][key]),fmt(r['reference_primal'])])
assert len(improves)==1
(OUT/'improvements.tex').write_text(table('The sole favorable bound observation is outside the original empty declaration. It remains alongside all adverse rows without a feature-cause attribution or a target completion benefit.',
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
(OUT/'actual-costs.tex').write_text(table('Both actual uncapped wall increases above five seconds. Neither meets both strict severe conditions. Both processes are normal return-zero and nonkilled. Truck remains limited with no incumbent/bound and zero nodes; kriging remains optimal with unchanged objective/bound -1.1566020692433 and 3661 nodes. No source/cost exemption follows.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source native constrained-counts recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default.}
Canonical v2 \texttt{0c0bf5c6}, accepted packet \texttt{d3c6e047}
and independent review \texttt{d836a247} bind run \texttt{40822539609}.
There is no gain, the full time guard fails and the declared cohort is
empty. No override is justified. The unpublished v1 was a draft, not a
separate decision or publication. Keep PR 10 open/unmerged and the
measured branch default \texttt{FALSE}. Actual PR-body publication \texttt{a76fce52} and registry receipt
\texttt{47d46d92} retain verified v2 advice, with independent factual
reader \texttt{3231b077}. They are completed records, not a new source,
default or merge action by this report preparation.

Candidate \path{79281b5eeb511ea980046f4acd3418c8103dec24} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/constrainedcounts/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The recorded naive window is \path{2026-10-29T05:35:47.297980} to
\path{2026-10-29T06:14:01.619445}, without timezone, occupancy, affinity,
overlap or timing-cause inference.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That own BASE and matching self are the only current
comparison/noise references. Old a767/820/48-worker records and advice
remain history, without substitution or automatic rescore.

\subsection{Full results and the original EMPTY declaration}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to796$, limits rise $800\to802$, with
no gains or unverified cases. Four wrong flags and seven errors remain
in each arm. Full shifted time worsens $13.0399475042\to13.2359341452$
seconds, ratio $1.0150297108882242$, above the $1.01$ guard.
Common-796 ratio $1.0416682944151727$ is also worse.

The original declaration is deliberately empty, full SHA256
\path{e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855}.
There are no instance rows. Feature affected means/ratios, affected
common means/ratios and matching-self/control affected values all remain
\emph{N/A} (null), not zero or one. Full self ratios
$1.0002244773630575$ and $1.000615502819398$ do not convert empty
cohort noise into a number. All 1609 rows remain primary for any reachable
original, normalized or copied structure and for full-solve costs.

Official metrics use rounded CSV walls for finished classes, 60 seconds
otherwise, and a one-second shift removed before ratios. Precise-wall
summary arithmetic is separate. The historical source-only screen of
735 headers, 733 parsed files, zero complete proofs and two reader errors
is not a new AB5 census or runtime inactivity proof. Four constructed
local activations establish selected mechanism evidence, not official
activation or a full-set exemption.

\subsection{Both proof losses and current control context}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both losses remain outside the empty declaration. Maximization
\path{blend480} goes from optimal at $58.99145361990668$ seconds and
7357 nodes to limited at $60.06170201697387$ seconds and 6796 nodes,
keeping incumbent $9.2266004024255$ with upper bound $9.64136620021135$.
Minimization \path{fo8} goes from optimal at $58.48289264505729$ seconds
and 65082 nodes to limited at $60.06599032715894$ seconds and 60038 nodes,
keeping incumbent $22.3818959431557$ with lower bound $19.7660702526495$.
Both BASE proofs finish after 55 seconds, making the flips borderline;
both actual losses remain charged. Their saved references and all raw
arm values remain in the tables and exact records.

Completed unchanged-source control 1 \texttt{40817702688} repeats both
losses with its own progress: blend480 shares the upper bound but has
6766 nodes; fo8 has 60352 nodes and lower bound $19.8549499776868$.
This is descriptive temporal context, not identical execution, unique
cause, marginal feature cost or zero overhead. Even if the recurring
losses receive bounded baseline-level context, the full guard fails and
there is no declared-cohort benefit to satisfy a default branch.

Self \texttt{40779254550} supplies fixed own BASE and matching noise;
control 1 is descriptive only. Cached BASE counts once, so self BASE,
self CAND and control-1 CAND remain three fresh baseline observations.
Feature CAND is not another baseline replicate. No control-2 result,
statistical independence, confidence interval, distribution, new noise
estimate or automatic prior-decision rescore is assumed.

\subsection{Both elapsed costs and the current watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. Both costs above five seconds remain: \path{truck}
adds $5.42506584990770$ seconds and \path{kriging_peaks-full050}
adds $5.30301447608508$ seconds. Stable classes, nodes and scalar
values do not explain or exempt those actual costs.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. Fixed BASE is normal at
$118.15945666702464$ seconds and zero nodes; feature CAND is killed
at $120.12747130007483$ seconds, return $-9$, without final status,
scalars or nodes. This real process/final-field loss remains adverse
below the wall gate. Prior occurrences and the normal return on 70k,
which self CAND killed, do not offset it or identify its cause.

Its startup point is explicitly rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry output. That is
neither an accepted final incumbent nor an infeasibility certificate.
Absent normal-self full stdout prevents a first-occurrence claim.
The initial mechanical screen remains \texttt{UNRESOLVED}. This run's
separate author and independent dispositions and final recorded-DATA
receipts resolve saved watchdog/class/parser/provenance consistency only.
They grant no source-safety, harmlessness, global correctness, known-kill
or hold-release waiver. All exact stage hashes are retained in the packet.

\subsection{All adverse quality and the favorable polygon bound}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 32 worse, 601 same and 167 absent
in both. Bounds have one better, 284 worse, 455 same and 60 absent in
both. The 32 incumbent and 284 bound entries overlap on 15 names:
316 directions across 301 adverse cases, all outside the empty cohort.
No parsed incumbent or finite-bound availability changes in these pairs;
25k's process loss remains separate. The improved \path{polygon100}
lower bound stays visible without feature attribution.

All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6502925592967788,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.3280901718862168,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.513292449885999.
\end{aligned}
\]
Every original sense, both references, missing/finite value, process,
raw wall/node/line field and gap remains in the 800-row quality record.
Missing references never default sense; finite zeros and negative or
near-zero values remain numbers. Saved-reference distances are descriptive,
not independent original-point or proof certificates, and identify no cause.

\subsection{Own publication contract and v2 resource qualification}

Only this exact head's constrained-count contract applies. The admitted
consecutive-block theorem and exact interval-quota frontier/DP or complete
enumeration produce a complete original attainer. Pure bounded-integer
original/live AST replay inspects \emph{every child}, including zero-scaled
children. Complete exact original attainment precedes fixing \emph{all}
mapped coordinates, including the epigraph value, under the required
strong-dual/native authority. There are \emph{no solution-check callbacks}
and no direct incumbent/bound publication. No Boolean-only fixing,
callback-based witness, main-only restriction, copied-work exclusion or
runtime inactivity claim is imported from another method. Existing
mathematics and source are unchanged.

The accepted v2 source assessment adds a material accounting qualification.
\path{linearRow} iterates stored linear-row entries without charging each
entry or imposing an entry-count cap. Each \path{column()} lookup can
scan up to 513 captured owners per entry. Fixed unique-column/row caps do
not bound repeated original entries: the owning linear constraint code
preserves nonzero duplicate entries and transformation copies them before
later merging. Consequently the 500000 checkpoints do \emph{not} bound
all row-entry/owner-lookup operations or total work/time. Separate frontier
and transition caps do not remove that uncharged path.

This is a static resource limitation, not an established current-corpus
trigger, answer defect, measured regression cause or supported substantial
campaign improvement. Exact v2 assessment and its independent review
retain that distinction. No aggregate-counter shortcut, source variant,
cap/order/copy policy, tolerance, new probe/census or extra experiment is
supported. Local qualification does not identify official first refusal
or prove universal nonexecution. OFF preserves the valid admitted theorem
while retaining every measured deficit and the resource caveat.

\subsection{Individual diagnostics and retained authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the recorded reference/tolerance checker; no fresh original final-point
replay is supplied. Unsupported tanh/vararg reader cases lack final parsed
status/scalars despite return zero. Numerical LPERROR $-6$ cases retain
node 688/LP 2021 with primal/dual 2295891/2287345 and node 1616/LP 8016
with 2354.342/693.0847; both return 255. LP numbers are counters, not
error codes. Numerical producer/public-API limits supply no new-failure
waiver, 62 PASS or global bug-free conclusion.

Six startup frames match self literal lines; one 25k frame has its own
current disposition. Rejected initial candidates are not final infeasible
incumbents or certificates. Scalar/tail DATA do not reconstruct full
stdout, callbacks or final original points. Final ROOT DATA binds the
frozen metrics, quality, adverse tables and complete readers additively;
older pending-stage and unresolved snapshots remain unchanged history.

The accepted v2 OFF is the sole current decision. No source, proof,
calculator, raw-classification or solver work is replayed here; portable
input copies retain safe exact bytes and original-custody hash anchors.
No historical rescore, new source/noise/cache/freeze, branch-default change,
merge, combined-feature speed or new report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-constrained-counts-final-40822539609-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-constrained-counts-40822539609/receipt.json';PUBLICATION=read(PUB)
assert sha(PUB)=='a76fce52896d301b35d8efce800e4bd14cd2b9221801773643279577447b8de3' and sha(REG)=='47d46d92bf3e390b72bac6c514d15c92f21961f764f3786afd0e9f67635fcace'
analysis={'kind':'External accepted v2 native constrained-counts OFF saved report','run_id':40822539609,'source_epoch':M['source_epoch'],'recommendation':'off','numerical_default':'off','explicit_default_override':False,'default_rule_evaluation':J['default_rule_evaluation'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'decision_reason':J['decision_reason'],'used_run_roles':J['used_run_roles']},'unpublished_predecessor':J['unpublished_predecessor'],'full':M['full'],'original_EMPTY_cohort':cohort,'original_cohort_rows':[],'matching_frozen_self':noise,'completed_control1_context':ctx,'both_actual_borderline_losses':losses,'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'all316_directional_entries':entries,'all301_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_polygon_row':Q['all_rows']['polygon100'],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'separate_current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematical_authority'],'source_opportunity_assessment_v2':J['source_opportunity_assessment'],'data_acceptance':J['data_acceptance'],'actual_PR_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'new-process-frame-review.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v2.json',JD/'review-independent-v2.json',JD/'judgment-narrative-v2.md',JD/'source-assessment-v2.json',JD/'source-assessment-v2.md',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-constrained-counts-actual-40822539609.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822539609/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External accepted-v2-OFF constrained draft; preview/portable custody/independent review pending','run_id':40822539609,'source_epoch':M['source_epoch'],'recommendation':'off','numerical_default':'off','explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_EMPTY':cohort['metrics'],'matching_EMPTY_self':noise['original_cohort'],'control1_EMPTY':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':2,'original_cohort_count':0,'cohort_rows':[],'all_EMPTY_cohort_means_ratios_common_values':None,'costs_over5':2,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':32,'weaker_bounds':284,'directional_entries':316,'adverse_cases':301,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'favorable_bound_directions':1,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'own_source_contract':J['mathematical_authority'],'resource_v2':J['source_opportunity_assessment']['resource_qualification'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted v2 source assessment and peer bind original source inputs; source text references inside saved records are hash custody only, not instructions to reread mutable source.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Variant/extra experiment','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Native constrained-counts accepted v2 OFF report

Accepted v2 0c0bf5c6/d3c6e047/d836a247 supplies the sole current decision; v1 was an unpublished draft. Source 7928/AB5, PR 10, default FALSE and unmerged. Actual publication a76fce52, registry 47d46d92 and factual reader 3231b077 are retained, with source/default/merge unchanged.

Original EMPTY has zero rows; every affected mean/common mean/ratio/self/control calibration remains null/N/A. All 1609 remain primary. Full 798→796 with no gains, ratio 1.0150297108882242/common 1.0416682944151727. Both outside borderline proof losses, both elapsed costs, new 25k risk and all 301 adverse cases remain. There are 316 directions (32 incumbent + 284 bound), 15 overlaps, no scalar availability changes and all three full means worsen. Polygon100 bound improves without attribution. All eleven inherited failure identities and seven warning frames remain individually qualified; initial UNRESOLVED and separate final recorded-DATA stages stay distinct.

Own contract is pure every-child original/live bounded-integer AST replay plus complete original attainer before fixing all captured coordinates including epigraph; there are no solution-check callbacks. No Boolean-only/main-only/copy-inactivity import. V2 explicitly qualifies uncharged linearRow stored entries and up-to-513-owner lookups; duplicate stored entries are preserved before later merging. The 500000 checkpoints are not a total-work/time bound. No current trigger, answer defect, cause or supported substantial revision is established; no source variant, cap or extra experiment is justified.

Fourteen preferred outputs retain three full summary views, three EMPTY/N_A views with no instance rows, all raw losses/control comparisons, all 316 quality directions, complete summary/positive/native-warning/process/cost tables and exact analysis. Self407792 remains BASE/noise, control408177 is descriptive only and control2 absent. Existing source/math and historical advice stay unchanged.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence/`. Safe portable direct inputs, matching 11pt A4 layout preview and independent saved/printed review are pending. No W edits, source/raw/calculator/solver replay or remote action.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
