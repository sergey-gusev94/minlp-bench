"""External transcription of accepted separable-refusal result records."""
from pathlib import Path
import datetime
import hashlib
import json

C = Path('/home/sgusev/work/minlp-campaign')
P = C / 'separable-refusal'
R = P / 'root-metrics-40796984124'
AUDIT = P / 'decision-investigation/40796984124'
JD = C / 'campaign-adjudication/discopt-separable-refusal-40796984124'
OUT = C / 'scip-baseline-transition/report-preparation/discopt-separable-refusal-40796984124'
OUT.mkdir(parents=True, exist_ok=True)
MFILE = R / 'root-metrics-prejudgment-v1.json'; QFILE = R / 'root-paired-limit-quality-v1.json'
JFILE = P / 'decision-delegated-final-40796984124-v1.json'
M = json.loads(MFILE.read_text()); Q = json.loads(QFILE.read_text()); J = json.loads(JFILE.read_text())
PREFIX = 'data/discopt-separable-refusal/local/decision-evidence/'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def fmt(v, n=10):
    return '---' if v is None or v == '' else format(float(v), f'.{n}g')

def path(v):
    return r'\path{' + str(v) + '}'

def table(caption, label, columns, headings, rows):
    return (r'\begingroup\scriptsize' + '\n' + r'\setlength{\tabcolsep}{2.5pt}' + '\n'
            + r'\begin{longtable}{' + columns + '}\n'
            + r'\caption{' + caption + r'}\label{tab:discopt-separable-407969-' + label + r'}\\' + '\n'
            + '\\toprule\n' + headings + r' \\' + '\n\\midrule\n\\endfirsthead\n\\toprule\n'
            + headings + r' \\' + '\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'
            + ''.join(' & '.join(row) + r' \\' + '\n' for row in rows)
            + '\\end{longtable}\n\\endgroup\n')

assert J['accepted_recommendation'] == 'off' and J['numerical_default'] == 'on' and J['explicit_default_override']
assert J['full'] == M['full'] and J['prospective_cohort'] == M['prospective_cohort']
assert J['paired_limit_quality'] == Q['summary']
assert M['prospective_cohort']['selector']['count'] == 313
assert len(Q['all_worse_incumbents']) == 3 and len(Q['all_weaker_bounds']) == 40 and len(Q['all_adverse_rows']) == 43
assert len(M['uncapped_all_class_raw_walls']['all_increases_over5s']) == 1
assert not M['uncapped_all_class_raw_walls']['strict_severe']

entries = []
for kind, key, value_key, gap_key in [('Inc.', 'all_worse_incumbents', 'objective', 'primal_gap'),
                                     ('Bound', 'all_weaker_bounds', 'bound', 'dual_gap')]:
    for row in Q[key]:
        canonical = Q['all_rows'][row['instance']]
        assert row['sense'] == canonical['sense']
        entries.append({'instance': row['instance'], 'in_original313': row['in_original_cohort'],
                        'sense': canonical['sense'], 'kind': kind, 'reference_primal': row['reference_primal'],
                        'reference_dual': row['reference_dual'], 'has_reference': row['has_reference'],
                        'base_value': row['raw']['base'][value_key], 'cand_value': row['raw']['cand'][value_key],
                        'base_reference_gap': row[gap_key]['base'], 'cand_reference_gap': row[gap_key]['cand'],
                        'saved_source_row': row})
entries.sort(key=lambda r: (r['instance'], r['kind'] != 'Inc.'))
(OUT / 'quality.tex').write_text(table(
    'All 43 directional adverse cases: three worse incumbents and 40 weaker bounds, without overlap. Nine are inside the original 313-case footprint and 34 outside. Objective sense and membership come directly from canonical saved rows. Reference is the feasible primal value; gaps use saved normalization. Missing and finite values remain distinct, and exact records retain both primal and dual references in analysis.json.',
    'quality', r'@{}p{0.21\textwidth}cclrrrrr@{}',
    'Instance & In313 & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
    [[path(r['instance']), 'yes' if r['in_original313'] else 'no', r['sense'], r['kind'], fmt(r['reference_primal']),
      fmt(r['base_value']), fmt(r['cand_value']), fmt(r['base_reference_gap'],6), fmt(r['cand_reference_gap'],6)] for r in entries]))

