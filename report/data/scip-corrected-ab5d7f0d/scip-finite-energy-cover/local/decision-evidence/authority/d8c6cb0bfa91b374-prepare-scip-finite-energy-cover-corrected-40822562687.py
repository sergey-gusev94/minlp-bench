"""External native finite-energy-cover OFF report: frozen saved records only."""
from pathlib import Path
import csv,datetime,hashlib,json,math,re
C=Path('/home/sgusev/work/minlp-campaign');P=C/'finite-energy-cover/scip-corrected-ab5d7f0d';R=P/'root-metrics-40822562687';AR=P/'decision-investigation/40822562687/author-audit';IR=P/'decision-investigation/40822562687/independent-reader';JD=C/'campaign-adjudication/scip-finite-energy-cover-scip-corrected-ab5d7f0d-40822562687';OUT=C/'scip-baseline-transition/report-preparation/scip-finite-energy-cover-corrected-40822562687';OUT.mkdir(parents=True,exist_ok=True)
read=lambda p:json.loads(Path(p).read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json';AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json';JFILE=P/'decision-delegated-final-40822562687-v1.json';M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);J=read(JFILE);I=read(R/'root-evidence-index-v1.json')
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-finite-energy-cover-final-40822562687-publication.json';REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-finite-energy-cover-40822562687/receipt.json';PUBLICATION=read(PUB)
assert sha(PUB)=='2904095066210a72726cfcd097fa5193b0a653ff0f0a1ac8b13fd3bf5505a160' and sha(REG)=='3c2102617cd92be587c93dc31d7cdcb81fc1e3e5be5aaa3fe17587454a5a9a38'
assert sha(JFILE)=='7a85addcdf6cdcc8fd00d100145311e6e953a97d5dc92142daafc28b552e0632' and J['recommendation']==J['protocol_default']=='off' and J['explicit_override'] is False
assert J['full_result']==M['full'] and J['original_cohort']==M['original_cohort'] and len(Q['all_worse_incumbents'])==31 and len(Q['all_weaker_bounds'])==283 and len(Q['all_adverse_rows'])==301
assert PD['initial_primary_screen']['mechanical_result']=='PASS with empty findings' and PD['current_kill_counts']==[5,5] and not PD['current_new_kill_names'] and not PD['current_unmatched_startup_frames'] and len(PD['startup_frames'])==6
PREFIX='data/scip-corrected-ab5d7f0d/scip-finite-energy-cover/local/decision-evidence/'
def fmt(v,n=10):
 if v is None or v=='':return '---'
 f=float(v)
 if math.isinf(f):return r'$-\infty$' if f<0 else r'$\infty$'
 return format(f,f'.{n}g')
def path(v):return r'\path{'+str(v)+'}'
def table(caption,label,cols,heads,rows,group=None):
 cols=re.sub(r'p\{',lambda _:r'>{\raggedright\arraybackslash}p{',cols)
 h=(group+r' \\'+'\n' if group else '')+heads+r' \\'+'\n'
 return (r'\begingroup\scriptsize'+'\n'+r'\setlength{\tabcolsep}{2pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\label{tab:scip-fecover-ab5-408225626-'+label+r'}\\'+'\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n')
cohort=M['original_cohort'];noise=M['current_source_bound_self_noise'];ctx=M['completed_control1_context'];CONTROL_FILE=Path(ctx['snapshot']['path']);CM=read(CONTROL_FILE);CR=CONTROL_FILE.parent;CONTROL_CSV=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688/instances.csv');CONTROL_ROWS={r['instance']:r for r in csv.DictReader(CONTROL_CSV.open())}
assert cohort['selector']['count']==2 and {r['instance'] for r in cohort['rows']}=={'ball_mk2_10','ball_mk2_30'}
views=[('Feature full',M['full']),('Frozen AB5 self full',noise['full']),('Control 1 full',ctx['full']),('Feature original TWO',cohort['metrics']),('Matching TWO self',noise['original_cohort']),('Control original TWO',ctx['current_original_cohort_metrics'])]
(OUT/'summary.tex').write_text(table('Official rounded-CSV full and original two-case scores. Feature, matching TWO self and control TWO ratios are one, retained as separate observations. All views share the fixed actual BASE, counted once. Full self does not replace matching two-case noise.', 'summary',r'@{}p{0.23\textwidth}rlrrrr@{}','View & $n$ & Finished & BASE SGM (s) & CAND SGM (s) & Ratio & Common ratio',[[name,str(x['instances']),str(x['finished']['base'])+r'$\to$'+str(x['finished']['cand']),fmt(x['sgm']['base'],12),fmt(x['sgm']['cand'],12),fmt(x['sgm_ratio'],13),fmt(x['both_finished_sgm_ratio'],13)] for name,x in views]))
cohortrows=[]
for r in cohort['rows']:
 assert r['base_nodes']=='1.0' and r['cand_nodes']=='0.0' and r['base_time']==r['cand_time']=='0.03'
 for arm,label in [('base','BASE'),('cand','Feature')]:cohortrows.append([path(r['instance']) if arm=='base' else '',label+'/'+r[arm+'_class'],fmt(r[arm+'_time']),fmt(r[arm+'_nodes']),fmt(r[arm+'_objective']),fmt(r[arm+'_bound']),fmt(r['ref_primal']) if arm=='base' else '',fmt(r['ref_dual']) if arm=='base' else ''])
