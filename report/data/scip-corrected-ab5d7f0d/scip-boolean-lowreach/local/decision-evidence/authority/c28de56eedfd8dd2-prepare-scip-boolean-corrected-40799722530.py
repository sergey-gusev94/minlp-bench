"""External current-AB5 Boolean report from final saved data and judgment."""
from pathlib import Path
import datetime
import hashlib
import json
import math

C=Path('/home/sgusev/work/minlp-campaign')
P=C/'scip-boolean/scip-corrected-ab5d7f0d'; R=P/'root-metrics-40799722530'; AROOT=P/'decision-investigation/40799722530/author-audit'
JD=C/'campaign-adjudication/scip-boolean-lowreach-scip-corrected-ab5d7f0d-40799722530'
OUT=C/'scip-baseline-transition/report-preparation/scip-boolean-corrected-40799722530';OUT.mkdir(parents=True,exist_ok=True)
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';JFILE=P/'decision-delegated-final-40799722530-v1.json'
M=json.loads(MFILE.read_text());Q=json.loads(QFILE.read_text());J=json.loads(JFILE.read_text())
AFILE=AROOT/'audit-data.json';A=json.loads(AFILE.read_text())
WARNFILE=AROOT/'retained-warning-reconciliation-v1.json';WARN=json.loads(WARNFILE.read_text())
SELF_METRIC_FILE=C/'baseline-transition-20261028/scip-corrected-self-40779254550/root-metrics/root-metrics-prejudgment-v1.json'
SELF_METRIC=json.loads(SELF_METRIC_FILE.read_text())
PREFIX='data/scip-corrected-ab5d7f0d/scip-boolean-lowreach/local/decision-evidence/'

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fmt(v,n=10):
    if v is None or v=='':return '---'
    f=float(v)
    if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
    return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
    header=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
    return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'
     +r'\caption{'+caption+r'}\label{tab:scip-boolean-ab5-407997-'+label+r'}\\'+'\n\\toprule\n'+header
     +'\\midrule\n\\endfirsthead\n\\toprule\n'+header+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
     +''.join(' & '.join(row)+r' \\'+'\n' for row in rows)+'\\end{longtable}\n\\endgroup\n')

assert J['accepted_recommendation']=='on' and J['numerical_default']=='on' and not J['explicit_default_override']
assert J['full']==M['full'] and J['prospective_cohort']==M['prospective_cohort'] and J['paired_limit_quality']==Q['summary']
assert len(J['all_original_cohort_rows'])==55 and len(M['finished_flips'])==15
assert len(Q['all_worse_incumbents'])==1 and len(Q['all_weaker_bounds'])==63 and len(Q['all_adverse_rows'])==64
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s'])==1 and not M['uncapped_all_class_raw_walls']['strict_severe']
assert len(M['all_wrong_and_error_rows'])==11 and len(WARN['frames'])==7