views = [('Full', M['full']), ('Original footprint', M['prospective_cohort']['metrics']),
         ('Outside footprint', M['prospective_cohort']['outside_metrics'])]
(OUT / 'summary.tex').write_text(table(
    'Official rounded-CSV results for the primary full set, fixed original footprint and its complement. The footprint is a structural exposure screen, not activation. Full contains the other two rows; these views are not independent samples.',
    'summary', r'@{}p{0.22\textwidth}rlrrrr@{}',
    'View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Full ratio & Common ratio',
    [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),
      fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))

cohort_rows = []
for label, key in [('Full', 'summary'),('Inside313','declared_cohort'),('Outside313','outside_cohort')]:
    x = Q[key]
    for quantity, a, b in [('Paired limits',x['instances'],x['instances']),('Known references',x['with_reference'],x['with_reference']),
                           ('Incumbents',*x['incumbents']),('Mean final gap',*x['final_gap']),
                           ('Mean primal gap',*x['primal_gap']),('Mean dual gap',*x['dual_gap'])]:
        cohort_rows.append([label,quantity,fmt(a,12),fmt(b,12)])
(OUT / 'cohort-quality.tex').write_text(table(
    'Saved paired-limit summaries for full, inside and outside the original footprint. Full contains both partitions. All three mean gaps improve in each view, while the complete adverse table retains individual losses.',
    'cohort-quality',r'@{}lp{0.34\textwidth}rr@{}','View & Quantity & BASE & CAND',cohort_rows))

controls = M['both_completed24_control_contexts']; flip = M['finished_flips'][0]
context = [
    {'label':'Origin BASE','run_id':40616068911,'source':'874','finished':609,'full_ratio':1,'common_ratio':1,
     'footprint_ratio':1,'footprint_common_ratio':1,'maxcsp':flip['raw']['base']},
    {'label':'D1 CAND','run_id':40644002760,'source':'874','finished':controls['D1_full_metrics']['finished']['cand'],
     'full_ratio':controls['D1_full_metrics']['sgm_ratio'],'common_ratio':controls['D1_full_metrics']['both_finished_sgm_ratio'],
     'footprint_ratio':controls['original313_control_metrics']['D1']['original313_footprint']['sgm_ratio'],
     'footprint_common_ratio':controls['original313_control_metrics']['D1']['original313_footprint']['both_finished_sgm_ratio'],
     'maxcsp':controls['D1']['maxcsp']['raw']['cand']},
    {'label':'D2 CAND','run_id':40771856920,'source':'874','finished':controls['D2']['full_metrics']['finished']['cand'],
     'full_ratio':controls['D2']['full_metrics']['sgm_ratio'],'common_ratio':controls['D2']['full_metrics']['both_finished_sgm_ratio'],
     'footprint_ratio':controls['original313_control_metrics']['D2']['original313_footprint']['sgm_ratio'],
     'footprint_common_ratio':controls['original313_control_metrics']['D2']['original313_footprint']['both_finished_sgm_ratio'],
     'maxcsp':controls['D2']['maxcsp']['D2_CAND']},
    {'label':'Separable CAND','run_id':40796984124,'source':'a530','finished':M['full']['finished']['cand'],
     'full_ratio':M['full']['sgm_ratio'],'common_ratio':M['full']['both_finished_sgm_ratio'],
     'footprint_ratio':M['prospective_cohort']['metrics']['sgm_ratio'],
     'footprint_common_ratio':M['prospective_cohort']['metrics']['both_finished_sgm_ratio'],'maxcsp':flip['raw']['cand']},
]
(OUT / 'control-context.tex').write_text(table(
    'Descriptive full-set context against the same fixed origin BASE. Origin ratios of one are identities, not a self measurement. Common ratios use the same 609 BASE finishes. The current feature row repeats this result, not an additional sample. Source abbreviations denote the complete SHAs in the text.',
    'controls',r'@{}p{0.25\textwidth}lrrrrr@{}',
    'Measurement & Source & Finished & Full ratio & Common ratio & MAXCSP (s) & Nodes',
    [[r['label']+' '+path(r['run_id']),r['source'],str(r['finished']),fmt(r['full_ratio'],13),fmt(r['common_ratio'],13),
      fmt(r['maxcsp']['wall'],11),fmt(r['maxcsp']['nodes'])] for r in context]))
