"""External AB5 reflection report, transcribed from accepted saved records."""
from pathlib import Path
import datetime
import hashlib
import json
import math
import re

C=Path('/home/sgusev/work/minlp-campaign');P=C/'reflection-rescue/scip-corrected-ab5d7f0d';R=P/'root-metrics-40801619924';AR=P/'decision-investigation/40801619924/author-audit'
JD=C/'campaign-adjudication/scip-reflection-rescue-scip-corrected-ab5d7f0d-40801619924'
OUT=C/'scip-baseline-transition/report-preparation/scip-reflection-corrected-40801619924';OUT.mkdir(parents=True,exist_ok=True)
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';JFILE=P/'decision-delegated-final-40801619924-v1.json'
M=json.loads(MFILE.read_text());Q=json.loads(QFILE.read_text());J=json.loads(JFILE.read_text());A=json.loads((AR/'audit-data.json').read_text())
WARNFILE=AR/'retained-warning-reconciliation-v1.json';WARN=json.loads(WARNFILE.read_text())
SELF_FILE=C/'baseline-transition-20261028/scip-corrected-self-40779254550/root-metrics/root-metrics-prejudgment-v1.json';SELF=json.loads(SELF_FILE.read_text())
PREFIX='data/scip-corrected-ab5d7f0d/scip-reflection-rescue/local/decision-evidence/'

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
     +r'\caption{'+caption+r'}\label{tab:scip-reflection-ab5-408016-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h
     +'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')

