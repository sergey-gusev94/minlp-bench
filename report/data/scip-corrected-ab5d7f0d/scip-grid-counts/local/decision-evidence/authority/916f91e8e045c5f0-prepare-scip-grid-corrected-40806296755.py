"""External AB5 grid report, transcribed from accepted saved records."""
from pathlib import Path
import datetime
import hashlib
import json
import math
import re

C=Path('/home/sgusev/work/minlp-campaign');P=C/'scip-grid-counts/scip-corrected-ab5d7f0d';R=P/'root-metrics-40806296755';AR=P/'decision-investigation/40806296755/author-audit'
JD=C/'campaign-adjudication/scip-grid-counts-scip-corrected-ab5d7f0d-40806296755'
OUT=C/'scip-baseline-transition/report-preparation/scip-grid-corrected-40806296755';OUT.mkdir(parents=True,exist_ok=True)
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';JFILE=P/'decision-delegated-final-40806296755-v1.json'
M=json.loads(MFILE.read_text());Q=json.loads(QFILE.read_text());J=json.loads(JFILE.read_text());A=json.loads((AR/'audit-data.json').read_text())
WARNFILE=AR/'retained-warning-reconciliation-v1.json';WARN=json.loads(WARNFILE.read_text())
SELF_FILE=C/'baseline-transition-20261028/scip-corrected-self-40779254550/root-metrics/root-metrics-prejudgment-v1.json';SELF=json.loads(SELF_FILE.read_text())
PREFIX='data/scip-corrected-ab5d7f0d/scip-grid-counts/local/decision-evidence/'

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fmt(v,n=10):
    if v is None or v=='':return '---'
    f=float(v)
    if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
    return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
    h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
    return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'
     +r'\caption{'+caption+r'}\label{tab:scip-grid-ab5-408062-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h
     +'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')