(OUT / 'cohort-controls.tex').write_text(table(
    'The same fixed original313 footprint in both baseline controls and the feature measurement. Every row retains148 finished and165 limited cases. These descriptive same-source/profile control observations do not estimate a feature effect or distribution.',
    'cohort-controls',r'@{}p{0.44\textwidth}rr@{}','Measurement & Footprint full ratio & Common148 ratio',
    [[r['label']+' '+path(r['run_id']),fmt(r['footprint_ratio'],13),fmt(r['footprint_common_ratio'],13)] for r in context]))

cost = M['uncapped_all_class_raw_walls']['all_increases_over5s'][0]
(OUT / 'actual-cost.tex').write_text(table(
    'The sole actual uncapped wall increase above five seconds. Rsyn0810m04m is outside313, remains normally limited in both arms and is a maximization model. It gains a finite upper bound while its wall increases. Neither that quality improvement nor the smaller node count removes the elapsed cost or identifies its cause.',
    'cost',r'@{}p{0.42\textwidth}rr@{}','Field & BASE & CAND',
    [[label,fmt(a,13),fmt(b,13)] for label,a,b in [
      ('Wall (s)',cost['raw']['base']['wall'],cost['raw']['cand']['wall']),
      ('Incumbent',cost['raw']['base']['objective'],cost['raw']['cand']['objective']),
      ('Upper bound',cost['raw']['base']['bound'],cost['raw']['cand']['bound']),
      ('Nodes',cost['raw']['base']['nodes'],cost['raw']['cand']['nodes']),
      ('Solver time (s)',cost['raw']['base']['solver_time'],cost['raw']['cand']['solver_time']),
      ('Load time (s)',cost['raw']['base']['load_time'],cost['raw']['cand']['load_time'])]]))

