"""External pending AB5 aliases report from frozen accepted DATA records."""
from pathlib import Path
import csv,datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'binary-aliases/scip-corrected-ab5d7f0d';R=P/'root-metrics-40809990538';AR=P/'decision-investigation/40809990538/author-audit';IR=P/'decision-investigation/40809990538/independent-reader'
OUT=C/'scip-baseline-transition/report-preparation/scip-aliases-corrected-40809990538';OUT.mkdir(parents=True,exist_ok=True)
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';WFILE=AR/'retained-warning-reconciliation-v1.json';PDFILE=AR/'process-warning-disposition-v1.json'
read=lambda p:json.loads(p.read_text())
M=read(MFILE);Q=read(QFILE);A=read(AFILE);W=read(WFILE);PD=read(PDFILE);I=read(R/'root-evidence-index-v1.json')
PREFIX='data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence/'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40809990538/run.json')];assert len(data_paths)==1
DATA=data_paths[0];csvrows={r['instance']:r for r in csv.DictReader((DATA/'instances.csv').open())}
names=M['prospective_cohort']['selector']['names'];cohortrows=[csvrows[n] for n in names]
assert len(names)==57 and 'fuzzy' not in names and M['recommendation'] is None
assert len(M['finished_flips'])==5 and len(Q['all_worse_incumbents'])==23 and len(Q['all_weaker_bounds'])==234 and len(Q['all_adverse_rows'])==247