noise=M['current_AB5_self_noise']; full=M['full'];cohort=M['prospective_cohort']['metrics']
summary=[('Feature full',full),('Feature original55',cohort),('AB5 self full',noise['full']),('AB5 self same55',noise['original55'])]
(OUT/'summary.tex').write_text(table(
 'Current AB5 feature results and the matching frozen AB5 self-reference. Full and original55 metrics retain separate scopes; same55 self metrics are used for that cohort, not replaced by full-self values. Views share rows and are not independent repetitions. Scores use official rounded CSV times.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[label,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for label,x in summary]))

short={'solved':'S','unverified':'U','limit':'L','wrong':'W','error':'E'}
cohort_rows=[]
for r in J['all_original_cohort_rows']:
    cohort_rows.append([path(r['instance']),short[r['base_class']],short[r['cand_class']],r['base_time'],r['cand_time'],
     r['base_gap'] or '---',r['cand_gap'] or '---',fmt(r['base_nodes']),fmt(r['cand_nodes'])])
(OUT/'cohort.tex').write_text(table(
 'Every one of the unchanged55 prospectively declared cases, including unchanged limits and refusals. S/L denote solved/limit. Times are rounded CSV walls; saved final gaps are shown for limits. No row is selected by timing outcome or removed because of inferred activation.',
 'cohort',r'@{}p{0.28\textwidth}llrrrrrr@{}','Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',cohort_rows,
 r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Time (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}'))

gain_rows=[];gain_values=[]
for r in M['finished_flips']:
    b=r['raw']['base'];c=r['raw']['cand'];ref=r['reference']
    gain_rows.append([path(r['instance']),fmt(b['wall'],11),fmt(c['wall'],11),fmt(b['nodes']),fmt(c['nodes']),fmt(ref['primalbound'])])
    for arm,label in [('base','BASE'),('cand','CAND')]:
        x=r['raw'][arm]
        gain_values.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else '',fmt(ref['dualbound']) if arm=='base' else ''])
(OUT/'gains.tex').write_text(table(
 'All15 clear completion gains, each within the original55. Every BASE is limited and every candidate is optimal below55 seconds with zero nodes. Walls here are actual and uncapped; Table~\\ref{tab:scip-boolean-ab5-407997-cohort} uses the official rounded CSV walls.',
 'gains',r'@{}p{0.29\textwidth}rrrrr@{}','Instance & BASE (s) & CAND (s) & BASE nodes & CAND nodes & Ref. primal',gain_rows))
(OUT/'gain-values.tex').write_text(table(
 'Both native scalar/status tuples and saved references for all15 gains. Each pair is BASE followed by CAND; senses are copied from the canonical saved references. Scalar/reference acceptance is not a newly reconstructed original solution vector.',
 'gain-values',r'@{}p{0.25\textwidth}p{0.17\textwidth}rrrr@{}','Instance (sense) & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual',gain_values))

entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
    for r in Q[key]:
        canonical=Q['all_rows'][r['instance']];assert r['sense']==canonical['sense']
        entries.append({'instance':r['instance'],'in_original55':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,
         'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],
         'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
(OUT/'quality.tex').write_text(table(
 'All64 directional adverse cases: one worse incumbent and63 weaker bounds, without overlap. Two are inside the original55 and62 outside. Sense and membership come directly from canonical rows, including absent-reference cases. Reference is the feasible primal value; saved normalized reference gaps are shown where known. Exact records retain both reference bounds and all process fields.',
 'quality',r'@{}p{0.21\textwidth}cclrrrrr@{}','Instance & In55 & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),'yes' if r['in_original55'] else 'no',r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))

quality_views=[]
for label,key in [('Full','summary'),('Inside55','declared_cohort'),('Outside55','outside_cohort')]:
    x=Q[key]
    for name,b,c in [('Paired limits',x['instances'],x['instances']),('Known references',x['with_reference'],x['with_reference']),('Incumbents',*x['incumbents']),('Mean final gap',*x['final_gap']),('Mean primal gap',*x['primal_gap']),('Mean dual gap',*x['dual_gap'])]:
        quality_views.append([label,name,fmt(b,12),fmt(c,12)])
(OUT/'quality-summary.tex').write_text(table('Saved paired-limit summaries for full, inside55 and outside55 views. Full contains the two partitions. All three full mean gaps worsen slightly; equal incumbent counts do not mean equal individual quality.',
 'quality-summary',r'@{}lp{0.35\textwidth}rr@{}','View & Quantity & BASE & CAND',quality_views))

wrong_rows=[];error_rows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
    ref=r['reference'];iswrong=r['base']['class']=='wrong'
    for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','CAND')]:
        x=r[arm]
        row=[path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc'])]
        row += [fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else '']
        (wrong_rows if iswrong else error_rows).append(row)
(OUT/'wrong-canaries.tex').write_text(table(
 'All four inherited wrong flags in accepted frozen AB5 self BASE and both current arms. Each is minimization, optimal, nonkilled, normal return code zero; objective equals bound. Every current tuple is checked against the accepted self individually. Values remain flagged, without a new returned-point proof.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrong_rows))
(OUT/'error-canaries.tex').write_text(table(
 'All seven inherited errors in accepted frozen AB5 self BASE and both current arms. Each is minimization, nonkilled and has missing parsed native status and nodes. Five unsupported-reader cases return zero without a successful solve. Two numerical LP errors retain return 255 and their parsed scalars. A dash is missing data.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',error_rows))
(OUT/'warnings.tex').write_text(table(
 "All seven retained rejected initial-candidate warning frames. Each includes the additional literal line ``all 1 solutions given by solution candidate storage are infeasible''. Listed lines match the accepted frozen self arms shown. These are limited records rejecting initial candidates before presolving, not published final feasible points or infeasibility certificates.",
 'warnings',r'@{}p{0.27\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',
 [[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_retained_lines'][0],'/'.join(r['matching_frozen_self_arms'])] for r in WARN['frames']]))

cost=M['uncapped_all_class_raw_walls']['all_increases_over5s'][0];b=cost['raw']['base'];c=cost['raw']['cand']
(OUT/'actual-cost.tex').write_text(table(
 r'The sole actual wall increase above five seconds, outside55 on acopf\_caseactivsg70k\_qcqp. Both classes are limited, but the normal BASE native-limit return becomes a known CAND watchdog kill. The extra 51.951164035 seconds remains a real cost despite ratio 1.760646718 below two. Self-CAND context does not erase this deficit.',
 'cost',r'@{}p{0.43\textwidth}rr@{}','Field & Current BASE & Boolean CAND',
 [['Wall (s)',fmt(b['wall'],13),fmt(c['wall'],13)],['Native status',path(b['status']) if b['status'] else '---',path(c['status']) if c['status'] else '---'],
  ['Return code',fmt(b['rc']),fmt(c['rc'])],['Killed',str(b['killed']).lower(),str(c['killed']).lower()],['Nodes',fmt(b['nodes']),fmt(c['nodes'])],
  ['Incumbent',fmt(b['objective']),fmt(c['objective'])],['Bound',fmt(b['bound']),fmt(c['bound'])],['Parsed solver time (s)',fmt(b['solver_time']),fmt(c['solver_time'])]]))

results=r'''\subsection{First current-AB5 Boolean recommendation}

\textbf{Recommend ON, agreeing with the numerical default.} Canonical
delegated judgment\texttt{9d04ff5a}, accepted packet\texttt{bdaa4fc8}
and independent review-v2\texttt{e091c97d} bind this recommendation to
corrected-source Boolean run\texttt{40799722530}. This is a performance
recommendation only. The measured branch switch remains off and PR2
remains open and unmerged. Earlier a767 Boolean data, heads and
recommendations, and rejected source-820 baseline-comparison evidence,
remain append-only history, not current inputs.

Candidate\path{b43cf2e1cf650ac5e81b76803c2dbfb9706415a6} is compared
with corrected baseline\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf},
using only\path{presolving/booleanlowreach/enabled=TRUE} and empty BASE
options. Actual harness\path{25583189} measures all1609 instances,
60 seconds,24 workers,automatic placement and16000\,MB with recipe
\path{ec76801e5129}. The recorded window is
\path{2026-10-28T22:25:59.416570} to
\path{2026-10-28T23:03:21.372520}, retained as naive timestamp strings
without timezone or overlap/occupancy inference. CPU null requests automatic
placement; it does not establish observed affinity or isolation.

All1609 BASE objects and original-order lines and16090 BASE/reference
CSV fields match accepted fresh self\texttt{40779254550}, frozen for the
new AB5 epoch. Actual reuse records that run and exact naive measured
string\path{2026-10-28T20:51:00.895387}. Independent profile/BASE
receipt\texttt{badcf663}, actual freeze\texttt{aefbdd9f} and ledger
acknowledgement \texttt{cf7d1adb} retain their own roles. There is no
fresh BASE in this feature run. Olda767/820, historical\texttt{40077599340}
and old origin\texttt{40616061160} supply neither BASE nor current noise.

\subsection{Full results, original55 cohort and matching self-reference}

The original prospective cohort remains exactly55 names, including
refusals, with unchanged membership hash and current source binding.
It is not a runtime activation list or a positive subset chosen after
results. All1609 remain primary. The current source's main-instance
restriction gives no measured cost, correctness or outside-cohort exemption.

\input{INCLUDE_PREFIXsummary}

Verified finishes rise$798\to813$; there are no unverified cases.
Limits change$800\to785$, with four wrong flags and seven errors in
each arm. All15 finish gains are clear and belong to the original55;
there is no lost or borderline finish. Official full shifted time is
$13.0399475042\to12.4310112823$ seconds, ratio$0.9533022489760619$.
The798 common finishes give$2.1550644117\to2.1124260787$ seconds,
ratio$0.9802148219706884$. Scores use rounded CSV walls,60 seconds
for every unfinished result and a one-second shift removed before division.
Precise-wall summary scores are separate and do not replace those metrics.

The55 cohort rises$14\to29$ finishes, with limits$41\to26$.
Its shifted time changes$26.9093675696\to6.5089209223$ seconds,
ratio$0.2418830879412927$; the14 common finishes give
$1.8266118771\to0.2235803295$ seconds, ratio$0.12240166195890924$.
The same55 frozen AB5 self rows retain14 finishes with full/common
ratios$1.0007477836986192$/$1.0043877564761212$. The self's separate
full-set ratios are$1.0002244773630575$/$1.000615502819398$.
These scopes are not interchangeable. This is the current accepted
source/profile/selector-bound reference, not a variability distribution,
independent repetition, confidence interval or unique-cause estimate.

\input{INCLUDE_PREFIXcohort}

Every original55 case is retained, including unchanged limits, adverse
times and refusals. Recorded zero nodes and rapid finishes are outcomes,
not complete recognition or callback telemetry. Source and exact-option
local activation evidence remain separately qualified.

\subsection{All15 clear gains and performance interpretation}

\input{INCLUDE_PREFIXgains}
\input{INCLUDE_PREFIXgain-values}

All15 gained candidate runs report optimal with zero nodes at actual
walls below55 seconds. Their saved original reference/status/scalar tuples
are retained, with no reconstruction of unpreserved original solution
vectors. The structurally concentrated completion gains and large cohort
timing reduction support the accepted ON judgment against the matched AB5
self-reference. Existing exact-option activations support the intended
mechanism, while no complete per-instance callback trace is available.

The accepted mechanism uses the admitted live-row inequality to produce a
carrier bound after exact Boolean complement-quotient window minimization.
A separately checked current/original attaining point can then close the
solve in presolve. This is not an individual-Boolean fixing or uncertain
incumbent-only mechanism. Existing exact-head source/math reviews and AB5
qualification remain the source authority; they are not rerun here.

\subsection{Watchdog cost and retained self context}

All precise raw walls and classes enter the strict severe scan. None
satisfies both$ t_{\rm CAND}>2t_{\rm BASE}$ and
$t_{\rm CAND}-t_{\rm BASE}>5$ seconds. The sole wall increase above
five seconds is outside55:

\input{INCLUDE_PREFIXactual-cost}

\path{acopf_caseactivsg70k_qcqp} changes from normal BASE time_limit at
$68.2986763950903$ seconds to a watchdog kill at$120.24984042998403$,
an increase$51.95116403489373$ at ratio$1.7606467178715088$.
BASE has zero nodes; CAND lacks parsed final status, nodes and scalars.
The accepted self CAND already kills this known case at
$120.24788447911851$ seconds, while its BASE is the same normal
$68.2986763950903$ record reused here. That same-source context identifies
neither a unique cause nor marginal feature cost. It does not replace or
erase the current process and wall deterioration, and scoring penalties
do not cap the observed cost.

Process counts remain explicit: BASE has1602 normal zero returns,
two return255 errors and five return-code-$-9$ kills; CAND has1601
zero returns,two return255 errors and six kills. The CAND kill identities
are the same six accepted self identities. A killed record is limited,
not a normal completed solve. Matching classes or known identities give
no marginal-cost exemption.

\subsection{All64 adverse quality cases}

There are785 paired limits,742 with known feasible references.
Parsed incumbents remain618 per arm, with two better,one worse,615
same and167 missing in both. Bounds have50 better,63 worse,612 same
and60 missing in both. No incumbent or finite bound appears or disappears.
All three mean gaps worsen slightly: final
$0.646862005848\to0.647002491227$, primal-reference
$0.329789437777\to0.329811782575$, dual-reference
$0.508457416649\to0.508632494024$.

\input{INCLUDE_PREFIXquality-summary}

One worse-incumbent and63 weaker-bound cases are disjoint:64 adverse
cases. Two are inside55, \path{autocorr_bern25-25} and maximization
case\path{hadamard_6}; the other62 are outside. All26 inside55 paired
limits have26 incumbents with no incumbent direction change and two
weaker bounds. Outside,759 pairs have716 references and592 incumbents
per arm, with two better and one worse incumbent,50 stronger and61 weaker
bounds. Neither membership nor the main-instance policy excludes a row.

\input{INCLUDE_PREFIXquality}

\path{slay10h}, minimization and outside55, has the sole worse incumbent:
$150522.08409196\to153806.653949535$ against saved feasible/dual
reference$129579.8838$. Both bounds stay$119090.305790266$ and nodes566;
its actual quality regression remains despite similar time, bound and node
values. Every weaker bound remains finite.\path{ball_mk4_10} lacks a
feasible reference primal and has infinite saved dual; its canonical
sense remains minimization and reference-normalized gaps remain absent.
Finite zero, missing data and a gap of one are distinct. The saved packet
retains all785 rows and both reference bounds, not only directional losses.
The directional union is not every possible adverse gap category.

The accepted ON judgment weighs these deficits against15 clear target
finishes and substantial same-cohort timing gains. It retains all three
worsened means, the sole worse incumbent, every weakened bound and the
watchdog cost without assigning their individual causes. These observations
expose no concrete new source defect or supported substantial revision
requiring a source, arithmetic, admission, route, tolerance or experiment
change under the accepted assessment.

\subsection{Inherited failures and retained startup warnings}

The four wrong flags and seven errors occur in both current arms.
Each of all11 nonclock native tuples and supported error signatures is
individually matched against the accepted corrected self, rather than
excused by class equality. Their original reference/tolerance,
unsupported-reader, numerical-LP and bounded API qualifications remain.

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

All four wrong cases are minimization and remain reference-classified
wrong, with their displayed values flagged under the recorded checker.
Emfl's saved primal lies below its saved dual; the other returned values
fall below their saved reference bounds. These qualifications do not
reconstruct returned original points or establish general benignity.
\path{ex7_3_5} retains accepted AB5 value$1.20596419925727$ and6695
nodes in the frozen self and both current arms.

The four tanh-reader cases and\path{fuzzy}'s vararg failure have no
parsed final native status or scalars despite process return zero.
\path{batchs201210m} retains LPERROR$-6$ at node688/LP2021, parsed
primal2295891/dual2287345; \path{wastewater12m2} retains LPERROR$-6$
at node1616/LP8016, primal2354.342/dual693.0847. The latter LP numbers
are counters,not error codes; both processes return255. The unresolved
numerical producer and checked-flag API scope remain bounded, with no
new-failure waiver,62 PASS or global bug-free claim.

\input{INCLUDE_PREFIXwarnings}

All seven retained startup warning frames match accepted frozen-self
literal lines and categories, rejecting initial candidates before
presolving. They are not accepted final infeasible incumbents or
infeasibility certificates. Available truncated tails and scalars do not
reconstruct normal full stdout, all callbacks or original final points.

Final raw DATA\texttt{89033d7f}, independent full reader\texttt{ca2217c0}
and ROOT\texttt{9604053f} pass within their native/reference/scalar/
process/provenance contract. This report does not repeat3218 raw
classifications. DATA acceptance is not fresh point-feasibility certification
or global correctness. Current ON is bound to b43/AB5 and accepted
self407792, while all old source epochs and recommendations remain intact.
No source/PR merge, branch-default flip, old rescore or combined-feature
claim follows from this report packet.
'''.replace('INCLUDE_PREFIX',PREFIX)
for before,after in [('judgment\\texttt','judgment \\texttt'),('packet\\texttt','packet \\texttt'),('review-v2\\texttt','review-v2 \\texttt'),('run\\texttt','run \\texttt'),('Candidate\\path','Candidate \\path'),('baseline\\path','baseline \\path'),('only\\path','only \\path'),('harness\\path','harness \\path'),('all1609','all 1609'),('All1609','All 1609'),('seconds,24','seconds, 24'),('workers,automatic','workers, automatic'),('and16000','and 16000'),('and16090','and 16090'),('self\\texttt','self \\texttt'),('string\\path','string \\path'),('receipt\\texttt','receipt \\texttt'),('freeze\\texttt','freeze \\texttt'),('Olda767','Old a767'),('rejected820','rejected 820'),('historical\\texttt','historical \\texttt'),('origin\\texttt','origin \\texttt'),('original55','original 55'),('exactly55','exactly 55'),('rise$','rise $'),('change$','change $'),('All15','All 15'),('all15','all 15'),('ratio$','ratio $'),('The798','The 798'),('give$','give $'),('walls,60','walls, 60'),('The55','The 55'),('rises$','rises $'),('limits$','limits $'),('changes$','changes $'),('the14','the 14'),('same55','same 55'),('retain14','retain 14'),('ratios$','ratios $'),('are$','are $'),('below55','below 55'),('both$','both $'),('outside55','outside 55'),('at$','at $'),('increase$','increase $'),('BASE has1602','BASE has 1602'),('return255','return 255'),('CAND has1601','CAND has 1601'),('returns,two','returns, two'),('All64','All 64'),('are785','are 785'),('limits,742','limits, 742'),('remain618','remain 618'),('better,one','better, one'),('worse,615','worse, 615'),('and167','and 167'),('have50','have 50'),('better,63','better, 63'),('worse,612','worse, 612'),('and60','and 60'),('and63','and 63'),('disjoint:64','disjoint: 64'),('inside55','inside 55'),('inside55,','inside 55,'),('inside55,','inside 55,'),('inside55','inside 55'),('case\\path','case \\path'),('other62','other 62'),('All26','All 26'),('have26','have 26'),('Outside,759','Outside, 759'),('have716','have 716'),('and592','and 592'),('incumbent,50','incumbent, 50'),('and61','and 61'),('reference$','reference $'),('stay$','stay $'),('nodes566','nodes 566'),('finite.\\path','finite. \\path'),('all785','all 785'),('against15','against 15'),('all11','all 11'),('value$','value $'),('and6695','and 6695'),('and\\path','and \\path'),('LPERROR$','LPERROR $'),('node688/LP2021','node 688/LP 2021'),('primal2295891/dual2287345','primal 2295891/dual 2287345'),('node1616/LP8016','node 1616/LP 8016'),('primal2354.342/dual693.0847','primal 2354.342/dual 693.0847'),('counters,not','counters, not'),('waiver,62','waiver, 62'),('DATA\\texttt','DATA \\texttt'),('reader\\texttt','reader \\texttt'),('ROOT\\texttt','ROOT \\texttt'),('repeat3218','repeat 3218'),('self407792','self 407792')]:results=results.replace(before,after)
(OUT/'results.tex').write_text(results)
# Plain prose and view labels use ordinary spaces; file identifiers stay fixed.
spacing={'original55':'original 55','same55':'same 55','unchanged55':'unchanged 55',
 'all15':'all 15','All15':'All 15','below55':'below 55','All64':'All 64',
 'and63':'and 63','and62':'and 62','inside55':'inside 55','outside55':'outside 55',
 'Inside55':'Inside 55','Outside55':'Outside 55','In55':'In 55','PR2':'PR 2'}
for fragment in OUT.glob('*.tex'):
    content=fragment.read_text()
    for compact,spaced in spacing.items():content=content.replace(compact,spaced)
    fragment.write_text(content)

analysis={'kind':'External currentAB5 Boolean accepted-ON saved report transcription;no new raw/source/math audit','run_id':40799722530,
 'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,
 'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},
 'full':M['full'],'original55_cohort':M['prospective_cohort'],'all55_original_cohort_rows':J['all_original_cohort_rows'],
 'all15_gains':M['finished_flips'],'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],
 'current_AB5_self_noise':noise,'paired_quality_summary':Q['summary'],'inside55_quality':Q['declared_cohort'],'outside55_quality':Q['outside_cohort'],
 'all64_adverse_rows':entries,'all785_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},
 'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],
 'all11_native_failure_canaries_with_frozen_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':WARN,
 'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],
 'accepted_AB5_self_watchdog_context':SELF_METRIC['all_uncapped_wall_gates']['every_increase_over5s'][0],
 'accepted_source_opportunity_scope':J['source_opportunity_assessment'],
 'old_epochs':'Olda767/820 measurements and decisions remain immutable,not current BASE/noise or rescore inputs. Main-instance policy gives no measured deficit exemption.',
 'precision_roles':J['precision_roles']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,JFILE,WARNFILE,SELF_METRIC_FILE,JD/'accepted-final-packet-v1.json',JD/'judgment-narrative-v1.md',JD/'review-independent-v2.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-evidence-index-v1.json',R/'cohort-noise-calibration-v1.json',R/'original-cohort55-v1.txt',R/'cohort-selector-v1.json',
 AROOT/'facts.md',AROOT/'data-audit-receipt-v1.json',AROOT/'audit-data.json',AROOT/'evidence-index.json',
 P/'decision-investigation/40799722530/independent-reader/data-receipt-v1.json',
 C/'scheduling-transition/review-scip-boolean-ab5-actual-40799722530.json']
# Use the exact indexed profile path; do not substitute a similarly named file.
if not inputs[-1].exists():
 idx=json.loads((R/'root-evidence-index-v1.json').read_text())
 candidates=[Path(x) for x in idx.get('input_hashes',{}) if 'scheduling-transition/review-' in x and 'actual-40799722530' in x]
 assert len(candidates)==1,candidates
 inputs[-1]=candidates[0]
freeze=C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json'
inputs += [freeze,C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json']
for d in [Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-boolean-lowreach/40799722530'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')]:
 if not d.exists() and 'scip-boolean-lowreach' in str(d):
  idx=json.loads((R/'root-evidence-index-v1.json').read_text());v=[Path(x).parent for x in idx.get('input_hashes',{}) if x.endswith('/40799722530/run.json')];assert len(v)==1;d=v[0]
 inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','gains.tex','gain-values.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-cost.tex','analysis.json']]
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External currentAB5 acceptedON draft;focused independent saved/printed review pending',
 'run_id':40799722530,'source_epoch':J['source_epoch'],'recommendation':'on','numerical_default':'on','explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,
 'full':M['full'],'original55_metrics':cohort,'current_same55_self_metrics':noise['original55'],'current_full_self_metrics':noise['full'],
 'quality_summary':Q['summary'],'coverage_checks':{'full':1609,'unchanged_original_cohort':55,'full_finished':[798,813],'cohort_finished':[14,29],
 'clear_gains':15,'all_gains_within55':True,'candidate_gain_nodes_allzero':True,'losses':0,'borderlines':0,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,
 'actual_over5_costs':1,'strict_severe':0,'paired_limits':785,'known_refs':742,'worse_incumbents':1,'weaker_bounds':63,'distinct_directional_adverse':64,
 'inside_adverse':2,'outside_adverse':62,'incumbent_appearances':[],'incumbent_disappearances':[],'finite_bound_disappearances':[]},
 'objective_sense_authority':"Every quality sense/membership copies canonical all_rows directly; absent-ref ball_mk4_10 keeps MIN and missing reference gaps.",
 'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},
 'baseline_noise_scope':'Only acceptedfresh407792 AB5 ownBASE+selfrows;current55calibration distinctfullself;no olda767/820 substitution/rescore.',
 'watchdog_context':'Current normalBASElimit→knowncandidatekill is real deficit;acceptedselfCANDknownkill does not establishcause or marginalexemption.',
 'peer_review':{'status':'pending'},'actions':['Read final accepted savedDATA/metrics/cohort55/noisecalibration/quality/failures/warnings/judgment','Write externalcomplete tables/exactsavedanalysis/checklist'],
 'excluded_actions':['Sharedreport edits','Raw3218 reaudit','Source/math/test replay','Solves','Variants/reruns','PDFbuild','Source/default/tag/freeze/merge/scheduling action','Olddecisionrescore'],'findings':[]}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 Boolean accepted-ON saved report packet

The first current-AB5 Boolean recommendation is ON, agreeing with numerical ON, bound to canonical `9d04ff5a`, accepted packet `bdaa4fc8` and final independent review-v2 `e091c97d`. Source b43/AB5 and exact own BASE/noise run 40779254550 are current. Earlier a767 Boolean measurements and recommendations and rejected source-820 baseline-comparison evidence remain historical append-only records.

| Required record | Preserved scope |
|---|---|
| Sources/profile | b43 candidate/AB5 BASE, exact Boolean switch, full 1609, 60 seconds, 24 automatic workers, 16000 MB, harness 255; cached 40779254550 BASE matches exactly |
| Outcomes | Full 798→813; 15 clear gains all in the original 55; cohort 14→29; no loss or borderline flip |
| Every cohort row | All 55 declared rows, including refusals, limits, times, gaps and nodes; all 15 raw gains and 30 scalar/status/reference arm rows |
| Current reference | Same-55 self ratio 1.0007477836986192/common 1.0043877564761212, distinct from full-self 1.0002244773630575/common 1.000615502819398 |
| Adverse quality | 1 incumbent + 63 bound entries = 64 disjoint cases, 2 inside/62 outside; all 3 mean gaps worsen; no availability changes |
| Actual cost | Normal BASE 68.298676→known watchdog 120.249840, +51.951164 seconds and below 2×; self-CAND history supplies no cause or marginal exemption |
| Failure qualification | All 11 history/BASE/CAND native tuples individually retained; all 7 literal startup warning frames; class equality alone is insufficient |
| New epoch | AB5 own BASE/noise only, with no old-source replacement; main-instance policy and membership give no exemption; default off and PR unmerged |

Twelve preferred outputs retain full and 55-case summaries, current self-reference scope, all 55 cohort rows, all 15 gains and 30 scalar arm rows, all 64 adverse entries, 18 quality-summary rows, 12 wrong and 21 error tuple rows, 7 warnings, eight cost fields and exact saved analysis. All 785 canonical paired rows remain bound. No new raw classification, source/math/tests, solve or shared edit occurred. Include prefix: `data/scip-corrected-ab5d7f0d/scip-boolean-lowreach/local/decision-evidence/`. Focused independent saved/printed and accepted-decision prose review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