results = r'''\subsection{Final OFF recommendation and measured comparison}

\textbf{Recommend OFF, overriding the numerical ON default.} Canonical
delegated judgment \texttt{eab73aec}, accepted-packet receipt
\texttt{b677d7e5} and independent review \texttt{c759ce64} bind the
decision to run \texttt{40796984124}. The exact mixed-difference
refusal retains its valid preservation argument under the existing grammar,
coefficient and expansion guards. The branch switch remains off and
PR17 remains open and unmerged. This result changes no theory or source.

Candidate \path{a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1} uses the
sole option \path{DISCOPT_SEPARABLE_REFUSAL=1}; BASE is
\path{8740242d1688072bd9b444cc106a5b2370ccad86} with empty options.
The actual profile is harness \path{25583189}, all1609 instances,
60 seconds,24 workers, automatic placement,16000\,MB and recipe
\path{ef1da1dff85c}. The recorded execution window is
\path{2026-10-28T21:38:27.763192} to
\path{2026-10-28T22:25:00.279780}, retained as naive metadata strings
without timezone, overlap, occupancy or causal inference. Automatic
placement does not establish physical affinity or isolation. All1609
complete BASE objects and lines and16090 BASE/reference CSV fields match
one origin BASE from\texttt{40616068911}; independent profile/identity
receipt\texttt{7365ca64} records the match. Cached copies add no samples.

\subsection{The original313 footprint and full outcomes}

The original footprint contains313 models declaring32 through128 original
scalar coordinates. It is an outcome-independent structural exposure
screen, including unsupported and no-refusal controls, not an admission or
activation list. No outcome-selected names replace it. The separate saved
original-DAG census records zero admissions and six earlier flattening
failures. Those are recognition metadata, not an empty footprint, six
current benchmark errors, global inactivity or zero overhead.
All1609 full-set cases remain primary, including all effects outside313;
no main-only or copied/internal-route exemption is inferred.

\input{INCLUDE_PREFIXsummary}

Full verified solves change $608\to609$; including the same one
unverified case, finishes change $609\to610$ and limits $1000\to999$.
Both arms have zero wrong and error results, with no lost or borderline
finish. The313 footprint retains148 solved and165 limited cases in each
arm, with no class or completion change. Official scores use rounded CSV
walls,60 seconds for unfinished results and a one-second shift removed
before division. Full shifted time changes
$21.9987828741\to21.9842183308$ seconds, ratio$0.9993379386762539$;
609 common finishes give$3.6355079440\to3.6299394224$ seconds,
ratio$0.9984682961335161$. Within313, shifted time changes
$19.9910084485\to19.9734088321$ seconds, ratio$0.9991196233830755$;
the148 common finishes give$5.3902857457\to5.3789599225$ seconds,
ratio$0.9978988454753706$. These small timing improvements remain
measured observations. Auxiliary precise-wall summaries, where retained,
are separate calculations and do not replace official rounded-CSV scores.

\subsection{Sole gained finish and the same footprint in both controls}

The sole clear gain is\path{maxcsp-geo50-20-d4-75-36}, outside the
original313 footprint. BASE is normally limited at$61.248663177$ seconds,
with no incumbent or bound and zero nodes. CAND is optimal at
$44.773912805$ seconds and one node, objective zero and bound
$-1.007105427357608\,10^{-12}$, against saved primal/dual zero.
The finished arm is below55 seconds, so the gain is clear and remains in
full totals. It does not create a footprint gain or new positive subset.

\input{INCLUDE_PREFIXcontrol-context}
\input{INCLUDE_PREFIXcohort-controls}

D1 and D2 unchanged-source controls also finish MAXCSP with the same
reported status, objective, bound and one node, at$44.670272084$ and
$44.721387898$ seconds. The original313 footprint in D1 has full/common
ratios$1.000238578707208$/$1.0005697432588623$; D2 has
$0.9988936391314255$/$0.9973598161240522$. This descriptive context
weakens the small observed changes as distinct solver-speed evidence
without proving zero feature effect, nonactivation, identical execution
or a timing cause. The control observations neither replace this feature
measurement nor calibrate a distribution or noise model.

There are three fresh baseline arms: origin BASE, original D1 CAND
\texttt{40644002760}, and D2 CAND\texttt{40771856920}, each counted
once. Administrative recovery\texttt{40655812264} adds none. Neither
the origin feature CAND nor current feature CAND is a baseline replicate.
Historical48-worker self\texttt{40441271447} remains separate from the
actual24-worker profile. No independence, confidence interval, unique
scheduling cause or old-decision rescore is inferred.

\subsection{Every elapsed cost and retained positive quality evidence}

No precise uncapped pair satisfies both$ t_{\rm CAND}>2t_{\rm BASE}$
and$t_{\rm CAND}-t_{\rm BASE}>5$ seconds across all result classes.
The sole increase above five seconds is\path{rsyn0810m04m}, outside313:

\input{INCLUDE_PREFIXactual-cost}

Its wall changes$60.54711262579076\to66.20766767603345$ seconds,
an increase$5.66055505024269$ at ratio$1.0934900906873552$.
Both are normal feasible limited returns, return code zero and not killed.
This maximization model keeps incumbent$6579.902621502044$ and gains
a finite upper bound$13316.785157778659$ from absence, against saved
primal/dual$6581.934408$/$6581.93555$. Nodes decline$1980\to1113$.
The better bound does not erase the elapsed cost, and these counters do
not identify the source or exclude feature overhead. Scoring penalties
do not cap actual observed walls.

There are999 paired limits,957 with known feasible references.
Parsed incumbents fall$564\to563$. All three full mean gaps improve:
final$0.818454774004\to0.817823320292$, primal-reference
$0.463066207814\to0.462940704113$, dual-reference
$0.700763295198\to0.699243674133$. Incumbents improve, worsen,
match or are missing in both on$5/3/556/435$ cases; bounds on
$41/40/661/257$ cases. These favorable aggregate observations remain
explicit alongside every individual deficit.

\input{INCLUDE_PREFIXcohort-quality}

Inside313, all165 paired limits have feasible references and131 incumbents
per arm. There are two better and no worse incumbents, twelve stronger and
nine weaker bounds. Outside313,834 paired limits have792 references,
with incumbents$433\to432$, three better and three worse incumbents,
29 stronger and31 weaker bounds. All three mean gaps also improve in
each partition. These views are contained in the full sample rather than
additional independent observations.

\subsection{All43 directional adverse cases}

Three worse incumbents and40 weaker bounds are disjoint:43 entries
across43 cases. Nine are inside313 and34 outside; all three worse
incumbents are outside. Table~\ref{tab:discopt-separable-407969-quality}
retains every case with canonical membership, objective sense, reference,
finite/missing values and normalized gaps. Exact records preserve both
reference bounds and all999 paired rows, processes, statuses and nodes.
This directional union does not list every possible adverse gap change.

\path{kan_r3_h1_n4} loses its parsed incumbent. The other two remain
finite: minimization\path{kissing2} worsens
$106.7206492407382\to107.84207068273729$ against reference$100$;
\path{sfacloc1_3_80} worsens$8.532742949476514\to8.77202191785124$
against$8.523067051$. No paired incumbent appears, explaining the net
loss of one. Kissing2 has no bound in either arm, while the other two
retain finite lower bounds, including zero for sfacloc.

\path{gabriel09} is the sole finite-bound disappearance. Its canonical
sense is maximization: upper bound$1211.9200000012136$ becomes missing,
against saved primal/dual$116.6153329$/$134.2114367$, with no incumbent
and one node in each arm. The corrected ROOT note-v2\texttt{6afaf487}
retains this direction; its prose-only correction binding\texttt{5ee3008b}
does not alter metrics, quality or decisions. Four finite bounds appear
on\path{autocorr_bern50-38},\path{qap},\path{rsyn0810m04m} and
\path{waterno2_24}. Finite negative, zero and near-zero bounds remain
numbers rather than missing data; a gap of one does not imply absence.

\input{INCLUDE_PREFIXquality}

\subsection{Final OFF override and bounded data acceptance}

The numerical ON default follows bounded correctness, no lost finish or
strict severe slowdown, net gain one and full ratio below$1.01$.
The accepted decision explicitly overrides it to OFF. Small timing changes
and the sole gain also seen in both controls do not establish a distinct
solver-speed benefit. The positive gap means and inside-footprint quality
changes remain credited descriptively, while all43 adverse cases and
the elapsed cost remain charged and their causes unknown.

The accepted preservation argument retains exact univariate recognition
and the oversized-square route before the bounded mixed-difference refusal.
A zero mixed-difference probe is inconclusive; source grammar, degree,
coefficient and expansion limits remain necessary guards. The hook
publishes no fixing, bound or attainer, and cannot repair earlier
additive-flattening or univariate-recursion failures. Existing source
qualification and these data expose no concrete implementation defect or
supported substantial speed revision. The accepted decision preserves the
valid method switched off and unmerged, without a speculative grammar,
expansion-cap or route change, earlier-recursion repair or repeat experiment.

Primary DATA receipt\texttt{b6f0e800}, independent full reader
\texttt{2a0bab8b} and ROOT receipt\texttt{f0c1c703} retain distinct
roles. This report does not repeat their3218-record classification.
Each arm has1605 normal zero returns and the same four return-code-$-9$
kills:\path{acopf_caseactivsg70k_qcqp},\path{autocorr_bern30-30},
\path{watercontamination0202} and\path{watercontamination0303}.
All remain limited; the first has parsed time-limit status before the
kill and the others lack parsed status. Retained warnings or partial
output do not establish a finish.

\path{ball_mk4_15} remains unverified infeasible in both arms, without
a feasible reference primal and with finite reference dual$58.828859$;
these references do not verify infeasibility. Version/concurrency fields
are consistency checks, not unique source identity. Complete ordinary
logs, original final points and whole-call traces are absent, so bounded
DATA PASS is no fresh point-feasibility or global correctness proof.
Original footprint, controls, prior judgments and historical SCIP source
epochs remain unchanged. This recommendation performs no default flip,
tag, freeze, merge, scheduling or source action and supplies no pooled
feature-effect or variation-distribution claim.
'''.replace('INCLUDE_PREFIX',PREFIX)
# Insert spaces in compact source text before printing, without touching values.
for before,after in [('all1609','all 1609'),('All1609','All 1609'),('seconds,24','seconds, 24'),('placement,16000','placement, 16000'),
('and16090','and 16090'),('from\\texttt','from \\texttt'),('receipt\\texttt','receipt \\texttt'),
('original313','original 313'),('contains313','contains 313'),('declaring32','declaring 32'),('through128','through 128'),
('outside313','outside 313'),('The313','The 313'),('retains148','retains 148'),('and165','and 165'),('walls,60','walls, 60'),
('ratio$','ratio $'),('give$','give $'),('Within313','Within 313'),('the148','the 148'),('is\\path','is \\path'),
('at$','at $'),('below55','below 55'),('ratios$','ratios $'),('CAND\\texttt','CAND \\texttt'),
('recovery\\texttt','recovery \\texttt'),('Historical48','Historical 48'),('self\\texttt','self \\texttt'),('actual24','actual 24'),
('both$','both $'),('and$','and $'),('changes$','changes $'),('increase$','increase $'),('incumbent$','incumbent $'),
('bound$','bound $'),('primal/dual$','primal/dual $'),('decline$','decline $'),('are999','are 999'),('limits,957','limits, 957'),
('fall$','fall $'),('final$','final $'),('on$','on $'),('Inside313','Inside 313'),('all165','all 165'),('and131','and 131'),
('Outside313,834','Outside 313, 834'),('have792','have 792'),('incumbents$','incumbents $'),('and31','and 31'),
('All43','All 43'),('and40','and 40'),('disjoint:43','disjoint: 43'),('across43','across 43'),('inside313','inside 313'),
('and34','and 34'),('all999','all 999'),('minimization\\path','minimization \\path'),('reference$','reference $'),
('worsens$','worsens $'),('against$','against $'),('note-v2\\texttt','note-v2 \\texttt'),('binding\\texttt','binding \\texttt'),
('on\\path','on \\path'),('},\\path','}, \\path'),('below$','below $'),('all43','all 43'),('DATA receipt\\texttt','DATA receipt \\texttt'),
('their3218','their 3218'),('has1605','has 1605'),('kills:\\path','kills: \\path'),('and\\path','and \\path'),('dual$','dual $')]:
    results=results.replace(before,after)
