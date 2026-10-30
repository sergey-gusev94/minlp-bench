"""Generate complete observation tables and append-only owning report proposal."""
from common import *
import collections,csv,math,sys
sys.path.insert(0,str(P/'scripts'))
# Pure numerical helpers; do not import the executing audit script.
def finite(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def norm(r,v):return None if finite(v) is None else (-1 if r['reference']['objsense']=='max' else 1)*finite(v)
def tex(s):
 return str(s).replace('\\','\\textbackslash{}').replace('_','\\_').replace('%','\\%').replace('&','\\&').replace('#','\\#').replace('{','\\{').replace('}','\\}')
def path(s):return r'\path{'+str(s)+'}'
def number(v):return '--' if v is None or v=='' else tex(str(v))
def stack(b,c):return r'\shortstack[l]{'+number(b)+r'\\'+number(c)+'}'
def table(name,caption,heads,widths,data):
 widths=[w*min(1,.92/sum(widths)) for w in widths]
 spec='@{}'+' '.join('p{'+str(w)+r'\textwidth}' for w in widths)+'@{}'
 out=[r'\begingroup\scriptsize\setlength{\tabcolsep}{2pt}',r'\begin{longtable}{'+spec+'}',r'\caption{'+caption+r'}\label{tab:jc04-'+name+r'}\\',r'\toprule',' & '.join(heads)+r'\\\midrule\endfirsthead',r'\toprule',' & '.join(heads)+r'\\\midrule\endhead',r'\bottomrule\endfoot']
 out+=[' & '.join(row)+r'\\' for row in data];out+=[r'\end{longtable}\endgroup']
 write(P/'proposed'/D/'tables'/(name+'.tex'),'\n'.join(out)+'\n')
A=read(P/'audit/independent-audit.json');pairs=read(P/'audit/all-paired-observations.json');adverse=read(P/'audit/all-adverse-observations.json');by={r['instance']:r for r in pairs};cohort=(B/'intake/prospective9.txt').read_text().splitlines();metrics=A['metrics']
# Exact per-pair numeric array includes every reference gap, sense and original raw/CSV record.
for r in pairs:
 r['numeric_gaps']={a:{'final':gap(norm(r,r[a+'_raw']['objective']),norm(r,r[a+'_raw']['bound'])),'primal_reference':gap(norm(r,r[a+'_raw']['objective']),norm(r,r['reference']['primalbound'])),'dual_to_reference_feasible':gap(norm(r,r[a+'_raw']['bound']),norm(r,r['reference']['primalbound'])),'note':'Gaps are computed even for non-limit rows only in this explicit supplementary audit; official CSV gaps exist only for class limit.'} for a in ['base','cand']}
jw(P/'proposed'/D/'independent-audit/exact-numerical-comparisons-all1609.json',pairs)
for names,tag,cap in [(cohort,'prospective9','Every fixed pre-outcome water-family name.'),([r['instance'] for r in pairs],'all1609','Complete full-set status and uncapped cost observations.')]:
 table(tag+'-cost',cap+' Within every cell, BASE is above CAND. Wall time uses full original precision; solver time and nodes remain distinct. Missing fields are --.',[r'Instance','Class','Status','Raw wall (s)','Solver (s)','Nodes','rc / killed'],[.22,.085,.11,.17,.10,.085,.10],[[path(n),stack(by[n]['csv']['base_class'],by[n]['csv']['cand_class']),stack(by[n]['base_raw']['status'],by[n]['cand_raw']['status']),stack(by[n]['base_raw']['wall'],by[n]['cand_raw']['wall']),stack(by[n]['base_raw']['solver_time'],by[n]['cand_raw']['solver_time']),stack(by[n]['base_raw']['nodes'],by[n]['cand_raw']['nodes']),stack(str(by[n]['base_raw']['rc'])+'/'+str(by[n]['base_raw']['killed']),str(by[n]['cand_raw']['rc'])+'/'+str(by[n]['cand_raw']['killed']))] for n in names])
 table(tag+'-values',cap+' Exact original objectives and bounds. BASE is above CAND. Raw final gap is printed only for limit classes, independently of rounded CSV gaps.', ['Instance','Incumbent B / C','Bound B / C','Raw final gap B / C'],[.23,.24,.24,.22],[[path(n),stack(by[n]['base_raw']['objective'],by[n]['cand_raw']['objective']),stack(by[n]['base_raw']['bound'],by[n]['cand_raw']['bound']),stack(*[by[n]['numeric_gaps'][a]['final'] if by[n]['csv'][a+'_class']=='limit' else None for a in ['base','cand']])] for n in names])
summary=[]
for scope,title in [('full1609','Full 1609'),('prospective9','Fixed 9'),('target_waterno2_06','Fixed target')]:
 m=metrics[scope]['csv'];raw=metrics[scope]['raw'];summary.append([title,str(m['instances']),str(m['finished']['base'])+'/'+str(m['finished']['cand']),f"{m['all_sgm']['base']:.9f}"+r'\newline'+f"{m['all_sgm']['cand']:.9f}",f"{m['all_sgm_ratio']:.9f}",f"{raw['all_sgm_ratio']:.9f}",str(m['both_finished']),number(None if m['both_finished_sgm_ratio'] is None else f"{m['both_finished_sgm_ratio']:.9f}")])
table('summary','All-scope arithmetic; ratios are CAND/BASE and carry no accepted judgment. CSV SGM cell shows BASE then CAND.', ['Scope','n','Fin. B/C','CSV SGM (s)','CSV ratio','Raw ratio','Both','Common CSV'],[.12,.045,.08,.16,.12,.12,.05,.12],summary)
table('paired-summary','Both-limit quality using the exact measured-harness rules. Change cells give better / worse / same / missing in both.', ['Scope','Limits / ref.','Incumbent','Bound','Final gap B / C','Primal ref. B / C','Dual ref. B / C'],[.12,.09,.13,.13,.16,.16,.16],[[scope.replace('target_waterno2_06','Target').replace('prospective9','Fixed 9').replace('full1609','Full 1609'),str(q['instances'])+'/'+str(q['with_reference']),'/'.join(str(q['incumbent_change'][k]) for k in ['better','worse','same','missing']),'/'.join(str(q['bound_change'][k]) for k in ['better','worse','same','missing']),stack(*[f'{x:.9f}' for x in q['final_gap']]),stack(*[f'{x:.9f}' for x in q['primal_gap']]),stack(*[f'{x:.9f}' for x in q['dual_gap']])] for scope,q in A['paired_limit_metrics'].items()])
qrows=[r for r in pairs if r['any_limit_quality']]
table('all804-quality','All 804 instances with at least one limit class, including four lost finishes. Sense is original min/max. BASE gap is above CAND. This table includes every favorable and adverse direction and all no-incumbent cases.', ['Instance','Sense','Classes B / C','Incumbent change','Bound change','Raw gap B / C'],[.24,.055,.12,.12,.12,.23],[[path(r['instance']),r['reference']['objsense'],stack(r['csv']['base_class'],r['csv']['cand_class']),r['any_limit_quality']['incumbent_change'],r['any_limit_quality']['bound_change'],stack(*[r['numeric_gaps'][a]['final'] if r['csv'][a+'_class']=='limit' else None for a in ['base','cand']])] for r in qrows])
code={'lost_finish':'L','uncapped_raw_wall_increase_over5s':'W','final_limit_incumbent_worse':'I','final_limit_bound_worse':'D','nodes_increase':'N','status_change_requires_review':'S','new_hard_kill':'K','candidate_wrong':'X','candidate_error':'E','process_risk_in_either_arm':'P'}
table('adverse331','Complete adverse union, independently reconstructed: 331 distinct names. Codes are defined in the text. BASE is above CAND; quality direction uses any-limit population.', ['Instance','Fixed 9','Classes B / C','Wall B / C (s)','I / D change','All reasons'],[.25,.05,.12,.19,.14,.15],[[path(r['instance']),'yes' if r['instance'] in cohort else 'no',stack(r['csv']['base_class'],r['csv']['cand_class']),stack(r['base_raw']['wall'],r['cand_raw']['wall']),stack(r['any_limit_quality']['incumbent_change'],r['any_limit_quality']['bound_change']) if r['any_limit_quality'] else '--',', '.join(code[x] for x in r['reasons'])] for r in adverse])
loss=[by[n] for n in metrics['full1609']['raw']['lost']];wall=[r for r in pairs if r['cand_raw']['wall']-r['base_raw']['wall']>5]
for tag,rr,cap in [('losses',loss,'Every lost finish; only blend480 and fo8 meet the finished-arm >55 s borderline rule.'),('wall6',wall,'Every uncapped raw wall increase >5 s. None meets the separate strict >2x AND >5 s protocol conjunction.')]:
 table(tag,cap,['Instance','Classes B / C','Raw wall B / C','Delta (s)','CSV wall B / C','Borderline flip'],[.24,.12,.20,.16,.12,.10],[[path(r['instance']),stack(r['csv']['base_class'],r['csv']['cand_class']),stack(r['base_raw']['wall'],r['cand_raw']['wall']),number(r['cand_raw']['wall']-r['base_raw']['wall']),stack(r['csv']['base_time'],r['csv']['cand_time']),'yes' if r['instance'] in metrics['full1609']['raw']['borderline_flips'] else 'no'] for r in rr])
procs=read(B/'analysis/process-risks.json')
table('process13','Every process-risk tuple, including rc=0 reader failures and all watchdog kills. BASE is above CAND.', ['Instance','Status','rc','Killed','Raw wall (s)','Solver (s)','Nodes'],[.29,.12,.055,.08,.18,.10,.085],[[path(r['instance']),stack(r['base_raw']['status'],r['cand_raw']['status']),stack(r['base_raw']['rc'],r['cand_raw']['rc']),stack(r['base_raw']['killed'],r['cand_raw']['killed']),stack(r['base_raw']['wall'],r['cand_raw']['wall']),stack(r['base_raw']['solver_time'],r['cand_raw']['solver_time']),stack(r['base_raw']['nodes'],r['cand_raw']['nodes'])] for r in procs])
# All 25 original tails, no invented native logs. Export ordinary escaped paragraphs for readable wrapping.
tails=[]
for r in procs:
 for a in ['base','cand']:
  if 'output_tail' not in r[a+'_raw']:continue
  tail=r[a+'_raw']['output_tail'];f=P/'proposed'/D/'tails'/(r['instance']+'-'+a+'.txt');write(f,tail)
  tails.append(r'\paragraph{'+tex(r['instance'])+' '+a.upper()+r'.}'+r'\VerbatimInput[fontsize=\tiny,breaklines=true,breakanywhere=true]{'+str(f.relative_to(P/'proposed/report'))+'}')
write(P/'proposed'/D/'tables/process-tails.tex','\n'.join(tails)+'\n');assert len(tails)==25
# Display both all wrong-class numerical comparisons and documented tolerance triggers.
wrong=read(B/'analysis/wrong-error-investigations.json');wrows=[];detail=[]
for r in wrong:
 n=r['instance'];p=by[n]
 if p['csv']['base_class']=='wrong':
  wrows.append([path(n),number(r['reference']['primalbound']),number(r['reference']['dualbound']),stack(p['base_raw']['objective'],p['cand_raw']['objective']),stack(p['base_raw']['bound'],p['cand_raw']['bound'])])
  for a in ['base','cand']:
   for reason in r['classification_reasons'][a]:
    if isinstance(reason,dict):detail.append([path(n),a,tex(reason['reason']),r'\newline '.join(tex(str(k))+': '+number(v) for k,v in reason.items() if k!='reason')])
table('wrong4','Exact same four wrong names in both arms; objective/bound equality does not resolve these flags.', ['Instance','Reference primal','Reference dual','Objective B / C','Bound B / C'],[.23,.15,.15,.23,.23],wrows)
table('wrong-triggers','Every documented pinned-classifier trigger, using exact reference rows and tolerances. These are classification explanations, not source-defect diagnoses.', ['Instance','Arm','Trigger','Exact values'],[.22,.05,.29,.38],detail)
local=read(B/'analysis/local-qualification-counters.json');base=next(x['metrics'] for x in local['controls'] if x['model']=='waterno2_06');on=local['ordinary_ON'];lp=[]
for k,v in base['LP_calls_iterations'].items():lp.append([tex(k),str(v['calls']),str(v['iterations']),str(on['LP_calls_iterations'][k]['calls']),str(on['LP_calls_iterations'][k]['iterations'])])
table('local-lp',r'Saved local waterno2\_06 node-limited native LP categories only; three BASE/OFF repetitions match. No server LP counters exist.', ['Category','BASE/OFF calls','BASE/OFF iterations','ON calls','ON iterations'],[.29,.16,.20,.14,.16],lp)
table('original5','Byte-for-byte canonical original artifacts; hashes are SHA256.', ['Original','Bytes','SHA256'],[.15,.10,.65],[[path(n),str(v['bytes']),path(v['sha256'])] for n,v in read(B/'preparation/receipt.json')['original_five'].items()])
# Complete prose follows the independently generated observation tables.
intro=r'''\section{SCIP JC04 completed observation: run 41048856763 (unaccepted)}
\label{sec:jc04-completed-unaccepted}

\textbf{UNACCEPTED report proposal, 30 October 2026.} The completed full-set
observation has 798 BASE finishes and 794 CAND finishes, no gains and four
losses. The rounded-CSV all-instance SGM ratio is 1.015159507. The fixed
nine-name cohort has three versus two finishes and ratio 1.075092124.
These are descriptive arithmetic results. Official JC04 DATA review,
ROOT's performance judgment and measurement admission remain pending.
This leaf grants no ON recommendation, code change, experiment or merge.

This dated checkpoint supersedes only the earlier absence of an observed
completed result and the initial in-progress workflow readback. All preceding
proofs, source/cost deferrals, diagnostic limitations, implementation
qualification, dated release and dispatch records retain their original bytes
and historical meaning. The opening UNMEASURED description remains an
admission checkpoint: an observed but unaccepted run does not add a measured
registry entry. Counts remain 22 topics, 43 implementations, 13 ON and 30 OFF.
The complete common-scalar proof is already in this chapter's author leaf;
it is not replaced or inferred from these measurements.

\subsection{Mathematical purpose and exact measured scope}
The implemented pilot adds only necessary global linear consequences of
literal original equalities $v=x^2$, $t=x^3$ with a declared global interval
$a\le x\le b$: $av-t\le0$ and $t-bv\le0$. Their slacks are
$(x-a)x^2$ and $(b-x)x^2$. Such a row can exclude a relaxation point that
satisfies separate scalar relaxations and may reduce subsequent search.
This possible mechanism does not prove a native marginal strength, a cost
saving or a speed result. The pilot implements only these fixed diagonal
rows, not the entire cubic moment hull or reciprocal-star family proved in
the unchanged exposition. Extra original constraints and objective terms stay
with the ordinary solver; no isolated feasible attainer or optimum is claimed.
Upward epigraph slack is not an original graph equality. Exact original
unit-equality proofs can connect renamed carriers, whereas rounded native
aggregation history supplies no graph authority.

The exact SCIP source is \path{8cb2898625bb82136e9276f7037ace461912f7fb},
PR~\href{https://github.com/sergey-gusev94/scip-dev/pull/32}{32}, branch
\path{feat/shared-scalar-cubic-cuts}. BASE and the remote PR holding base are
AB5, \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf},
\path{baseline/corrected-20261028}. The sole CAND option is
\path{separating/sharedscalar/enabled=TRUE}; BASE options are empty.
The registered feature default remains FALSE. The run uses the full 1609,
60 seconds, 24 workers, automatic placement (\path{cpus:null}), 16000 MB
SCIP memory setting, one-second SGM shift, host \path{dantzig.ecn.purdue.edu},
measured harness \path{255831890a6a446257916e8f9e2df039976a9456} and
recorded recipe \path{ec76801e5129}. No fresh BASE was requested.

The source grammar, exact original-variable and unit-alias proof, finite
endpoint restrictions, optimal root LP and empty separation-store checks,
row readback, native efficacy and duplicate checks, transform/reset lifetime,
OFF path and deadline contract remain as in the implementation leaf.
At most one accepted row is attempted per solve, with caps of 20000 original
constraints/variables, 1024 power equalities and unit rows, 256 triples,
64 eligible callbacks/constructed rows, 32 alias vertices and 1000000 work
credits. Zero-endpoint one-column rows are skipped by this two-column pilot.
All ordinary baseline relaxations and enforcement remain enabled. Source
recognition, proof acquisition, row storage/insertion, LP reoptimization and
later search must all be charged to the ordinary solve. Bounded refusal alone
is not a cost or payoff qualification from the measured data.

Discopt still lacks the required genuine Rust-kernel LP primal acquisition
and ownership/cost contract. Its native port remains deferred. The solvers
need not have symmetric implementations or comparisons; the joint discussion
cannot manufacture a Discopt activation, result or recommendation.

\subsection{Observation custody, chronology and authentic BASE reuse}
The workflow completion checkpoint records completed/success, created
2026-10-30T11:32:56Z and updated 2026-10-30T12:12:14Z. These explicit Z
workflow times are UTC. In contrast, \path{run.json} has host-naive
started \path{2026-10-30T07:33:54.341702} and finished
\path{2026-10-30T08:12:10.346187}; the reused BASE measured string is
\path{2026-10-28T20:51:00.895387}. They are not relabeled UTC or used to
invent per-arm boundaries. No workflow was queried, watched or rerun to
prepare this proposal.

BASE is exactly the earlier BASE observation from the fresh corrected-AB5
self-comparison 40779254550, not its CAND arm or an old a767 baseline.
All 1609 original BASE JSONL lines match in sequence byte-for-byte; keyed
objects and all BASE/reference CSV fields match the origin. Its four
published canonical files equal the preserved origin download; its fifth
raw file is also retained. The source, empty options, host, parser, recipe,
instance set, limit, memory, workers, placement and shift match. The reused
measured string equals the origin's naive finished string. The original
fresh self had both AB5 arms built and no reuse descriptor. Repeating the
cached BASE in this run does not add an independent measurement.

Exactly 1609 unique CSV names and 3218 unique raw pairs exhaust the pinned
full set, without duplicate, missing or extra names. Independent arithmetic
checks all 25744 raw/reference-to-CSV fields. Replaying only the pinned
harness report generator on private copies reproduces \path{summary.json},
\path{instances.csv} and \path{report.md} byte-for-byte. This replay calls
no solve, build or source fetch. The independent audit also reconstructs all
331 adverse names and their exact reason sets, all metric populations and
the source archives' 2928 BASE and 2931 CAND Git blob identities.

The five original files are frozen byte-for-byte in
\path{data/scip-shared-scalar-graphs/41048856763/}. Their original first-freeze
record, preparation manifest/receipt, raw run metadata, full workflow log,
protocol, measured harness and current reviewed calculator are retained in
the evidence inventory. The originals are not regenerated to replace their
rounding, labels, gaps or source identifiers. The private independent audit
is author validation, not an independent official DATA vote.
\input{data/scip-shared-scalar-graphs/41048856763/tables/original5}

\subsection{Formulas, fixed filters and complete numerical populations}
Finished means class solved or unverified. For each fixed scope $S$ use
$T_{a,i}$ equal to its serialized CSV wall time when finished and 60 seconds
for every other class. With shift one,
\[
 G_a(S)=\exp\left(\frac{1}{|S|}\sum_{i\in S}\log(1+T_{a,i})\right)-1,
 \qquad R(S)=G_C(S)/G_B(S).
\]
The common-finished view uses the intersection of finished names and their
actual durations. It omits every lost finish; it cannot replace the full
view. Independent raw-wall SGM uses the same class/60-second rule with
unrounded wall durations. Nonfinished wrong/error wall costs and uncapped
limit overruns are concealed by that SGM penalty and are shown separately.

The three fixed scopes are full1609, the pre-outcome nine water names, and
the individual local target waterno2\_06. The full set is primary. The nine
are exactly waterno2\_01, 02, 03, 04, 06, 09, 12, 18 and 24; their original
suffix mapping removes only the declared .nl suffix. They are structural
expectations, not an outcome-selected affected subset, an activation census
or exclusive reach. For example the earlier source count of 312 triples for
waterno2\_24 exceeds the pilot's 256-triple cap; membership in this family
cannot guarantee admission. The fixed outside-nine complement has 1600
names and 325 adverse names, so side effects outside the expected family
remain visible. No unaffected or inactive claim is inferred there.

The reviewed calculator is frozen from report 9b332a9, unchanged at the
current publication. It was replayed for all three scopes using AB5 self
40779254550, without historical-profile overrides. Its full source, README,
original commands/outputs and private replay commands/outputs are preserved.
Full uses the pinned full.txt; nine uses prospective9.txt with
\path{--summarize-affected}; the individual target omits that flag. No filter
uses measured improvement. The explicit original and private command arrays
allow replay into a new empty directory without writing the sealed inputs.

\input{data/scip-shared-scalar-graphs/41048856763/tables/summary}
Full classes are solved 798/794, unverified 0/0, limit 800/804, wrong 4/4
and error 7/7. Both-finished CSV SGM is 2.110560070/2.197664182 seconds
for 794 names; its raw ratio is 1.041080071. In the nine, two are commonly
finished with CSV SGM 2.823990063/3.769444412 and raw ratio 1.334599363.
The target has zero finishes in both arms; its forced SGM entries are 60/60
and the common-finished statistic is missing, not zero.

The prior matched self has 798/798 finishes, no flips, full CSV ratio
1.000224477, and nine-name ratio 0.998835155 with three/three finishes.
These describe that earlier side-by-side experiment. They are not confidence
intervals or fresh between-run variation estimates. The dev/full corpus has
already been seen during development and is not held out. Each new CAND arm
is observed once. Shared hardware, timing, scheduling and search can affect
results; this observation does not attribute a difference to any one cause.

\subsection{Every fixed water-family member and the local target}
\input{data/scip-shared-scalar-graphs/41048856763/tables/prospective9-cost}
\input{data/scip-shared-scalar-graphs/41048856763/tables/prospective9-values}
Waterno2\_01 is solved with less observed wall time (1.37 to 1.12 CSV
seconds) and fewer nodes (11 to 1); waterno2\_02 remains solved but takes
5.17 to 9.73 CSV seconds with 113 to 67 nodes. These favorable/adverse fields
coexist; node count alone cannot establish LP or feature work.
Waterno2\_03 is a lost finish at raw 49.425361609 to 60.105014497 seconds,
9249 to 9302 nodes and candidate gap about 0.147752. Its BASE time is below
55 seconds, so this loss is not borderline.

Waterno2\_06 is limited in both arms. Its incumbent changes from
292.723592554314 to 315.152247464024 and bound from 61.998990232563 to
61.4654304697095; both directions are adverse under the minimization
contract. Raw final gap changes from 0.788199544521 to 0.804965914207.
Its identical 60-second SGM entries do not establish equal final quality,
LP strength, activation or speed. Water09 and water18 have better bounds
and worse incumbents, water12 improves both, water04 has a worse bound with
a tolerance-equivalent incumbent, and water24 is unchanged in quality.
The all-pair records preserve each field and each rounded/raw gap distinction.
All server LP-call/iteration and feature acceptance/refusal counters are
absent, including every water model. No local activation is transferred to
these records.

\subsection{All finish losses, uncapped costs and process risks}
There are no gained finishes. All four losses are retained, including three
outside the fixed nine. Only blend480 and fo8 have a finished-arm time
strictly above 55 seconds; the two other losses remain clear under that
labeling rule. Ex8\_4\_5 has candidate gap 0.0 under the harness tolerance
but remains status time\_limit and class limit. A numerical zero gap does
not rewrite a status or establish a completed proof. The causes of these
losses remain unknown; missing counters preclude a feature-specific diagnosis.
\input{data/scip-shared-scalar-graphs/41048856763/tables/losses}
The strict protocol slowdown rule is $C>2B$ \emph{and} $C-B>5$ seconds,
over every result class. Exact decimal fractions find zero such names in
both raw and CSV arithmetic, without rounding-only discrepancies. Six
uncapped raw wall increases exceed five seconds regardless of the ratio.
They include a wrong-class case and several overruns hidden by the 60-second
SGM penalty. They are not dismissed because the strict conjunction is empty.
\input{data/scip-shared-scalar-graphs/41048856763/tables/wall6}
The measured harness sets SCIP limits/time=60, limits/memory=16000,
lp/threads=1 and parallel/maxnthreads=1, plus the exact candidate option.
It runs the ordinary read/optimize/quit route and constrains external thread
variables. The process watchdog is $1.5(60)+30=120$ seconds; observed wall
can slightly exceed that threshold under scheduling. This memory parameter
is not measured RSS or proof of an OS memory cap. No RSS data exist.

There are five BASE kills and six CAND kills. The five common names are
acopf\_case13659pegase\_qcqp, arki0018, parabol\_p,
radar-3000-10-a-8\_lat\_7 and saa\_2. The new kill is
acopf\_caseactivsg25k\_qcqp: BASE status time\_limit, rc=0, killed=false,
wall 118.159456667, solver time 115.31 and nodes 0; CAND has missing status,
rc=-9, killed=true, wall 120.145491443 and missing solver time/nodes.
Objective and bound are missing in both. This is the only newly missing
numeric-field transition. No watchdog tuple is a successful solve.
\input{data/scip-shared-scalar-graphs/41048856763/tables/process13}
Every one of the 13 process-risk names and all 25 available original output
tails is retained below and in raw arrays. They are truncated native output
(up to 3000 characters), not full per-instance logs. Missing tails are not
filled. The complete raw status transitions are 12 null/null, six
infeasible/infeasible, 792 optimal/optimal, four optimal/time\_limit,
one time\_limit/null and 794 time\_limit/time\_limit.

Status is missing 12/13 times; objective 178/178, bound 71/71,
nodes 12/13 and solver time 12/13. The 3218-record missing-field inventory
explicitly marks load time, LP calls/iterations and feature counters ABSENT,
without substituting zero. The three node increases are polygon100 1/2,
waterno2\_03 9249/9302 and waterno2\_12 251/268. Full cost/status arrays
and the complete 1609-name table preserve decreases as well as increases.

\subsection{Wrong/error identities, tolerance and unresolved correctness}
Equal counts alone cannot establish absence of a new wrong name. The exact
sets are equal in both arms: emfl050\_5\_5, ex7\_3\_5,
hybriddynamic\_fixedcc and hybriddynamic\_varcc. The independent set
difference for CAND-only wrong names is empty. Their objectives and bounds
also match exactly between arms; this establishes inheritance of labels,
not global solver correctness, a resolved reference issue or lack of any
unobserved source bug.
\input{data/scip-shared-scalar-graphs/41048856763/tables/wrong4}
\input{data/scip-shared-scalar-graphs/41048856763/tables/wrong-triggers}
The pinned tolerance is $\tau(v)=10^{-6}+10^{-4}\max(1,|v|)$.
For emfl050\_5\_5, the bound exceeds the reference primal by
0.0019451690373, beyond 0.001892165289; its optimal objective triggers the
same primal check. The reference dual also exceeds its reference primal,
an authentic reference inconsistency retained without correction. For the
other three, the reported objective improves past the reference dual by
0.00068884874273, 0.00025090992875 and 0.00053978128185 respectively,
exceeding the corresponding tolerances. These explain the classifier's
flags; they do not diagnose a specific production defect or waive the flags.
The historical baseline investigations remain immutable published context.
AB5's accepted self 40779254550 already retained four wrong labels and seven
errors in each arm. Its finite local qualification also retained three LP
errors and one timeout; it did not establish 62 passing native cases.
Baseline DATA acceptance and freeze are source-bound prior decisions, not
global correctness certification or a waiver of current adverse evidence.
The complete repair/qualification/self exposition is preserved by immutable
references in \path{provenance/baseline-context.json.gz}; the original native
logs, historical self observations and classification limitations remain
available under that same published report commit.

The exact seven error names also match: ann\_compressor\_tanh,
ann\_cumene\_tanh, ann\_fermentation\_tanh, ann\_peaks\_tanh,
batchs201210m, fuzzy and wastewater12m2. The four ann tails document an
unsupported tanh reader expression and fuzzy an unsupported vararg expression;
all five return rc=0 without final status and remain class error.
Batchs201210m and wastewater12m2 have LP solver error -6 tails and rc=255,
without final status. Those logged causes are retained; deeper numerical
causes of the LP errors remain unknown. No label is changed to noise,
correctness or a resolved solver limitation. New-error set difference is
empty, but correctness gate acceptance is still a ROOT/DATA task.

\subsection{Quality: objective sense, signs, missing values and all directions}
Both-limit statistics use exactly the 800 names limited in both arms,
including 757 with a finite reference feasible value. There are 633
incumbents in each arm. The broader any-limit table contains 804 names and
includes every lost finish. Neither denominator includes wrong/error rows.
Objective sense is normalized to minimization for direction comparisons:
lower incumbent and higher bound are better, reversed for maximization.
A finite value beats missing; missing in both is a distinct category.
Direction uses $\tau(\mathrm{BASE})$ with no extra materiality threshold.

For finite $a,b$, gap is zero if $|a-b|\le\tau(b)$; otherwise it is one
if their signs differ, and $|a-b|/\max(|a|,|b|)$ otherwise. A missing
argument gives one. The tolerance branch handles zero and near-zero values
before division. Final gap compares incumbent to bound. Both primal and dual
reference gaps compare against the reference \emph{feasible primal} value,
exactly as the measured harness does; the latter is not distance to reference
dual. An incumbent better than a nonoptimal reference may still have a
positive gap. CSV prints six-decimal gaps only for limit classes; objectives,
bounds and nodes retain raw values. Separate per-row records retain raw gaps,
CSV gaps, reference primal/dual and both reference-gap calculations.
\input{data/scip-shared-scalar-graphs/41048856763/tables/paired-summary}
For full paired limits, incumbent improves on one and worsens on 35;
bound improves on four and worsens on 287. The broader any-limit population
has 290 worse bounds, adding three lost-finish bounds. Every favorable and
adverse direction appears in the 804-row table; the 331-row union is not
substituted for this comparison. Supplemental own-arm final-limit averages
in the intake use 800 versus 804 populations and a separately labeled
finite-reference-dual comparison; they are not substituted for paired metrics.

The explicit boundary array contains 1032 distinct names with at least one
tag. Tags overlap: 264 maximization names; four class changes; missing
incumbents 178 per arm; negative objective/bound/reference values 580 per
arm; a value of absolute size at most $10^{-6}$ in 183/184 names; infinite
reference values in eight per arm; opposite-sign final gaps in 45/46 limit
names; and tolerance-zero final gaps in 33/34 limit names. The array stores
actual records and reference strings, not only a formula or compact count.
The threshold $10^{-6}$ defines this audit's near-zero tag only; it does not
change the measured tolerance. Infinity reference strings and missing solver
numbers remain distinct. The SCIP parser maps nonfinite and absolute values
at least $10^{20}$ to missing and can recover objective/bound from the last
complete progress line when final status is absent. This cannot create LP
statistics or a completed status. All numerical cases remain in full tables
and canonical raw data, including negative and no-incumbent rows.

\subsection{Exhaustive adverse inventory and favorable context}
The independently reconstructed adverse union has 331 distinct names; reasons
overlap. L denotes a lost finish (4), W uncapped added wall >5 s (6),
I worse any-limit incumbent (35), D worse any-limit bound (290), N node
increase (3), S raw status change (5), K new kill (1), X candidate wrong (4),
E candidate error (7), and P a process risk in either arm (13).
A process risk means nonzero rc, killed, or null/error status in either arm.
There is no extra protocol-slowdown name; the strict conjunction is empty.
The union is a review inventory, not a structural activation cohort or
performance decision. Its exact reason arrays and original objects are
retained. The favorable observation array has 268 names with any raw wall
decrease or any-limit better incumbent/bound. A tiny wall decrease alone
is merely an observation. Complete timing/quality tables retain both sides
of every comparison, with no selective removal of favorable or adverse data.
\input{data/scip-shared-scalar-graphs/41048856763/tables/adverse331}

\subsection{Local qualification and server attribution limits}
Earlier local controls retain 12 observations, three immutable BASE and
three final OFF repeats for each of waterno2\_06 and nuclearva. Status,
nodes, primal/dual and all seven native LP categories match within each
model, under one-node limits and nonbinding solver/external ceilings.
They are saved qualification records, not fresh server runs. The accepted
local target row is
$-\operatorname{binary64}(0.8)t_{x96}+t_{x942}\le0$, with zero constant,
global flags and exact stored bytes checked at acceptance and LP application.
The binary64 coefficient is not decimal $4/5$. Local counters record
accepted=1, applied=1, source\_triples=78, renamed=54, points=1,
nonviolated=49, weak=5, rows=1, workleft=961878 (38122 credits used).
Credits are not instructions, elapsed time or an end-to-end cost bound.

The adverse local ON incumbent remains 432.587959509805 while its dual is
23.8305262499699 versus BASE/OFF 23.9707035075580. Local ON dual LP
work is 56 calls/17973 iterations versus 54/17962; other categories are
preserved below. This is a node-limited floating observation, with unknown
cause, not a theorem that the cut weakens the root relaxation. It supplies
no causal explanation of the completed target's worse final quality.
\input{data/scip-shared-scalar-graphs/41048856763/tables/local-lp}
The qualified local build recompiles changed units and reuses 434 AB5
objects under authenticated configuration/library identities. It is not a
fresh full rebuild or transitive runtime attestation. Exact source/test
objects, build commands, logs, controls, failed attempts and source-review
receipts remain bound. Two final whole-source reviews apply to this exact
head and content manifest, not to completed-result DATA. Both identities
are inherited session gpt-6.1-sol, without provider-signed runtime attestation.
The pre-dispatch ROOT audit is a third distinct source/profile audit, also
not a result vote. The rejected source and earlier review findings remain
unchanged and available by exact copy or immutable published reference.

The captured full workflow log contains option and recipe strings but no
native LP statistics, feature counters, SCIP Status or per-instance out.txt
content. Every raw server record lacks feature activation/refusal/row and
LP-call/iteration fields. Thus this experiment establishes no native server
activation census, exclusive reach, final-root persistence, feature-specific
strength effect or cost attribution. Source intent and a local accepted row
cannot supply those missing observations.

The recorded server recipe is ec76801e5129 for both cached-origin and current
CAND. The preserved local conda-lock context reconstructs 3f62bdc1da4b,
which does not match. Local lock bytes are retained as context, never used
to claim server reproduction. Saved recipe scripts name SoPlex v8.1.0,
PaPILO v3.0.2, Release SCIP with Ipopt/PaPILO, SoPlex LP, TPI none,
and ZIMPL/GMP/MPFR/readline disabled. Actual server lock, build.log,
executable and complete runtime dependency closure are unavailable. This
limits reproducibility; source/record/profile consistency does not close it.
No remote build or needless solver rerun was performed to fill the gap.

\subsection{Arithmetic default, unresolved questions and next ROOT gates}
The protocol's numerical ON predicates fail: full net finishes are -4,
full ratio exceeds 1.01 and fixed-nine ratio exceeds 0.98. Even if two
borderline losses are separated, two nonborderline losses remain. Conditional
on a separate accepted correctness gate, the numerical default is therefore
OFF \emph{arithmetically only}. This is not DATA acceptance, ROOT judgment,
a performance recommendation or an authorized registry/admission change.
Unknown loss causes separately block an ON conclusion under the protocol.
No claim of global correctness or new-wrong absence beyond the exact observed
label sets follows from matching counts or the previous source reviews.

Supported diagnostic questions are narrow: whether any row was accepted in
the actual lost/target server solves; how much recognition and post-insertion
LP work occurred; and where the new watchdog instance stopped. They require
server native output/counters that were not artifacted. If ROOT later obtains
existing output, it should retain exact instance/arm/source/profile identities
and both favorable and adverse cases. No outcome-selected fix, causal theory,
rerun, code variant or additional experiment is released by this proposal.

ROOT must inspect this complete unaccepted report, apply only the explicit
additive files, build/read back the actual combined report and obtain two
fresh whole-actual-report integration reviews. Publication and subsequent
two fresh official JC04 DATA reviews/judgment remain ROOT-controlled gates.
No official reviewer is authorized by this proposal. The independent IM02
DATA process was not consulted. All original theory, native diagnosis,
source qualification, historical reviews and failed attempts remain in
place with their original identities. Matrix, ledger, tags, baselines,
source-history/tranche pins, source defaults and accepted counts are untouched.

\subsection{Evidence inventory, exact identities and application boundary}
The canonical five originals are followed by a complete member-by-member
\path{provenance/evidence-coverage.json}: all 372 sealed benchmark members
have a disposition. It copies 352 evidence files and five canonical originals,
deduplicates five byte-identical saved replay files, and retains ten local
executable/object files as external runtime identities. All raw failure
data, production/test source, native logs, controls, review/correction history,
preparation tools/logs and original manifest/ready/packet/review identities
are retained. The full 1609 corpus/build environment stays external with
explicit names/sizes/hashes; nine existing fixtures and both solver-source
archives are copied. No missing intermediate source is invented.
The individual \path{provenance/transitive-original-bindings.json} crosswalk
also resolves every one of the original 3902 ROOT preflight inputs and 316
upstream preservation entries. Each maps to an exact copy, a verified
immutable published object (with reversible gzip when applicable), or an
archived exact source-tree member. Unmatched but available original
antecedents are copied by content hash. These two identity sets have no
unresolved copy omission. This does not fill the already missing historical
uncommitted separator version or the absent actual server runtime closure.

The compressed \path{provenance/published-antecedents.json.gz} contains 4019
verified immutable publication references for the theory/implementation,
native-diagnostic packets, complete retained reviews/corrections and actual
report gate chains at report commit
\path{3dbdf186668e3c7b9817c269116f9a3c5b1e0b79}.
The full published Git tree and exact object identities support transitive
lookup without copying all data/runtime bytes. Original preparation manifest
SHA256 is \path{49acb3c19eab28ec69d83ed56436f860471904b9c5811e4cfac574e5176cee0f};
its receipt is \path{baa65b4cfb104eb849441b317fafda4150a9c3f659c0c07f0b708730b55fb3db}.
The actual report release gate is
\path{ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598},
with both original PASS review chains copied and bound separately.
Those PASS reviews predate this new result leaf and do not review it.

ROOT's private application manifest names every new destination and the sole
existing owner edit. The entire published shared-scalar-graphs wrapper is an
exact byte prefix; only the appended include introduces this full result
leaf and its generated table inputs. Both original author leaves remain
unchanged. The 476 preexisting dirty/untracked worktree paths are separately
hashed and protected; no directory overwrite or staging is performed.
Private report/build/readback/ready seals explicitly list their self-excluded
control paths to avoid circular self-hashes. The standalone build proves
only this component's preparation; actual shared-report integration is not
reviewed and accepted DATA remain false.

\subsection{Every any-limit comparison}
\input{data/scip-shared-scalar-graphs/41048856763/tables/all804-quality}
\subsection{Every original process output tail}
\input{data/scip-shared-scalar-graphs/41048856763/tables/process-tails}
\subsection{Full 1609 status, cost and numerical tables}
The following complete tables include all classes, every favorable wall
observation, negative/signed bounds, missing incumbents and numerical corner
cases. BASE is above CAND. Exact reference strings and every raw object,
including original rc/killed/status/tails and conditional raw/CSV gaps,
are also in the canonical originals and explicit per-pair arrays. A missing
gap for a non-limit class is not zero. These full tables are supporting
observations, not an outcome-selected proof of activation.
\input{data/scip-shared-scalar-graphs/41048856763/tables/all1609-cost}
\input{data/scip-shared-scalar-graphs/41048856763/tables/all1609-values}
'''
write(P/'proposed'/LEAF,intro)
append=r'''

% Append-only completed observation checkpoint; all earlier bytes remain exact.
\begingroup
\input{results/scip-jc04-41048856763}
\endgroup
'''
write(P/'owner-append.tex',append);write(P/'proposed'/OWNER,git(PUB,OWNER)+append.encode())
# Include the immutable author proof/implementation unchanged for standalone contextual readback.
for rel in ['report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/evidence/scip-jc04-implementation.tex']:write(P/'standalone-context'/rel,git(PUB,rel))
write(P/'report-component.tex',r'''\documentclass[10pt,a4paper]{report}
\usepackage[margin=17mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,booktabs,longtable,array,seqsplit,xurl,fvextra}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{3em}
\makeatletter
% Explicit external-label placeholder for unchanged historical wrapper only.
% This is not an actual report label or proposed report source.
\newlabel{ch:development-status}{{[external published status]}{[external]}{Published development status}{external-status}{}}
\makeatother
\begin{document}
\hypertarget{external-status}{}
\chapter*{Standalone JC04 unaccepted observation proposal}
This standalone component includes the unchanged historical owning chapter
and its author proof/implementation, followed by the new complete result leaf.
The bracketed external status reference denotes the existing published report
chapter; it is not a new or fabricated actual-report page reference.
Actual shared-report integration and official DATA acceptance remain pending.
\tableofcontents
\input{chapters/shared-scalar-graphs}
\end{document}
''')
print(json.dumps({'leaf':LEAF,'tables':len(list((P/'proposed'/D/'tables').glob('*.tex'))),'canonical_pairs':len(pairs),'all_adverse':len(adverse),'process_tails':len(tails),'wrapper_exact_prefix':(P/'proposed'/OWNER).read_bytes().startswith(git(PUB,OWNER))}))