def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-aliases-ab5-408099-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
noise=M['current_AB5_self_noise'];full=M['full'];cohort=M['prospective_cohort']['metrics']
(OUT/'summary.tex').write_text(table('Official rounded-CSV feature and accepted AB5 self-reference scores. Full and matching original 57 views are distinct, share observations and are not independent repetitions. Recommendation remains pending.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',
 [[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in [('Feature full',full),('Feature original 57',cohort),('AB5 self full',noise['full']),('AB5 self same 57',noise['original57'])]]))
(OUT/'cohort.tex').write_text(table('All 57 unchanged prospective cases, once. Times and gaps are recorded CSV fields; nodes are native totals. The three new finishes require search, not zero nodes. Refused and unchanged cases remain; this is not an activation list. A dash denotes an absent CSV gap, not a reconstructed zero.',
 'cohort',r'@{}p{0.25\textwidth}llrrrrrr@{}','Instance & BASE & CAND & BASE & CAND & BASE & CAND & BASE & CAND',
 [[path(r['instance']),r['base_class'],r['cand_class'],r['base_time'],r['cand_time'],fmt(r['base_gap'],6),fmt(r['cand_gap'],6),fmt(r['base_nodes']),fmt(r['cand_nodes'])] for r in cohortrows],
 r' & \multicolumn{2}{c}{Class} & \multicolumn{2}{c}{Time (s)} & \multicolumn{2}{c}{Gap} & \multicolumn{2}{c}{Nodes}'))
gains=[r for r in M['finished_flips'] if r['direction']=='gain'];losses=[r for r in M['finished_flips'] if r['direction']=='loss'];assert len(gains)==3 and len(losses)==2
assert [r['raw']['cand']['nodes'] for r in gains]==[1099,1116,20]
(OUT/'gains.tex').write_text(table('All three clear gains, inside the original 57. Actual uncapped walls remain separate from rounded CSV scoring. Every candidate is optimal, but the gains retain nonzero search nodes.',
 'gains',r'@{}p{0.29\textwidth}rrrrr@{}','Instance & BASE (s) & CAND (s) & BASE nodes & CAND nodes & Ref. primal',
 [[path(r['instance']),fmt(r['raw']['base']['wall'],11),fmt(r['raw']['cand']['wall'],11),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes']),fmt(r['reference']['primalbound'])] for r in gains]))
scalarrows=[]
for r in gains:
 for arm,label in [('base','BASE'),('cand','CAND')]:
  x=r['raw'][arm];ref=r['reference'];scalarrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else '',fmt(ref['dualbound']) if arm=='base' else ''])
(OUT/'gain-values.tex').write_text(table('Both native status/scalar tuples and original-sense references for the three gains. Saved scalar/reference checks are not fresh original final-point reconstruction.',
 'gain-values',r'@{}p{0.25\textwidth}p{0.17\textwidth}rrrr@{}','Instance (sense) & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual',scalarrows))
lossrows=[]
for r in losses:
 assert r['borderline'] and not r['in_original_cohort']
 for arm,label in [('base','BASE'),('cand','CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual proof losses, outside the original 57. Both BASE finishes exceed 55 seconds and are borderline under the fixed protocol. Their raw loss counts, changed nodes and open candidate bounds remain; equal incumbents do not establish inactivity or remove either loss.',
 'losses',r'@{}p{0.18\textwidth}p{0.18\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense']
  entries.append({'instance':r['instance'],'in_original57':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']})
assert len(entries)==257 and len({r['instance'] for r in entries})==247 and len(overlap)==10
(OUT/'quality.tex').write_text(table('All 257 directional entries across 247 adverse paired-limit cases: 23 worse incumbents and 234 weaker bounds, with ten overlapping names. The adverse union contains 13 original-cohort and 234 outside cases. Membership and objective sense copy canonical rows, including missing-reference cases. Reference is feasible primal; exact analysis retains both references, processes and finite/missing fields.',
 'quality',r'@{}p{0.21\textwidth}cclrrrrr@{}','Instance & In 57 & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',
 [[path(r['instance']),'yes' if r['in_original57'] else 'no',r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
qrows=[]
for name,q in [('Full',Q['summary']),('Inside 57',Q['declared_cohort']),('Outside 57',Q['outside_cohort'])]:
 for field,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]:qrows.append([name,field,fmt(b,12),fmt(c,12)])
(OUT/'quality-summary.tex').write_text(table('Saved paired-limit summaries. All three full-set means worsen. Inside 57, final/primal means worsen but dual improves; outside means all worsen. These overlapping views are not independent samples, and no mean erases individual deficits.',
 'quality-summary',r'@{}lp{0.34\textwidth}rr@{}','Scope & Quantity & BASE & CAND',qrows))
wrong_rows=[];error_rows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];iswrong=r['base']['class']=='wrong'
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','CAND')]:
  x=r[arm];(wrong_rows if iswrong else error_rows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table('All four inherited wrong flags in accepted frozen AB5 self BASE and both current arms. Each is minimization, optimal, nonkilled, return zero and objective equal to bound. Every nonclock tuple is individually matched; the flags remain under the recorded checker without fresh final-point reconstruction.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrong_rows))
(OUT/'error-canaries.tex').write_text(table('All seven inherited errors, individually matched to accepted self. Each is minimization, nonkilled and lacks parsed final status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 with parsed scalars. A dash is missing data.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',error_rows))
(OUT/'warnings.tex').write_text(table("All seven retained startup-warning frames. Six match accepted self literal lines; the 25k candidate frame is newly retained and separately reviewed. Every frame also contains ``all 1 solutions given by solution candidate storage are infeasible''. These reject initial candidates before presolving, not final incumbents or infeasibility certificates. No match for 25k is not proof of first occurrence because full normal self stdout is unavailable.",
 'warnings',r'@{}p{0.25\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',
 [[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_retained_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in W['frames']]))
cost=M['uncapped_all_class_raw_walls']['all_increases_over5s'][0];b=cost['raw']['base'];c=cost['raw']['cand']
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'actual-cost.tex').write_text(table(r'The sole uncapped wall increase above five seconds: telecomsp\_nor\_sun, outside 57. Both are normal limited returns, with no incumbent/bound and zero nodes. The real extra 5.336446005 seconds remains despite a ratio below two. Cause and marginal aliases cost are unknown.',
 'cost',r'@{}p{0.43\textwidth}rr@{}','Field & Current BASE & Aliases CAND',[[label,fieldval(b,key),fieldval(c,key)] for label,key in fields]))
proc=PD['new_process_case'];current=proc['current'];self25=proc['accepted_self_both_arms']
(OUT/'new-process.tex').write_text(table(r'New watchdog identity on acopf\_caseactivsg25k\_qcqp, absent from both accepted self kill sets. Current BASE is the exact reused self BASE. The additional 1.970933434 seconds is below the wall gate, but loss of normal return and final parsed status/nodes remains adverse. Same missing incumbent/bound values do not remove that process deficit.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Aliases CAND',[[label,*[fieldval(x,key) for x in [self25['base'],self25['cand'],current['base'],current['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source aliases evidence; judgment pending}

\textbf{The performance recommendation is pending.} This section preserves
complete recorded DATA for aliases run \texttt{40809990538}; it does not
infer ON or OFF. The measured branch default remains off and PR 6 remains
open and unmerged. Earlier ada/a2a/a767 measurements, losses, structural
revision and advice, together with the unmeasured a734/820 package, remain
append-only history and provide no current BASE or noise credit.

Candidate \path{2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/binaryaliases/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
automatic placement and 16000\,MB, with recipe \path{ec76801e5129}.
The window \path{2026-10-29T00:22:30.229201} to
\path{2026-10-29T01:00:32.459340} retains naive metadata strings;
no timezone, occupancy, overlap or cause inference is made.
CPU null requests automatic placement, not observed affinity or isolation.

Every one of the 1609 actual BASE objects and lines and 16090
BASE/reference CSV fields matches accepted own BASE \texttt{40779254550}.
Reuse records its exact naive measured string
\path{2026-10-28T20:51:00.895387}; no fresh BASE is measured here.
Identity \texttt{1094ab89}, freeze \texttt{aefbdd9f} and ledger-row-44
acknowledgement \texttt{cf7d1adb} retain distinct roles. Old a767/820
records, self \texttt{40077599340} and origin \texttt{40616061160}
are not current comparisons or noise inputs.

\subsection{Full results, all 57 prospective cases and self-reference}

The exact original 57 names remain frozen under hash \texttt{df67b0f0},
comprising 23 objective and 34 endpoint-equality models. Refusals and
unchanged controls remain in the list; it is neither selected by current
outcomes nor activation telemetry. \path{fuzzy} is separate full-run
reader qualification, not one of the 57. Additive clarification
\texttt{c9f578c7} corrects older six-row and fuzzy-membership wording,
without changing any list, scalar, score or cohort.

All 1609 cases remain primary. Aliases permits ordinary plugin/problem
copies under the reviewed ownership, native source/store and strong-dual
guards. The Boolean/grid main-instance-only restriction is not imported.
The existing endpoint identities preserve feasible points; objective
identities preserve an optimum under their captured full-cube and
strong-dual proof. Structural scope and selected local checks establish
neither runtime activation nor whole-solve zero cost. This saved-data
section changes no proof, publication or point-validation contract.

\input{INCLUDE_PREFIXsummary}

Full verified finishes change $798\to799$, limits $800\to799$, with
four wrong flags, seven errors and no unverified case in each arm.
Three clear gains inside 57 and two borderline losses outside 57 give
raw net $+1$; the losses are not deleted from the counts.
Full shifted time worsens $13.0399475042\to13.0929836239$ seconds,
ratio $1.0040672034614975$. Common-796 time also worsens,
$2.1318369436\to2.1845326679$ seconds, ratio $1.0247184591259775$.

The original 57 improve $16\to19$ finishes and $41\to38$ limits, with
no cohort loss. Their shifted time is $32.4473443116\to27.5529249699$
seconds, ratio $0.8491580915027527$; common-16 time is
$6.1718408478\to5.4244347512$ seconds, ratio $0.8789006205761412$.
Outside 57, finishes fall $782\to780$, with shifted-time ratio
$1.0105421090692646$ and common-780 ratio $1.0288389439078192$.

Official metrics use rounded CSV times for finished results, 60 seconds
for unfinished results, and a one-second shift removed before ratios.
Precise-wall summary arithmetic is separate. Accepted AB5 self on the
same 57 names remains $16\to16$, with ratios $0.9994294342042372$ and
common-16 $0.9977102607243139$. Full-self ratios $1.0002244773630575$
and $1.000615502819398$ do not replace that matching cohort calibration.
These are observed reference rows, not an independent sample distribution,
confidence interval or unique-cause estimate. No new control is included
or assumed in this pending packet.

\input{INCLUDE_PREFIXcohort}

All 57 rows are shown once, including unchanged limits and adverse gaps,
times and node progress. The three gained finishes require native search;
none is reported as a zero-node exact-optimum solve.

\subsection{Three clear target gains and both actual proof losses}

\input{INCLUDE_PREFIXgains}
\input{INCLUDE_PREFIXgain-values}

The two maximization \path{chimera_k64maxcut-01} and
\path{chimera_k64maxcut-02} cases finish at actual times
$6.2715795720$ and $6.1719747360$ seconds, with objective and bound
$23.6$ and 1099/1116 nodes. \path{ising2_5-300_5555} finishes at
$2.0664828380$ seconds with value $8579363$ and 20 nodes.
Their BASE records are limited above 60 seconds. Saved reference pairs
support the optimal scalar values. These measured completions are not
complete presolver or copied-instance activation telemetry.

\input{INCLUDE_PREFIXlosses}

Both losses remain outside 57. \path{blend480}, a maximization model,
changes from optimal at $58.99145361990668$ seconds and 7357 nodes to
limited at $60.051560359075665$ seconds and 6770 nodes. The incumbent
stays $9.2266004024255$ but the candidate upper bound is
$9.64136620021135$, against saved feasible reference $9.2266$.
\path{fo8}, minimization, changes from optimal at $58.48289264505729$
seconds and 65082 nodes to limited at $60.045517090009525$ seconds and
63414 nodes. Its incumbent remains $22.3818959431557$, but the candidate
lower bound is $20.6435655383611$, against reference $22.38189652$.

Each BASE proof finishes after 55 seconds and is borderline under the
fixed protocol. That classification does not erase either actual proof
loss, changed node progress or open candidate bound. Runtime cause and
marginal aliases cost remain unresolved. Unchanged incumbents and source
scope do not prove inactivity or provide an exemption.

\subsection{Actual telecom cost and new watchdog identity}

The all-class uncapped scan finds no pair satisfying both
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
The only increase above five seconds is outside 57:

\input{INCLUDE_PREFIXactual-cost}

\path{telecomsp_nor_sun} changes $100.30121197295375\to105.63765797810629$
seconds, an additional $5.33644600515254$ seconds, ratio
$1.05320420262311$. Both are normal \path{time_limit} returns, with
no incumbent or bound and zero nodes. Parsed solver time changes
$92.2\to97.29$ seconds. Its actual cost remains despite the ratio below
two; source or elapsed-time cause is not identified.

A separate adverse process change occurs on
\path{acopf_caseactivsg25k_qcqp}, a \emph{new} watchdog-kill identity
absent from both accepted self kill sets:

\input{INCLUDE_PREFIXnew-process}

Current BASE is normal \path{time_limit} at $118.15945666702464$
seconds, zero nodes and parsed solver time $115.31$ seconds.
CAND is killed with return $-9$ at $120.1303901008796$ seconds and
no final parsed status, scalars or nodes. The extra $1.97093343385496$
seconds, ratio $1.016680285179451$, falls below the strict wall gate,
but the process deterioration and loss of final fields remain real.
Accepted self CAND returned normally at $117.86227165278979$ seconds
and zero nodes. This is not a known-kill waiver.

Its retained tail rejects an initial candidate with right-side violation
$0.0361582299280353$, then enters presolving and symmetry computation.
The rejection precedes presolving and describes neither an accepted final
incumbent nor an infeasibility certificate. The frame is newly retained
for this case. Normal self runs lack full retained stdout, so missing
older tail lines do not prove this was its first occurrence.
The killed record has no final solution tuple.

The initial author screen \texttt{744d32d4} remains immutable as
\texttt{UNRESOLVED}; the initial independent screen also remains unchanged.
Separate process-warning dispositions \texttt{dbbaf610} and
\texttt{7136fd58} explicitly resolve the recorded class/process issue.
Final raw DATA \texttt{9d03fbf1} and independent DATA \texttt{a337e10a}
bind that additive review rather than silently changing the primary
screen to PASS. Recorded harness-255 watchdog and parser rules classify
this killed record as limited. No new wrong/error, parser or provenance
contradiction is established, without identifying the cause or making a
performance, source-release or global correctness judgment.
Recorded consistency does not establish source safety or harmlessness and
does not recommend releasing any source-anomaly or performance hold.

Kills total $5\to6$. All five actual BASE kill identities persist.
Accepted self CAND had killed \path{acopf_caseactivsg70k_qcqp}; the
current candidate instead returns a normal $70.86950151599012$-second,
zero-node limit there. This recovery does not offset or excuse new 25k.
BASE has 1602 zero returns, two return-255 errors and five return-$-9$
kills; CAND has 1601, two and six. Counts alone conceal changed identities.

\subsection{All adverse quality and parsed availability}

There are 797 paired limits, 754 with known feasible references.
Incumbents remain 630: four better, 23 worse, 603 same and 167 absent in
both. Bounds have ten better, 234 worse, 493 same and 60 absent in both.
No parsed incumbent or finite bound appears or disappears within these
paired scalar comparisons. This does not negate 25k's separate loss of
normal return and final status/nodes.

\input{INCLUDE_PREFIXquality-summary}

All three full-set means worsen: final gap
$0.6484434207622217\to0.6507286031554411$, primal distance
$0.3271232646905587\to0.32875716944358246$ and dual distance
$0.5120033964545639\to0.513788063622762$.
Inside 57, 38 pairs retain 34 incumbents: four better, six worse, 24 same
and four absent; eight bounds improve and nine weaken. Inside final and
primal means worsen, while dual distance improves. Outside 57, 759 pairs
have 716 references and 596 incumbents: zero better/17 worse incumbents,
and two better/225 weaker bounds. These distances to saved feasible
references are descriptive, not independent proof deficits.

The 23 worse incumbents and 234 weaker bounds have ten overlapping names:
257 directional entries across 247 cases. The adverse union has 13 cases
inside 57 and 234 outside. That outside-case count happens to equal the
full weaker-bound count; these are different sets.

\input{INCLUDE_PREFIXquality}

The maximization Selby rows illustrate material finite incumbent losses.
\path{chimera_selby-c16-01} falls $187.1\to64.3712023148148$ against
reference $746.4$. \path{chimera_selby-c8-onc8-01} falls
$157.7\to149.7$ against $178.9$, and
\path{chimera_selby-c8-onc8-02} falls $148.697002863295\to86.6$
against $169.7$. These are not only missing or near-zero values.
All directions, original senses, memberships, references, processes and
node totals remain in the exact packet. Missing feasible references do
not default objective sense; for example \path{mpbp_19} and
\path{mpbp_31} retain canonical maximization. Missing normalized gaps
remain missing. No row is dismissed by membership, refusal scope,
possible copied activity, small elapsed change or aggregate target gains.
Individual causes remain unknown.

\subsection{Inherited failures, warning evidence and pending judgment}

Both arms retain four wrong flags and seven errors. All eleven nonclock
tuples and known error signatures individually match accepted frozen AB5
self. Existing reference/tolerance, unsupported-reader, numerical-LP and
documented public-API limitations remain explicit.

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

The flags remain wrong under the recorded checker, without fresh final
original-point reconstruction. \path{ex7_3_5} retains accepted AB5 value
$1.20596419925727$ and 6695 nodes. The four tanh-reader cases and
\path{fuzzy}'s vararg failure have no parsed final status or scalars despite
return zero. \path{batchs201210m} retains LPERROR $-6$, node 688/LP 2021,
primal 2295891 and dual 2287345; \path{wastewater12m2} retains LPERROR
$-6$, node 1616/LP 8016, primal 2354.342 and dual 693.0847.
Both numerical-error processes return 255. LP numbers are counters, not
error codes. The producer remains unresolved; bounded API review supplies
no new-failure waiver, 62 PASS or global bug-free claim.

\input{INCLUDE_PREFIXwarnings}

Six retained startup-warning frames match self literal lines. The new
25k frame remains separate under its explicit disposition. None reports
an accepted final infeasible incumbent. Truncated tails and scalar DATA
do not reconstruct full stdout, every callback or original final points.

Final supporting author receipt \texttt{d314577b}, facts
\texttt{1b3bcd68} and index \texttt{25bf7e8c}, with independent
supporting receipt \texttt{c0cafd24}, retain that recorded-consistency
qualification without a hold-release or harmlessness inference.
Final ROOT DATA \texttt{58915936} binds exact metrics, quality and both
full readers after the additive process resolution. This report does not
repeat the 3218 raw classifications or source/proof/test qualification.
An immutable metrics interpretation field still carries copied ``grid''
and ``main-instance'' prose. The current ROOT note and actual aliases
source contract establish the ordinary-copy scope stated above; that
stale wording changes no numeric payload or source and is not imported.
The earlier six-row/fuzzy clarification also remains additive.

A separately accepted adjudicator packet must supply any final
performance recommendation. Until then, these full counts, both proof
losses, the new watchdog risk, telecom cost and all 247 adverse cases are
saved evidence, not an ON/OFF decision. No new queue, root-availability,
PDF or prose gate is introduced, and no merge, branch-default flip,
old-source rescore or combined-feature claim is made.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External pending current-AB5 aliases saved DATA transcription; no performance judgment inferred','run_id':40809990538,'source_epoch':M['source_epoch'],'recommendation':'pending','numerical_default':None,'accepted_judgment':None,
 'full':M['full'],'original57_cohort':M['prospective_cohort'],'all57_original_cohort_rows':cohortrows,'all3_gains':gains,'both2_borderline_losses':losses,
 'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'current_AB5_self_noise':noise,
 'paired_quality_summary':Q['summary'],'inside57_quality':Q['declared_cohort'],'outside57_quality':Q['outside_cohort'],'all257_directional_entries':entries,'all247_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,
 'all797_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':W,'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],
 'initial_raw_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'additive_new_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'saved_record':PD},
 'source_copy_scope':'Ordinary aliases plugin/problem copies remain eligible under reviewed ownership/source/native-store/strong-dual guards. No imported Boolean/grid main-only rule; no runtime activation or zero-cost claim.',
 'immutable_interpretation_caveat':'M prospective_cohort.interpretation contains copied grid/main-instance prose. Preserve exact M; current ROOT note4526/source contract supplies ordinary-copy scope. Additive c9f covers earlier six/fuzzy wording but not this interpretation field.',
 'precision_roles':'Official CSV scores separate precise-wall summary arithmetic. Matching57 frozen self separate fullself. No old epoch substitute or control result assumed.',
 'limits':'Pending performance advice; DATA contract PASS not final-point/global correctness, no new source/variant/experiment or queue gate.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,WFILE,PDFILE,IR/'process-warning-disposition-v1.json',AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'classification-reader.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',R/'cohort-noise-calibration-v1.json',R/'original-cohort57-v1.txt',R/'cohort-selector-v1.json',R/'preparation-wording-clarification-v1.json',
 AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',IR/'supporting-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-aliases-actual-40809990538.json',
 C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',
 P/'decision-investigation/40809990538/preparation/metadata-archive/current_whole_independent_review.json',P/'decision-investigation/40809990538/preparation/metadata-archive/current_whole_SOL_review.json',P/'decision-investigation/40809990538/preparation/metadata-archive/current_author_qualification.json']
for d in [DATA,Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','gains.tex','gain-values.tex','losses.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-cost.tex','new-process.tex','analysis.json']]
tex_issues=[]
for f in OUT.glob('*.tex'):
 for line_no,line in enumerate(f.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):tex_issues.append((f.name,line_no,'unescaped underscore'))
assert not tex_issues,tex_issues
checks={'full':1609,'original_cohort':57,'full_finished':[798,799],'cohort_finished':[16,19],'clear_gains':3,'gain_candidate_nodes':[1099,1116,20],'raw_losses':2,'both_losses_outside57':True,'both_losses_borderline':True,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'historical_matched_warning_frames':6,'new_warning_frames':1,'new_watchdog_name':'acopf_caseactivsg25k_qcqp','actual_over5_costs':1,'strict_severe':0,'paired_limits':797,'known_refs':754,'worse_incumbents':23,'weaker_bounds':234,'directional_entries':257,'distinct_adverse_cases':247,'overlap_names':overlap,'inside_adverse':13,'outside_adverse':234,'all_three_full_quality_means_worsen':True,'no_parsed_incumbent_or_finite_bound_availability_change':True,'new_process_final_status_nodes_lost':True}
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External pending performance judgment draft; focused independent saved/printed review pending','run_id':40809990538,'recommendation':'pending','numerical_default':None,'accepted_judgment':None,
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original57_metrics':cohort,'current_same 57_self_metrics':noise['original57'],'current_full_self_metrics':noise['full'],'quality_summary':Q['summary'],'coverage_checks':checks,
 'objective_sense_authority':'Every quality sense directly copies canonical all_rows; missing references never default to MIN. mpbp_19/mpbp_31 remain MAX.',
 'initial_and_final_data_roles':analysis['initial_raw_screen'],'additive_process_resolution':{'path':str(PDFILE),'sha256':sha(PDFILE),'independent_sha256':sha(IR/'process-warning-disposition-v1.json')},
 'copy_scope':analysis['source_copy_scope'],'immutable_interpretation_caveat':analysis['immutable_interpretation_caveat'],
 'tex_preflight':{'bare_underscore_issues':tex_issues,'plain_prose_spacing':'Ordinary prose counts separated; established source/model/version IDs unchanged.'},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'peer_review':{'status':'pending'},'findings':[],
 'excluded_actions':['Performance ON/OFF inference','New raw 3218 classification','Source/proof/census/tests/solves','New report calculator replay','Shared report edits','Remote/queue/tag/cache/freeze/default/merge action','Prior decision rescore']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 aliases pending saved DATA packet

Performance recommendation remains pending. No numerical or final default is inferred. Final ROOT 58915936, M 3c2f89a6, Q ebc7df39 and note 4526b804 bind exact 2bae/AB5, run 40809990538 and PR 6, with branch default off and PR unmerged.

| Required record | Retained scope |
|---|---|
| Outcomes | Full 798→799 from three clear gains and both outside-57 borderline losses; full/common ratios 1.0040672034614975/1.0247184591259775 worsen |
| Original cohort | All 57 rows once, 16→19; ratio 0.8491580915027527/common 0.8789006205761412; gain nodes 1099, 1116 and 20, not zero |
| Matching self | Same 57 ratios 0.9994294342042372/0.9977102607243139 remain separate from full self; BASE and noise come only from accepted 407792 |
| Proof losses | blend480 MAX and fo8 MIN preserve incumbent but have open candidate bounds; changed native nodes and actual loss counts retained |
| Quality | All 23 incumbent and 234 bound entries, 257 directions/247 cases with ten overlaps; 13 inside and 234 outside; all three full gap means worsen |
| Availability | No paired incumbent/finite-bound change; new 25k separately loses normal return/final status/nodes |
| Actual cost | Telecom +5.336446005s retained; no strict severe pair |
| New watchdog | 25k normal BASE→new candidate kill, not a known kill; +1.970933434s remains process risk below wall gate; six known warning frames plus one new 25k frame |
| DATA lineage | Initial author744d and independent mechanical UNRESOLVED screens remain immutable; explicit dbbaf610/7136 dispositions precede final9d03/a337 DATA |
| Method/copy scope | Existing standalone aliases theory untouched; ordinary copies eligible under same guards, with no Boolean/grid main-only or zero-node claim |

Fourteen preferred outputs include all 57 cohort rows once, all three gains and six gain scalar-arm rows, both losses in four complete arm rows, every 257 directional quality entry, eighteen full/cohort/outside quality-summary rows, eleven individual failure identities in 33 observations, seven literal warning frames, telecom cost and four-observation 25k process tables, plus exact saved analysis. All 797 canonical quality rows remain bound. Senses copy canonical rows directly, including missing-reference MAX cases.

The frozen M interpretation contains copied grid/main-instance prose. Current ROOT note and actual aliases source receipts supply the correct ordinary-copy scope; M bytes remain unchanged. Existing c9f578c7 independently corrects old six-row and fuzzy-membership wording but not that interpretation field. All 57 names/numbers were unchanged. Final supporting receipts d314577b/c0cafd24 bind recorded consistency only, not source safety, harmlessness or hold release. Final recommendation is pending; no further control result is assumed and no queue/prose gate is introduced.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence/`. TeX underscores/prose spacing preflight applied. No raw re-audit, source/math/tests, solve, calculator replay, shared edit or PDF build. Focused independent saved/printed review is pending.
''')
print(json.dumps({'inputs':len(inputs),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