(OUT/'results.tex').write_text(results)

analysis={'kind':'External accepted separable-refusal saved-data and final-decision transcription, no new data/source audit',
 'run_id':40796984124,'recommendation':'off','numerical_default':'on','explicit_default_override':True,
 'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},
 'full':M['full'],'original313_footprint':M['prospective_cohort'],'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],
 'all_finish_changes':M['finished_flips'],'all_actual_costs':M['uncapped_all_class_raw_walls'],'paired_limit_summary':Q['summary'],
 'inside313_quality':Q['declared_cohort'],'outside313_quality':Q['outside_cohort'],'all43_directional_entries':entries,
 'all999_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},
 'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'completed_control_contexts':controls,'four_displayed_context_rows':context,'historical48_role':M['historical48_reference'],
 'accepted_source_opportunity_scope':J['source_opportunity_assessment'],
 'note_correction':{'current_note':str(R/'root-metrics-note-v2.md'),'sha256':sha(R/'root-metrics-note-v2.md'),
                    'binding':str(R/'note-correction-binding-v1.json'),'scope':'Gabriel09 maximization upper bound disappearance clarified in note prose only; saved metrics/quality unchanged.'},
 'limits':'Original313 exposure is not admission/activation;0source admissions/6earlierflattenfailures are distinct current0errors. No cause/noise distribution/oldrescore/newsource action.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,JFILE,JD/'accepted-final-packet-v1.json',JD/'judgment-narrative-v1.md',JD/'review-independent-v1.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v2.md',R/'root-metrics-note-v1.md',R/'note-correction-binding-v1.json',R/'root-evidence-index-v1.json',
 R/'cohort-selector-v1.json',R/'prospective-footprint-v1.txt',R/'prospective-manifest-v1.json',R/'author-quality-crosscheck-v1.json',
 AUDIT/'author-audit/facts.md',AUDIT/'author-audit/audit-data.json',AUDIT/'author-audit/data-audit-receipt-v1.json',AUDIT/'author-audit/evidence-index.json',
 AUDIT/'author-audit/all-adverse.md',AUDIT/'independent-reader/data-receipt-v1.json',AUDIT/'independent-reader/supporting-receipt-v1.json',
 C/'scheduling-transition/review-discopt-separable-actual-40796984124.json',Path(controls['D1']['control_snapshot']),Path(controls['D2']['snapshot']),Path(controls['D2']['DATA_receipt'])]
