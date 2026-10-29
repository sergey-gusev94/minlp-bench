"""Write the external frontier report from frozen saved records; no solver replay."""
from pathlib import Path
import datetime, hashlib, json, re

C=Path('/home/sgusev/work/minlp-campaign')
P=C/'count-frontier/scip-corrected-ab5d7f0d'
R=P/'root-metrics-40909287519'
AR=P/'decision-investigation/40909287519/author-audit'
IR=P/'decision-investigation/40909287519/independent-reader'
JD=C/'campaign-adjudication/scip-count-frontier-scip-corrected-ab5d7f0d-40909287519'
D=C/'scip-baseline-transition/report-preparation/scip-count-frontier-corrected-40909287519'
D.mkdir(parents=True,exist_ok=True)
PREFIX='data/scip-corrected-ab5d7f0d/scip-count-frontier/local/decision-evidence/'
read=lambda p:json.loads(Path(p).read_text())
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
MFILE=R/'root-metrics-prejudgment-v1.json';QFILE=R/'root-paired-limit-quality-v1.json'
AFILE=AR/'audit-data.json';PDFILE=AR/'process-warning-disposition-v1.json'
ROOTFILE=R/'root-data-audit-receipt-v1.json';INDEXFILE=R/'root-evidence-index-v1.json'
M=read(MFILE);Q=read(QFILE);A=read(AFILE);PD=read(PDFILE);ROOT=read(ROOTFILE);I=read(INDEXFILE)
assert sha(MFILE)=='45962afcac14ad0df7533145d07233df7098204df37a0efc85fb9b78b13d1454'
assert sha(QFILE)=='4a37328ed3a492d6b0fe0b9d8c9f0d5783918812df0101989bb0f5e4e9c94cb1'
assert sha(ROOTFILE)=='41ad0e7ea8fa280dbc25c9bb893aa05a6e93a851cf5fbd3e1fa4559ee6b1ecce'
assert M['candidate']=='f6a65b63666e5eddaf86b81e451dc85908f7b49b'
assert len(Q['all_adverse_rows'])==303 and len(Q['all_worse_incumbents'])==30 and len(Q['all_weaker_bounds'])==287
assert Q['finite_bound_disappearances']==['qspp_0_14_0_1_10_1']
JFILE=P/'decision-delegated-final-40909287519-v1.json'
ACCEPTED=JD/'accepted-final-packet-v1.json'
J=read(JFILE) if JFILE.exists() and ACCEPTED.exists() else None
PUB=C/'measured-decisions/scip-corrected-ab5d7f0d/scip-count-frontier-final-40909287519-publication.json'
REG=C/'measured-decisions/scip-corrected-ab5d7f0d/registry-final-off-count-frontier-40909287519/receipt.json'
authority=(r'\textbf{Final recommendation pending.} Completed recorded DATA is retained here; '
           r'the accepted delegated source assessment and judgment have not yet been bound. '
           r'No ON/OFF advice or default change is inferred from these measurements.')
if J:
 assert J['full']==M['full'] and J['original_cohort']==M['original_cohort']
 assert sha(JFILE)=='58407a17a511e40a4f51a91dad4adacbb1be584dd4400df7ada6e5abd061eb73'
 assert sha(ACCEPTED)=='3378593fa538555cd61c685d8ae1f321eeebda36086319cf206bec1b15ed35d6'
 assert J['recommendation']==J['numerical_default']=='off' and J['explicit_default_override'] is False
 authority=(r'\textbf{Recommend '+str(J['recommendation']).upper()+r' for measured f6a65.} '
  r'Canonical decision \texttt{'+sha(JFILE)[:8]+r'}, accepted packet \texttt{'+sha(ACCEPTED)[:8]+r'} '
  r'bind the final judgment. The full protocol default is \texttt{'+str(J['numerical_default']).upper()+r'}; '
  r'explicit override is \texttt{'+str(J['explicit_default_override']).lower()+r'}. '
  r'The full ratio is strictly above $1.01$, neither timing branch passes, '
  r'and no declared-target completion or rounded-time gain supports an override. '
  r'Thresholds, measured losses, quality deficits and process risk remain unchanged. '
  r'Final narrative \texttt{3cb336d5} and independent review \texttt{485d735f} retain their roles.')
