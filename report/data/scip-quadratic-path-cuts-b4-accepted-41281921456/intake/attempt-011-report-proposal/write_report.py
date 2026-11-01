from pathlib import Path
import json,hashlib
A=Path(__file__).parent;O=A.parent;C=O/'attempt-009-calculation';I=O/'attempt-008-custody';views=json.loads((C/'views.json').read_text());quality=json.loads((C/'quality.json').read_text());pairs=[json.loads(l) for l in (C/'tables/all-pairs.jsonl').read_text().splitlines()];pages=[]
def tex(s):return s.replace('\\','\\textbackslash{}').replace('_','\\_').replace('%','\\%').replace('&','\\&').replace('#','\\#')
def section(title,text):pages.append('\\section*{'+title+'}\n'+text)
def table(headers,rows,spec=None):
 return '\\begin{center}\n\\small\n\\begin{tabular}{'+(spec or 'l'+'r'*(len(headers)-1))+'}\\toprule\n'+' & '.join(headers)+r'\\\midrule'+'\n'+'\n'.join(' & '.join(map(str,row))+r'\\' for row in rows)+'\n\\bottomrule\\end{tabular}\n\\end{center}\n'
def link(path,label):return '\\href{../'+path+'}{'+tex(label)+'}'
section('Preliminary intake: quadratic path cuts',r'''
\textbf{PRELIMINARY\_UNACCEPTED.} This is a private DATA intake and report
proposal for completed SCIP run \texttt{41281921456}. Numerical advice is
\textbf{OFF}. There are no finish gains or losses. Neither the full-set nor
prospective-cohort charged shifted geometric mean meets the protocol's 0.98
threshold. This intake issues no current accuracy PASS, SOURCE vote, DATA
review, ROOT judgment, admission, integration or publication approval.

The original archive binds candidate
\path{15e2f70100d06a7789e16d08263f157efb90b3d9}, frozen BASE
\path{b4a481d944097755c652877421d4d40ba043f3fa}, and harness
\path{255831890a6a446257916e8f9e2df039976a9456}.
The runner is \path{bench/measurement-25583189}. The original option is
\texttt{separating/pathcuts/enabled=TRUE}; BASE options are empty.
PR~31 remains at its retained open, unmerged, default-OFF publication
checkpoint. No current PR poll or mutation was made.

The profile is SCIP/full, 1,609 names, 60 solver seconds, 24 workers,
automatic CPU placement (null), 16,000 MB, shift 1 second, and recorded recipe
\texttt{ec76801e5129}. BASE is reused, with \texttt{fresh\_base=false}.
The original annotated baseline tag is
\path{94246651ae80fcfcb631fc4b68049caf3f1d30c7}.

The complete original benchmark ZIP, workflow ZIP and extracted original
members are retained. All 3,218 records, 1,609 pairs, 1,609 CSV rows and
1,609 candidate progress lines reconcile. CSV and summary reconstruct
byte-exactly; the workflow's complete exported report equals original
\texttt{report.md}. The ownBASE exactly matches the accepted self's original
BASE objects and ordered LF bytes, including all three golden hashes.

There are four inherited wrongs and seven inherited errors in each arm.
All classes, kills and return codes stay unchanged. Quality nevertheless
worsens on 93 distinct names: three incumbent regressions and 91 bound
regressions overlap on one name. These endpoints remain material evidence
for OFF; no activation, causal or global correctness conclusion follows.

The complete private proposal preserves the existing frozen scientific
bodies and proofs byte-for-byte. It adds only this source-specific current
measurement chapter and evidence tables. Actual R remains exclusively
owned by the separate five-admission publisher.
''')
section('Frozen mathematics and its exact scope',r'''
The existing full theory component is retained byte-exactly at
\path{attempt-008-custody/frozen-report/topics/theory/quadratic-path-cuts.tex}.
Its historical opening states the development stage of that original body;
this current measurement is a separate successor observation. No old claim
or result is silently rewritten. The original theorem/proof coverage includes:

\begin{itemize}
\item the two fan identities, nonnegative scales, four independent box
reflections, compact graph validity and upward square-epigraph extension;
\item generic exact fixed-embedding pricing by 31 nonempty supports, including
the minimum-support argument for singular/flat faces and rational recovery;
\item compact-only sign pricing, the 16-support reference, four two-by-two
systems, and the stronger exact-triple promise needed for one system;
\item exact finite scalar-stage endpoints/vertex, promise-dependent global
pricing, endpoint elimination, piecewise linear-quadratic construction,
distinctness, graph accounting and reflections;
\item exact examples and baseline increment, source/normalization authority,
directed physical export, and practical improvement dispositions.
\end{itemize}

SCIP uses only the already reviewed native subset: both path directions,
all 16 reflections and fixed scale vectors $(3,3,1,3,3)$ and $(7,8,2,2,0)$.
It does not implement the generic or global pricing theorems. No compact
moment closure, consistent triple law, binary diagonal promise or full
cheap-strength closure is inferred from a root LP checkpoint.

The valid graph inequality extends to arbitrary upward square slack only
because the final physical square coefficients remain nonnegative. Finite
graph square ranges are used for conversion reserves, not as upper bounds
on epigraph slack. Product auxiliaries require equality semantics.
Floating proposal scores rank candidates; they confer no validity authority.

The full unchanged theory, both historical solver bodies, old measurements,
provenance and joint discussion retain their separate source/run authority.
The old AB5 run~41010769189 and the Discopt epoch are not pooled with this b4
run. The inherited adverse OFF judgments and failures stay preserved.
The current measurement cannot turn finite samples into a theorem or certify
reference-point or exact original-model feasibility.
''')
section('Current native mechanism and row consumer',r'''
The source screen accepts only active, nonlocal nonlinear constraints with
direct transformed-variable children. Four square carriers require positive
nonlinear locks. Three unit-coefficient two-child product carriers require
both lock signs and distinct children. Eleven distinct existing LP columns
prevent aliasing, affine substitution and new-column creation. Original names
do not license a coordinate map.

Normalization uses the actual transformed children's finite global bounds,
strictly inside $(-10^8,10^8)$, with a computed width not below $10^{-8}$.
Directed certification independently requires positive width. Nested or
aggregated maps, unsupported products, missing columns, nonfinite/range
failures and tiny nonzero exported coefficients are refused.

Directed interval arithmetic encloses the exact dyadic physical polynomial.
A positive power-of-two normalization and downward conversion reserve over
valid graph ranges compensate coefficient conversion; the lower row side
is rounded outward. Square recession signs are checked after conversion.
The actual stored row must have exactly the expected nonzero count,
variables, coefficient bytes, zero constant and lower side. No unverified
row cleanup supplies missing authority. Directed final-byte violation must
exceed $10^{-5}$ and native efficacy must pass before insertion.

The completed caller-owned row is released after success, rejection,
recognized stop and postconstruction errors. Native sepastore/LP storage
holds its own captured row references; row destruction unlinks columns.
Borrowed graph pointers remain on the callback stack. Expression iterators
are freed after completed, refused, overflowed, interrupted or failed scans.
Nothing borrowed survives the callback.

OFF exits before discovery. Enabled execution requires root depth, an optimal
LP, no pending cuts and no completed-offer latch. Per solve there are at most
16 eligible points. Per point: 5,000 constraints, 20,000 expression visits,
128 vertices, 512 edges and 1,024 directed paths; each path has 16 reflections
and two scales. Only the best floating proposal is certified. A successful
offer latches done even if subsequent selection discards the row. These caps
do not bound all adjacency/loop work or impose a hard callback deadline.

Stop polls bracket discovery, source visits, path boundaries, certification,
row construction and insertion. Interrupted partial scans and unpublished
proposals are discarded. The NULL-safe destructor is installed before data
allocation. Copies register independent owners; parameter copying transfers
the switch but not pointers, done state or counters. Permitted copied SCIP
roots may therefore do enabled work. A live copied-root activation was not
performed; its route is statically reviewed.
''')
section('Qualification reused; error limits preserved',r'''
ROOT's exact two-more-SCIP release binds both complete SOURCE reviews and
the ordinary-build inventory. All seven review/receipt/manifest bindings
rehash. This intake adds no SOURCE or mathematical vote and executes none
of the saved producer, checker, calculator or ROOT drivers.

The current ordinary build compiled 873 fresh objects from 438 source files,
with zero reused objects and one compiler job. The standard CLI, shared
library and two focused executables use the ordinary Release recipe,
SoPlex, PaPILO, Ipopt, TPI none and unchanged numerical flags. All 25 actual
numerical/configuration fields match the retained recipe. The tests passed
17 pathcuts plus four unchanged minor cases. Exactly four current CLI
attempts cover nvs17 omitted/OFF/ON and nvs24 ON; both enabled cases record
one found, added and applied row. Their nonclock signatures match prior
qualified evidence. These are retained local observations, not fresh work
by this intake and not a physical remote-binary qualification.

The original 18 repeated pristine/omitted/OFF controls, three authentic CLI
activations and three separate native API captures retain source permission,
row, global-bound, original/transformed map, objective/offset, graph reserve,
square-sign and incumbent checks. They do not prove exact original feasibility
or a reference solution point. Current API evidence is not invented.

The old null-valued 25-field cache summary remains failed evidence. Its
proper successor is the exact ROOT path-cache parser reconciliation, with
actual line-parsed values. This intake's own initial cohort reader also
made two wrong assumptions: that all census rows were cohort members and
that the digest excluded final LF. The failed checks remain intact.
A fresh successor reads the original writer as data, selects its recorded
leads and recovers the unchanged 295 names with each original LF.

Registration/row/iterator cleanup tests have narrow ownership scope.
Event/filter/phase/checker/allocator failure paths do not establish global
rollback or recovery. A successfully constructed caller-owned SCIP solution
temporary, nonconsuming \texttt{SCIPtrySol} submission, native copied storage,
stored-incumbent ownership, error/stop handling and partial-constructor
failure are distinct contracts. A copied native incumbent does not transfer
ownership of the caller's temporary. Partial constructor failures need their
own owner-specific cleanup; endpoint agreement supplies no qualification.

The historical 13/17 fixture failure, setup/observer/checker/sealing failures,
Debug negative-time clock failure, successful control and serial retry,
failed column fixtures, elec25 timeout and callback-not-reached observations
remain retained. Cause and feature attribution remain unresolved. No fresh
solver, build, corpus, sanitizer, fault sweep or native consumer call occurred.
''')
section('Original intake, protocol and BASE provenance',r'''
Only four bounded GET acquisitions were made: this completed run's artifact
catalog, jobs, original workflow-log ZIP and exact benchmark ZIP. No status
poll, retry, dispatch or other-run retrieval occurred. Every raw response,
HTTP header, stderr, return code and digest is retained. Catalog artifact
13075707066 is \texttt{bench-41281921456}, size 225,335 bytes; its API SHA256
matches the original ZIP and original upload-log digest. ZIP members passed
name, duplicate, symlink and CRC checks before private extraction.

The five benchmark members remain unmodified: \texttt{run.json},
\texttt{summary.json}, \texttt{instances.csv}, \texttt{report.md} and
\texttt{results.jsonl}. The complete workflow ZIP contains
\texttt{0\_bench.txt} and \texttt{bench/system.txt}; it supplies the complete
candidate progress and report export. Separate step files, original server
build log, physical binary hash, settings files and complete per-instance
solver outputs are absent from this archive. Only retained output tails
are available for exceptional records; missing material is not fabricated.

The fresh reader implements the pinned scoring source without importing it.
Absolute/relative check tolerance is $10^{-6}+10^{-4}\max(1,|v|)$.
Known reference infeasibility counts as solved; finished uncheckable cases
count as unverified. Killed, wrong, error and unfinished cases score 60 s.
Uncapped wall remains distinct and includes loading. Missing values,
finite zeros, nulls and optional-field absence stay distinct. No nonfinite
raw numeric token or duplicate JSON key was found.

Accepted self~41243606306 supplies exactly these 1,609 original BASE objects,
including measured fields and ordered original LF bytes. Canonical BASE,
original LF and reference/BASE CSV reproduce the three task golden hashes.
The cache key includes source, recipe, options, sorted names, time, workers,
memory, CPU placement, host and SCIP parser version~2. Its derived ID is
\texttt{e8e8b327e3606675}. The original reuse run directory and measured
string equal the self's original directory and finished string. No direct
remote-cache read or binary/lock qualification is claimed.

API UTC, runner UTC-like logs, naive host timestamps, raw ZIP date tuples
and PDF creation metadata remain separate observations. API late job/artifact
stamps differ by about one hour from late step/log stamps. The run's naive
02:25--03:03 host interval on the fall-back date is not assigned a timezone
or fold. Per-instance wall uses \texttt{time.monotonic}. One reused self is
descriptive; it supplies no between-run distribution, significance or loss
cause. Reused BASE counts once.
''')
text=r'''
The original full1609 declaration is fixed. Its 295-name prospective subset
includes refusals and is a structural expectation, not an activation list or
exhaustive source-reach certificate. The remaining 1,314 names form the
complement. No selection, option, cap or ordering variant was inferred.
All six class transition cells are unchanged except that there are five
class labels: only solved, limit, wrong and error are populated.
'''
# Avoid an inaccurate count sentence: create the exact resulting text before sealing.
text=text.replace('All six class transition cells are unchanged except that there are five\nclass labels: only solved, limit, wrong and error are populated.','All classes are unchanged; only solved, limit, wrong and error are populated.')
text+=table(['Population','Solved B/C','Limit B/C','Wrong B/C','Error B/C'],[[g,f"{views[g+'/raw']['classes']['solved'][0]}/{views[g+'/raw']['classes']['solved'][1]}",f"{views[g+'/raw']['classes']['limit'][0]}/{views[g+'/raw']['classes']['limit'][1]}",f"{views[g+'/raw']['classes']['wrong'][0]}/{views[g+'/raw']['classes']['wrong'][1]}",f"{views[g+'/raw']['classes']['error'][0]}/{views[g+'/raw']['classes']['error'][1]}"] for g in ['full','cohort','complement']])
text+=r'Unverified is zero in every arm and population. Gains/losses, clear flips, borderline flips and small-cost finish losses are all zero. The six reference-classified infeasible solves are included in solved.\par'
text+=r'\paragraph{Charged times, raw precision (seconds).}'
text+=table(['Population','Mean B','Mean C','SGM B','SGM C','C/B'],[[g]+[f'{views[g+"/raw"]["all_charged"][k]:.6f}' for k in ['BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio']] for g in ['full','cohort','complement']])
text+=r'\paragraph{Charged times, original CSV rounding (seconds).}'
text+=table(['Population','SGM B','SGM C','C/B'],[[g]+[f'{views[g+"/originalCSV"]["all_charged"][k]:.6f}' for k in ['BASE_SGM','CAND_SGM','SGM_ratio']] for g in ['full','cohort','complement']])
text+=r'\paragraph{Common finished, raw precision (seconds).}'
text+=table(['Population','Pairs','Mean B','Mean C','SGM B','SGM C','C/B'],[[g,views[g+'/raw']['common_finished_time']['n']]+[f'{views[g+"/raw"]["common_finished_time"][k]:.6f}' for k in ['BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio']] for g in ['full','cohort','complement']])
text+=r'SGM is $\exp(\operatorname{mean}(\log(t+1)))-1$ with a 1 s shift. C/B compares levels. The CSV uses original 0.01 s time rounding and CRLF; raw floats remain separately retained. Complete means, SGM levels/ratios and finished-arm denominators for raw and CSV views are in \path{attempt-009-calculation/views.json}. These are descriptive, source-specific results.'
section('Outcomes and time: full, cohort, complement',text)
text=r'''
All 732 positive wall changes are retained: 118 in the cohort and 614 in the
complement. No uncapped wall cost exceeds 5 s, no charged cost exceeds 5 s,
and no slowdown satisfies both ratio $>2$ and delta $>5$ s. No endpoint
is waived because it is outside the cohort or near a limit.
'''
text+=table(['Largest wall costs','BASE s','CAND s','Delta s'],[[tex(p['name'])]+[f'{v:.6f}' for v in [p['BASE']['wall'],p['CAND']['wall'],p['wall_delta']]] for p in sorted(pairs,key=lambda x:x['wall_delta'],reverse=True)[:5]],'lrrr')
text+=r'''
\paragraph{Inherited wrongs.}
\path{emfl050_5_5}, \path{ex7_3_5}, \path{hybriddynamic_fixedcc} and
\path{hybriddynamic_varcc} keep their original optimal claims and nonclock
objective/bound tuples. Their reference discrepancies remain. They are
neither newly attributed nor cleared by this intake.

\paragraph{Inherited errors.}
\path{ann_compressor_tanh}, \path{ann_cumene_tanh},
\path{ann_fermentation_tanh}, \path{ann_peaks_tanh} and \path{fuzzy}
retain unsupported-reader/error tails, null final statistics, rc 0 and
not-killed flags. \path{batchs201210m} and \path{wastewater12m2} retain
LP-error tails and rc 255. Their last complete progress objectives/bounds
are retained despite missing final node/time statistics. Error scores stay
60 s; neither rc 0 nor finite progress values make an error a finish.

\paragraph{Watchdog canaries.}
The same six names have rc $-9$, killed true and missing final statistics:
\path{acopf_case13659pegase_qcqp}, \path{acopf_caseactivsg25k_qcqp},
\path{arki0018}, \path{parabol_p}, \path{radar-3000-10-a-8_lat_7}
and \path{saa_2}. Their roughly 120 s uncapped walls remain visible;
the harness hard limit is $1.5\cdot60+30=120$ s. No kill/status/rc
transition occurs. Current 25k and historical other-epoch 70k observations
remain distinct; no historical cause is transferred.

Across both arms there are 26 null statuses, 26 retained tails and 26
null node/solver-time values. All other 3,192 records lack the optional
output-tail field. There are 358 null objectives and 142 null bounds,
while 90 objective values and 177 bound values are finite zero.
CPU is null on all 3,218 records. Complete field/exception denominators,
full raw tails and explicit absence markers are retained. A separately
labeled run-path-normalized tail comparison never replaces original bytes.

All original tuples, raw cost lists, empty severe/loss lists and complete
cohort/complement endpoints are in the evidence table index. No activation
or cost attribution is inferred from code, equal classes or nodes.
'''
section('Costs, inherited exceptions and absent tails',text)
text=r'''
Direction uses the original objective sense and BASE-relative tolerance.
Missing is worse than finite; both missing remains missing. Counts below
are better/worse/same/both-missing. Bound direction is reversed from
incumbent direction. Final gaps and reference gaps are distances, not
signed improvement scores.
'''
text+=table(['Population/context','N','Incumbent B/W/S/M','Bound B/W/S/M'],[[g+'/'+ct,quality[g+'/'+ct]['n'],'/'.join(str(quality[g+'/'+ct]['incumbent_change'][k]) for k in ['better','worse','same','missing']),'/'.join(str(quality[g+'/'+ct]['bound_change'][k]) for k in ['better','worse','same','missing'])] for g in ['full','cohort','complement'] for ct in ['all','paired-limit','neither-finished']],'lrrr')
text+=r'''
The 802 BASE paired-limit and 813 BASE neither-finished contexts match actual
CAND classifications, rather than a forced future expectation. In paired
limits, both arms have 634 finite incumbents: 633 finite/finite pairs,
one missing-to-finite gain, one finite-to-missing loss and 167 both-missing.
Bounds have 742 finite/finite and 60 both-missing pairs. Equal incumbent
counts therefore conceal an availability exchange.

\paragraph{Paired-limit mean gaps with exact denominators.}
'''
rows=[]
for g in ['full','cohort','complement']:
 q=quality[g+'/paired-limit']
 for label,key in [('final','final_gap'),('primal/ref-primal','primal_reference_gap'),('dual/ref-primal','dual_reference_primal_gap'),('dual/ref-dual (supp.)','supplemental_dual_reference_dual_gap')]:rows.append([g, label,q[key]['base']['n'],f"{q[key]['base']['mean']:.6f}",f"{q[key]['cand']['mean']:.6f}"])