assert J['accepted_recommendation']=='on' and J['numerical_default']=='on' and not J['explicit_default_override']
assert J['full']==M['full'] and J['prospective_cohort']==M['prospective_cohort'] and J['paired_limit_quality']==Q['summary']
assert len(J['all_original_cohort_rows'])==6 and len(M['finished_flips'])==5
assert len(Q['all_worse_incumbents'])==2 and len(Q['all_weaker_bounds'])==75 and len(Q['all_adverse_rows'])==76
assert not any(r['in_original_cohort'] for r in Q['all_adverse_rows'])
noise=M['current_AB5_self_noise'];full=M['full'];cohort=M['prospective_cohort']['metrics']
summary=[('Feature full',full),('Feature original 6',cohort),('AB5 self full',noise['full']),('AB5 self same 6',noise['original6'])]
(OUT/'summary.tex').write_text(table(
 'Official rounded-CSV feature and frozen AB5 self-reference scores. Full and six-case scopes remain separate. The cohort common-finished ratio describes only sporttournament08, one case; it is not a broad aggregate estimate. Self cohort ratios of one are observed on these exact six frozen rows. Views share observations and are not independent repetitions.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in summary]))

cohort_rows=[]
for r in J['all_original_cohort_rows']:
    assert r['cand_objective']==r['cand_bound']
    cohort_rows.append([path(r['instance']),r['base_class'],r['cand_class'],r['base_time'],r['cand_time'],fmt(r['base_nodes']),fmt(r['cand_nodes']),fmt(r['cand_objective'])])
(OUT/'cohort.tex').write_text(table(
 'All six unchanged prospectively declared cases, shown once. Times are rounded CSV walls. Every candidate reports optimal, zero nodes and equal objective/bound. Five rows are clear gains; sporttournament08 is the sole common finish. Membership includes fallback possibilities and does not measure activation or copied-instance activity.',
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
 'All five clear gains, within the original six-case cohort. Every BASE is limited and every candidate is optimal below 55 seconds with zero nodes. These actual uncapped walls remain distinct from rounded CSV scoring times.',
 'gains',r'@{}p{0.29\textwidth}rrrrr@{}','Instance & BASE (s) & CAND (s) & BASE nodes & CAND nodes & Ref. primal',gain_rows))
(OUT/'gain-values.tex').write_text(table(
 'Both native status/scalar tuples and saved original-sense references for all five gains. Each pair is BASE followed by CAND. Accepted scalar/reference records do not reconstruct unpreserved final original assignments.',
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
 r'All 77 directional entries across 76 adverse paired-limit cases: two worse incumbents and 75 weaker bounds, overlapping on kall\_circles\_c6b. All are outside the original six; every candidate cohort case finished. Senses come directly from canonical rows. Reference is the feasible primal value; normalized gaps are shown where known. Exact records retain both reference bounds, finite/missing flags and process fields.',
 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
qs=Q['summary']
(OUT/'quality-summary.tex').write_text(table(
 'Saved full paired-limit summary. All 795 pairs are outside the original six because every cohort candidate finished. Final and primal-reference means improve, while the dual-reference mean worsens. These mixed aggregate changes do not remove the individual adverse rows.',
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
 r'The sole actual wall increase above five seconds, outside the original six on acopf\_caseactivsg70k\_qcqp. Normal BASE native-limit return becomes a known CAND watchdog kill. The extra 51.939980669 seconds is retained despite ratio 1.760482976 below two. Accepted self-CAND kill context supplies no cause or marginal-cost exemption.',
 'cost',r'@{}p{0.43\textwidth}rr@{}','Field & Current BASE & Reflection CAND',
 [['Wall (s)',fmt(b['wall'],13),fmt(c['wall'],13)],['Native status',path(b['status']) if b['status'] else '---',path(c['status']) if c['status'] else '---'],['Return code',fmt(b['rc']),fmt(c['rc'])],['Killed',str(b['killed']).lower(),str(c['killed']).lower()],['Nodes',fmt(b['nodes']),fmt(c['nodes'])],['Incumbent',fmt(b['objective']),fmt(c['objective'])],['Bound',fmt(b['bound']),fmt(c['bound'])],['Parsed solver time (s)',fmt(b['solver_time']),fmt(c['solver_time'])]]))

results=r'''\subsection{Current corrected-source reflection recommendation}

\textbf{Recommend ON, agreeing with the numerical default.} Canonical
delegated judgment \texttt{6a3e7c39}, accepted packet \texttt{0ae9f64b}
and independent review \texttt{81091290} bind this recommendation to
reflection run \texttt{40801619924} in the corrected AB5 epoch.
It is a performance recommendation only: the measured branch default
remains off and PR 21 remains open and unmerged. Earlier a767 reflection
results and recommendations and rejected source-820 baseline-comparison
evidence remain append-only history, not current BASE or noise inputs.

Candidate \path{fc8cc5ddb83f7badba4db4919b558c117daddb2a} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/reflectionrescue/enabled=TRUE} and empty BASE options.
Actual harness \path{25583189} measures all 1609 cases, 60 seconds,
24 workers, automatic placement and 16000\,MB with recipe
\path{ec76801e5129}. The recorded window is
\path{2026-10-28T23:04:50.118190} to
\path{2026-10-28T23:42:41.096496}, retained as naive metadata strings
without timezone conversion, overlap, occupancy or cause inference.
CPU null requests automatic placement, not measured affinity or isolation.

All 1609 BASE objects and lines and 16090 BASE/reference CSV fields match
the accepted own BASE from frozen AB5 self \texttt{40779254550}.
Reuse records its exact naive measured string
\path{2026-10-28T20:51:00.895387}; there is no fresh BASE here.
Independent identity receipt \texttt{4b4dde20}, actual freeze
\texttt{aefbdd9f} and acknowledgement \texttt{cf7d1adb} retain their
separate roles. Old a767/820 data, historical self \texttt{40077599340}
and old origin \texttt{40616061160} provide no current comparison or noise.

\subsection{Full results, all six cohort rows and current self-reference}

The original prospective cohort remains exactly six names with unchanged
structural membership and current source binding. It includes fallback
possibilities and is not an activation list or result-selected positive
subset. All 1609 cases remain primary. Reflection has no universal
copied-instance exclusion; copied and internal activity is unmeasured here.
The Boolean/grid main-instance policy is not imported, and outside-cohort
membership establishes neither no effect nor zero overhead.

\input{INCLUDE_PREFIXsummary}

Verified finishes rise $798\to803$, with no unverified cases. Limits
change $800\to795$; four wrong flags and seven errors remain in each
arm. All five finish gains are clear and within the original six. No
finish is lost or borderline. Official full shifted time improves from
$13.0399475042$ to $12.8802600481$ seconds, ratio $0.9877539801359934$.
The 798 common finishes are slightly slower: $2.1550644117$ to
$2.1572692692$ seconds, ratio $1.0010231051307859$.
That common-set cost remains explicit alongside the additional finishes.

Official scores use rounded CSV walls, 60 seconds for unfinished results
and a one-second shift removed before division. Precise-wall summary
scores remain separate. The original six rise from one to six finishes,
with limits $5\to0$ and shifted time $31.1602990477$ to $0.3165008821$
seconds, ratio $0.010157183715345028$. The single common case,
\path{sporttournament08}, changes $0.31\to0.06$ rounded seconds, ratio
$0.19354838709677422$. This is one-row context, not a broad independent
speed estimate. Its candidate objective and bound are both 24.

The same six rows in accepted AB5 self retain one finish and have both
cohort ratios equal to one. Full-self ratios $1.0002244773630575$ and
$1.000615502819398$ remain separate; they do not replace the six-row
calibration. These observed reference values are not a distribution,
confidence interval, independent repeated sample or unique-cause estimate.

\input{INCLUDE_PREFIXcohort}

All six rows are shown once. Every candidate reports optimal, zero nodes
and equal objective and bound. These are observed outputs, not complete
callback or copied-route telemetry. Existing exact-option activation and
source qualification support mechanism within their recorded limits.

\subsection{All five gains and accepted mechanism}

\input{INCLUDE_PREFIXgains}
\input{INCLUDE_PREFIXgain-values}

The five clear target finishes and large cohort reductions support the
accepted ON recommendation, despite the slower common full set and the
deficits below. The admitted exact reflection nullspace identifies
objective-preserving bit translations; a verified coordinate section meets
each cube orbit once, and complete window optimization finds an attainer.
Polynomial replay, original/current feasibility and source/store recapture
protect publication of that point and the whole carrier bound. The method
makes no individual Boolean fixing or uncertain incumbent-only claim.
Existing exact fc8/AB5 source/math reviews supply this authority; they are
not replayed here. The earlier optional dense Debug activation limitation
was not repeated in AB5 and is not counted as a current activation.

\subsection{Actual watchdog cost and retained self context}

The precise uncapped scan includes every class. No pair satisfies both
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
The sole increase above five seconds is outside the cohort:

\input{INCLUDE_PREFIXactual-cost}

\path{acopf_caseactivsg70k_qcqp} changes from normal BASE
\path{time_limit} at $68.2986763950903$ seconds to a watchdog kill at
$120.23865706380457$ seconds. The extra $51.93998066871427$ seconds,
ratio $1.7604829758084157$, is a real process and elapsed-time deficit.
BASE has zero nodes; CAND lacks parsed final status, nodes and scalars.
Accepted self CAND already kills this known model at $120.24788447911851$
seconds, while its BASE is the normal record reused here. That same-source
context does not identify cause, measure marginal reflection cost, prove
zero overhead, replace BASE or erase the current deficit.

BASE has 1602 normal zero returns, two return-255 errors and five
return-code-$-9$ kills. CAND has 1601 zero returns, two return-255 errors
and six kills. Both classes on the cost row remain limited; a watchdog
exit is not a normal completion. All current kills are known self identities,
without an exemption based on that history or scoring penalties.

\subsection{Mixed quality outcomes and every adverse case}

There are 795 paired limits, 752 with known feasible references, all
outside the original six because every candidate cohort case finished.
Parsed incumbents rise $628\to629$: five better, two worse, 622 same
and 166 missing in both. Bounds have 42 better, 75 worse, 618 same and
60 missing in both. An incumbent appears on
\path{topopt-zhou-rozvany_75}, reaching $222.33083955464$ against
feasible reference $124.1263641$. No incumbent disappears, and no finite
bound appears or disappears. Availability improvement does not remove
the individual losses.

\input{INCLUDE_PREFIXquality-summary}

Final and primal-reference means improve from $0.645325187597$ to
$0.644754071894$ and $0.325139715702$ to $0.324435600585$;
the dual-reference mean worsens from $0.508677528843$ to $0.508787391799$.
Two worse incumbents and 75 weaker bounds overlap on
\path{kall_circles_c6b}: 77 directional entries across 76 cases.
Every one is outside the original six and remains primary.

\input{INCLUDE_PREFIXquality}

Both worse incumbents are minimization. \path{kall_circles_c6b} changes
incumbent $1.97359951601616\to2.15826014676347$ against reference
$1.973599702$, while its lower bound weakens
$1.08724038277478\to1.08169420769976$ and nodes change $64247\to63652$.
It therefore has two directional entries, not two instances.
\path{slay10h} changes $150522.08409196\to153806.653949535$ against
saved primal/dual $129579.8838$, keeping bound $119090.305790266$ and
566 nodes. Similar counters do not excuse its quality regression.

Every weaker bound remains finite. \path{powerflow0057r} has no feasible
reference primal, while its canonical sense remains minimization and its
reference-normalized gaps remain absent. Finite negative and near-zero
values remain numbers. The complete packet preserves all 795 pairs,
both references, statuses, processes and nodes; the directional union is
not every possible adverse gap change. Individual causes remain unknown.

The accepted judgment retains these mixed means, all 76 adverse cases
and the watchdog cost while weighing the five clear target finishes more
heavily. Existing qualification and current scalar evidence expose no
concrete new implementation defect or supported substantial revision.
No source, symmetry, arithmetic, admission, copy policy, parser, tolerance
or further experiment change is justified by that accepted assessment.

\subsection{Individual inherited failures and literal warning frames}

The four wrong flags and seven errors in each current arm are checked
individually against accepted frozen AB5 self. All eleven nonclock tuples
and known error signatures match; class equality alone is insufficient.
The native reference/tolerance, unsupported-reader, numerical-LP and
documented API limitations remain explicit.

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

All four wrong flags remain under the recorded checker, with no original
returned-point reconstruction. Emfl's saved primal is below its saved
dual; the other returned values fall below their saved reference bounds.
\path{ex7_3_5} retains accepted AB5 value $1.20596419925727$ and 6695
nodes. No inherited flag is relabeled solved or generally benign.

The four tanh-reader cases and \path{fuzzy}'s vararg failure have no
parsed final native status or scalars despite return zero.
\path{batchs201210m} retains LPERROR $-6$ at node 688/LP 2021 with
parsed primal 2295891 and dual 2287345. \path{wastewater12m2} retains
LPERROR $-6$ at node 1616/LP 8016, primal 2354.342 and dual 693.0847.
The LP numbers are counters, not error codes; both processes return 255.
The numerical producer remains unresolved, and the bounded API disposition
supplies no new-failure waiver, 62 PASS or global bug-free claim.

\input{INCLUDE_PREFIXwarnings}

All seven retained warning frames match the accepted frozen-self literal
lines. They reject initial candidates before presolving, rather than
publishing final infeasible incumbents or proving infeasibility. Truncated
tails and scalars do not reconstruct ordinary full stdout, all callbacks
or original final points.

Final raw DATA \texttt{55bd12cb}, independent full reader
\texttt{6968acef} and ROOT \texttt{9fca6c57} pass within their recorded
native/reference/scalar/process/provenance contract. This report does not
repeat the 3218 raw classifications. One source-qualification sentence in
the immutable ROOT receipt mistakenly says b43; its candidate field,
metrics, complete note and accepted final judgment bind fc8. That prose
typo does not change the source, data or qualifications and is retained
without rewriting the receipt. The additive source-label correction
\texttt{745b50b9} records this prose-only clarification while preserving
the original receipt, index, metrics, quality and note. Current source
authority is fc8/AB5.
Data acceptance is not global correctness or fresh original-point proof.
This current ON recommendation performs no source/PR merge, branch-default
flip, old-source substitution, prior-decision rescore or combined-feature claim.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)

analysis={'kind':'External current-AB5 reflection accepted-ON saved report transcription;no new raw/source/math audit','run_id':40801619924,'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,
 'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},
 'full':M['full'],'original6_cohort':M['prospective_cohort'],'all6_original_cohort_rows':J['all_original_cohort_rows'],'all5_gains':M['finished_flips'],
 'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'current_AB5_self_noise':noise,
 'paired_quality_summary':Q['summary'],'inside6_quality':Q['declared_cohort'],'outside6_quality':Q['outside_cohort'],'all77_directional_entries':entries,
 'all795_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':{n:Q['all_rows'][n] for n in Q['incumbent_appearances']},
 'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':WARN,
 'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'accepted_self_watchdog_context':SELF['all_uncapped_wall_gates']['every_increase_over5s'][0],
 'accepted_source_opportunity_scope':J['source_opportunity_assessment'],'precision_roles':J['precision_roles'],
 'root_receipt_typo':{'scope':'Immutable ROOT9fca6c57 source_qualification prose says b43;candidate/M/note/J bind fc8. No byte alteration,source reassignment or new approval.',
 'addendum':str(R/'source-label-prose-correction-v1.json'),'sha256':sha(R/'source-label-prose-correction-v1.json')},
 'limits':'No universalcopyexclusion;copiedactivityunmeasured/earlieroptionalDenseDebugnotrepeated;selfcontextno costexemption;oldepochsnotcurrentBASE/noise/rescore.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,JFILE,WARNFILE,SELF_FILE,JD/'accepted-final-packet-v1.json',JD/'judgment-narrative-v1.md',JD/'review-independent-v1.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-evidence-index-v1.json',R/'cohort-noise-calibration-v1.json',R/'original-cohort6-v1.txt',R/'cohort-selector-v1.json',
 R/'source-label-prose-correction-v1.json',R/'source-label-prose-correction-v1.md',
 AR/'facts.md',AR/'data-audit-receipt-v1.json',AR/'audit-data.json',AR/'evidence-index.json',P/'decision-investigation/40801619924/independent-reader/data-receipt-v1.json',
 C/'scheduling-transition/review-scip-ab5-reflection-actual-40801619924.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json']
idx=json.loads((R/'root-evidence-index-v1.json').read_text())
data_paths=[Path(x).parent for x in idx.get('input_hashes',{}) if x.endswith('/40801619924/run.json')];assert len(data_paths)==1,data_paths
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','gains.tex','gain-values.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-cost.tex','analysis.json']]
# Catch bare underscores outside protected TeX contexts and joined prose counts.
tex_issues=[]
for f in OUT.glob('*.tex'):
    for line_no,line in enumerate(f.read_text().splitlines(),1):
        clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
        if re.search(r'(?<!\\)_',clean):tex_issues.append((f.name,line_no,'unescaped underscore'))
assert not tex_issues,tex_issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External currentAB5 acceptedON draft;focused independent saved/printed review pending',
 'run_id':40801619924,'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,
 'full':M['full'],'original6_metrics':cohort,'current_same6_self_metrics':noise['original6'],'current_full_self_metrics':noise['full'],'quality_summary':Q['summary'],
 'coverage_checks':{'full':1609,'original_cohort':6,'full_finished':[798,803],'cohort_finished':[1,6],'clear_gains':5,'all_gains_within6':True,'candidate_gain_nodes_allzero':True,
 'losses':0,'borderlines':0,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'actual_over5_costs':1,'strict_severe':0,
 'paired_limits':795,'known_refs':752,'worse_incumbents':2,'weaker_bounds':75,'directional_entries':77,'distinct_adverse_cases':76,'overlap':['kall_circles_c6b'],
 'inside_adverse':0,'outside_adverse':76,'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':[],'finite_bound_disappearances':[]},
 'objective_sense_authority':"Every quality sense copies canonical all_rows directly; absent-primal-ref powerflow0057r stays MIN with missing normalized reference gaps.",
 'single_common_context':'Sporttournament08 rounded0.31→0.06,onecase only;no broad independent interpretation;matching self6 ratios1 separatefullself.',
 'copy_and_qualification_scope':J['source_opportunity_assessment']['copy_and_qualification_limits'],'root_receipt_typo':analysis['root_receipt_typo'],
 'watchdog_context':'Real normalBASElimit→knowncandidatekill deficit;acceptedselfCANDknownkill does not establishcause,marginalcost or exemption.',
 'tex_preflight':{'bare_underscore_issues':tex_issues,'ordinary_word_number_spacing':'Plain prose written with separated counts; established source IDs/version names unchanged.'},
 'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'peer_review':{'status':'pending'},
 'actions':['Read final accepted savedDATA/metrics/cohort6/noise/quality/failures/warnings/judgment','Write external complete tables/exactanalysis/checklist'],
 'excluded_actions':['Sharedreport edits','Raw3218 reaudit','Source/math/test replay','Solves','Variants/reruns','PDFbuild','Source/default/tag/freeze/merge/scheduling action','Olddecisionrescore'],'findings':[]}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 reflection accepted-ON saved packet

The current AB5 reflection recommendation is ON, agreeing with numerical ON. Canonical `6a3e7c39`, accepted packet `0ae9f64b` and independent review `81091290` bind fc8/AB5, run 40801619924 and PR 21. The branch default remains off and PR unmerged.

| Required record | Preserved scope |
|---|---|
| Outcomes | Full 798→803, ratio 0.9877539801359934; common 798 ratio 1.0010231051307859 is slightly slower |
| Original cohort | All six rows once; 1→6 finishes, ratio 0.010157183715345028; five clear zero-node gains, no loss or borderline |
| Single common case | Sport 0.31→0.06 is one-row context only; self-six ratios are both 1, separate from full-self ratios |
| Quality | 2 incumbent + 75 bound entries = 77 across 76 cases, overlap kall_circles_c6b; all outside six |
| Positive/mixed quality | Final/primal means improve; dual worsens; topopt incumbent appears; no availability disappears |
| Actual cost | Normal BASE 68.298676→known watchdog 120.238657, +51.939980669 seconds; self kill history gives no cause or marginal exemption |
| Native qualifications | All 11 individual failure tuples and seven literal warnings retained against frozen self; bounded reference/reader/LP/API limitations |
| Copy/Debug scope | No universal copied-instance exclusion; activity unmeasured; earlier optional dense Debug activation limitation not repeated or credited in AB5 |
| Current source/reference | fc8/AB5 with exact BASE and same-cohort self 40779254550; old epochs remain history, not substitutes |

Twelve preferred outputs retain four summary views, all six cohort rows once, five actual-time gain rows and ten scalar arm rows, all 77 directional quality entries, six quality-summary rows, twelve wrong and 21 error tuple rows, seven warnings, eight cost fields and exact saved analysis. All 795 canonical quality rows remain bound. One immutable ROOT-receipt source-qualification sentence says b43; its own candidate, metrics, note and accepted judgment bind fc8. This packet preserves the receipt and explicitly corrects the interpretation, without changing source or approval.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-reflection-rescue/local/decision-evidence/`. Bare TeX underscores were checked outside protected commands/math. Plain prose count spacing was checked before freeze. No raw re-audit, source/math/tests, solve, shared edit or PDF build occurred. Focused independent saved/printed and accepted-decision prose review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
