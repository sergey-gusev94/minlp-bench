"""External native diagonal OFF report: transcribe frozen saved records only."""
from pathlib import Path
import datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'diagonal-attainment/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822555330';AR=P/'decision-investigation/40822555330/author-audit';IR=P/'decision-investigation/40822555330/independent-reader';JD=C/'campaign-adjudication/scip-diagonal-attainment-scip-corrected-ab5d7f0d-40822555330';OUT=C/'scip-baseline-transition/report-preparation/scip-diagonal-corrected-40822555330';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822555330-v1.json';CLFILE=JD/'clear-loss-investigation-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);CL=read(CLFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-diagonal-attainment-final-40822555330-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-diagonal-attainment-40822555330/receipt.json';PUBLICATION=read(PUB)
assert sha(PUB)=='5104a666982a3637888be57d0c6083964d8e7996f467ae9fec53e1efac8386ab' and sha(REG)=='267dd8fb9824d3ae4e8b2dab6b5b4a33a985e7027ae4126d9b66d68928b1787e'
assert sha(JFILE)=='f410525327005683ea3e13b4498a6a90cdd2b813183f3223e2b40516b090ba19' and J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
assert J['full']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==29 and len(Q['all_weaker_bounds'])==283 and len(Q['all_adverse_rows'])==298
PREFIX='data/scip-corrected-ab5d7f0d/scip-diagonal-attainment/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-diagonal-ab5-408225553-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent
assert cohort['selector']['count']==1 and [r['instance'] for r in cohort['rows']]==['nvs09']
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original ONE',cohort['metrics']),('Matching ONE self',noise['original_cohort']),('Control original ONE',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original singleton scores. Matching ONE self and control remain separate observations, despite equal singleton ratios. All views share the fixed actual BASE, counted once; full self does not replace singleton noise. The singleton ratio is its individual time ratio, not a robust aggregate.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
r=cohort['rows'][0];cohortrows=[]
for arm,label in [('base','BASE'),('cand','Feature')]:cohortrows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective'],16),fmt(r[arm+'_bound'],16),fmt(r['ref_primal'],12) if arm=='base' else '',fmt(r['ref_dual'],12) if arm=='base' else ''])
(OUT/'cohort.tex').write_text(table('The original ONE case, SHA256 cd935cb4..., shown once. Both native statuses are optimal. Rounded wall improves 0.11 to 0.06 seconds and nodes fall 37 to zero. The two finite objective/bound outputs differ slightly and both pass the recorded reference tolerance; they are not an identical-point or exact-reference certificate.', 'cohort',r'@{}p{0.10\textwidth}lrrrrrr@{}','Instance & Arm/class & Wall (s) & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',cohortrows))
losses=M['finished_flips'];assert len(losses)==3 and all(r['direction']=='loss' and not r['in_original_cohort'] for r in losses);clear=[r for r in losses if not r['borderline']];assert len(clear)==1 and clear[0]['instance']=='crudeoil_lee3_05'
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+'; '+('borderline' if r['borderline'] else 'clear')+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('All three actual proof losses outside nvs09. Crudeoil is CLEAR because its BASE proof finishes before 55 seconds; blend480 and fo8 are borderline after 55 seconds. Every loss remains charged, with unchanged incumbent but open feature bound. Current control does not reproduce the clear loss.', 'losses',r'@{}p{0.20\textwidth}p{0.21\textwidth}rrrrr@{}','Instance (sense; kind) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
controlraw={r['instance']:r['raw']['cand'] for r in CM['finished_flips']};controlraw['crudeoil_lee3_05']=CL['current_records']['40817702688']['cand']['record']
(OUT/'control-losses.tex').write_text(table('Current unchanged-source control 1 repeats only the two borderline losses; it SOLVES the clear crude-oil case. Feature and control nodes/bounds differ. This is descriptive temporal context, not a cause, marginal cost, replacement noise or loss waiver.', 'control-losses',r'@{}p{0.20\textwidth}lrrrrrr@{}','Loss & Control class & Feature & Control & Feature & Control & Feature & Control',[[path(r['instance']),'solved' if controlraw[r['instance']]['status']=='optimal' else 'limit',fmt(r['raw']['cand']['wall'],12),fmt(controlraw[r['instance']]['wall'],12),fmt(r['raw']['cand']['nodes']),fmt(controlraw[r['instance']]['nodes']),fmt(r['raw']['cand']['bound']),fmt(controlraw[r['instance']]['bound'])] for r in losses],r' & & \multicolumn{2}{c}{Wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound}'))
clear_context=[('Frozen BASE',CL['current_records']['40779254550']['base']['record']),('Self CAND',CL['current_records']['40779254550']['cand']['record']),('Control 1 CAND',CL['current_records']['40817702688']['cand']['record']),('Feature CAND',CL['current_records']['40822555330']['cand']['record'])]
(OUT/'clear-loss-context.tex').write_text(table('Exact current-epoch contrast for maximization crudeoil\\_lee3\\_05. The fixed BASE, fresh self CAND and control CAND close the same scalar tuple at 413 nodes. Feature CAND returns normally but remains limited at 43 nodes with an open upper bound. Cached BASE is one observation. Old 48-worker history cannot explain, reclassify or waive this clear loss.', 'clear-context',r'@{}p{0.20\textwidth}lrrrrrr@{}','Observation & Native status & Wall (s) & Nodes & Incumbent & Upper bound & Return & Killed',[[name,path(x['status']),fmt(x['wall'],14),fmt(x['nodes']),fmt(x['objective'],15),fmt(x['bound'],15),fmt(x['rc']),str(x['killed']).lower()] for name,x in clear_context]))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==312 and len(overlap)==14 and all(r['incumbent_change']!='better' and r['bound_change']!='better' for r in Q['all_rows'].values())
(OUT/'quality.tex').write_text(table('All 312 directional entries across 298 adverse paired-limit cases: 29 worse incumbents and 283 weaker bounds with 14 overlaps. All are outside nvs09. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions. The three solved-to-limit losses are separate from these paired limits.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. No directional quality improves; all three full means worsen, without incumbent or finite-bound availability changes. Nvs09 solves in both arms, so its paired-limit mean gaps are N/A/null, not zero. The three proof losses and new 25k process risk remain separate.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('ONE paired limits',cq['instances'],cq['instances']),('ONE mean final gap',*cq['final_gap']),('ONE mean primal gap',*cq['primal_gap']),('ONE mean dual gap',*cq['dual_gap'])]]))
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
(OUT/'actual-costs.tex').write_text(table('All three actual uncapped wall increases above five seconds. None meets both strict severe conditions; all are normal return-zero and nonkilled. Crudeoil loses its proof and node progress; pedigree and kriging retain solved scalar/node tuples. No source or cost exemption follows.',
 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Parsed solver time (s)','solver_time')]
def fieldval(x,key):
 if key=='status':return path(x[key]) if x[key] else '---'
 if key=='killed':return str(x[key]).lower()
 return fmt(x[key],13)
(OUT/'new-process.tex').write_text(table(r'New candidate watchdog identity relative to both accepted self arms on acopf\_caseactivsg25k\_qcqp. This current occurrence loses normal return and final status/nodes despite elapsed increase below five seconds. Separate saved-DATA resolution grants no known-kill, harmlessness, inactivity, cause or hold-release waiver.',
 'process',r'@{}p{0.27\textwidth}rrrr@{}','Field & Self BASE & Self CAND & Current BASE & Feature CAND',[[label,*[fieldval(x,key) for x in [PD['accepted_self_both_arms']['base'],PD['accepted_self_both_arms']['cand'],PD['current']['base'],PD['current']['cand']]]] for label,key in fields]))
results=r'''\subsection{Current corrected-source native diagonal recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default.}
Canonical decision \texttt{f4105253}, accepted packet \texttt{2fd9625c}
and independent review \texttt{325a52a1} bind run \texttt{40822555330}.
The small nvs09 improvement remains positive evidence. It does not
outweigh an unexplained \emph{clear} proof loss, two additional borderline
losses, full/common timing deterioration, all adverse quality rows and
the new process risk. The loss gate and full time guard both fail under
actual-count and clear-only readings; there is no override. Keep PR 7
open and unmerged, with the measured default \texttt{FALSE}. Actual
publication \texttt{5104a666}, registry \texttt{267dd8fb} and independent
factual reader \texttt{644611f9} retain the completed final advice,
without changing source, branch default or merge state. This report
preparation takes no remote action.

Candidate \path{5a43b4777b3904e3c018e5396284cd91b0420c0b} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/diagonal/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The naive recorded window is \path{2026-10-29T06:54:16.389683} to
\path{2026-10-29T07:32:30.335936}. These timestamps establish no timezone,
occupancy, affinity, overlap or timing cause.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That own BASE and matching self supply the current
comparison and noise references. Old a767, rejected 820 and 48-worker
records remain history, without substitution, reclassification or rescore.

\subsection{Full result and the individual nvs09 benefit}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to795$, limits rise $800\to803$, with no
gains or unverified cases. Four wrong flags and seven errors remain in
each arm. Full shifted time worsens $13.0399475042\to13.2242739628$
seconds, ratio $1.0141355215200405$, above the $1.01$ guard.
Common-795 ratio $1.0390248981870895$ is also worse. Every full-set
outcome and elapsed cost remains primary, including original, normalized
or copied activity.

The unchanged original ONE declaration is \path{nvs09}, SHA256
\path{cd935cb4a9fe19713c72f753d1a0aa5c57b528e198fc9b6d936f314f9e50cf57}.
It screens a complete common positive integer box and exchangeable
objective, including interval refusals. It is not an implementation name
check, observed official admission, copied-route telemetry or an
outcome-selected subset. Nvs09 remains solved and improves rounded wall
$0.11\to0.06$ seconds and nodes $37\to0$. Its singleton/common-one
ratio is $0.5454545454545454$, an individual observation rather than
a meaningful aggregate. Matching singleton self and control each have
ratio one and retain $0.11$ seconds and 37 nodes. Full self ratios
$1.0002244773630575$ and $1.000615502819398$ do not replace the
matching singleton calibration.

The BASE objective/bound is $-43.134337711686$; feature CAND is
$-43.1343369180353$. Both pass the saved reference tolerance against
primal and dual $-43.13433692$, but the values differ. This is neither
an identical point/tuple claim nor a new original-point certificate.
The exact-source local nvs09 activation supports the mechanism separately;
it is not official telemetry for every current or copied invocation.

Official metrics use rounded CSV walls for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise raw-wall summaries remain separate. Nvs09 is solved in both
arms and has no paired-limit row; its three paired-limit mean gaps
are N/A/null, not zero. Its nonempty time cohort remains numerical.

\subsection{The unexplained clear crude-oil proof loss}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXclear-loss-context}
\input{INCLUDE_PREFIXcontrol-losses}

The exact clear-loss identity is \path{crudeoil_lee3_05}, a
maximization case outside nvs09. BASE proves optimal at
$52.234129945980385$ seconds and 413 nodes. This is before 55 seconds,
so the loss is \emph{clear} under the fixed protocol. Feature CAND
returns normally at $60.10089082503691$ seconds and 43 nodes, still
limited. Incumbent $85.4489133394566$ is unchanged, while the upper
bound opens to $86.8475927425116$; saved primal and dual are
$85.44891308$ and $85.44891312$. It is a proof loss, not a new wrong
flag, reader error or watchdog.

Fresh self CAND solves it at $51.97715756809339$ seconds; current
control CAND solves it at $54.448570566950366$ seconds. Both close
the same scalar tuple at 413 nodes. Cached BASE counts once. The current
control therefore does \emph{not} reproduce or explain the clear loss.
Old 48-worker, old-source borderline crude-oil losses and their old
control observations cannot explain, reclassify or waive this current
clear loss. Bounded current-source investigation \texttt{6cbee0df}
retains that conclusion; the loss remains unexplained and blocks ON.

The other two actual losses are \path{blend480} and \path{fo8}, also
outside nvs09. Their BASE proofs exceed 55 seconds, making them
borderline. Current control repeats those two only. Candidate incumbents
remain unchanged but bounds and node progress differ; all three raw
losses remain charged. Descriptive current control is not identical
execution, a unique cause, marginal feature cost or zero overhead.

The accepted source assessment finds that the ordinary unchanged MAX
main state fails the first sense guard before ownership/evaluation.
The owning sense accessor supplies original sense. This cheap refusal
does not cover every copied model, establish official inactivity,
measure zero overhead or explain the regression. Saved normal objects
lack a complete progress, callback, admission/refusal, copy or LP-phase
trace; they do not locate a search divergence or support causal apportionment.
No concrete bug or supported substantial revision is established.

Self \texttt{40779254550} supplies fixed own BASE and matching noise;
control 1 \texttt{40817702688} is descriptive only. Self BASE, self CAND
and control-1 CAND are three fresh baseline observations, counting cached
BASE once. Feature CAND is not another baseline replicate. No control-2
outcome, distribution, independence, confidence interval, replacement
noise or automatic old-decision rescore is assumed.

\subsection{All three actual costs and the new watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All three uncapped costs remain: the clear
\path{crudeoil_lee3_05} loss adds $7.866760879056525$ seconds,
\path{pedigree_ex485} adds $5.52014259994030$ seconds and
\path{kriging_peaks-full050} adds $5.11271841893904$ seconds.
The latter two keep solved scalar/node tuples. Such equality does not
explain or exempt elapsed cost, and no activity-based waiver applies.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. BASE returns normally at
$118.15945666702464$ seconds and zero nodes; feature CAND is killed at
$120.13895647390746$ seconds, return $-9$, without final status,
scalars or nodes. Its $1.97949980688281$-second increase is below the
wall gate, but the process/final-field loss remains a real risk. Prior
feature/control occurrences and the normal different 70k case do not
offset or explain it.

The stored startup candidate is rejected for right-side linear violation
$0.0361582299280353$ before presolving and symmetry output; it is not
an accepted final point or infeasibility certificate. Incomplete normal
self stdout prevents a first-occurrence claim. Initial \texttt{add64874}
remains \texttt{UNRESOLVED}; separate current author \texttt{d3c44c72},
independent \texttt{ced5f0a3} dispositions and final recorded-DATA
receipts resolve saved watchdog/class/parser/provenance consistency only.
They grant no source-safety, harmlessness, known-kill, global correctness
or hold-release waiver. The cause stays unknown.

\subsection{All adverse paired-limit quality}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: zero better, 29 worse, 604 same and 167 absent
in both. Bounds have zero better, 283 worse, 457 same and 60 absent
in both. The 29 incumbent and 283 bound directions overlap on 14 names:
312 directions across 298 adverse cases, all outside nvs09. There are
no parsed incumbent or finite-bound availability changes and no favorable
paired-limit direction. All three full means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.650570085706568,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.32798990662654404,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5136016943874416.
\end{aligned}
\]
The three solved-to-limit proof losses lie outside this paired-limit
definition and stay separately visible; their deficits are not absorbed
in the means. The watchdog process risk also stays separate. Every
canonical sense, both references, missing/finite value, process, raw
wall/node/line field and gap remains in the paired-limit quality record.
Missing references never default sense; finite zeros and negative or
near-zero values remain numbers. Reference distances describe achieved
quality, not independent original-point or exact proof certificates.

\subsection{Own fixing authority and bounded work}

Only the exact 5a43/AB5 diagonal contract applies. The complete
exchangeable objective on an independent common positive integer box
admits a minimizing diagonal; strict interval separation certifies a
unique optimum. Exact source dyadics and directed logarithm/exponential
intervals with explicit analytic tails refuse unsupported domains,
saturation, overlap and exhausted limits. Only the uniquely optimizing
\emph{integer coordinates} are fixed. Native SCIP retains the continuous
carrier, objective/epigraph evaluation and result publication. No native
point-callback authority or exactly represented objective guarantee is
imported. Existing mathematics and source stay unchanged.

Current minimization, exactly one current row and at most 65 current
variables are checked before owner capture. Complete current objective,
constraint/domain and removed-owner authority are read afresh, including
genuine finite constant-fixed extras and refusal of nonconstant
aggregates. Recognition has its own 200000-visit account and interval
evaluation has a separate 200000-visit account. Fixed log/exp series and
bounded template loops are not charged per arithmetic operation. These
are not a single total CPU/work budget or a hard elapsed-time/marginal-cost
bound. Stop polling is cooperative; copies can include the plugin.

Accepted assessment \texttt{b94802c8} and independent final review retain
these limits. Exact-source nvs09 Release activation and 25 unit groups
in each build mode support selected correctness/mechanism evidence;
repeated omitted-option OFF groups match. They are not official copy
telemetry, broad source safety or a timing-cause certificate. No supported
substantial revision, cap/order/copy/tolerance variant or extra test,
solve, probe or census follows from these saved records.

\subsection{Individual failures, warnings and retained authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the recorded checker, saved references and tolerances, without a new
original final-point replay. Five unsupported tanh/vararg reader cases
lack parsed final status/scalars despite return zero. Numerical LPERROR
$-6$ retains node 688/LP 2021 with primal/dual 2295891/2287345 and
node 1616/LP 8016 with 2354.342/693.0847, returning 255. LP numbers
are counters, not error codes. No 62 PASS or global bug-free claim follows.
Six literal startup frames match self; the seventh is this run's newly
retained 25k rejection, separately disposed, not a final published point.

The current OFF recommendation preserves the actual individual nvs09
benefit and all deficits. Saved direct records and frozen official
snapshots are copied into the portable packet; nested source/raw/proof
paths retain original-custody hashes only. Mutable live-ready state is
not an input. No source, proof, calculator, raw-classification or solver
work is replayed here. No historical rescore, new source/noise, cache or
freeze change, branch-default change, merge, combined-feature speed or
new report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External accepted native diagonal OFF saved report','run_id':40822555330,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_default_override':J['explicit_default_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'decision_reason':J['decision_reason'],'used_run_roles':J['used_run_roles']},'default_rule_evaluation':J['default_rule_evaluation'],'full':M['full'],'original_ONE':cohort,'matching_frozen_self':noise,'completed_control1_context':ctx,'all_three_actual_losses':losses,'clear_loss_investigation':{'path':str(CLFILE),'sha256':sha(CLFILE),'record':CL},'clear_loss_current_context':clear_context,'control_loss_raw_rows':controlraw,'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all312_directional_entries':entries,'all298_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_directions':[],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'separate_current_process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematical_authority'],'bounded_source_assessment':J['source_opportunity_assessment'],'data_acceptance':J['data_acceptance'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,CLFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'new-kill-individual-review.json',AR/'facts.md',AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'protocol-read-v1.md',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-diagonal-attainment-actual-40822555330.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822555330/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688')]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','clear-loss-context.tex','quality.tex','quality-summary.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','new-process.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External native diagonal OFF draft; actual publication bound; preview/portable custody/independent review pending','run_id':40822555330,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'numerical_default':J['numerical_default'],'explicit_default_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_ONE':cohort,'matching_ONE_self':noise['original_cohort'],'control1_ONE':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,795],'gains':0,'clear_loss':'crudeoil_lee3_05','clear_loss_count':1,'clear_loss_current_control_solves':True,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':1,'cohort_finished':[1,1],'nvs09_nodes':[37,0],'nvs09_rounded_wall':[.11,.06],'nvs09_scalars_differ_but_reference_accepted':True,'costs_over5':3,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':29,'weaker_bounds':283,'directional_entries':312,'adverse_cases':298,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'cohort_paired_limits':0,'cohort_paired_quality_means':None,'favorable_directions':0,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','control2_outcomes':None},'own_source_contract':J['mathematical_authority'],'resource_qualification':J['source_opportunity_assessment'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted source assessment and peer bind nested source/raw/proof references as original-custody hash anchors only. No mutable live-ready file is read or copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Variant/extra experiment','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Native diagonal accepted OFF report

Accepted f4105253, packet 2fd9625c and peer 325a52a1 supply the current OFF, agreeing with numerical OFF without override. Candidate 5a43/AB5, PR 7, default FALSE and unmerged. Actual publication 5104a666, registry 267dd8fb, reader 644611f9 and exact final body are retained. They confirm the open/unmerged/default FALSE state; no new remote action occurs here.

The clear loss is exactly crudeoil_lee3_05, BASE proof 52.234 seconds before 55, versus normal feature limit at 60.1009 seconds and 43 nodes/open upper bound. Current self CAND and control CAND both solve the closed tuple at 413 nodes. Current control does not reproduce, explain or waive the loss; old 48-worker history cannot reclassify it. Blend480 and fo8 are two additional borderline losses. Full finishes fall from 798 to 795 with no gains, ratio 1.0141355215200405/common 1.0390248981870895. The one original nvs09 benefit stays visible: .11 to .06 seconds, 37 to zero nodes, with differing reference-accepted finite scalars, not identical-point evidence. Singleton self and control ratios are separately one.

All 298 adverse cases are outside nvs09: 312 directions (29 incumbent + 283 bound), 14 overlaps, no favorable directions or availability changes. All three full means worsen. No singleton paired limit means null paired-quality means, while singleton time metrics exist. All three actual costs, new 25k staged process risk, 11 inherited failure identities and seven startup frames remain individually qualified. Initial UNRESOLVED and separate recorded-DATA dispositions do not establish harmlessness or explain cause.

Only uniquely optimizing integer coordinates are fixed; continuous carrier, objective/epigraph and result publication remain native. Separate recognition and evaluator accounts of 200000 visits are not a total CPU/work/time bound. Cheap ordinary MAX main refusal does not establish copied inactivity, zero overhead or cause. Accepted bounded source investigation finds no concrete defect or supported substantial revision; no variant or extra experiment follows. Existing mathematics and source stay unchanged.

Fourteen preferred outputs preserve six full/singleton feature/self/control summaries, one target printed once, all three raw losses, current clear-loss context and comparisons, all 312 quality directions, quality summary, failures, warnings, costs, process risk and exact analysis. Self 407792 remains own BASE/noise; control 408177 is descriptive and control 2 absent. Safe frozen copies, not mutable live-ready or nested original source/raw paths, supply direct inputs.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-diagonal-attainment/local/decision-evidence/`. Matching 11pt A4 preview, safe portable input map and independent saved/printed review are pending. No shared edits, source/raw/calculator/solver/test replay or remote actions.
''')
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