w=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-separable-refusal');inputs.extend(w/'40796984124'/n for n in ['summary.json','instances.csv','report.md','run.json']);inputs.append(w/'declaration/affected.txt')
outputs=[OUT/n for n in ['results.tex','summary.tex','quality.tex','cohort-quality.tex','control-context.tex','cohort-controls.tex','actual-cost.tex','analysis.json']]
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External final-decision draft; focused independent saved/printed review pending',
 'run_id':40796984124,'recommendation':'off','numerical_default':'on','explicit_default_override':True,'accepted_judgment':analysis['accepted_judgment'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,
 'full':M['full'],'footprint_metrics':M['prospective_cohort']['metrics'],'quality_summary':Q['summary'],
 'coverage_checks':{'full':1609,'original_footprint':313,'footprint_finished':[148,148],'source_admissions':0,'earlier_census_failures':6,'current_errors':0,
 'gains':1,'gain_inside313':False,'losses':0,'borderlines':0,'wrong':0,'actual_over5_costs':1,'strict_severe':0,'paired_limits':999,'known_refs':957,
 'worse_incumbents':3,'weaker_bounds':40,'directional_entries':43,'distinct_cases':43,'inside_adverse':9,'outside_adverse':34,
 'inside_better_incumbents':2,'inside_worse_incumbents':0,'inside_stronger_bounds':12,'inside_weaker_bounds':9,
 'incumbent_appearances':[],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances']},
 'objective_sense_authority':"Every table sense and313membership copy canonical all_rows[name] directly; gabriel09 MAX bound loss retained, corrected note-v2 used.",
 'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},
 'positive_evidence_retained':'All3 full quality means improve;inside2better0worseinc/12stronger9weakerbounds;solecost also gainsfiniteMAXupperbound. No causal or uniform-improvement inference.',
 'note_correction':analysis['note_correction'],'new_audit_or_calculator':'None: saved metrics/labels/values transcribed;no raw3218/source/proof/test/census replay.',
 'peer_review':{'status':'pending'},'actions':['Read final accepted saved metrics/quality/note-v2/decision/control records','Write external complete result/table/analysis/checklist fragments'],
 'excluded_actions':['Sharedreport edits','Raw3218 audit','Source/proof/census work','Tests','Solves','Variant/rerun','PDFbuild','Newjudgment/default/tag/freeze/merge/scheduling action'],'findings':[]}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Separable refusal final saved-data report packet

Accepted OFF overrides numerical ON, bound to canonical eab73aec, accepted packet b677d7e5 and independent review c759ce64. This writer transcribes the accepted decision, without a new source or performance judgment.

| Record | Retained scope |
|---|---|
| Full results |609→610, official full/common ratios0.9993379386762539/0.9984682961335161; sole MAXCSP outside313 also attained by D1/D2 |
| Original footprint |313 declaring32–128 original scalar coordinates,148→148 finishes;0sourceadmissions/six earlier flattenfailures are distinct current0errors |
| Footprint results |Ratios0.9991196233830755/0.9978988454753706; samefootprint D1/D2 descriptive contexts retained |
| All quality |3 worse incumbents+40 weaker bounds=43 disjoint cases;9inside34outside;one incumbent andonefinite bound disappear |
| Positive quality |All3 mean gaps improve;inside2better0worseinc,12stronger9weakerbounds;partition means retained |
| Sole elapsed cost |Rsyn0810m04m MAX,outside313,+5.66055505s/<2x,sameinc/newfiniteupperbound/nodes1980→1113; no cause claim |
| Sense correction |Gabriel09 remains canonicalMAX upperbound→missing;ROOTnote-v2 iscurrent, v1prose/history unchanged |
| Other qualifications |4kills/arm andunverifiedball retained;DATA scope notoriginal-point/globalcorrectness proof |
| Boundaries |Footprintnotadmission/activation;nocopied/internal exclusion,statisticaldistribution,noiseref,oldrescore or source variant |

Eight preferred outputs retain full/footprint/complement metrics, all43 adverse entries with membership and canonical sense,18paired-quality summary rows,four full-control contexts,four footprint-control contexts,six fields oftheactualcost and exact saved analysis. All999 quality rows remain bound by canonical file/hash. Existing proof and source guards remain untouched.

Include prefix: `data/discopt-separable-refusal/local/decision-evidence/`. No raw reclassification, source/proof/census/test replay, solve, shared edit or PDF build occurred. Focused independent saved/printed and accepted-decision prose review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