assert J['accepted_recommendation']=='on' and J['numerical_default']=='on' and not J['explicit_default_override']
assert J['full']==M['full'] and J['prospective_cohort']==M['prospective_cohort'] and J['paired_limit_quality']==Q['summary']
assert len(J['all_original_cohort_rows'])==6 and len(M['finished_flips'])==4
assert len(Q['all_worse_incumbents'])==3 and len(Q['all_weaker_bounds'])==67 and len(Q['all_adverse_rows'])==68
assert not any(r['in_original_cohort'] for r in Q['all_adverse_rows'])
noise=M['current_AB5_self_noise'];full=M['full'];cohort=M['prospective_cohort']['metrics']
summary=[('Feature full',full),('Feature original 6',cohort),('AB5 self full',noise['full']),('AB5 self same 6',noise['original6'])]
(OUT/'summary.tex').write_text(table(
 'Official rounded-CSV feature and frozen AB5 self-reference scores. Full and six-case scopes remain separate. The cohort common-finished ratio describes the two smaller cliques. Self cohort ratios use these exact six frozen rows, separately from full self. Views share observations and are not independent repetitions.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in summary]))

cohort_rows=[]
for r in J['all_original_cohort_rows']:
    assert r['cand_objective']==r['cand_bound']
    cohort_rows.append([path(r['instance']),r['base_class'],r['cand_class'],r['base_time'],r['cand_time'],fmt(r['base_nodes']),fmt(r['cand_nodes']),fmt(r['cand_objective'])])
(OUT/'cohort.tex').write_text(table(
 'All six unchanged prospectively declared cases, shown once. Times are rounded CSV walls. Every candidate reports optimal, zero nodes and equal objective/bound. Four rows are clear gains; clique-20 and clique-30 are common finishes. Membership includes fallback possibilities and does not measure activation or copied-instance activity.',
 'cohort',r'@{}p{0.26\textwidth}llrrrrr@{}','Instance & BASE & CAND & BASE & CAND & BASE & CAND & CAND obj.=bound',cohort_rows,
 r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Time (s)} & \multicolumn{2}{c}{Nodes} &'))

gain_rows=[];gain_values=[]
for r in M['finished_flips']:
    b=r['raw']['base'];c=r['raw']['cand'];ref=r['reference']
    gain_rows.append([path(r['instance']),fmt(b['wall'],11),fmt(c['wall'],11),fmt(b['nodes']),fmt(c['nodes']),fmt(ref['primalbound'])])
    for arm,label in [('base','BASE'),('cand','CAND')]:
        x=r['raw'][arm]
        gain_values.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else '',fmt(ref['dualbound']) if arm=='base' else ''])
(OUT/'gains.tex').write_text(table(
 'All four clear gains, within the original six-case cohort. Every BASE is limited and every candidate is optimal below 55 seconds with zero nodes. These actual uncapped walls remain distinct from rounded CSV scoring times.',
 'gains',r'@{}p{0.29\textwidth}rrrrr@{}','Instance & BASE (s) & CAND (s) & BASE nodes & CAND nodes & Ref. primal',gain_rows))
(OUT/'gain-values.tex').write_text(table(
 'Both native status/scalar tuples and saved original-sense references for all four gains. Each pair is BASE followed by CAND. Accepted scalar/reference records do not reconstruct unpreserved final original assignments.',
 'gain-values',r'@{}p{0.25\textwidth}p{0.17\textwidth}rrrr@{}','Instance (sense) & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual',gain_values))

entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
    for r in Q[key]:
        canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense']
        entries.append({'instance':r['instance'],'in_original6':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,
         'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],
         'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
(OUT/'quality.tex').write_text(table(
 r'All 70 directional entries across 68 adverse paired-limit cases: three worse incumbents and 67 weaker bounds, overlapping on autocorr\_bern35-09 and pb351555. All are outside the original six; every candidate cohort case finished. Senses come directly from canonical rows. Reference is the feasible primal value; normalized gaps are shown where known. Exact records retain both reference bounds, finite/missing flags and process fields.',
 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
qs=Q['summary']
(OUT/'quality-summary.tex').write_text(table(
 'Saved full paired-limit summary. All 796 pairs are outside the original six because every cohort candidate finished. All three gap means improve slightly. These mixed aggregate changes do not remove the individual adverse rows.',
 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & CAND',
 [[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Paired limits',qs['instances'],qs['instances']),('Known references',qs['with_reference'],qs['with_reference']),('Incumbents',*qs['incumbents']),('Mean final gap',*qs['final_gap']),('Mean primal gap',*qs['primal_gap']),('Mean dual gap',*qs['dual_gap'])]]))

wrong_rows=[];error_rows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
    ref=r['reference'];iswrong=r['base']['class']=='wrong'
    for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','CAND')]:
        x=r[arm]
        (wrong_rows if iswrong else error_rows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,
         fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table(
 'All four inherited wrong flags in accepted frozen AB5 self BASE and both current arms. Each is minimization, optimal, nonkilled, return zero and objective equal to bound. Each current tuple is checked individually against the accepted self. Values remain flagged under the recorded reference/tolerance checker; no new original-point certificate is supplied.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrong_rows))
(OUT/'error-canaries.tex').write_text(table(
 'All seven inherited errors in accepted frozen AB5 self BASE and both current arms. Each is minimization, nonkilled and has missing parsed native status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors retain return 255 and parsed scalars. A dash is missing data.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',error_rows))
(OUT/'warnings.tex').write_text(table(
 "All seven retained startup initial-candidate warning frames. Each includes the further literal line ``all 1 solutions given by solution candidate storage are infeasible''. Listed lines match the accepted frozen self arms shown. These reject initial candidates before presolving; they do not publish final infeasible incumbents or infeasibility certificates.",
 'warnings',r'@{}p{0.27\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',
 [[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_retained_lines'][0],'/'.join(r['matching_accepted_self_arms'])] for r in WARN['frames']]))
cost=M['uncapped_all_class_raw_walls']['all_increases_over5s'][0];b=cost['raw']['base'];c=cost['raw']['cand']
(OUT/'actual-cost.tex').write_text(table(
 r'The sole actual wall increase above five seconds, outside the original six on acopf\_caseactivsg70k\_qcqp. Normal BASE native-limit return becomes a known CAND watchdog kill. The extra 51.926739748 seconds is retained despite ratio 1.760289108 below two. Accepted self-CAND kill context supplies no cause or marginal-cost exemption.',
 'cost',r'@{}p{0.43\textwidth}rr@{}','Field & Current BASE & Grid CAND',
 [['Wall (s)',fmt(b['wall'],13),fmt(c['wall'],13)],['Native status',path(b['status']) if b['status'] else '---',path(c['status']) if c['status'] else '---'],['Return code',fmt(b['rc']),fmt(c['rc'])],['Killed',str(b['killed']).lower(),str(c['killed']).lower()],['Nodes',fmt(b['nodes']),fmt(c['nodes'])],['Incumbent',fmt(b['objective']),fmt(c['objective'])],['Bound',fmt(b['bound']),fmt(c['bound'])],['Parsed solver time (s)',fmt(b['solver_time']),fmt(c['solver_time'])]]))

results=r'''\subsection{Current corrected-source grid-count recommendation}

\textbf{Recommend ON, agreeing with the numerical default.} Canonical
delegated judgment \texttt{8c835094}, accepted packet \texttt{6f4b7a2d}
and independent review \texttt{ffe9} bind this recommendation to
run \texttt{40806296755} in the corrected AB5 epoch. The measured branch
default remains off and PR 1 remains open and unmerged. Earlier a767/39f
measurements and advice, the unmeasured 10b/820 package and rejected
source-820 baseline comparison remain history. They supply no current
BASE, current noise or replacement source evidence.

Candidate \path{0864c85f396ca42fe2b18ee7e169f6e145972d1f} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/gridcounts/enabled=TRUE} and empty BASE options.
Harness \path{25583189} measures all 1609 cases, 60 seconds, 24 workers,
automatic placement and 16000\,MB with recipe \path{ec76801e5129}.
The recorded window is \path{2026-10-28T23:43:39.918778} to
\path{2026-10-29T00:21:30.636004}. These are naive metadata strings,
without timezone conversion, overlap, occupancy or cause inference.
CPU null requests automatic placement, not measured affinity or isolation.

All 1609 BASE objects and lines and 16090 BASE/reference CSV fields match
the accepted own BASE from frozen AB5 self \texttt{40779254550}.
Reuse retains its exact naive measured string
\path{2026-10-28T20:51:00.895387}; no fresh BASE is measured here.
Identity receipt \texttt{bae87371}, actual freeze \texttt{aefbdd9f}
and acknowledgement \texttt{cf7d1adb} retain separate roles. Historical
self \texttt{40077599340}, old origin \texttt{40616061160} and other
a767/820 observations provide no current comparison or noise bridge.

\subsection{Full results, all six cohort rows and current self-reference}

The original prospective cohort remains exactly six names with unchanged
structural membership and current source binding. It includes refusals,
not a result-selected positive subset or activation list. All 1609 cases
remain primary. The reviewed main-instance policy uses a private copied
marker and public sub-SCIP depth guard to decline documented copy routes
before model recognition and buffer allocation. Those bounded source and
local contracts do not establish arbitrary external-clone provenance,
measure copied activity or quantify all registration and dispatch costs.
They exempt no full-set timing, quality, process or correctness change.
The current independent source receipt is v2 \texttt{ba7fc251}.

\input{INCLUDE_PREFIXsummary}

Verified finishes rise $798\to802$, with no unverified cases. Limits
change $800\to796$; four wrong flags and seven errors remain in each arm.
All four finish gains are clear and within the original six:
\path{graphpart_clique-40} through \path{graphpart_clique-70}.
No finish is lost or borderline. Official full shifted time improves
$13.0399475042\to12.8865083422$ seconds, ratio $0.9882331457214832$.
The 798 common finishes also improve slightly, $2.1550644117\to2.1491862793$
seconds, ratio $0.9972724098520025$.

Official scores use rounded CSV walls for finished results, 60 seconds
for unfinished results, and a one-second shift removed before division.
Precise-wall summary arithmetic remains separate. The original six rise
from two to six finishes, with limits $4\to0$ and shifted time
$24.2165130817\to0.0529499555$ seconds, ratio $0.002186522697248209$.
The two common finishes have shifted time $3.3091878585\to0.03$ seconds,
ratio $0.009065668460851363$.

The matching six frozen AB5 self rows remain two finishes, with ratios
$0.9973617591660766$ and common-two $0.9901273105942179$.
Full-self ratios $1.0002244773630575$ and $1.000615502819398$ are
separate and do not replace the same-six calibration. These observed
references are not a distribution, confidence interval, independent
repeated sample or unique-cause estimate.

\input{INCLUDE_PREFIXcohort}

All six rows are shown once. Every candidate reports optimal, zero nodes
and equal objective and bound: respectively $147,495,1183,2312,3990,6348$.
These outputs do not supply complete presolver or copied-work telemetry.
The already solved clique-20 changes $0.87\to0.03$ rounded seconds and
$111\to0$ nodes; clique-30 changes $8.93\to0.03$ seconds and $384\to0$
nodes. Their common-two improvement accompanies the four new finishes.

\subsection{All four gains and accepted mechanism}

\input{INCLUDE_PREFIXgains}
\input{INCLUDE_PREFIXgain-values}

For an admitted complete ordered-grid assignment clique, a group's
pair-distance lower bound depends on its count. Disjoint consecutive
blocks attain the group bounds together. Nondecreasing marginal costs
give an exact count allocation. Original/current source binding and full
point validation then authorize choosing and fixing one verified global
optimum. This does not assert that each selected assignment bit is forced
in every optimum. Existing exact-head source/math reviews, same-mode
qualification, selected native activation and disabled checks support
that mechanism within their recorded limits; none is replayed here.
Zero-node outcomes are consistent with the intended count reduction,
without identifying every runtime route.

The four clear target gains and substantial reductions on both already
solved cohort cases support the accepted ON recommendation. Full and
common-full scores remain primary alongside the deficits below. Outside
the six, finishes stay $796\to796$ but the shifted-time ratio is
$1.0009235994493841$, with common-796 ratio $1.0025306732764623$.
That slower outside-cohort observation is retained without cause or
zero-cost inference.

\subsection{Actual watchdog cost and retained self context}

The precise uncapped scan covers every class. No pair satisfies both
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
The sole increase above five seconds is outside the original six:

\input{INCLUDE_PREFIXactual-cost}

\path{acopf_caseactivsg70k_qcqp} changes from normal BASE
\path{time_limit} at $68.2986763950903$ seconds to a watchdog kill at
$120.22541614319198$ seconds. The extra $51.92673974810168$ seconds,
ratio $1.7602891079135828$, is a real elapsed and process deficit.
BASE has zero nodes; CAND lacks parsed final status, nodes and scalars.
Accepted self CAND already kills this model at $120.24788447911851$
seconds, while its BASE is the normal record reused here. That same-source
context does not identify cause, measure marginal grid cost, establish
zero overhead, replace BASE or erase the current deficit.

BASE has 1602 normal zero returns, two return-255 errors and five
return-code-$-9$ kills. CAND has 1601 zero returns, two return-255 errors
and six kills. Both classes on the cost row remain limited; a watchdog
exit is not normal completion. All current kill identities are known
from self, without any process or cost exemption.

\subsection{Quality tradeoffs and every adverse case}

There are 796 paired limits, 753 with known feasible references, all
outside the original six because every candidate cohort case finishes.
Parsed incumbents remain 629: four better, three worse, 622 same and
167 absent in both. Bounds have 56 better, 67 worse, 613 same and 60
absent in both. No parsed incumbent or finite bound appears or disappears.

\input{INCLUDE_PREFIXquality-summary}

All three aggregate gap means improve slightly. Final gap changes
$0.646160417070377\to0.6460608978340067$, primal distance
$0.32607453087168264\to0.32599520120997355$ and dual distance
$0.5096624834798004\to0.5095949751788907$.
Those means do not erase any individual deficit. Three worse incumbents
and 67 weaker bounds overlap on \path{autocorr_bern35-09} and
\path{pb351555}: 70 directional entries across 68 cases, all outside
six and all retained.

\input{INCLUDE_PREFIXquality}

All three worse incumbents have original minimization sense.
\path{autocorr_bern35-09} changes $-4856\to-4828$ against feasible
reference $-5108$, while its lower bound weakens $-15004\to-15288$ and
nodes change $646\to624$. \path{pb351555} changes
$4821246\to5062162$ against reference $4639128$, while its lower bound
weakens $1080866.39619515\to1071711.36052843$ and nodes change
$237\to195$. Each contributes two directions, not two instances.
\path{slay09h} changes $126386.760507496\to127038.223909841$ against
primal/dual reference $107805.7529$, with unchanged bound
$104522.038426779$ and 2372 nodes. Similar timing or counters give no
exemption or source-cause explanation.

Every weaker bound remains finite. \path{ball_mk4_10} lacks a feasible
primal reference and has infinite saved dual; \path{chp_shorttermplan2c}
also lacks a feasible primal reference. Both retain canonical
minimization sense and absent reference-normalized gaps. Negative and
near-zero finite values remain numbers. Complete saved quality records
retain all 796 pairs, both reference bounds, processes, statuses, nodes
and gaps. This directional union is not every possible adverse gap
change. Individual causes remain unknown.

The accepted judgment weighs the four clear target finishes and count
savings more heavily than these 68 adverse cases and the watchdog cost.
Available exact-head qualification and scalar records expose no concrete
new implementation defect or supported substantial speed revision.
No source, arithmetic, admission, copy policy, tolerance or additional
experiment change is justified by that accepted assessment.

\subsection{Individual inherited failures and literal warning frames}

The four wrong flags and seven errors in each current arm are checked
individually against accepted frozen AB5 self. All eleven nonclock tuples
and error signatures match, not just aggregate counts. Existing native
reference/tolerance, unsupported-reader, numerical-LP and documented
public-API qualifications remain explicit.

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

All four flags remain wrong under the recorded checker, without original
returned-point reconstruction. Emfl's saved primal is below its saved
dual; the other returned values fall below saved reference bounds.
\path{ex7_3_5} retains accepted AB5 value $1.20596419925727$ and 6695
nodes. No inherited flag is relabeled solved or generally benign.

The four tanh-reader cases and \path{fuzzy}'s vararg failure have no
parsed final native status or scalars despite return zero.
\path{batchs201210m} retains LPERROR $-6$ at node 688/LP 2021, with
parsed primal 2295891 and dual 2287345. \path{wastewater12m2} retains
LPERROR $-6$ at node 1616/LP 8016, primal 2354.342 and dual 693.0847.
LP numbers are counters, not error codes; both processes return 255.
The numerical producer remains unresolved. The bounded API disposition
provides no new-failure waiver, 62 PASS or global correctness claim.

\input{INCLUDE_PREFIXwarnings}

All seven retained startup-warning frames match the accepted frozen-self
literal lines. They reject initial candidates before presolving; they do
not publish final infeasible incumbents or prove infeasibility. Truncated
tails and scalars do not reconstruct full ordinary stdout, every callback
or final original points.

Final raw DATA \texttt{60234243}, independent reader \texttt{37cfd932}
and ROOT \texttt{67e83466} pass within the recorded native/reference,
scalar, process and provenance contract. This report does not repeat
3218 raw classifications. The source independent v2 \texttt{ba7fc251}
remains current. DATA acceptance is not global bug freedom or fresh
original-point proof. The recommendation performs no merge, branch-default
flip, old-source substitution, prior-decision rescore or combined-feature
claim.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)

analysis={'kind':'External current-AB5 grid accepted-ON saved report transcription; no new raw/source/math audit','run_id':40806296755,'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,
 'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},
 'full':M['full'],'original6_cohort':M['prospective_cohort'],'all6_original_cohort_rows':J['all_original_cohort_rows'],'all4_gains':M['finished_flips'],
 'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'current_AB5_self_noise':noise,
 'paired_quality_summary':Q['summary'],'inside6_quality':Q['declared_cohort'],'outside6_quality':Q['outside_cohort'],'all70_directional_entries':entries,
 'all796_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],
 'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':WARN,
 'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'accepted_self_watchdog_context':SELF['all_uncapped_wall_gates']['every_increase_over5s'][0],
 'accepted_source_opportunity_scope':J['source_opportunity_assessment'],'precision_roles':J['precision_roles'],
 'limits':'One global optimizer selected, not individually forced bits. Documented main/copy guards give no full-row cost/correctness exemption or global runtime inactivity. Self context gives no cost exemption; old epochs not current BASE/noise/rescore.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,JFILE,WARNFILE,SELF_FILE,JD/'accepted-final-packet-v1.json',JD/'judgment-narrative-v1.md',JD/'review-independent-v1.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-evidence-index-v1.json',R/'cohort-noise-calibration-v1.json',R/'original-cohort6-v1.txt',R/'cohort-selector-v1.json',
 AR/'facts.md',AR/'data-audit-receipt-v1.json',AR/'audit-data.json',AR/'evidence-index.json',P/'decision-investigation/40806296755/independent-reader/data-receipt-v1.json',
 C/'scheduling-transition/review-scip-ab5-grid-actual-40806296755.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',
 P/'decision-investigation/40806296755/preparation/metadata-archive/current_whole_independent_review_v2.json',
 P/'decision-investigation/40806296755/preparation/metadata-archive/current_whole_SOL_review.json',
 P/'decision-investigation/40806296755/preparation/metadata-archive/current_author_qualification.json']
idx=json.loads((R/'root-evidence-index-v1.json').read_text())
data_paths=[Path(x).parent for x in idx.get('input_hashes',{}) if x.endswith('/40806296755/run.json')];assert len(data_paths)==1,data_paths
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','gains.tex','gain-values.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-cost.tex','analysis.json']]
tex_issues=[]
for f in OUT.glob('*.tex'):
    for line_no,line in enumerate(f.read_text().splitlines(),1):
        clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
        if re.search(r'(?<!\\)_',clean):tex_issues.append((f.name,line_no,'unescaped underscore'))
assert not tex_issues,tex_issues
assert len(entries)==70 and len({r['instance'] for r in entries})==68
assert all(float(r['cand_nodes'])==0 for r in J['all_original_cohort_rows'])
assert not Q['incumbent_appearances'] and not Q['incumbent_disappearances'] and not Q['finite_bound_disappearances']
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External current AB5 accepted-ON draft; focused independent saved/printed review pending',
 'run_id':40806296755,'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,
 'full':M['full'],'original6_metrics':cohort,'current_same6_self_metrics':noise['original6'],'current_full_self_metrics':noise['full'],'quality_summary':Q['summary'],
 'coverage_checks':{'full':1609,'original_cohort':6,'full_finished':[798,802],'cohort_finished':[2,6],'clear_gains':4,'all_gains_within6':True,'candidate_cohort_nodes_allzero':True,
 'losses':0,'borderlines':0,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'actual_over5_costs':1,'strict_severe':0,
 'paired_limits':796,'known_refs':753,'worse_incumbents':3,'weaker_bounds':67,'directional_entries':70,'distinct_adverse_cases':68,'overlap':['autocorr_bern35-09','pb351555'],
 'inside_adverse':0,'outside_adverse':68,'all_three_quality_means_improve':True,'incumbent_appearances':[],'incumbent_disappearances':[],'finite_bound_disappearances':[]},
 'objective_sense_authority':'Every quality sense copies canonical all_rows directly; missing-primal-reference ball_mk4_10 and chp_shorttermplan2c stay MIN with absent normalized reference gaps.',
 'copy_and_qualification_scope':J['source_opportunity_assessment']['copy_policy_limits'],'mechanism_scope':J['source_opportunity_assessment']['expected_mechanism'],
 'watchdog_context':'Real normal BASE limit to known candidate kill deficit; accepted self CAND known kill does not establish cause, marginal cost or exemption.',
 'tex_preflight':{'bare_underscore_issues':tex_issues,'ordinary_word_number_spacing':'Plain prose counts are separated; established source IDs/version names unchanged.'},
 'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'peer_review':{'status':'pending'},
 'actions':['Read final accepted saved DATA/metrics/cohort6/noise/quality/failures/warnings/judgment','Write external complete tables/exact analysis/checklist'],
 'excluded_actions':['Shared report edits','Raw 3218 reaudit','Source/math/test replay','Solves','Variants/reruns','New report calculator run','PDF build','Source/default/tag/freeze/merge/scheduling action','Old decision rescore'],'findings':[]}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 grid accepted-ON saved packet

Current AB5 grid recommendation is ON, agreeing with numerical ON. Canonical `8c835094`, accepted packet `6f4b7a2d` and independent review `ffe9` bind exact 0864/AB5, run 40806296755 and PR 1. The branch default remains off and PR unmerged.

| Required record | Preserved scope |
|---|---|
| Full outcomes | 798→802, ratio 0.9882331457214832; common 798 ratio 0.9972724098520025 |
| Original cohort | All six rows once; 2→6 finishes, ratio 0.002186522697248209; four clear zero-node gains; no loss or borderline |
| Same-six calibration | Accepted self ratios 0.9973617591660766/common-two 0.9901273105942179; distinct from full self |
| Outside observations | 796→796 finishes, ratio 1.0009235994493841/common 1.0025306732764623 retained without causal attribution |
| Quality | 3 worse incumbents + 67 weaker bounds = 70 directional entries across 68 cases; overlaps autocorr_bern35-09 and pb351555; all outside six |
| Quality means/availability | All three means improve slightly; no parsed incumbent or finite bound appears or disappears; individual deficits remain |
| Actual cost | Normal BASE 68.298676→known watchdog 120.225416, +51.926739748 seconds; self kill context supplies no cause or marginal exemption |
| Native qualifications | All 11 individual failure tuples and seven literal warnings match accepted frozen self; bounded reference/reader/LP/API limitations |
| Source and mechanism | Exact count allocation chooses one verified global optimizer, not individually forced bits; current independent receipt-v2 ba7fc251 retained |
| Main/copy scope | Documented copy guards do not quantify all dispatch costs, establish arbitrary clone provenance or exempt full rows |

Twelve preferred outputs retain four summary views, all six cohort rows once, four actual-time gain rows and eight scalar arm rows, all 70 directional quality entries, six quality-summary rows, twelve wrong and 21 error tuple rows, seven literal warnings, eight cost fields and exact saved analysis. All 796 canonical quality rows remain bound. Objective senses copy canonical rows directly, including missing-primal-reference cases. No new calculator run was needed.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-grid-counts/local/decision-evidence/`. Bare TeX underscores and ordinary prose count spacing were checked before freeze. No raw re-audit, source/math/tests, solve, shared edit or PDF build occurred. Independent focused saved/printed and accepted-decision prose review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