text+=table(['Population','Gap','N','BASE','CAND'],rows,'llrrr')
text+=r'''
Protocol dual gap is bound-to-reference-primal. Supplemental dual-to-reference-dual
is labeled separately. Missing references are excluded from the corresponding
means with explicit denominators; a missing endpoint within a known-reference
population has gap 1. The same complete gap tables exist for all-pair and
neither-finished populations, with full/cohort/complement splits.
'''
section('Quality: availability, direction and gaps',text)
text=r'''
The 93-name adverse union is unchanged across all-pair, paired-limit and
neither-finished contexts: 25 cohort names, 68 complement names. Incumbent
and bound losses overlap only on \path{radar-2000-10-a-6_lat_7}.
All 91 adverse bound names and exact endpoints, including all outside-cohort
cases, remain in \path{attempt-010-supplement/quality-directions.md} and
\path{attempt-009-calculation/tables/quality-adverse-union.jsonl}.

\paragraph{Every adverse incumbent and the availability gain.}
'''
for n in ['genpooling_meyer04','radar-2000-10-a-6_lat_7','telecomsp_njlata','parabol5_2_4']:
 p=next(p for p in pairs if p['name']==n);b=p['BASE'];c=p['CAND'];text+='\\noindent\\path{'+n+'} ('+('cohort' if p['cohort'] else 'complement')+'): incumbent '+str(b['objective'])+' $\\to$ '+str(c['objective'])+'; bound '+str(b['bound'])+' $\\to$ '+str(c['bound'])+'.\\par\n'