(OUT/'cohort.tex').write_text(table('Both original TWO cases, SHA256 894f2c2d..., shown once. Each remains optimal with native objective/bound and both references zero, while nodes fall one to zero. Rounded wall remains 0.03 seconds in both arms. The structural node benefit is real evidence without a demonstrated rounded timing gain or universal activation/copy claim.', 'cohort',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Arm/class & Wall (s) & Nodes & Incumbent & Bound & Ref. primal & Ref. dual',cohortrows))
losses=M['finished_flips'];assert len(losses)==3 and all(r['direction']=='loss' and not r['in_original_cohort'] for r in losses);clear=[r for r in losses if not r['borderline']];assert len(clear)==1 and clear[0]['instance']=='pedigree_ex485'
lossrows=[]
for r in losses:
 for arm,label in [('base','BASE'),('cand','Feature CAND')]:
  x=r['raw'][arm];ref=r['reference'];lossrows.append([path(r['instance'])+' ('+ref['objsense']+'; '+('borderline' if r['borderline'] else 'clear')+')' if arm=='base' else '',label+'/'+path(x['status']),fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
(OUT/'losses.tex').write_text(table('All three actual proof losses outside the TWO. Pedigree is CLEAR because its BASE proof finishes before 55 seconds; blend480 and fo8 are borderline after 55 seconds. Every loss remains charged, with unchanged incumbent but open feature bound. Current control solves pedigree and does not reproduce the clear loss.', 'losses',r'@{}p{0.20\textwidth}p{0.21\textwidth}rrrrr@{}','Instance (sense; kind) & Arm/status & Wall (s) & Nodes & Incumbent & Bound & Ref. primal',lossrows))
(OUT/'control-losses.tex').write_text(table('Official rounded-CSV comparison with current unchanged-source control 1. Control repeats only the two borderline losses and SOLVES pedigree. The raw uncapped feature walls are retained separately in the loss table. This context neither explains nor waives the clear loss or other costs.', 'control-losses',r'@{}p{0.20\textwidth}lrrrrrr@{}','Loss & Control class & Feature & Control & Feature & Control & Feature & Control',[[path(r['instance']),CONTROL_ROWS[r['instance']]['cand_class'],fmt(r['csv']['cand_time']),fmt(CONTROL_ROWS[r['instance']]['cand_time']),fmt(r['csv']['cand_nodes']),fmt(CONTROL_ROWS[r['instance']]['cand_nodes']),fmt(r['csv']['cand_bound']),fmt(CONTROL_ROWS[r['instance']]['cand_bound'])] for r in losses],r' & & \multicolumn{2}{c}{Rounded wall (s)} & \multicolumn{2}{c}{Nodes} & \multicolumn{2}{c}{Bound}'))
entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  canonical=Q['all_rows'][r['instance']];assert canonical['sense']==r['sense'] and not r['in_original_cohort'];entries.append({'instance':r['instance'],'in_original_cohort':r['in_original_cohort'],'sense':canonical['sense'],'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'));overlap=sorted({r['instance'] for r in Q['all_worse_incumbents']} & {r['instance'] for r in Q['all_weaker_bounds']});assert len(entries)==314 and len(overlap)==13
(OUT/'quality.tex').write_text(table('All 314 directional entries across 301 adverse paired-limit cases: 31 worse incumbents and 283 weaker bounds with 13 overlaps. All are outside the TWO. Senses copy canonical rows even with missing references. Reference is feasible primal; exact records retain both references and missing/finite/process distinctions. The three solved-to-limit losses remain separate.', 'quality',r'@{}p{0.23\textwidth}clrrrrr@{}','Instance & Sense & Kind & Reference & BASE value & CAND value & BASE gap & CAND gap',[[path(r['instance']),r['sense'],r['kind'],fmt(r['reference_primal']),fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries]))
q=Q['summary'];cq=Q['declared_cohort'];assert cq['instances']==0 and all(x is None for k in ['final_gap','primal_gap','dual_gap'] for x in cq[k])
(OUT/'quality-summary.tex').write_text(table('Saved full paired-limit summary. All three full means worsen without incumbent or finite-bound availability changes. The TWO solve in both arms, so their paired-limit mean gaps are N/A/null, not zero. Three proof losses remain outside this paired-limit definition.', 'quality-summary',r'@{}p{0.45\textwidth}rr@{}','Quantity & BASE & Feature CAND',[[name,fmt(b,12),fmt(c,12)] for name,b,c in [('Full paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap']),('TWO paired limits',cq['instances'],cq['instances']),('TWO mean final gap',*cq['final_gap']),('TWO mean primal gap',*cq['primal_gap']),('TWO mean dual gap',*cq['dual_gap'])]]))
improves=[]
for n,r in Q['all_rows'].items():
 for kind,status,key in [('Inc.','incumbent_change','objective'),('Bound','bound_change','bound')]:
  if r[status]=='better':improves.append([path(n),r['sense'],kind,fmt(r['raw']['base'][key],13),fmt(r['raw']['cand'][key],13),fmt(r['reference_primal'])])
assert len(improves)==2
(OUT/'improvements.tex').write_text(table('Both favorable paired-limit directions outside the TWO remain alongside all adverse rows without feature attribution. Optmass improves its incumbent at unchanged lower bound -0.127940926784736; polygon100 improves its lower bound. Neither is a new finish or a target timing benefit.', 'improvements',r'@{}p{0.25\textwidth}clrrr@{}','Instance & Sense & Kind & BASE value & CAND value & Ref. primal',improves))
wrongrows=[];errorrows=[]
for r in A['known_AB5_wrong_error_frames_both_current_arms']:
 ref=r['reference'];iswrong=r['base']['class']=='wrong'
 for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','Feature CAND')]:
  x=r[arm];(wrongrows if iswrong else errorrows).append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
(OUT/'wrong-canaries.tex').write_text(table('All four inherited wrong identities, individually matched to accepted self. Each is minimization, optimal, nonkilled, return zero and objective equal to bound. These remain wrong under recorded reference/tolerance checks, without fresh final original-point proof.',
 'wrong',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',wrongrows))
(OUT/'error-canaries.tex').write_text(table('All seven inherited errors individually matched to accepted self. All are minimization, nonkilled and lack parsed final status/nodes. Five unsupported-reader cases return zero without success; two numerical LP errors return 255 with parsed scalars. Missing values remain dashes.',
 'errors',r'@{}p{0.23\textwidth}lrrrrrr@{}','Instance & Observation & Incumbent & Bound & Nodes & Return & Ref. primal & Ref. dual',errorrows))
(OUT/'warnings.tex').write_text(table("All six retained startup rejection frames literally match accepted self. Each also contains ``all 1 solutions given by solution candidate storage are infeasible''. They reject initial candidates before presolving, not final accepted points or certificates. No unmatched frame is present; incomplete normal stdout does not prove universal warning absence.", 'warnings',r'@{}p{0.24\textwidth}crp{0.36\textwidth}l@{}','Instance & Arm & Raw line & Literal violation line & Matching self arm(s)',[[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms'])] for r in PD['startup_frames']]))
(OUT/'actual-costs.tex').write_text(table('All four actual uncapped wall increases above five seconds; none meets both strict severe conditions. All are normal return-zero and nonkilled. Pedigree loses proof; junkturn retains one node and finite bound -1e-9 without an incumbent. Telecomsp and truck retain zero nodes without incumbent/bound. No cost is attributed or exempted.', 'costs',r'@{}p{0.20\textwidth}lrrrrrr@{}','Instance & Class & BASE & CAND & Increase (s) & Ratio & BASE & CAND',[[path(r['instance']),r['base_class']+r'$\to$'+r['cand_class'],fmt(r['raw']['base']['wall'],12),fmt(r['raw']['cand']['wall'],12),fmt(r['increase_seconds'],12),fmt(r['ratio'],12),fmt(r['raw']['base']['nodes']),fmt(r['raw']['cand']['nodes'])] for r in M['uncapped_all_class_raw_walls']['all_increases_over5s']],r' & & \multicolumn{2}{c}{Wall (s)} & & & \multicolumn{2}{c}{Nodes}'))
normalrows=[]
for r in [PD['current25k'],PD['current70k']]:
 for arm in ['base','cand']:
  x=r[arm];assert x['rc']==0 and x['killed'] is False and x['nodes']==0 and x['status']=='time_limit';normalrows.append([path(r['instance']) if arm=='base' else '',arm.upper(),fmt(x['wall'],13),path(x['status']),fmt(x['rc']),str(x['killed']).lower(),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound'])])
(OUT/'normal-process.tex').write_text(table('Both current 25k and 70k arms return normally, limited, with zero nodes and no incumbent/bound. These are this run\x27s records, distinct from watchdog occurrences in other measurements. No new kill or unmatched startup frame is present. Normal return does not prove a cause, zero overhead or source harmlessness.', 'normal-process',r'@{}p{0.25\textwidth}lrlrlrrr@{}','Instance & Arm & Wall (s) & Native status & Return & Killed & Nodes & Inc. & Bound',normalrows))
kills=[]
for name in sorted({r['name'] for r in A['all_killed']['base']}):
 for arm in ['base','cand']:
  x=next(r for r in A['all_killed'][arm] if r['name']==name);assert x['rc']==-9 and x['killed'] and all(x[k] is None for k in ['status','nodes','objective','bound']);kills.append([path(name) if arm=='base' else '',arm.upper(),fmt(x['wall'],13),str(x['raw_line']),fmt(x['rc']),str(x['killed']).lower(),'---','---','---'])
assert len(kills)==10
(OUT/'known-kills.tex').write_text(table('All five individually reviewed killed identities in both current arms. Every record is classified limited, returns -9, is killed and has no final status/scalars/nodes. Raw lines and walls retain individual records; identical name/count categories do not waive inherited process limits or establish their causes. The disposition retains each tail and parser context.', 'known-kills',r'@{}p{0.28\textwidth}lrrrrrrr@{}','Instance & Arm & Wall (s) & Raw line & Return & Killed & Status & Inc. & Bound',kills))
results=r'''\subsection{Current corrected-source native finite-energy-cover recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default.}
Canonical decision \texttt{7a85addc}, accepted packet \texttt{fc082b37}
and independent review \texttt{948afc51} bind run \texttt{40822562687}.
The two targets' one-to-zero node reductions remain positive structural
evidence, with unchanged rounded times and no new finish. An unexplained
clear pedigree proof loss, two borderline losses, full timing above the
$1.01$ guard and broad adverse quality prevent ON; neither numerical
branch passes and there is no override. Keep PR 12 open and unmerged,
with the measured default \texttt{FALSE}. Actual publication
\texttt{29040950}, registry \texttt{3c210261} and independent factual
reader \texttt{6271af47} retain the completed final advice, without changing
source, default or merge state. This report preparation takes no remote action.

Candidate \path{ac66093de8a602f8b10c4b92c9cb5a937a3c06a2} is compared
with \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/finiteenergycover/enabled=TRUE} and empty BASE options.
Harness \path{25583189} records all 1609 cases, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB and recipe \path{ec76801e5129}.
The naive window is \path{2026-10-29T07:33:30.271267} to
\path{2026-10-29T08:11:43.413253}, without timezone, affinity, occupancy,
overlap or timing-cause inference.

All 1609 actual BASE objects and original lines and all 16090
BASE/reference CSV fields match accepted own BASE \texttt{40779254550},
measured at \path{2026-10-28T20:51:00.895387}; no fresh BASE is run.
Freeze \texttt{aefbdd9f} and row-44 acknowledgement \texttt{cf7d1adb}
retain their roles. That BASE and matching self supply the current
comparison and noise references. Old a767, rejected 820 and 48-worker
records remain immutable history, without substitution or rescore.

\subsection{Full results and both structural target benefits}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Verified finishes fall $798\to795$, limits rise $800\to803$, with no
gains or unverified cases. Four wrong flags and seven errors remain
in each arm. Full time ratio $1.0143639217964362$ exceeds $1.01$;
common-795 ratio $1.0397080046654208$ is also worse. Every full-set
outcome and cost remains primary, including original, normalized and
copied activity.

The unchanged original TWO declaration, SHA256
\path{894f2c2dbd7c7eb21aa21fa34bf1b3f03394d4e8684f43fda141e9a2031e2865},
contains \path{ball_mk2_10} and \path{ball_mk2_30}. It is a prospective
structural declaration including refusals, not observed admission,
a new census or an outcome-selected subset. Each remains optimal with
objective, bound and both saved references zero. Each drops from one
node to zero, but rounded wall remains $0.03$ seconds. Both full/common
cohort ratios are one, as are matching TWO self and control ratios,
retained separately. This supports a structural node benefit without
a demonstrated rounded timing gain or an all-route activation claim.
Full self ratios $1.0002244773630575$ and $1.000615502819398$ do not
replace matching two-case noise.

Official SGM uses rounded CSV wall for solved/unverified classes,
60 seconds otherwise, and a one-second shift removed before ratios.
Precise raw-wall costs stay separate. Both targets solve in both arms;
they contribute no paired-limit rows, so their three paired-limit gap
means are N/A/null, not zero. Their nonempty time cohort remains numerical.

\subsection{The unexplained clear pedigree loss and both borderline losses}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Minimization \path{pedigree_ex485}, outside the TWO, is a clear proof
loss. BASE proves optimal at $53.43337897094898$ seconds, before 55,
and 1205 nodes. Feature CAND returns normally at $60.12481708498672$
seconds and 1190 nodes, still limited. Incumbent $-21931.57$ remains,
but the lower bound opens to $-22177.7891944129$. Current unchanged-source
control 1 solves it at rounded $57.26$ seconds and 1205 nodes, with
objective and bound $-21931.57$. It does \emph{not} reproduce, explain
or waive this clear loss. The source/copy/backend/setup/load causes
cannot be separated from these saved records.

The other two outside losses, \path{blend480} and \path{fo8}, are
borderline because their BASE proofs exceed 55 seconds. Current control
repeats these two only. All three losses remain charged with their
unchanged incumbents and open proof bounds. Their raw feature walls
and official rounded control comparisons are explicitly distinguished
in the tables. Old-source or old 48-worker crude-oil history supplies
no explanation, reclassification or waiver for this current pedigree loss.

Pinned dimension sidecar \texttt{92ec5d2c} records pedigree's 485
original variables and 296 rows, exceeding this feature's original
256-variable and 128-row caps. Direct same-original heavy cover search
therefore declines before variable maps and expression/cover construction.
That fact does not measure or exclude pre-cap setup, permission/event
checks or copied-instance cost, and does not explain the loss. No complete
current admission/refusal/copy/progress trace or concrete source defect
is established.

Self \texttt{40779254550} remains own BASE and matching noise; control 1
\texttt{40817702688} is descriptive only. Cached BASE counts once, so
self BASE, self CAND and control-1 CAND are three fresh baseline
observations. Feature CAND is not another baseline replicate. No control-2
outcome, distribution, independence, confidence interval, marginal feature
cost, replacement noise or automatic old-decision rescore is inferred.

\subsection{All four elapsed costs and this run's own process evidence}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnormal-process}
\input{INCLUDE_PREFIXknown-kills}

No raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an increase
above five seconds. All four uncapped costs remain: \path{junkturn}
adds $14.25471866200679$ seconds, \path{pedigree_ex485} adds
$6.69143811403774$, \path{telecomsp_nor_sun} adds $5.92101681814529$
and \path{truck} adds $5.21569917793386$ seconds. Junkturn remains
limited at one node, with no incumbent and finite lower bound $-10^{-9}$;
telecomsp and truck remain limited at zero nodes without scalars.
The fields neither explain nor exempt elapsed cost.

This run's initial mechanical screen \texttt{49e3e8d3} actually passes
with empty findings. Both arms retain the same five individually reviewed
watchdog-kill names: \path{acopf_case13659pegase_qcqp}, \path{arki0018},
\path{parabol_p}, \path{radar-3000-10-a-8_lat_7} and \path{saa_2}.
Each is limited, return $-9$, killed, without final status, scalars or
nodes. Process counts in each arm are 1602 normal return-zero records,
five kills and two return-255 numerical errors. There is no new kill
name and no unmatched retained warning frame. Individual saved records,
not equal counts alone, support the bounded recorded consistency.

Both \path{acopf_caseactivsg25k_qcqp} and
\path{acopf_caseactivsg70k_qcqp} return normally in both current arms,
limited at zero nodes without scalars. Their actual wall increases are
$1.337644879007712$ and $2.011493703816086$ seconds. Other measurements'
new-kill or unresolved-screen labels are not facts about this run.
Normal return does not explain these or other inherited limitations,
prove source harmlessness or establish universal absence of warnings.
The own author disposition \texttt{ec83461b}, independent review
\texttt{46f37147} and final recorded-DATA receipts retain each identity
and tail/parser context within the saved contract.

Preferred facts-v2 \texttt{4d58b88e} and additive correction
\texttt{5acab687} correct only the retained native-tail replay count
from 25 to 24. Primary raw audit already records 24; old facts, metrics,
quality and DATA receipts are unchanged. This is a prose correction,
not a data change, second judgment or new gate.

\subsection{All adverse quality and both favorable directions}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXquality}
\input{INCLUDE_PREFIXimprovements}

There are 800 paired limits, 757 with finite saved feasible references.
Incumbents remain 633: one better, 31 worse, 601 same and 167 absent
in both. Bounds have one better, 283 worse, 456 same and 60 absent
in both. The 31 incumbent and 283 bound directions overlap on 13 names:
314 directions across 301 adverse cases, all outside the TWO. No parsed
incumbent or finite-bound availability changes occur. All three full
means worsen:
\[
\begin{aligned}
\text{Final gap}:&\quad0.6467831871439474\to0.6507189767702574,\\
\text{Primal distance}:&\quad0.32606638014396383\to0.32899184789195907,\\
\text{Dual distance}:&\quad0.5105944672215028\to0.5136138795204399.
\end{aligned}
\]
The improved \path{optmass} incumbent and \path{polygon100} lower bound
stay visible without feature attribution. The three solved-to-limit
losses remain outside this paired-limit definition and are printed
separately, rather than hidden in a mean. Every canonical sense, both
references, missing/finite value, raw wall/node/line, process and gap
remains in the paired-limit quality record. Missing references never
default sense; zeros and negative or near-zero finite values remain
numbers. Reference distances are descriptive quality, not new point
feasibility or exact proof certificates.

\subsection{Own complete-cover and native-publication contract}

Only this exact ac66/AB5 complete-cover contract applies. A finite cover
contains every feasible integer point of the recognized necessary
resource/balance structure. Complete objective optimization and a feasible
attaining point permit fixing an optimal representative under strong-dual
permission. Empty or partial covers publish neither optimum nor
infeasibility. The recognized finite endpoint reconstructs the continuous
carrier when present, retaining objective order and all full-model filters.
Existing mathematical derivations and source stay unchanged.

Exact polynomial proof is distinct from native point validity.
Coordinates and objective must round-trip exactly to finite binary64;
complete original/current row and objective-order authority are required.
\emph{Both} \path{SCIPcheckSolOrig} and current \path{SCIPcheckSol}
precede incumbent submission or any fixing. No callback-free evaluator,
main-only restriction or another feature's point/publication policy is
imported. There is no universal callback-safety or native exact-real
optimality claim. The earlier held a86 witness-scope correction was
unmeasured: native evaluation rejected a canceled-expression candidate,
while both ordinary continuations had the correct mathematical optimum
and status. It is neither an invented wrong optimum/status nor a held-source
benchmark.

Accepted whole-source assessment \texttt{375769ec} and independent
static peer \texttt{f79169c1} retain original size limits 256/128,
4096 polynomial terms, 2048 points, at most 32 original midpoint pairs,
eight binary chords, 200000 charged operations and a polled 50-ms deadline
per model attempt. Permission/event/counting checks precede original-size
refusal. Native calls and between-poll work are not preemptive wall-time
or marginal-cost guarantees; copies may include the plugin.

The bounded four-counter observation is safe but not material evidence.
If all four \emph{original} binary, integer, implied-binary and
implied-integer counts are zero, capture cannot append an active integer
coordinate and ultimately declines. An early screen could remove some
bounded rejection work. No saved attempt count or cost establishes
substantial benefit or a current trigger, and pedigree has 426 original
binary variables, so this observation does not address its loss. No
implementation, cap/order/copy/tolerance variant or rerun is justified
by these records. Runtime admissions, first refusals and the causes of
all deficits remain unknown.

\subsection{Individual failures, six matched warnings and retained authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

All four inherited wrong identities and seven error signatures/nonclock
tuples individually match accepted frozen self. The four remain wrong
under the saved checker, references and tolerances, without a new original
final-point replay. Five unsupported tanh/vararg reader cases lack final
parsed status/scalars despite return zero. Numerical LPERROR $-6$ retains
node 688/LP 2021 with primal/dual 2295891/2287345 and node 1616/LP 8016
with 2354.342/693.0847, returning 255. LP numbers are counters, not error
codes. No 62 PASS or global bug-free claim follows.

All six retained startup frames literally match self lines. They reject
initial candidates before presolving; none is a final accepted point or
infeasibility certificate. Matching records do not waive inherited errors
or process limits, and incomplete normal stdout cannot establish universal
warning absence. Their causes and any unmeasured copied activity remain
unknown.

Current OFF preserves both structural node benefits and every deficit.
Only safe direct saved records and frozen official snapshots enter the
portable packet; nested source/raw/proof paths retain original-custody
hashes. Mutable live-ready state is not an input. No source, proof,
calculator, raw-classification, solver or test replay, historical rescore,
new source or noise, cache or freeze change, branch-default change, merge, combined-feature
speed or new report/model/runtime gate follows.
'''.replace('INCLUDE_PREFIX',PREFIX)
(OUT/'results.tex').write_text(results)
analysis={'kind':'External accepted native finite-energy-cover OFF saved report','run_id':40822562687,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':J['explicit_override'],'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},'fixed_protocol_application':J['fixed_protocol_application'],'full':M['full'],'original_TWO':cohort,'matching_frozen_self':noise,'completed_control1_context':ctx,'all_three_actual_losses':losses,'clear_loss_investigation':J['clear_loss_investigation'],'control_loss_CSV_rows':{r['instance']:CONTROL_ROWS[r['instance']] for r in losses},'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all314_directional_entries':entries,'all301_adverse_names':sorted({r['instance'] for r in entries}),'overlap_names':overlap,'favorable_rows':{n:Q['all_rows'][n] for n in ['optmass','polygon100']},'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':M['all_wrong_and_error_rows'],'all11_native_failure_canaries_with_self_BASE':A['known_AB5_wrong_error_frames_both_current_arms'],'all6_warning_frames':PD['startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'PASS with empty findings','preserved_unchanged':True},'actual_current_process_evidence':J['actual_current_process_evidence'],'all_current_killed_records':A['all_killed'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'mathematical_authority':J['mathematics_and_expected_speedup'],'bounded_source_assessment':J['bounded_source_investigation'],'code_activation_evidence':J['code_activation_evidence'],'preferred_facts':J['preferred_facts'],'facts_prose_correction':J['facts_prose_correction'],'facts_correction_scope':J['facts_correction_scope'],'data_acceptance':J['complete_DATA'],'actual_PR_final_publication':{'path':str(PUB),'sha256':sha(PUB),'record':PUBLICATION},'actual_registry':{'path':str(REG),'sha256':sha(REG),'record':read(REG)},'limits':J['limits_and_actions']}
(OUT/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[PUB,REG,Path(PUBLICATION['factual_reader']['path']),Path(PUBLICATION['body']['path']),Path(__file__),MFILE,QFILE,AFILE,PDFILE,JFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'current-process-frame-review.json',AR/'facts.md',Path(J['preferred_facts']['path']),Path(J['facts_prose_correction']['path']),AR/'evidence-index.json',AR/'audit-receipt.json',R/'root-data-audit-receipt-v1.json',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-evidence-index-v1.json',JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',JD/'pedigree-source-dimensions-v1.json',CONTROL_FILE,CR/'root-data-audit-receipt-v1.json',C/'scheduling-transition/review-scip-ab5-finite-energy-cover-actual-40822562687.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json',Path(cohort['selector']['frozen_list'])]
data_paths=[Path(x).parent for x in I['input_hashes'] if x.endswith('/40822562687/run.json')];assert len(data_paths)==1
for d in [data_paths[0],Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline-corrected-ab5d7f0d/40779254550'),CONTROL_CSV.parent]:inputs.extend(d/n for n in ['summary.json','instances.csv','report.md','run.json'])
outputs=[OUT/n for n in ['results.tex','summary.tex','cohort.tex','losses.tex','control-losses.tex','quality.tex','quality-summary.tex','improvements.tex','wrong-canaries.tex','error-canaries.tex','warnings.tex','actual-costs.tex','normal-process.tex','known-kills.tex','analysis.json']]
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues,issues
checklist={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External native finite-energy-cover OFF draft; actual publication bound; preview/portable custody/independent review pending','run_id':40822562687,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'],'protocol_default':J['protocol_default'],'explicit_override':False,'accepted_judgment':analysis['accepted_judgment'],'actual_PR_final_publication':analysis['actual_PR_final_publication'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs},'integration_include_prefix':PREFIX,'full':M['full'],'original_TWO':cohort,'matching_TWO_self':noise['original_cohort'],'control1_TWO':ctx['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,795],'gains':0,'clear_loss':'pedigree_ex485','clear_loss_count':1,'clear_loss_current_control_solves':True,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':2,'cohort_finished':[2,2],'both_target_nodes':[1,0],'both_target_rounded_wall':[.03,.03],'all_cohort_time_ratios':1,'costs_over5':4,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':31,'weaker_bounds':283,'directional_entries':314,'adverse_cases':301,'overlap_names':overlap,'all_adverse_outside':True,'incumbent_availability_changes':False,'finite_bound_availability_changes':False,'all_three_quality_means_worsen':True,'cohort_paired_limits':0,'cohort_paired_quality_means':None,'favorable_directions':2,'wrong_each':4,'errors_each':7,'failure_identities':11,'warnings':6,'initial_screen':'PASS with empty findings','kills_each':5,'current_new_kill_names':[],'unmatched_warning_frames':[],'current25k70k_both_normal':True,'retained_native_tail_replays':24,'control2_outcomes':None},'own_source_contract':J['mathematics_and_expected_speedup'],'resource_qualification':J['bounded_source_investigation'],'objective_sense_authority':'All row senses directly from canonical all_rows, including missing references. Finite zeros and missing values kept distinct.','source_original_custody':'Accepted source assessment and peer bind nested source/raw/proof references as original-custody hash anchors only. No mutable live-ready file is read or copied.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'layout_preview':{'status':'pending external matching report preview'},'portable_inputs':{'status':'pending safe copies'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edits','Raw3218/source/math/proof/census/tests/solver/calculator replay','Variant/extra experiment','Invented PR publication','Noise/source/default/freeze/merge/remote action','Historical rescore/new runtime gate']}
(OUT/'checklist.json').write_text(json.dumps(checklist,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text("""# Native finite-energy-cover accepted OFF report

Accepted decision 7a85addc, packet fc082b37 and peer 948afc51 supply current OFF, agreeing with protocol OFF without override. Candidate ac66/AB5, PR 12, default FALSE and unmerged. Actual publication 29040950, registry 3c210261, reader 6271af47 and exact final body are retained. Open/unmerged/default FALSE state is unchanged; no new remote action occurs here.

The clear loss is pedigree_ex485: BASE proves at 53.433 seconds before 55, while the normal feature limit at 60.125 seconds retains incumbent -21931.57 and an open lower bound -22177.7891944129. Current control solves at rounded 57.26 seconds and 1205 nodes; it does not reproduce, explain or waive the loss. Blend480 and fo8 are additional borderline losses. Full finishes fall from 798 to 795, with no gains, ratio 1.0143639217964362 and common ratio 1.0397080046654208. Both original TWO targets reduce nodes from one to zero while retaining rounded .03 seconds and zero objective/bound/references. This is structural evidence without demonstrated rounded speed; time ratios and matching self/control separately equal one.

All 301 adverse cases are outside the TWO: 314 directions (31 incumbent + 283 bound), 13 overlaps, no availability changes and all three full means worse. Favorable optmass incumbent and polygon100 lower bound remain. All four actual costs, 11 inherited failure identities and six literal self-matched startup frames remain. Own process is initial PASS with empty findings, five individually reviewed same-name kills in each arm, no new kill or unmatched frame, and normal current 25k/70k. Other runs' new-kill or unresolved labels are not imported. Preferred facts-v2 and correction change only the tail count from 25 to 24; raw already records 24 and old facts, metrics, quality and DATA are unchanged.

Own complete-cover proof, finite coordinate/objective roundtrip, exact original/current authority and BOTH original/current native solution checks precede submission or fixing. No callback-free/main-only policy is imported. Held a86 was an unmeasured witness-scope correction, not wrong optimum/status or a held-source benchmark. Pedigree's original size excludes direct heavy cover work, not setup/copy cost or a loss cause. A four-original-counter early refusal is safe, but no material benefit is established; no implementation or run is justified. Existing mathematics and source stay unchanged.

Fifteen preferred outputs retain six full/TWO summaries, both target rows once, all raw losses and rounded control comparisons, all 314 adverse directions, quality summary and improvements, diagnostic/warning/cost/normal-process tables, ten individual killed records and exact analysis. Self 407792 remains BASE/noise, control 408177 is descriptive and control 2 absent. Safe frozen direct inputs are copied; nested raw/source/proof paths remain original-custody hashes.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-finite-energy-cover/local/decision-evidence/`. Matching 11pt A4 preview, safe portable input map and final independent authority rebind are pending; primary saved/printed review is retained unchanged. No shared edits, source/raw/calculator/solver/test replay or remote actions.
""")
print(json.dumps({'inputs':len(checklist['input_hash_manifest']),'outputs':checklist['output_hash_manifest'],'checklist':sha(OUT/'checklist.json')},indent=2))