publication=''
if PUB.exists() and REG.exists():
 pub=read(PUB)
 assert pub['verified_open_unmerged'] is True and pub['branch_default'] is False
 assert pub['recommendation']=='off' and pub['candidate']==M['candidate'] and pub['baseline']==M['baseline']
 publication=(r' Actual PR 18 publication \texttt{'+sha(PUB)[:8]+r'}, body \texttt{'+pub['body']['sha256'][:8]+r'} '
  r'and final registry receipt \texttt{'+sha(REG)[:8]+r'} retain OPEN/unmerged/default \texttt{FALSE}. '
  r'This report preparation performs no remote action.')
results=r'''\subsection{Current corrected-source count-frontier results}

AUTHORITY PUBLICATION

Final ROOT DATA \texttt{41ad0e7e}, author \texttt{2f5389fa} and independent
\texttt{f971bb5a} bind run \texttt{40909287519}. Candidate
\path{f6a65b63666e5eddaf86b81e451dc85908f7b49b} is compared with
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, using only
\path{presolving/countfrontier/enabled=TRUE} and empty BASE options.
Harness \texttt{25583189} records full 1609, 60 seconds, 24 workers,
CPU null (automatic placement), 16000\,MB, no fresh BASE and recipe
\texttt{ec76801e5129}. Recorded naive timestamps run from
\path{2026-10-29T12:46:36.941718} to
\path{2026-10-29T13:24:50.032640}; they are not UTC conversions,
observed affinity, queue order, physical isolation or a timing cause.

Actual cached BASE is accepted own BASE \texttt{40779254550}, retaining
its recorded measured string \path{2026-10-28T20:51:00.895387}.
All 1609 BASE objects and original lines and BASE/reference CSV fields
match that frozen origin. Freeze \texttt{aefbdd9f} and row-44
acknowledgement \texttt{cf7d1adb} retain their roles. Current BASE and
matching TEN self rows supply comparison and noise; old a767/820 or
48-worker histories do not replace either source-bound role.

\subsection{Full results and every original TEN row}

\input{INCLUDE_PREFIXsummary}
\input{INCLUDE_PREFIXcohort}

Full verified finishes fall $798\to796$, with no gains or unverified
cases; limits rise $800\to802$. Each arm retains four wrong flags and
seven errors. Full SGM rises from $13.039947504235268$ to
$13.219568519516582$ seconds, ratio $1.0137746731896715$; the
common-796 ratio is $1.0381597545392245$. Every full-set outcome and
elapsed cost remains primary, including normalized and copied work.

The unchanged original TEN selector has SHA256
\path{e753c03222d878dff9abc9ad80d0fcf88d417e93196c258694a6e9146c6bcb99}.
It includes refusals and is a prospective declaration, not an admission,
activation, new census or outcome-selected list. Nine cases remain
solved and one remains limited. Both TEN ratios are exactly one in the
official rounded-CSV view, as are matching TEN self and both completed
controls. All nine solved cases retain class, status, rounded time,
objective, bound, gap and nodes; raw wall differences remain. No
declared-target completion or rounded-time benefit is measured, and
these terminal records do not establish runtime inactivity.

The sole limited target, minimization \path{cardqp_iqp}, retains
incumbent $3779.1041301$ but weakens its lower bound from
$2102.912679203$ to $2090.04746095595$, with nodes
$21234\to19894$. Its saved primal and dual references are both
$3760.715066$. Final gap increases from $0.4435420123902873$ to
$0.44694631610993885$. Dual-reference distance increases from
$0.4408210560233387$ to $0.4442420060345114$.

Primal-reference distance stays $0.004865985023681632$.
Fewer nodes do not supply a
new proof or quality gain. Its corresponding control rows stay
descriptive, with their own lower bounds and node progress.

Official SGM uses rounded CSV time for finished classes and 60 seconds
for unfinished classes, with a one-second shift removed before ratios.
Actual wall overruns stay visible separately. The full self ratios
$1.0002244773630575$ and $1.000615502819398$ do not replace the
matching TEN calibration. One common-cohort or paired-limit case
does not establish a general speed distribution.

\subsection{Both proof losses and the two completed controls}

\input{INCLUDE_PREFIXlosses}
\input{INCLUDE_PREFIXcontrol-losses}

Both \path{blend480} and \path{fo8} lose proof outside the TEN.
Their BASE proof times exceed 55 seconds, making both flips borderline;
the actual losses and open candidate bounds remain charged. Incumbents
stay unchanged. Completed controls \texttt{40817702688} and
\texttt{40876751066} repeat both loss classes, with distinct candidate
bound, node and time records. Shared classes are descriptive temporal
context, not identical execution, scalar/process equivalence, a unique
cause, marginal feature cost, zero overhead or an automatic loss waiver.

The corrected-source baseline series contains four actual fresh arms:
self BASE, self CAND, control-1 CAND and control-2 CAND across three
dedicated workflows. Cached BASE counts once. Feature CAND has another
role and is not an additional baseline replicate. Both controls retain
their own completed DATA authority and do not refresh frozen noise or
automatically rescore earlier decisions. No independence, distribution,
confidence interval or hardware/load attribution is inferred.

\subsection{Every elapsed cost and this run's own watchdog risk}

\input{INCLUDE_PREFIXactual-costs}
\input{INCLUDE_PREFIXnew-process}

No all-class raw pair meets both $t_{\rm CAND}>2t_{\rm BASE}$ and an
increase above five seconds. All three costs remain: telecom adds
$7.03257897496224$ seconds, kriging adds $6.455952188931406$ and
pedigree adds $5.16551242000423$. Telecom remains limited at zero
nodes without scalars; kriging and pedigree retain solved scalar/node
tuples. Those terminal fields neither explain nor exempt elapsed cost.

\path{acopf_caseactivsg25k_qcqp} is a new candidate watchdog identity
relative to both accepted self arms. Normal BASE wall is
$118.15945666702464$ seconds with return zero and zero nodes; current
CAND is killed at $120.13441133615561$, return $-9$, without final
parsed status, scalars, nodes or solver time. The $1.974954669130966$-second
increase is below five seconds, but process and final-field loss remain
real unknown risk. Equal source, earlier feature or control kills and
normal 70k behavior supply no cause, cure, harmlessness or waiver.

Initial mechanical screen \texttt{0be372e8} stays \texttt{UNRESOLVED}.
Separate own disposition \texttt{8e2e8998}, independent process review
\texttt{11a13188}, final author DATA \texttt{2f5389fa}, independent
\texttt{f971bb5a} and ROOT \texttt{41ad0e7e} resolve recorded
class/reference/parser/process/provenance consistency only. The retained
startup rejection has right-side violation $0.0361582299280353$ before
four fast presolve rounds and a 22.0-second symmetry-start marker.
It rejects an initial candidate, not a final accepted point or an
infeasibility certificate. Incomplete normal self stdout prevents a
first-occurrence claim. Recorded DATA is not a source-safety or
hold-release proof and creates no new runtime gate.

\subsection{All adverse quality and the finite-bound disappearance}

\input{INCLUDE_PREFIXquality-summary}
\input{INCLUDE_PREFIXavailability}
\input{INCLUDE_PREFIXquality}

The 800 paired limits have 757 finite saved feasible references.
Parsed incumbents remain 633: zero better, 30 worse, 603 same and
167 missing in both arms. Bounds have zero better, 287 worse,
453 same and 60 missing in both. Thirty incumbent and 287 bound
directions overlap on 14 names: 317 directions across 303 adverse
cases, one inside TEN and 302 outside. Neither quality direction has
an improvement. The full means worsen: final gap
$0.6467831871439474\to0.6507168222782661$, primal-reference distance
$0.32606638014396383\to0.32885596047772625$ and dual-reference
distance $0.5105944672215028\to0.5137952738955182$.

There are no incumbent appearances or disappearances. One finite
bound disappears outside TEN on minimization
\path{qspp_0_14_0_1_10_1}: lower bound $338.875702272552$ becomes
missing, while incumbent $1426$ stays and nodes fall $62\to0$.
References are feasible primal $1363$ and dual $1044$. Final gap rises
from $0.7623592550683366$ to one, dual-reference distance from
$0.751375126725934$ to one. This is an availability and proof-progress
loss, not finite zero or unchanged availability. All 303 adverse cases
and exact finite/missing values remain; reference distances are saved
quality descriptors, not independent point-feasibility or proof audits.

\subsection{The particular missing-bound investigation}

The accepted current investigation \texttt{cc59afcb}, its plain account
\texttt{0304f46a} and independent review \texttt{0771e909} retain the
unexplained loss. Both accepted self arms retain this finite lower
bound at 62 nodes. Control 1 retains it at one node and control 2 at
1047 nodes. Neither control reproduces its disappearance; repeating
the two completion-loss classes is no explanation or waiver for this
different outcome. The feature returns normally on this case in both
arms, with time-limit status, return zero, no kill and native solver
time 60 seconds. Zero completed nodes does not identify a solve phase,
hardware condition or cause.

Measured harness 255 retains local output tails only for missing or
error status, so the ordinary time-limited stdout and progress trace
are absent. With recognized time-limit status, its parser reads final
statistics without progress fallback. A missing, unmatched, nonfinite
or absolute value at least $10^{20}$ becomes null; a finite printed
zero remains zero. Without the missing normal stdout, the saved
evidence cannot distinguish an unavailable native bound from a
missing or unmatched final label. No alternative finite bound can be
recovered. The investigation establishes no parser or source bug and
requests no speculative repair or extra trace solve.

The bound investigation also retains a separate source limitation:
the input declares 364 variables and the owning reader adds every
declared variable, possibly with an objective carrier. The wrapper
requires at most 65 current variables and equality of current and
original variable counts before capture. Under the supported static
reader/presolve contract, this excludes the ordinary main problem
from its DP and publication path. It neither explains the missing
bound nor proves absent copied or reconstructed work, registration,
setup or refusal cost. This feature has no explicit public-depth or
private-copy guard; another method's main-only policy is not imported.

Current source-result assessment \texttt{44b2bdda} incorporates the
actual missing benefit, losses, elapsed costs, watchdog and particular
bound loss. It finds no demonstrated recording/source defect or
supported substantial speed revision. Existing extraction, resource
and kernel caps are cooperative per-attempt limits, not total parent
wall or RSS bounds. No source or baseline change, parser rewrite,
separator/cap/order/copy/tolerance variant or extra measurement is
requested. The unknown causes and marginal integration costs remain
unknown; this is not a claim that no conceivable improvement exists.

\subsection{Individual failures, warnings and retained authority}

\input{INCLUDE_PREFIXwrong-canaries}
\input{INCLUDE_PREFIXerror-canaries}
\input{INCLUDE_PREFIXwarnings}

Four inherited wrong identities and seven errors individually match
accepted AB5 self nonclock tuples and signatures. Five unsupported
tanh/vararg reader cases return zero without a parsed final success.
Two numerical LPERROR $-6$ cases return 255: node 688/LP 2021 and
node 1616/LP 8016 are diagnostic counters, not error codes or parsed
final nodes. The four remain wrong under saved reference/tolerance
checks; no fresh universal final-point or global bug-free claim follows.
Six literal startup frames match self, with the current newly retained
25k frame separately qualified above.

Existing exact f6a65 qualification and whole reviews govern this
feature's own admission, resource, copy and publication contract.
Terminal records do not establish first refusal, runtime activation,
nonexecution, copied-work exclusion, avoidable cost or a source defect.
Safe saved records and immutable snapshots provide portable inputs;
nested source/raw/proof references remain original-custody hashes.
No raw classification, mathematical derivation, source, calculator,
solver or test replay, shared edit, variant, extra experiment,
automatic rescore, new noise/cache/freeze, merge or remote action occurs.
'''.replace('AUTHORITY',authority).replace('PUBLICATION',publication).replace('INCLUDE_PREFIX',PREFIX)
(D/'results.tex').write_text(results)
entries=[]
for kind,key,val,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
 for r in Q[key]:
  assert Q['all_rows'][r['instance']]['sense']==r['sense']
  entries.append({'instance':r['instance'],'kind':kind,'sense':r['sense'],'in_original_cohort':r['in_original_cohort'],'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],'base_value':r['raw']['base'][val],'cand_value':r['raw']['cand'][val],'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
overlap=sorted(set(r['instance'] for r in Q['all_worse_incumbents'])&set(r['instance'] for r in Q['all_weaker_bounds']))
assert len(entries)==317 and len(overlap)==14
analysis={'kind':'External current AB5 count-frontier saved report','run_id':40909287519,'source_epoch':M['source_epoch'],'recommendation':J['recommendation'] if J else None,'numerical_default':J['numerical_default'] if J else None,'explicit_override':J['explicit_default_override'] if J else None,'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'record':J} if J else None,'full':M['full'],'original_TEN':M['original_cohort'],'matching_TEN_self':M['current_source_bound_self_noise'],'completed_control1_context':M['completed_control1_context'],'completed_control2_context':M['completed_control2_context'],'both_actual_borderline_losses':M['finished_flips'],'source_and_profile':M['actual_run_metadata'],'actual_BASE_identity':M['actual_BASE_identity'],'paired_quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'all317_directional_entries':entries,'all303_adverse_names':sorted(r['instance'] for r in Q['all_adverse_rows']),'overlap_names':overlap,'availability_loss':Q['all_rows']['qspp_0_14_0_1_10_1'],'all800_saved_quality_rows':{'path':str(QFILE),'sha256':sha(QFILE),'key':'all_rows'},'incumbent_appearances':Q['incumbent_appearances'],'incumbent_disappearances':Q['incumbent_disappearances'],'finite_bound_disappearances':Q['finite_bound_disappearances'],'all11_individual_failure_canaries':A['known_AB5_wrong_error_frames_both_current_arms'],'all7_warning_frames':PD['retained_startup_frames'],'all_uncapped_wall_costs':M['uncapped_all_class_raw_walls'],'initial_screen':{'path':str(AFILE),'sha256':sha(AFILE),'status':'UNRESOLVED','preserved_unchanged':True},'individual_process_resolution':ROOT['individual_process_resolution'],'process_disposition':{'path':str(PDFILE),'sha256':sha(PDFILE),'record':PD},'source_qualification':M['source_qualification'],'final_ROOT_DATA':{'path':str(ROOTFILE),'sha256':sha(ROOTFILE),'record':ROOT},'limits':M['limits']}
if J:
 analysis['accepted_packet']={'path':str(ACCEPTED),'sha256':sha(ACCEPTED),'record':read(ACCEPTED)}
 analysis['used_run_roles']=J['used_run_roles']
 analysis['particular_bound_loss_assessment']=J['particular_bound_availability_loss']
 analysis['bounded_source_assessment']=J['source_result_assessment']
 analysis['data_acceptance']=J['data_acceptance']
if PUB.exists():analysis['actual_PR_final_publication']={'path':str(PUB),'sha256':sha(PUB),'record':read(PUB)}
if REG.exists():analysis['actual_registry']={'path':str(REG),'sha256':sha(REG),'record':read(REG)}
(D/'analysis.json').write_text(json.dumps(analysis,indent=2,allow_nan=False)+'\n')
inputs=[Path(__file__),D.parent/'prepare-scip-count-frontier-tables-40909287519.py',D.parent/'close-scip-count-frontier-corrected-40909287519.py',D.parent/'scip-control2-corrected-40876751066/preview/source-report-preamble.tex',MFILE,QFILE,AFILE,PDFILE,ROOTFILE,INDEXFILE,AR/'data-audit-receipt-v1.json',IR/'data-receipt-v1.json',IR/'process-warning-disposition-v1.json',AR/'facts.md',AR/'all-adverse.md',AR/'all-cohort-rows.md',R/'peer-metrics-review-v1.json',R/'root-metrics-note-v1.md',R/'root-adverse-quality-v1.md',R/'root-original-cohort-rows-v1.md',R/'supporting-tables-receipt-v1.json',R/'author-quality-crosscheck-v1.json',Path(M['original_cohort']['selector']['frozen_list']),C/'baseline-transition-20261028/promotion-self-ab5-v1/actual-self-freeze-receipt.json',C/'baseline-transition-20261028/promotion-self-ab5-v1/report-ledger-actual-frozen-ack.json']
for x in M['source_qualification']['whole_reviews']+[M['source_qualification'][k] for k in ['author_qualification','factual_reader','frozen_body','publication_manifest']]:inputs.append(Path(x['path']))
for k in ['completed_control1_context','completed_control2_context']:
 inputs.extend(Path(M[k][x]['path']) for x in ['snapshot','DATA_receipt'])
official=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
for directory in [official/'scip-corrected-ab5d7f0d/scip-count-frontier/40909287519',official/'scip-baseline-corrected-ab5d7f0d/40779254550',official/'scip-corrected-ab5d7f0d/scip-baseline-control-1/40817702688',official/'scip-corrected-ab5d7f0d/scip-baseline-control-2/40876751066']:
 inputs.extend(directory/n for n in ['summary.json','instances.csv','report.md','run.json'])
for p in [AR/'audit-receipt.json',AR/'evidence-index.json',AR/'support-binding.json']:
 if p.exists():inputs.append(p)
if J:
 inputs.extend([JFILE,ACCEPTED])
 assert len(read(ACCEPTED)['packet'])==20
 for descriptor in read(ACCEPTED)['packet'].values():
  p=Path(descriptor['path']);assert sha(p)==descriptor['sha256'],str(p)
  inputs.append(p)
if PUB.exists():
 inputs.append(PUB)
 for key in ['body','factual_reader','manifest','actual_readback']:
  x=read(PUB).get(key)
  if x and 'path' in x:inputs.append(Path(x['path']))
if REG.exists():inputs.append(REG)
tables=['summary','cohort','losses','control-losses','quality','quality-summary','availability','wrong-canaries','error-canaries','warnings','actual-costs','new-process']
if (D/'cardqp-control.tex').exists():tables.append('cardqp-control')
outputs=[D/'results.tex',*[D/(n+'.tex') for n in tables],D/'analysis.json']
pending=[str(p) for p in outputs if not p.exists()]
issues=[]
for p in D.glob('*.tex'):
 for n,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append([p.name,n])
assert not issues,issues
inputs=list(dict.fromkeys(inputs))
check={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External saved frontier packet; final judgment/publication/preview/one independent report review not yet all bound.','run_id':40909287519,'source_epoch':M['source_epoch'],'recommendation':analysis['recommendation'],'numerical_default':analysis['numerical_default'],'explicit_override':analysis['explicit_override'],'input_hash_manifest':{str(p):sha(p) for p in inputs},'output_hash_manifest':{str(p):sha(p) for p in outputs if p.exists()},'pending_output_files':pending,'integration_include_prefix':PREFIX,'full':M['full'],'original_TEN':M['original_cohort'],'matching_TEN_self':M['current_source_bound_self_noise']['original_cohort'],'control1_TEN':M['completed_control1_context']['current_original_cohort_metrics'],'control2_TEN':M['completed_control2_context']['current_original_cohort_metrics'],'quality_summary':Q['summary'],'cohort_paired_quality':Q['declared_cohort'],'coverage_checks':{'full':1609,'finished':[798,796],'gains':0,'borderline_losses':['blend480','fo8'],'all_losses_outside':True,'original_cohort_count':10,'cohort_finished':[9,9],'cohort_limited':[1,1],'nine_solved_official_tuples_unchanged':True,'cohort_and_matching_self_control_ratios':[1,1],'costs_over5':3,'strict_severe':0,'paired_limits':800,'known_refs':757,'worse_incumbents':30,'weaker_bounds':287,'directional_entries':317,'adverse_cases':303,'overlap_names':overlap,'inside_adverse':1,'outside_adverse':302,'incumbent_availability_changes':False,'finite_bound_disappearances':['qspp_0_14_0_1_10_1'],'directional_improvements':0,'all_three_full_quality_means_worsen':True,'failure_identities':11,'warnings':7,'new_watchdog':'acopf_caseactivsg25k_qcqp','completed_controls':[40817702688,40876751066]},'final_ROOT_DATA':analysis['final_ROOT_DATA'],'accepted_judgment':analysis['accepted_judgment'],'source_original_custody':'Nested original raw/source/proof paths are hash custody only; no reread, production source or live-ready input.','tex_preflight':{'bare_underscore_issues':issues},'exact_values':{'path':str(D/'analysis.json'),'sha256':sha(D/'analysis.json')},'layout_preview':{'status':'pending'},'portable_inputs':{'status':'pending'},'peer_review':{'status':'pending'},'findings':[],'excluded_actions':['Shared report edit','Raw classification/source/math/harness/calculator/tests/solver replay','Runtime activation/first-refusal or universal copied-work inference','Historical rescore/noise refresh/baseline freeze','New source/variant/experiment/remote/merge']}
(D/'checklist.json').write_text(json.dumps(check,indent=2,allow_nan=False)+'\n')
(D/'checklist.md').write_text('''# Corrected SCIP count-frontier: saved report packet

Final ROOT 41ad0e7e, author 2f5389fa and independent f971bb5a bind measured f6a65/AB5 run 40909287519. Accepted final judgment remains pending unless explicitly added to the checklist. No recommendation is inferred here.

All TEN rows remain visible once: nine solved with unchanged official tuples, one limited cardqp_iqp with unchanged incumbent but weaker lower bound. Matching TEN self and both completed control views remain distinct from full self noise. Full finishes 798 to 796 retain two outside borderline losses, all three actual costs and the current new 25k unknown process risk with its own initial UNRESOLVED and separate DATA dispositions.

All 317 adverse directions across 303 cases retain canonical senses and references: 30 incumbent directions, 287 bound directions, 14 overlapping names, one inside TEN and 302 outside. There are no directional quality improvements or incumbent availability changes. One finite lower bound disappears outside TEN on qspp_0_14_0_1_10_1; missing is never represented as finite zero or unchanged availability. All three full mean gaps worsen.

Only safe saved records and immutable official snapshots are direct inputs. Nested raw/source/proof paths retain original custody; no raw classification, source, derivation, calculator, solver, tests or shared report changes occur. Final authority, portable copies, matching layout preview and one bounded independent saved-to-printed review will be sealed before integration.
''')
if J:
 p=D/'checklist.md';s=p.read_text().replace('Accepted final judgment remains pending unless explicitly added to the checklist. No recommendation is inferred here.','Accepted final decision 58407a17, packet 3378593f, narrative-v2 3cb336d5 and independent 485d735f bind OFF/default OFF without override. All 20 accepted descriptors are copied and rehashed as safe direct records. Own qspp investigation cc59afcb and review 0771e909 establish no demonstrated parser/source bug or recoverable alternative finite bound; neither control reproduces the disappearance. Current source-result assessment 44b2bdda requests no source revision or extra measurement.')
 p.write_text(s)
 check['status']='External accepted OFF/default OFF frontier packet: accepted 20-descriptor authority bound; actual publication/registry, matching layout and one independent report review to be finalized.'
 check['accepted_descriptor_count']=20
 check['particular_bound_loss_assessment']=analysis['particular_bound_loss_assessment']
 check['bounded_source_assessment']=analysis['bounded_source_assessment']
 if PUB.exists():check['actual_PR_final_publication']=analysis['actual_PR_final_publication']
 if REG.exists():check['actual_registry']=analysis['actual_registry']
 if PUB.exists() and REG.exists():
  check['status']='Accepted OFF/default OFF frontier packet: all 20 accepted descriptors and actual publication/registry bound; matching layout and one independent report review to be sealed.'
  p=D/'checklist.md';s=p.read_text();s+='\nActual PR 18 publication 950a49ab, body a61dcae9, factual reader a681e0ff and registry 56f2d65c retain exact f6a65/AB5, OPEN/unmerged/default FALSE. The publication manifest and actual readback are safe copied authority; no remote action is performed here.\n';p.write_text(s)
 (D/'checklist.json').write_text(json.dumps(check,indent=2,allow_nan=False)+'\n')
print(json.dumps({'inputs':len(inputs),'outputs_present':len(check['output_hash_manifest']),'pending':pending,'checklist':sha(D/'checklist.json')},indent=2))