text+=r'''
All four are paired limits. The radar loss includes an incumbent becoming
missing and a bound falling to zero. The parabol incumbent gain is a separate
name and does not erase that loss. The two complement incumbent regressions
remain material even though a syntax-based cohort would not predict them.

\paragraph{Interpretation.}
Quality changes can reflect timing, inherited behavior, changed search,
source discovery, row work, LP reoptimization or other unmeasured effects.
The original artifact contains no per-instance activation trace, physical
binary digest or complete original solution points. No unique cause,
activation list, global SOURCE certificate, cleanup guarantee or numerical
certificate follows from these endpoints.

The full-set raw charged SGM ratio is 0.999506; the prospective-cohort ratio
is 0.997835. The original-CSV ratios are 0.999486 and 0.997831. There is no
positive finish net gain, and neither charged SGM ratio is at most 0.98.
The default numerical predicate for ON is therefore false in both views.
Accuracy and ROOT adjudication remain separate gates; this reasoning issues
no conditional PASS or merge recommendation.

Local controls and exact row proofs support their own contracts. They do
not explain away adverse quality or endpoint costs. One descriptive reused
self cannot quantify between-run uncertainty. Both dev and full have been
seen during development; there is no held-out claim or significance claim.
No outcome-selected source epoch, cohort, copy policy, caps, options or
reordering is proposed.
'''
section('All adverse evidence remains material to OFF',text)
section('Private proposal, recovery and remaining gates',r'''
The private report proposal adds this standalone source-specific chapter,
full original artifact and linked complete evidence tables. Frozen scientific
bodies/proofs, historical source/measured components and discussion are
copied and reference-bound byte-exactly, rather than rewritten. Their exact
input manifest and original paths remain in the packet. No canonical
metadata, pin, module, ledger or future count proposal is required or made.

The reader sources are fresh and owned. The complete raw/all-pair,
quality/gap/cost/cohort/exception tables, raw numeric lexemes, reconstruction
checks, provenance, chronology, source/build/review reuse and retention
notes form the proposal's evidence. DATA-only reconstruction can use the
retained original ZIPs, self originals, pinned source-as-data and fresh
reader sources. It never executes a saved producer or solver.

Recovery uses the sealed data-only archive and dependency inventory.
Unique original source/command/log/failure/review records remain at their
hash-bound paths; no source/runtime/report tree copy or disposable cleanup
was performed. Removed historical build objects remain historical removals
under their existing recovery receipts, not newly recovered binaries.
The unrelated grid's missing first administrative build receipt remains an
explicit retention nonconformity under ROOT's exact disposition; no missing
original is manufactured and no scientific gate is waived.

The literal task string \path{/home/sgusev/repo/minlp-bench25583189} does not
exist locally. Early read-only Git commands against it failed. Pinned harness
objects were instead read from the existing \path{/home/sgusev/repo/minlp-bench}
Git store at the exact recorded commit; no checkout/ref selection occurred.
The actual store's state is captured and checked. This administrative path
observation does not authenticate a remote runtime.

\paragraph{ROOT-owned next steps.}
Two official independent DATA reviews, ROOT adjudication and any future
actual report review/application remain outstanding and unrequested by
this intake. No new SOURCE/math review, benchmark, dispatch, server action,
PR mutation or runtime/default/baseline change is authorized here.
The wider Discopt practical baseline stays held.

\paragraph{Explicit gates.}
Current accuracy acceptance, DATA review/acceptance, ROOT judgment,
adoption, admission, actual integration, publication and default activation
are all \textbf{false}. The retained historical approvals keep their exact
limited scopes; they are not new votes. The final handoff reports actual
checks and known limitations truthfully, with every failed attempt retained.
''')
body='\n\\clearpage\n'.join(pages)
(A/'report-ready.tex').write_text(body+'\n')
(A/'REPORT.txt').write_text('PRELIMINARY_UNACCEPTED\n\n'+ 'Complete private chapter: report-ready.tex; built/readback PDF and all page renders are in the subsequent fresh report-build attempt.\n\n'+ '\n\n'.join(re.sub(r'\\[a-zA-Z*]+','',p) for p in []) if False else 'PRELIMINARY_UNACCEPTED\n\nThe complete private report proposal is report-ready.tex. Its compiled PDF, complete text extraction, page renders and personal visual inspection receipt are in the next fresh build attempt. Frozen science and historical bodies remain byte-exact in attempt-008-custody/frozen-report. All source/qualification controls are reused by exact authority; no new vote is issued.\n')
(A/'BRIEF.txt').write_text('PRELIMINARY_UNACCEPTED\n\nSCIP run 41281921456; candidate 15e2f70100d06a7789e16d08263f157efb90b3d9 versus frozen b4. Original archive and logs reconcile all 3218 records/1609 pairs. BASE equals the accepted self originals and golden hashes. 796 solved, 802 limits, four inherited wrongs, seven errors each; no class/kill/rc changes or finish flips. Raw charged SGM C/B full 0.9995060637650577, cohort 0.9978350341598113. Numerical advice OFF; no current accuracy or acceptance vote. Quality worsens on 93 names (25 cohort, 68 complement), with 3 incumbent losses and 91 bound losses overlapping once. All 732 positive wall costs remain; no cost >5s or severe ratio>2 AND delta>5 slowdown. Original clocks are preserved without timezone/fold inference. Every review/adoption/admission/integration/publication gate is false.\n')
(A/'MECHANISM.txt').write_text('PRELIMINARY_UNACCEPTED.\n\nComplete current mechanism, proof-use boundaries, native consumer/lifetime/copy/stop/resource/error contracts and qualifications appear on chapter pages 2-4 in report-ready.tex. Exact final source blobs are in attempt-008-custody/source-blobs. The complete reused SOURCE reviews are hash-bound in attempt-008-custody/INPUT-MANIFEST.json and ROOT authority checks in attempt-010-supplement/authority-checks.json. Original full frozen theory is retained byte-exact. No new source/math vote is issued.\n')
proposal={'status':'PRELIMINARY_UNACCEPTED','current_chapter':'report-ready.tex','frozen_science':'../attempt-008-custody/frozen-report/topics/theory/quadratic-path-cuts.tex','complete_tables':'../attempt-009-calculation/tables','complete_quality_names':'../attempt-010-supplement/quality-directions.md','intended_application':'ROOT-owned future review only; actual R untouched','DATA_review':False,'ROOT_judgment':False,'adoption':False,'admission':False,'actual_integration':False,'publication':False,'accuracy_acceptance':False,'source_vote_issued':False}
(A/'proposal.json').write_text(json.dumps(proposal,indent=2)+'\n')
print('Sections',len(pages),'TeX bytes',len(body.encode()))
