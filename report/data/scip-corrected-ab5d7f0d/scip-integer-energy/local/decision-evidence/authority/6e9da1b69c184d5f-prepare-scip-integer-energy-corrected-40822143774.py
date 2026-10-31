"""External accepted AB5 integer-energy report from saved canonical records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'integer-energy/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822143774';AR=P/'decision-investigation/40822143774/author-audit';IR=P/'decision-investigation/40822143774/independent-reader';JD=C/'campaign-adjudication/scip-integer-energy-scip-corrected-ab5d7f0d-40822143774'
OUT=C/'scip-baseline-transition/report-preparation/scip-integer-energy-corrected-40822143774';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822143774-v1.json'
M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json');JOIN=read(JD/'control-outside-class-context-v1.json')
CONTROL_FILE=Path(J['completed_control1_context']['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert sha(JFILE)=='31cc33be301ca1b121ffbaec9a9020388c0e9e294b5b1b6115427d5b5303e469'
assert J['accepted_recommendation']==J['numerical_default']=='on' and not J['explicit_default_override'] and J['default_gate_assessment']['loss_explanation_condition_satisfied']
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and J['paired_limit_quality']==Q['summary']
assert len(Q['all_worse_incumbents'])==30 and len(Q['all_weaker_bounds'])==276 and len(Q['all_adverse_rows'])==292
PREFIX='data/scip-corrected-ab5d7f0d/scip-integer-energy/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2.5pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-energy-ab5-408221-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];cohort=M['original_cohort'];ctrlrows={r['instance']:r for r in ctx['current_original_cohort_rows']}
views=[('Feature full',M['full']),('Feature original 6',cohort['metrics']),('Frozen AB5 self full',noise['full']),('Frozen self same 6',noise['original_cohort']),('Control 1 full',ctx['full']),('Control 1 same 6',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV feature, frozen self and completed control views. Finished includes solved and unverified: feature full verified counts are 798 to 797 plus one unverified. Matching-six self is the noise reference; control is descriptive loss/target context only. Shared BASE is counted once, and these views are not independent repetitions.',
 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
(OUT/'cohort.tex').write_text(table('All six unchanged prospective cases, once. Every feature CAND reports native infeasible, zero nodes and no finite objective/bound. Ball15 remains externally unverified, unlike ball10. Times are rounded CSV walls; control fields are its own recorded CAND values and do not replace feature or self rows. Refused/unchanged cases remain, without activation inference.',
 'cohort',r'@{}p{0.20\textwidth}llrrrrrr@{}','Instance & BASE & Feature & BASE & Feature & Control & BASE & Feature & Control',
 [[path(r['instance']),r['base_class'],r['cand_class'],r['base_time'],r['cand_time'],ctrlrows[r['instance']]['cand_time'],fmt(r['base_nodes']),fmt(r['cand_nodes']),fmt(ctrlrows[r['instance']]['cand_nodes'])] for r in cohort['rows']],
 r' & \multicolumn{2}{c}{Class} & \multicolumn{3}{c}{Time (s)} & \multicolumn{3}{c}{Nodes}'))
gains=[r for r in M['finished_flips'] if r['direction']=='gain'];losses=[r for r in M['finished_flips'] if r['direction']=='loss'];assert len(gains)==len(losses)==2
assert [r['csv']['cand_class'] for r in gains]==['solved','unverified']
(OUT/'gains.tex').write_text(table('Both clear new finishes, but only ball10 is externally verified. Both are native infeasible, return zero, nonkilled and zero nodes, with no finite objective or bound. Ball15 has no feasible primal reference and finite dual 58.828859; its UNVERIFIED class is preserved. Actual uncapped walls stay separate from rounded CSV scoring.',
 'gains',r'@{}p{0.18\textwidth}lrrrrrr@{}','Instance & CAND class & BASE (s) & CAND (s) & BASE nodes & CAND nodes & Ref. primal & Ref. dual',
 [[path(r['instance']),r['csv']['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes']),fmt(r['reference']['primalbound']),fmt(r['reference']['dualbound'])] for r in gains]))
gainvalues=[]
for r in gains:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];gainvalues.append([path(r['instance']) if arm=='base' else '',label+'/'+path(x['status']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else '',fmt(ref['dualbound']) if arm=='base' else ''])
(OUT/'gain-values.tex').write_text(table('Native status/scalar tuples and saved reference pairs for both new finishes. Infeasibility-only publication supplies no attaining point, finite objective/bound or fixing. Mathematical/local certificate authority remains separate from external reference completeness; ball15 is not relabeled verified.',
 'gain-values',r'@{}p{0.18\textwidth}p{0.27\textwidth}rrrr@{}','Instance & Arm/status & Incumbent & Bound & Ref. primal & Ref. dual',gainvalues))
lossrows=[]
for r in losses:
 assert r['borderline'] and not r['in_original_cohort']
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('Both actual outside-cohort proof losses. Each BASE finishes after 55 seconds and is borderline. The accepted bounded control explanation satisfies this decision loss condition without erasing either raw loss, unchanged incumbent, open bound or node deficit. Runtime and marginal feature causes remain unknown.',
 'losses',r'@{}p{0.17\textwidth}p{0.22\textwidth}rrrrr@{}','Instance (sense) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlflips={r['instance']:r for r in CM['finished_flips']}
(OUT/'control-losses.tex').write_text(table('Control 1 independently repeats both proof losses. All 1603 outside-cohort CAND classes match under the saved join. Fo8 nodes and bound match while walls differ; blend480 nodes and upper bound differ. This supplies the accepted bounded baseline-level loss explanation, not identical execution, unique cause, zero overhead or a marginal feature-cost estimate.',
 'control-losses',r'@{}p{0.15\textwidth}rrrrrrr@{}','Loss & Feature (s) & Control (s) & Feature nodes & Control nodes & Feature bound & Control bound & Shared incumbent',
 [[path(r['instance']),fmt(r['raw']['cand']['wall'],12),fmt(controlflips[r['instance']]['raw']['cand']['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlflips[r['instance']]['raw']['cand']['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlflips[r['instance']]['raw']['cand']['bound']),fmt(r['raw']['cand']['objective'])] for r in losses]))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort']
  entries.append({'instance':r['instance'],'in_original6':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==306 and len(overlap)==14
(OUT/'quality.tex').write_text(table('All 306 directional entries across 292 adverse paired-limit cases: 30 worse incumbents and 276 weaker bounds with 14 overlaps. Every case is outside the original six and remains charged. Senses copy canonical rows, including missing-reference cases. Reference is feasible primal; exact records retain both references, finite/missing flags and process fields.',
 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary']
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three means worsen despite target infeasibility gains. Parsed incumbent and finite-bound availability does not change in these pairs; the new 25k process separately loses normal return/final status/nodes. Paired sets differ across feature runs and are not controlled causal rankings.',
 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]]))
wrongrows=[];errorrows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];iswrong=r['base']['class']=='wrong'
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','Feature CAND')]:
  x=r[arm];(wrongrows if iswrong else errorrows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table('All four inherited wrong flags, individually matched to accepted self BASE. Every tuple is minimization, optimal, nonkilled, return zero and objective equal to bound. Flags remain reference-classified wrong; no fresh original final-point certificate or general waiver is supplied.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrongrows))
(OUT/'error-canaries.tex').write_text(table('All seven inherited errors, individually matched to accepted self. All are minimization, nonkilled and lack parsed final native status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 and parsed scalars. A dash remains missing data.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',errorrows))
(OUT/'warnings.tex').write_text(table("All seven retained startup-warning frames: six literal self matches and one newly retained 25k frame. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. These reject initial candidates before presolving, not final accepted incumbents or infeasibility certificates. Normal self full stdout is absent; no retained match for 25k is not first-occurrence proof.",
 'warnings',r'@{}p{0.24\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',[[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in PD['retained_startup_frames']]))
(OUT/'actual-costs.tex').write_text(table('All three uncapped wall increases above five seconds, all outside six. Every process is normal zero-return and nonkilled. Pedigree remains optimal with objective/bound -21931.57 and 1205 nodes; telecom and truck remain limited with missing incumbent/bound and zero nodes. No strict severe pair occurs and no deficit is excused by the control.',
 'costs',r'@{}p{0.22\textwidth}lrrrrrr@{}','Instance & Class & BASE (s) & CAND (s) & Increase (s) & Ratio & BASE nodes & CAND nodes',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']]))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. Fixed BASE is exact self BASE. This current-run process loss remains real even below the wall gate and after its separate recorded-DATA disposition. Prior aliases/control occurrences grant no known-kill, harmlessness, inactivity or cause waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source integer-energy recommendation}

\textbf{Recommend ON, agreeing with the full protocol default after the
accepted bounded loss explanation.} Canonical delegated judgment
\texttt{31cc33be}, accepted packet \texttt{d6a721bf}, independent review
\texttt{cd2938e6} and final narrative-v2 \texttt{f234316b} bind this
recommendation to run \texttt{40822143774}. It uses the second default
branch: nonnegative finished change, material cohort reduction and full
ratio within $1.01$, after satisfying the loss-explanation condition.
It is not an explicit default override. The measured branch default
remains off and PR 8 remains open and unmerged.

\textbf{This method publishes infeasibility only.} One new result,
\path{ball_mk4_10}, is externally verified; \path{ball_mk4_15} remains
externally \texttt{UNVERIFIED}. They are two new finished results, not
two new verified answers. Full verified solves decline $798\to797$ plus
one unverified, while protocol finished count stays 798. No finite
objective or bound, attaining point or fixing is published.

Candidate \path{2ff1489366dba2101fb92231215f1ba649f6e163} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/integerenergy/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
automatic placement and 16000\,MB with recipe \path{ec76801e5129}.
The recorded window is \path{2026-10-29T01:39:53.496132} to
\path{2026-10-29T02:18:02.108688}, retained as naive metadata without
timezone, occupancy, overlap or timing-cause inference. CPU null requests
automatic placement, not observed affinity or isolation.

Every one of the 1609 actual BASE objects and original lines and 16090
BASE/reference CSV fields exactly matches accepted own BASE
\texttt{40779254550}, measured at the exact naive string
\path{2026-10-28T20:51:00.895387}. No fresh BASE is run here.
Identity \texttt{b5011467}, freeze \texttt{aefbdd9f} and row-44
acknowledgement \texttt{cf7d1adb} retain separate roles. Only accepted
407792 own BASE and its matching six self rows provide comparison and
noise. Historical a767/820/48-worker records and advice remain unchanged,
without rescoring or a current-source bridge.

\subsection{Full counts, all six cohort rows and reference qualifications}

\input{INCLUDE_PREFIXsummary}

Full verified solves are $798\to797$, unverified $0\to1$, limits
$800\to800$, wrong flags $4\to4$ and errors $7\to7$.
Finished, which includes solved and unverified, stays $798\to798$.
Two clear target finishes coexist with two actual outside-cohort losses.
Full shifted time worsens $13.0399475042\to13.1369239837$ seconds,
ratio $1.0074368765251687$; common-796 time also worsens,
$2.1318369436\to2.2082816513$ seconds, ratio $1.035858609156046$.
Both deficits remain primary despite the accepted ON recommendation.

The unchanged prospective cohort has six names under hash
\texttt{261659b5}. Its own declaration includes exposure, refusals and
unchanged cases; it is not runtime activation telemetry or an
outcome-selected positive subset. All 1609 cases remain primary.
Cohort finished rises $4\to6$, with shifted-time ratio
$0.008637876444908226$ and common-four ratio $0.14199180361010477$.
Matching frozen self ratios are $0.99790749124498$ and
$0.9860338545668345$, separately from full-self ratios
$1.0002244773630575$ and $1.000615502819398$.

Official scoring uses rounded CSV times for solved/unverified results,
60 seconds for unfinished results, and a one-second shift removed before
division. Precise-wall summary arithmetic is separate. Completed control 1
is descriptive target/loss context, not a replacement noise estimate:
its matching six remain $4\to4$, ratio $1.0053913558046104$ and
common-four $1.0360360928318113$. No independent sample distribution,
confidence interval, unique cause or marginal-cost estimate follows.

\input{INCLUDE_PREFIXcohort}
\input{INCLUDE_PREFIXgains}
\input{INCLUDE_PREFIXgain-values}

Both new candidate records are native \path{infeasible}, zero nodes,
return zero and nonkilled, with no finite objective or bound.
For \path{ball_mk4_10}, the saved primal is missing and dual is
$+\infty$, so the recorded checker class is solved. Its actual wall
changes $60.30863693309948\to0.032016239827498794$ seconds, with
$75395\to0$ nodes. For \path{ball_mk4_15}, the primal is also missing
but the dual is finite, $58.828859$; the external class is unverified.
Its actual wall changes $60.14989305799827\to0.032038513105362654$
seconds, with $12388\to0$ nodes. The existing exact certificate/local
qualification does not upgrade that external reference class, and DATA
consistency is not a new proof of the unverified case.

Control 1 leaves both new targets limited at rounded 60.31/60.15 seconds
and 70656/11326 nodes. Already solved \path{ball_mk4_05} changes
$0.97\to0.03$ rounded seconds and $3567\to0$ nodes; control retains
1.02 seconds and 3567 nodes. These are measured outcomes, without complete
callback or copied-route telemetry or an attaining-point claim.

\subsection{Both proof losses and the bounded control explanation}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both actual losses remain outside the six. Maximization \path{blend480}
changes from optimal at $58.99145361990668$ seconds and 7357 nodes to
limited at $60.04995287093334$ seconds and 6878 nodes. Its incumbent
remains $9.2266004024255$, with upper bound $9.62407521297179$ against
feasible reference $9.2266$. Minimization \path{fo8} changes from optimal
at $58.48289264505729$ seconds and 65082 nodes to limited at
$60.10498225991614$ seconds and 60352 nodes. Incumbent
$22.3818959431557$ remains, with lower bound $19.8549499776868$ against
reference $22.38189652$. Both BASE proofs finish after 55 seconds,
making the flips borderline; that label alone does not explain or erase
the actual lost proofs.

The completed AB5 empty-option control independently repeats both losses.
Saved join \texttt{aa17aca1} compares every mandatory name outside the
unchanged original six: \emph{all 1603 outside candidate classes match},
with zero class differences. Fo8 also has the same recorded bound and
60352 nodes; blend480 instead has control bound $9.64136620021135$ and
6766 nodes. The walls differ. Class equality is not identical whole
execution, source inactivity, a unique timing mechanism or zero overhead.

The accepted judgment treats that current same-source control evidence
as a bounded baseline-level explanation adequate for this decision's
loss condition. Both losses remain in every count and table, and their
runtime causes and marginal feature contributions remain unresolved.
With finished change zero, cohort ratio at most $0.98$ and full ratio at
most $1.01$, the second default branch then yields ON. The slower full
and common-full results remain explicit. This does not automatically
rescore aliases or another prior feature, erase deficits, refresh noise
or change the frozen source/reference.

The three used runs have distinct roles: feature \texttt{40822143774},
accepted self \texttt{40779254550} for own BASE and matching-six noise,
and control \texttt{40817702688} for descriptive loss/target context.
Cached BASE is counted once. There are three fresh baseline arms
(self BASE, self CAND, control-1 CAND); this feature CAND is not another
baseline replicate. No control-2 outcome is used or assumed.

\subsection{All elapsed costs and the current-run watchdog risk}

\input{INCLUDE_PREFIXactual-costs}

The complete uncapped wall scan has no pair meeting both
$t_{\rm CAND}>2t_{\rm BASE}$ and $t_{\rm CAND}-t_{\rm BASE}>5$ seconds.
All three increases above five seconds remain: \path{pedigree_ex485}
costs $5.81206223811023$ seconds, \path{telecomsp_nor_sun}
$5.29964938107878$ seconds and \path{truck} $5.02227985090577$ seconds.
Pedigree remains optimal with objective/bound $-21931.57$ and 1205 nodes;
its parsed solver time rises $53.32\to59.15$ seconds. Telecom and truck
remain normal limits with zero nodes and no incumbent/bound, with parsed
solver times $92.2\to97.13$ and $72.68\to76.17$ seconds. Stable counters,
source refusals and control observations give no cost exemption.

\input{INCLUDE_PREFIXnew-process}

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both frozen self kill sets. Fixed BASE was normal at
$118.15945666702464$ seconds, \path{time_limit}, zero nodes and missing
incumbent/bound. Feature CAND is killed at $120.12311175186187$ seconds,
return $-9$, with no final parsed status, scalars or nodes. Its increase
is below five seconds, but its process and final-field availability losses
remain real risks. Accepted self CAND was normal at
$117.86227165278979$ seconds. Earlier aliases/control occurrences do not
waive this one, establish harmlessness or identify cause.

The retained startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry output. That is not
an accepted final incumbent or infeasibility certificate. The warning is
newly retained for this case; normal self full stdout is absent, so it
is not proof of first occurrence. Original mechanical screen
\texttt{8e05138a} remains immutable as \texttt{UNRESOLVED}.
Current-run author disposition \texttt{7a6b428c} and independent
\texttt{4483de4c}, followed by final DATA \texttt{1eb45e4d} and
\texttt{b699882a}, resolve saved watchdog/class/parser/provenance
consistency only. They do not establish source safety, harmlessness,
global correctness or hold release. The candidate's normal return on
70k, which self CAND killed, does not offset 25k. All actual process
counts and individual identities remain bound.

\subsection{All adverse quality and accepted source limits}

\input{INCLUDE_PREFIXquality-summary}

There are 798 paired limits, 757 with finite saved feasible references.
Parsed incumbents stay 633: zero better, 30 worse, 603 same and 165
absent in both. Bounds have zero better, 276 worse, 462 same and 60
absent in both. The 30 incumbent and 276 bound entries overlap on
14 names: 306 directions across 292 adverse cases, all outside six.
No parsed incumbent or finite-bound availability changes in these pairs;
that does not negate 25k's separate loss of normal return/status/nodes.

All three full paired-limit means worsen: final gap
$0.6458979319738822\to0.6491690964052319$, primal distance
$0.32606638014396383\to0.3278934473841683$ and dual distance
$0.5105944672215028\to0.5136640991264217$.

\input{INCLUDE_PREFIXquality}

Every deficit remains primary, including where the baseline control shows
broad quality variation. Complete records retain all 798 pairs, both saved
reference bounds, original senses, finite/missing values, processes,
raw walls, nodes and gaps. Missing reference primals never select a default
sense; negative and near-zero finite values remain numbers. Saved feasible
reference distances are descriptive, not independent proof deficits.
Paired sets change when completions change, so cross-feature mean/count
comparisons are not controlled cause rankings.

The accepted exact-source assessment \texttt{af13d98d} and independent
static review \texttt{a1532e6f} support the existing infeasibility-only
mechanism: signed graph-square terms and exact integer univariate minima
give a row lower bound; independently checked original and current
contradictions authorize only native cutoff. Additional constraints cannot
restore feasibility to an impossible row. Source/math contracts and the
existing report derivation are not changed or replayed here.

Original row count above 1024 exits before capture; recorded original
25k, telecom and truck states exceed that cap. Blend480, fo8 and pedigree
remain capture-eligible. Shared 50000 charged work, 128 variables,
4096 terms, depth 64 and dyadic caps bound one batch, but the producer
has no stop/deadline polling. A finite work batch is not a deadline or
zero-overhead proof. Ordinary copies remain eligible under the method's
own contract. Neither size refusals nor these finite limits attribute
observed cost or imply global runtime inactivity. Available exact-head
review and current records expose no concrete new bug or supported
substantial speed revision. No source, work cap, stop/copy policy,
arithmetic, tolerance, variant or further experiment change is supported.

\subsection{Individual inherited failures and literal warnings}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The flags remain wrong
under the recorded reference/tolerance checker, without fresh original
final-point replay. \path{ex7_3_5} retains AB5 value
$1.20596419925727$ and 6695 nodes. Unsupported tanh/vararg reader cases
lack parsed final status/scalars despite return zero. Numerical
\path{batchs201210m} retains LPERROR $-6$, node 688/LP 2021, primal
2295891 and dual 2287345; \path{wastewater12m2} retains LPERROR $-6$,
node 1616/LP 8016, primal 2354.342 and dual 693.0847. Both return 255;
LP numbers are counters, not error codes. Existing unresolved numerical
producer and public-API qualifications supply no new-failure waiver,
62 PASS or global bug-free claim.

\input{INCLUDE_PREFIXwarnings}

Six frames literally match self and one 25k frame is separately reviewed.
Rejected initial candidates are not final infeasible incumbents or global
infeasibility certificates. Saved scalar/tail DATA do not reconstruct
all stdout, callbacks or original final points.

Final ROOT \texttt{a6ae27a7} binds metrics \texttt{0791bf2d}, quality
\texttt{5b482f0b}, all adverse rows \texttt{7e472a28} and both complete
readers additively. Earlier pending-stage and unresolved-screen snapshots
remain unchanged. The accepted recommendation weighs direct target
infeasibility benefit above the retained full/common slowdown, losses,
quality deficits and process risks within its bounded control explanation.
No noise/source/baseline substitution, historical rescore, combined-feature
speed claim, merge or branch-default change occurs. Queue and runtime
authority remain independent of this report; no new source, run, model,
PDF, prose or root-availability gate is added.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External final accepted corrected-AB5 integer-energy ON saved report','run_id':40822143774,'source_epoch':M['source_epoch'],'recommendation':'on','accepted_recommendation':'on','numerical_default':'on','explicit_default_override':False,'default_gate_assessment':J['default_gate_assessment'],
 'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},'full':M['full'],'original6_cohort':cohort,'all6_cohort_rows':cohort['rows'],'infeasibility_classification':J['infeasibility_classification'],'both_new_finishes':gains,'both_actual_borderline_losses':losses,
 'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'matching_frozen_self_noise':noise,'completed_control1_context':ctx,'all1603_outside_class_context':{'path':str(JD/'control-outside-class-context-v1.json'),'sha256':sha(JD/'control-outside-class-context-v1.json'),'saved_record':JOIN},'control_loss_raw_rows':{n:controlflips[n] for n in ['blend480','fo8']},
 'paired_quality_summary':Q['summary'],'cohort_quality':Q['declared_cohort'],'outside_quality':Q['outside_cohort'],'all306_directional_entries':entries,'all292_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'all798_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],
 'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_process_screen':{'path':str(AFILE),'sha256':sha(AFILE),'mechanical_status':'UNRESOLVED','preserved_unchanged':True},'current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'saved_record':PD},
 'accepted_source_opportunity_assessment':J['source_opportunity_assessment'],'precision_roles':J['precision_roles'],'limits':'Infeasibility only; one externally verified and one unverified gain. Accepted bounded loss explanation is not unique cause, identical execution, zero overhead, marginal feature cost, noise replacement or automatic rescore. No control 2 outcome assumed. Source/theory unchanged and all deficits remain primary.'}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,IR/'process-warning-disposition-v1.json',AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',
 R/'root-data-audit-receipt-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',
 JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v2.md',JD/'control-outside-class-context-v1.json',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',JD/'static-work-peer-binding-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',
 C/'scheduling-transition/review-scip-ab5-integer-energy-actual-40822143774.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json']
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822143774/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
inputs.append(Path(cohort['selector']['frozen_list']))
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','gains.tex','gain-values.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External accepted-ON integer-energy draft; independent saved/printed review pending','run_id':40822143774,'source_epoch':M['source_epoch'],'recommendation':'on','accepted_recommendation':'on','numerical_default':'on','explicit_default_override':False,'loss_explanation_condition_satisfied':True,'default_branch':'second after bounded current baseline-level loss explanation','accepted_judgment':analysis['accepted_judgment'],
 'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original6_metrics':cohort['metrics'],'same6_frozen_self':noise['original_cohort'],'control1_original6_metrics':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],
 'coverage_checks':{'full':1609,'full_verified':[798,797],'full_unverified':[0,1],'full_finished':[798,798],'original6_finished':[4,6],'new_finishes':2,'new_verified':1,'new_unverified':1,'ball15_reference_primal':None,'ball15_reference_dual':'58.828859','method':'infeasibility only, no finite optimum/bound/attaining point/fixing','losses':2,'both_losses_borderline':True,'both_losses_outside6':True,'all1603_outside_candidate_classes_match_control1':True,'fo8_control_nodes_bound_match':True,'blend_control_nodes_bound_differ':True,'wrong_each':4,'errors_each':7,'failure_canaries':11,'warning_frames':7,'new_warning_frames':1,'actual_over5_costs':3,'strict_severe':0,'new_watchdog_name':'acopf_caseactivsg25k_qcqp','paired_limits':798,'known_refs':757,'worse_incumbents':30,'weaker_bounds':276,'directional_entries':306,'distinct_adverse_cases':292,'overlap_names':overlap,'inside_adverse':0,'outside_adverse':292,'all_three_full_quality_means_worsen':True,'paired_availability_changes':False,'control2_outcome':None},
 'control_context_scope':'All1603 outside class match and repeated losses provide accepted bounded baseline-level explanation, not unique cause, identical execution, marginal cost, zero overhead, noise replacement or automatic rescore. Fo8 selected fields match; blend selected fields differ. Three actual fresh baseline arms, feature CAND not baseline replicate.',
 'source_scope':J['source_opportunity_assessment'],'objective_sense_authority':'Every adverse sense copies canonical all_rows directly; missing references never default sense. Missing and finite values retain their distinctions.',
 'tex_preflight':{'bare_underscore_issues':issues,'plain_prose_spacing':'Ordinary words/counts separated; exact model/source/version IDs retained.'},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'peer_review':{'status':'pending'},'findings':[],
 'excluded_actions':['Shared report/PDF edits','Raw3218 reclassification','Source/math/proof/census/tests/solves','Calculator replay','Variant/rerun','Noise/source/baseline/default/merge change','Historical rescore','Queue/model/runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 integer-energy accepted-ON saved packet

Canonical 31cc33be, accepted packet d6a721bf, independent cd2938e6 and final narrative-v2 f234316b bind 2ff/AB5, run 40822143774 and PR 8. ON agrees with the full protocol default, using the second branch after the explicit bounded same-source loss explanation. It is not an override; branch default remains off and PR unmerged.

| Required distinction | Retained evidence |
|---|---|
| Infeasibility only | No finite objective/bound, attaining point or fixing; ball10 verified, ball15 UNVERIFIED with missing primal and finite dual 58.828859 |
| Full results | Verified 798→797 plus U1; finished 798→798; full/common ratios 1.0074368765251687/1.035858609156046 are slower |
| Original cohort | All six rows once, 4→6 finished; ratios 0.008637876444908226/common-four 0.14199180361010477; own matching frozen-self ratios 0.99790749124498/0.9860338545668345 |
| Current control | Same six remain 4→4; both targets limited; control is descriptive loss/target context, not noise or baseline replacement |
| Both actual losses | blend480 MAX and fo8 MIN retained; both borderline; raw nodes/bounds/unchanged incumbents explicit |
| Loss condition | Exact saved join aa17aca1 has all 1603 outside CAND classes matching control; fo8 nodes/bound match, blend differ; accepted bounded baseline-level explanation, not unique cause or zero cost |
| Quality | 30 incumbent + 276 bound entries = 306 directions/292 cases/14 overlaps, all outside six; all three full means worsen and paired scalar availability unchanged |
| Costs and process | All three costs above five seconds, no strict severe pair; current new 25k risk and its own process/warning disposition remain charged |
| Native diagnostics | All eleven inherited failures and seven warnings individually bound to self/current dispositions; initial UNRESOLVED and final DATA roles separate |
| Source limits | Existing infeasibility derivation/source unchanged; finite charged work does not poll stop/deadline or prove zero cost; ordinary copies eligible; no concrete bug or supported substantial revision |

Fifteen preferred outputs retain six summary views, all six cohort rows with control fields, two gain rows and four scalar-arm rows with reference qualifiers, four loss-arm rows and two precise control-loss comparison rows, all 306 quality entries, six quality-summary rows, twelve wrong and 21 error observations, seven literal warnings, all three costs and eight process fields across four observations, plus exact analysis. All 798 complete quality records remain bound. Objective senses come directly from canonical rows, including missing-reference cases.

Only feature 40822143774, own BASE/matching self 40779254550 and descriptive control 40817702688 have current roles. Cached BASE counts once; three baseline fresh arms remain descriptive and no control 2 result is assumed. Old source epochs/advice remain unchanged. No automatic prior-decision rescore, unique cause, identical whole execution, marginal feature-cost or new noise estimate is inferred.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-integer-energy/local/decision-evidence/`. TeX/prose spacing preflight applies. No raw re-audit, source/theory/proof/tests, solver or calculator replay, shared edit or PDF build occurred. Independent saved/printed/prose review is pending.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist_sha256':sha(OUT/'checklist.json')},indent=2))
