from pathlib import Path
import csv,hashlib,io,json,math,platform,subprocess,sys
O=Path(__file__).resolve().parent;B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');L=B.parent/'release-87540072';C=R/'report/data/discopt-book-star-cuts/40995788260'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):(O/p).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
i=json.loads((O/'independent-metrics.json').read_text());c=json.loads((O/'comparison.json').read_text());hashes=json.loads((O/'input-hashes.json').read_text())
def bind(p):
 p=Path(p);b=p.read_bytes();hashes[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def js(p):return json.loads(bind(p))
# A concurrent root documentation append was detected on final hash verification.
doc=R/'report/tools/README.md';old=hashes[str(doc)]
frozen=subprocess.check_output(['git','-C',str(R),'show','629bc42:report/tools/README.md'])
assert sha(frozen)==old['sha256'] or (O/'concurrent-documentation-change.json').exists()
# The exact original doc is retained under an immutable Git identity and as local bytes.
(O/'calculator-readme-at-review-start.md').write_bytes(frozen)
hashes['git:'+str(R)+'@629bc42:report/tools/README.md']={'sha256':sha(frozen),'bytes':len(frozen)}
newdoc=bind(doc)
change_note={'path':str(doc),'initial_sha256':sha(frozen),'current_sha256':sha(newdoc),'scope':'Root concurrent documentation append about measured-topic-extension admission; calculator and measurement inputs unchanged. Read new appendix; no extension-code approval in this review.','old_bytes_retained':'calculator-readme-at-review-start.md'}
save('concurrent-documentation-change.json',change_note)
ready=js(L/'ready.json')
changed_paths=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','diff','--name-only',ready['exact_base'],ready['exact_head']],text=True).splitlines()
assert set(changed_paths)==set(ready['source_files_sha256'])
actual=js(C/'run.json')
assert all(actual[k]==v for k,v in {'solver':'discopt','set':'full','time_limit':60,'memory_mb':16000,'workers':24,'cpus':None,'shift':1,'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','results_recipe':'ef1da1dff85c'}.items())
assert actual['arms']['cand']['ref']=='feat/book-star-cuts' and actual['arms']['base']['ref']=='baseline'
release=js('/home/sgusev/work/minlp-theory-speed-20261030/jc03-implementation-release.json');gate=js(release['root_gate_path'])
assert sha(bind(release['root_gate_path']))==release['root_gate_sha256']==ready['source_theory']['current_root_gate_sha256']
assert sha(bind('/home/sgusev/work/minlp-theory-speed-20261030/jc03-implementation-release.json'))==ready['source_theory']['release_receipt_sha256']
assert gate['root_report_gate']=='PASS' and gate['ready_for_code']
# Inspect exact recorded local activation/OFF checks without rerunning any solver.
local=[]
for n in ['nvs13','nvs18','st_iqpbk1']:
 r=js(L/f'final-e6e0e0e8/checks/activation-{n}-0.json')
 assert r['env']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0','DISCOPT_BOOK_CUTS':'1'}
 expected=next(x for x in ready['activation'] if x['name']==n)
 assert r['outcome']==expected['outcome'] and r.get('source_point_check')==expected['source_point_check']
 assert any(x.get('book_callback') for x in r['native'])
 assert sum(len(call['rows']) for book in r['book'] for call in book['calls'])==8
 local.append({'name':n,'input_sha256':r['input_sha256'],'exact_options':r['env'],'settings':r['solve_kwargs'],'outcome':r['outcome'],'exported_native_rows':expected['exported_native_rows'],'source_point_check':r.get('source_point_check'),'scope':'recorded pre-run local qualification only'})
off=[]
for n in ['nvs13','nvs03','nvs04','gear']:
 tuples=[]
 for a in ['baseline','candidate-off']:
  for k in [0,1]:
   r=js(L/f'final-e6e0e0e8/checks/{a}-{n}-{k}.json');v=r['outcome'];tuples.append([v[f] for f in ['status','objective','bound','node_count']])
   assert r['wall_budget_check_s']<600 and r['solve_kwargs']=={'time_limit':600,'threads':1,'deterministic':True,'max_nodes':1}
 assert all(t==tuples[0] for t in tuples)
 off.append({'instance':n,'four_observations':tuples,'identical':True})
raw=[json.loads(x) for x in bind(B/'download/bench-40995788260/results.jsonl').decode().splitlines()];by={(r['name'],r['arm']):r for r in raw}
refs={r['name']:r for r in csv.DictReader(io.StringIO(bind('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').decode()),delimiter=';')}
rows=list(csv.DictReader(io.StringIO(bind(C/'instances.csv').decode(),newline='')))
def num(v):
 try:x=float(v)
 except (ValueError,TypeError):return None
 return x if math.isfinite(x) else None
def change(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 t=1e-6+1e-4*max(1,abs(b));return 1 if c<b-t else -1 if c>b+t else 0
allquality=[]
for row in rows:
 n=row['instance'];sgn=-1 if refs[n]['objsense']=='max' else 1
 r={'instance':n,'base_class':row['base_class'],'cand_class':row['cand_class'],'objective_sense':refs[n]['objsense']}
 for a in ['base','cand']:
  for k in ['objective','bound']:r[a+'_'+k]=by[n,a][k]
 x=lambda a,k:None if num(r[a+'_'+k]) is None else sgn*num(r[a+'_'+k])
 r['incumbent_change']=change(x('base','objective'),x('cand','objective'))
 r['bound_change']=change(None if x('base','bound') is None else -x('base','bound'),None if x('cand','bound') is None else -x('cand','bound'))
 allquality.append(r)
save('all-quality-changes.json',allquality)
quality=json.loads((O/'paired-limit-quality.json').read_text());adverse=[q for q in quality if q['incumbent_change']<0 or q['bound_change']<0]
save('all-adverse-quality-rows.json',adverse)
save('local-evidence-checks.json',{'activation':local,'off':off})
compact={k:{f:v for f,v in m.items() if f not in ['large_slowdowns','wrong']} for k,m in i.items() if k in ['full','primary_affected','prospective_raw_leads','historical_noise_full','historical_noise_raw_leads']}
compact.update({'raw_precision_sgm':i['raw_summary_recomputed']['sgm'],'raw_precision_sgm_ratio':i['raw_sgm_ratio'],'paired_limits':i['raw_summary_recomputed']['limits'],'adverse_paired_limit_union':len(adverse),'all_class_adverse_quality_union':sum(x['incumbent_change']<0 or x['bound_change']<0 for x in allquality)})
save('metrics.json',compact)
save('input-hashes.json',hashes)
# Final read-only integrity check of every bound filesystem input.
changed=[]
for p,v in hashes.items():
 if not p.startswith('git:') and sha(Path(p).read_bytes())!=v['sha256']:changed.append(p)
assert not changed,changed
receipt={'reviewer':{'identity':'independent DATA reviewer A; user-assigned review sub-agent','runtime_model':'gpt-6.1-sol','reasoning_effort':'ultra','provider':'OpenAI','independent_of_author_and_DATA_B':True,'no_subagents':True,'no_parallel_DATA_or_cost_research_consulted':True},'run':40995788260,'baseline':ready['exact_base'],'candidate':ready['exact_head'],'option':'DISCOPT_BOOK_CUTS=1','report_checkpoint':subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip(),'hash_algorithm':'SHA256','inputs':hashes,'script_hashes':{p.name:sha(p.read_bytes()) for p in O.glob('*.py')},'input_revalidation':'All scientific inputs and tool source unchanged after computation. One concurrent documentation append is recorded in concurrent-documentation-change.json; initial bytes retained by Git and local copy, current appendix read and hashed. Immutable Git blobs read with git show; solver working-tree sources never used.','current_base':{'origin':'40616068911','measured_naive_host_time':'2026-10-28T00:26:20.770985','cache_key_hash16':i['cache_key_hash16'],'raw_records_1609_identical':True,'exact_base_line_bytes_sha256':'e7573d9c05b4234063be427533faaf571373a110834f2e935c956a7979ac3f31','exact_base_line_bytes':529730,'canonical_base_columns_1609_identical':True,'server_cache_files_read':False},'build_identity_limitations':[c['recipe_reconstruction_limitation'],'Local qualification binaries were rehashed; server executable, dependency lock, work/out.txt logs and original feasibility points are not supplied by the benchmark artifact. Metadata/source/cache identity is not a binary attestation.'],'qualification_hashes_verified':True,'local_evidence_rechecked_without_execution':True,'published_discopt_files_byte_identical':len(c['published_discopt_packet_checks']),'preservation':c['preservation'],'scope':'DATA and relevant source/methodology audit; not a new entire production-source or mathematical-proof review.'}
save('source-receipt.json',receipt)
report='''PASS for the recorded DATA; recommend OFF for candidate e6e0e0e8. This is an independent review recommendation. Root owns the accepted judgment and publication; no accepted decision is recorded by this review.

I acted as independent DATA reviewer A (OpenAI gpt-6.1-sol, ultra), not an author or reviewer B. I read the complete assigned brief, applicable PROTOCOL.md/preflight, measured harness and worker, calculator, relevant full Discopt report/methodology sections, theory contracts, declaration scanner/census, exact-source admission/callback changes and qualification seals. I derived metrics from raw records and CSV before reading the coordinator's generated analyses. I did not consult parallel DATA review B or cost/strength research, start subagents, run solvers/builds/tests, or mutate repositories, workflows, PRs or shared reports. Every write is inside data-review-a. This is not a fresh whole-production-source review or a new proof review.

The recommendation binds frozen BASE 8740242d1688072bd9b444cc106a5b2370ccad86, candidate e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c, exact option DISCOPT_BOOK_CUTS=1 and run 40995788260. The branch default remains OFF. The following evidence supports documenting this negative result; it does not authorize ON, merge, a default change or another benchmark.

Inputs, identities and independent derivation

All five download hashes and lengths match artifact-intake.json. The four canonical files match downloads byte-for-byte. There are 1609 distinct official full-set names, exactly one raw observation per arm/name (3218 total), and exactly one CSV row/name. All raw CPU fields are null. Every available completed worker record identifies DISCOPT_MILP_CONCURRENT_CROSS=0 and version 0.9.1.dev0. Pinned instancedata.csv and minlplib_nl.zip hashes match measured-harness data/minlplib.sha256. Every census input hash/size matches both the local NL file and its entry in that pinned archive; every refusal/name is retained.

The actual run uses harness 255831890a6a446257916e8f9e2df039976a9456, recipe ef1da1dff85c, full1609, nominal 60 s, 24 workers, automatic placement, memory metadata 16000 MB, empty BASE options and shift 1 s. The 16000 MB argument is a SCIP settings limit in this measured harness; Discopt's worker does not enforce it as a per-process memory cap. Do not infer a measured/enforced Discopt memory ceiling or memory-use result.

BASE was not newly solved: metadata points to run40616068911, measured 2026-10-28T00:26:20.770985. This is a naive host run.finished timestamp, not a UTC stamp or a per-arm finish time. That original run has no reuse descriptor and the same source, options, names and execution/cache profile. Its 1609 raw BASE records match exactly, including serialized field order/values/times; every canonical BASE/reference column matches. Both origin and historical-noise canonical four-file records match immutable report Git objects at 629bc42. The measured cache-key contract gives c53ce68dc2e17b39. I did not read server cache files; exact retained origin records and the pinned fresh-write/reuse contract establish the available cache identity.

The candidate's six changed source blobs match ready.json using immutable Git objects, not either author's checkout. Qualification, build, tests, activation, OFF, two final whole-source review seals, release gate, theory, declaration and remote-publication receipts match their hashes. Recorded local baseline/candidate extensions and build log were rehashed. All 70 selected published Discopt qualification files equal their originals. All 476 pre-existing dirty report files still match the preservation manifest; none was altered.

Recipe limitation: the artifact records results recipe ef1da1dff85c and build suffix179b1dd7ed97, but does not contain the server resolved conda lock or executable. The available local highs-node-lp facility lock hashes to6acc8c40c45240b6dced5063b86ed16d5d355857d8ade9d6ce818f9da0954480 and yields build6789f1d3329a/current-results364e5eab6383/historical-resultsd9fd51679d8a. Those do not reproduce the server recipe IDs. This unrelated local lock cannot authenticate the server package installation. Source recipe inputs, measured metadata and raw/cache identities pass; independent attestation of server binaries/dependency installation remains unavailable. I do not treat this as proof of a server mismatch.

I independently implemented the classification/tolerance/gap/paired-sense rules and checked each against measured bench.py. Every raw status, class, objective, bound, node count, reference value, rounded time and rounded limit gap matches CSV. There were 29026 explicit assertions in independent_audit.py. Raw summary and all necessary metrics recompute. Calling only the pinned reporting function on review-local copies reproduces instances.csv, summary.json and report.md byte-for-byte. This calls no solver. After freezing independent-metrics.json, I ran the existing analyze_run.py in this directory with the authorized historical-noise flag. Both full and source-lead analysis JSONs equal root outputs exactly; generated TeX agrees apart from intentional label identifiers. No scientific output discrepancy was found. Initial audit-script comparisons differed only because absolute versus relative path strings and duplicate full-affected display rows differed; using root's actual invocation shape resolved those formatting comparisons.

Outcome and timing

Finished includes solved and unverified. The primary declared affected cohort is all1609, identical to full. The separate41-name prospective raw-source subset is supporting evidence only.

| View | Finished BASE/CAND | All-instance SGM BASE/CAND (s) | Ratio | Both finished | Both-finished SGM BASE/CAND (s) | Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Full and primary affected |609/607|21.998782874/22.452833207|1.020639793|607|3.595494434/3.840782796|1.068221038|
| Prospective raw-source leads |11/11|28.955803091/30.155437995|1.041429861|11|3.306910759/3.985705936|1.205265647|
| Historical self, full |605/605|23.281522658/23.287540356|1.000258475|605|4.264835274/4.268306071|1.000813817|
| Historical self, same41 leads |11/11|29.982043697/29.981765365|0.999990717|11|3.883064937/3.882901432|0.999957893|

CSV protocol SGM is exp(mean(log(1+t)))-1; t is recorded wall time for solved/unverified and exactly60 for all other classes. Finished times are not clamped at60: a solved67.31 s observation remains67.31. The downloaded summary instead uses full raw precision: 21.998417416 ->22.447002410, ratio RAW_RATIO. The CSV/raw difference is expected from rounding and does not reverse advice. No canonical metadata/means were replaced.

Classes are solved608/606, unverified1/1, limit1000/1002, wrong0/0 and error0/0. There are no gains, two losses, net-2. Both losses are borderline because the BASE finish is after55 s; clear gains/losses are0/0, borderline gains/losses0/2. They still remain losses and enter protocol totals. There are no strict >2x and >5 s slowdowns in any class, using exact serialized decimal comparisons; the raw-precision screen also finds none.

Historical40441271447 is the unchanged solver baseline with empty options but48 workers pinned to CPUs0..47 and recipe c83b22f43a69, under harness172fd5139b7ad508a3a459cbb5027ff51644623a. Solver, set, names, limit, memory metadata, host and shift invariants match. Comparing immutable recipe sources shows only a worker comment changes the recipe; placement/concurrency/cache-key changes are explicit execution-profile differences. Historical noise is approved context, not24-auto variability, a significance test, proof of cache identity or an AB5/SCIP bridge. This review validates its preserved metadata/CSV and source identity; it does not reconstruct absent historical raw observations.

Every completion loss

| Instance | Classes/status BASE ->CAND | Wall BASE ->CAND (s) | Objective BASE/CAND | Bound BASE ->CAND | Nodes BASE ->CAND |
|---|---|---:|---:|---|---:|
|cvxnonsep_psig20|solved/optimal ->limit/feasible|59.692842439 ->60.451950064|93.81138766483132 /same|93.80286726923613 ->missing|4795 ->4154|
|squfl020-150|solved/optimal ->limit/feasible|67.309728666 ->70.218551999|557.848649973387 /same|557.8486499791696 ->556.6237360411287|13 ->13|

cvxnonsep_psig20 preserves the reference-consistent incumbent but returns no bound. Raw loading is0.001652429 ->0.001579750 s; model.solve is59.376235574 ->60.097649960 s. The raw structural scan has20 originals and one quadratic-form decline, with no raw star centers. That syntactic result does not establish native nonactivation after reformulation. The observation supports a near-budget proof loss; it does not identify a changed algorithm path, book cost or server-load cause.

squfl020-150 preserves the same incumbent, loses the proof and returns final gap0.002196. Loading is0.116832300 ->0.123154713 s; model.solve66.805648610 ->69.647631336 s, both beyond nominal60 s. The raw source has3020 originals and a size refusal, outside the prospective scanner/production original-count cap before any presolve. This does not prove the final native spec's size or nonactivation. Same13 reported whole-solve nodes does not establish same LP work. This is an existing time-budget/route risk exposed in both arms, with a new observed completion loss; its specific cause remains unknown. Neither loss is waived as noise. Both are unexplained for the ON gate.

Correctness and quality limits

There are no wrong/error flags in either arm, so the requirement to investigate every such row has an empty set here. No new solver-attributed wrong result was identified from retained evidence. The classifier checks only reference-consistent scalar values, at tolerance1e-6+1e-4*max(1,abs(reference)); it does not validate original feasibility, exact optimality or gap certificates. A within-tolerance optimum may retain a nonzero bound gap. Original server points, certificates and full solver logs were not captured. Finite local point checks do not verify all server incumbents. Known reference/tolerance limitations remain applicable; no global solver-correctness conclusion follows.

ball_mk4_15 is the one unverified finish in each arm: status infeasible, no objective/bound, finite reference dual58.828859 but no finite primal and no infinite infeasibility reference. It counts finished by protocol and remains unverified. Its unchanged inherited status is not a newly verified infeasibility result.

On the1000 both-limit rows,958 have a finite reference feasible value. Incumbents exist on564 BASE and560 candidate rows. Final mean gaps0.818636319230 ->0.819786735998; primal distances to reference0.463626681501 ->0.467706399713; dual distances0.701075650840 ->0.703285529571. Missing values or opposite signs count as gap1; within tolerance counts0. Primal/dual values are distances, not oriented shortfalls, and are not comparable feasibility certificates. Comparisons use each source's objective sense and the baseline-value tolerance.

Incumbents: better6, worse31, same529, both missing434. Bounds: better13, worse174, same553, both missing260. The adverse union contains199 rows; all are listed below with exact raw scalars retained in paired-limit-quality.json and all-adverse-quality-rows.json. Their causes remain unresolved: final quality differs, but cached versus later timed executions and absent activation/iteration logs prevent attribution to this method. Aggregate improvements do not excuse these rows.

Six incumbent presences are lost: deb7, faclay30h, kan_r3_h1_n4, p_ball_30b_10p_2d_m, product and qap. Two are gained: autocorr_bern30-30 and watertreatnd_flow. Seven bound presences are lost: autocorr_bern35-26, autocorr_bern35-35fix, gabriel09, nd_netgen-2000-2-5-a-a-ns_7, nd_netgen-2000-3-4-b-a-ns_7, syn40m04hfsg and transswitch0118r; two gained: autocorr_bern30-30 and rsyn0810m04m. Full-arm missing incumbents are443/447; missing bounds269/275. all-quality-changes.json also screens every class: the only two extra adverse rows beyond comparison tolerance are the two proof losses (201 adverse rows across all classes). It also retains smaller raw bound changes such as nvs18's within-tolerance drift. The1000-row comparison does not include the proof losses.

Costs, kills and uncapped observations

Actual summed wall is66528.299373605 ->66836.997245406 s (+308.697871801). This is sum of per-instance elapsed times, not workflow elapsed time or CPU time. On1606 rows with both timing breakdowns, loading adds18.115875146 s, solver time305.174062055 s and wall-minus-load-minus-solve residual46.374278212 s. Different field availability means these partial sums must not be added to explain the1609-row total. On607 common finishes, wall adds274.279262741 s: loading0.334440986, solver time258.975750495, residual14.969071260. There are586 slower common finishes and595 larger model.solve times. These are descriptive observations across different measurement windows. Loading occurs before solve and the new callback, and the broad loading/residual changes show why the full wall regression cannot all be labeled book pricing overhead. They do not prove that server load caused the regression either.

There are970/973 wall times above60 s and967/970 recorded solver times above60 s. Wall maxima are126.032740978/124.454474630 s. The harness watchdog target is120 s (1.5*60+30), not an exact returned wall bound; waiting, process-group kill and reaping can extend elapsed time. All four kills per arm have rc=-9 and are classified limit, including records that retained time_limit status. There are no nonzero-return-code records outside those kills and no error-class records. Candidate kan_peaks_h1_n2_g24 returns status unknown at61.303212257 s, no incumbent, bound-5.195664996854569 and7 nodes; the measured classifier retains it as limit, not error. It supplies no proof of successful completion. The three missing timing records in BASE and two in CAND must not be assigned zero costs.

| Killed instance | BASE wall/status | CAND wall/status |
|---|---|---|
|acopf_caseactivsg70k_qcqp|120.264910818/time_limit|120.264890384/time_limit|
|watercontamination0202|126.032740978/no status|124.454474630/no status|
|watercontamination0303|124.708884349/no status|123.844780583/no status|
|autocorr_bern30-30|120.028160894/no status|completed limit; not killed|
|parabol_p|completed limit; not killed|120.047193859/time_limit|

The three common kills are inherited observations, not new candidate failures. Candidate-only parabol_p kill is an adverse process risk even though both arms are limit; its BASE wall116.573220821, solver114.310058063 become120.047193859 and118.507324629. BASE-only autocorr_bern30-30 kill disappears: candidate wall61.504187396, finite incumbent and bound. Hard-kill output tails retain large/infinite-bound warnings and, on autocorr_bern30-30 BASE, a dense-McCormick-size refusal/fallback message. These inherited route messages are not book activation logs or evidence the new method fixes them.

Largest positive uncapped wall deltas are ghg_3veh+18.135051541 s (63.798730617 ->81.933782158), emfl050_3_3+13.636118450 (71.710644451 ->85.346762901) and powerflow0118r+9.868166589 (98.649616701 ->108.517783290). All are both-limit and below the strict2x criterion; none is hidden by the lack of large-slowdown flags. Raw timing files retain every overrun and all1345 positive wall deltas, with every paired load/solver/node/residual value in all-paired-timings.csv. Under a fixed time budget, fewer final nodes can mean less work completed; full nodes falling by159672 cannot establish a search saving. The inherited convex-cut pivot/OBBT diagnostic counters are also not exact cost measurements.

Prospective source evidence and activation

The ready packet and published pre-run dispatch receipt bind the declaration before outcomes. Primary affected.txt retains all1609 names/hashdb359b6e...; raw-source-leads.txt retains41/hashdfe2337c... . Censusd9ec3279... retains every source hash and official name,809 size-limit refusals plus115 byte-limit refusals (924 total),685 scanned and zero scan errors. Scan limits are1 MB,100 originals,1000 constraints,100000 expression nodes and50000 quadratic terms/row. Refusal, quadratic decline or no raw centers is not a mathematical absence proof or server nonactivation test. The41 leads do not replace the primary declaration, and no outcome-selected subset is used.

Static source inspection confirms the owning callback is constructed after final native root/cutoff-box selection, executes once after existing root cuts and retains rows only in that native solve. Admission uses existing disjoint bare-square and unit/zero-offset bilinear descriptors; at most32 originals and1024 columns/descriptors, at least four square-bearing leaves, and an all-binary unit-box exclusion. Nine samples and three forms, caps256 repricings/eight rows/4096 bits/one soft discovery second may miss useful cuts; the time check is between bounded samples, not a hard one-second total operation or LP re-solve bound. Exact fixed-embedding repricing does not make discovery globally complete. Row construction/export/callback failure handling has valid-consequence safeguards according to the qualified contract; this DATA audit does not replace the two whole-source reviews.

Local exact-option checks show eight accepted rows on nvs13, nvs18 and st_iqpbk1 at deterministic one-native-node/nonbinding600 s settings, distinct from server settings. Local original points were checked when present; st_iqpbk1 had none. nvs13 cuts its previous root point after30 ordinary rounds but does not move the degenerate root objective. Native baseline closure is weaker than promised full PSD/RLT plus exact triples; this finite point cut does not isolate an irreducible four-leaf benefit. OFF repeated tuples match on four targets. These are preserved local qualification facts, not server activation/strength/timing proof.

Server raw records contain no book callback, exported-row or native-route logs. On these same three names, CSV nvs13 is1.47 ->1.82 s and23 ->19 nodes; nvs18 is2.07 ->2.62 s and49 ->41 nodes (bound-778.400000001 ->-778.441731885, both optimal/reference-consistent); st_iqpbk1 is0.97 ->1.67 s and9 ->11 nodes. All remain solved. None demonstrates a timing gain, and none proves activation or explains cost. raw-timing.json/comparison.json preserve their exact raw fields. No claim of server activation for any name, or full-set activation rate, is supported. Missing expected speed could reflect caps, weak/degenerate bound effects, limited carrier reach, cut/LP cost, inherited timed behavior or external variability; these remain hypotheses, not diagnoses.

Protocol verdict and recommended judgment

Numerical default: OFF. Net finishes=-2 is negative and full SGM1.020639793 exceeds1.01; neither ON numerical branch applies. Even setting both borderline flips aside leaves net0 with full1.020639793 and primary-affected1.020639793, and the supporting source subset1.041429861 supplies no2% gain. Both proof losses lack a causal explanation, independently blocking ON. No new solver-attributed wrong result is identified, but scalar classification is only the observed correctness screen.

Recommended judgment: OFF for this exact isolated source, with no override. Preserve the negative result, both borderline proof losses,199 adverse paired-limit rows, candidate-only kill, overruns, favorable changes and provenance/activation limitations. No result here establishes an intrinsic negative theorem about all book cuts, a generic source fix, a reason to withdraw the valid mathematics, or an automatic NOT-MERGED decision. Root may choose the final report disposition after both independent DATA reviews. An improved source needs a concrete diagnosis, two renewed whole-source reviews, fresh local qualification and its own decision evidence; this first loss alone does not justify another timing run.

Review artifacts and reproducibility

independent_audit.py performs the raw/canonical/reference/census/cache audit and freezes independent-metrics.json before generated-output comparison. compare_outputs.py replays only pinned report generation and runs the protocol calculator, recording exact commands and comparisons. finalize_review.py binds final qualification/local checks, preserves all quality observations and emits this review and receipt. These are offline data calculations; no solver or old mathematical suite is executed. source-receipt.json and input-hashes.json contain complete SHA256 paths/Git object identities, tool/declaration hashes and independent reviewer identity; review.json binds the recommendation to these artifacts. Pinned reproduction copies remain review-local. All scientific input/tool hashes were checked again at completion. A concurrent root append to report/tools/README.md was detected, read and recorded in concurrent-documentation-change.json, with the initial exact bytes retained under the629bc42 Git identity and in calculator-readme-at-review-start.md. The append describes extension admission and changes no calculator or measurement input. It is not approved as extension code by this DATA review.

Every adverse paired-limit quality row (values below are in minimization sense)

In the following table, absent is missing, incumbent worse means the candidate is larger or loses a value beyond tolerance, and bound worse means its lower bound is smaller or missing. Both flags can occur on the same row. This table is the complete199-row union, including gains in the other component. Specific causal attribution is unknown for each row; no unsupported explanation is substituted for the retained observation.

| Instance | Incumbent BASE ->CAND | Bound BASE ->CAND | Adverse component |
|---|---|---|---|
'''.replace('RAW_RATIO',f"{i['raw_sgm_ratio']:.12f}")
def fmt(v):return 'absent' if v is None else repr(v)
for q in adverse:
 flags=', '.join(k for k in ['incumbent','bound'] if q[k+'_change']<0)
 report+=f"|{q['instance']}|{fmt(q['base_objective_min'])} ->{fmt(q['cand_objective_min'])}|{fmt(q['base_bound_min'])} ->{fmt(q['cand_bound_min'])}|{flags}|\n"
# Keep prose legible while preserving exact identifiers and table numbers.
for before,after in {
 'all1609':'all 1609','full1609':'full 1609','Full1609':'Full 1609','separate41':'separate 41','same41':'same 41','complete199':'complete 199','complete1609':'complete 1609',
 'run40616068911':'run 40616068911','run40995788260':'run 40995788260','Historical40441271447':'Historical run 40441271447','report Git objects at 629bc42':'report Git objects at 629bc42',
 'on564':'on 564','on564 BASE':'on 564 BASE','on1000':'on 1000','the1000':'the 1000','the41':'the 41','the1609':'the 1609','the629bc42':'the 629bc42','On1606':'On 1606','On607':'On 607','on607':'on 607',
 'source has3020':'source has 3020','has20':'has 20','same13':'same 13','after55':'after 55','after30':'after 30','before55':'before 55',
 'limit1000':'limit 1000','solved608':'solved 608','unverified1':'unverified 1','wrong0':'wrong 0','error0':'error 0',
 'full SGM1.020639793':'full SGM 1.020639793','leaves net0':'leaves net 0','incumbents are443':'incumbents are 443','missing bounds269':'missing bounds 269',
 'There are970':'There are 970','and967':'and 967','All four':'All four','All70':'All 70','all1345':'all 1345','by159672':'by 159672',
 'at61.303212257':'at 61.303212257','candidate wall61.504187396':'candidate wall 61.504187396','BASE wall116.573220821':'BASE wall 116.573220821','solver114.310058063':'solver 114.310058063',
 'discovery1':'discovery 1','script55':'script 55','workflow elapsed':'workflow elapsed','on nvs13':'on nvs13',
 'hashdb359b6e':'hash db359b6e','hashdfe2337c':'hash dfe2337c','Censusd9ec3279':'Census d9ec3279',
 'with924':'with 924','name/hash':'name/hash','retains41':'retains 41','retains all1609':'retains all 1609','therefore256':'therefore 256',
}.items():report=report.replace(before,after)
(O/'review.md').write_text(report)
review={'verdict':'PASS','scope':'Recorded DATA acceptance only; recommendation for root, not accepted decision','reviewer':receipt['reviewer'],'run':40995788260,'source':{'base':ready['exact_base'],'candidate':ready['exact_head'],'cand_opts':'DISCOPT_BOOK_CUTS=1','default':'OFF','harness':'255831890a6a446257916e8f9e2df039976a9456'},'numerical_default':'OFF','recommended_judgment':'OFF','override':False,'accepted_decision_recorded':False,'reason':'Net finishes -2; full CSV SGM ratio1.020639793346156 >1.01; neither ON rule applies; two causally unexplained borderline proof losses also block ON. Source-lead subset also regresses.','correctness_observed':{'wrong_base':0,'wrong_cand':0,'error_base':0,'error_cand':0,'new_solver_attributed_wrong_identified':False,'global_correctness_established':False,'server_point_feasibility_available':False},'metrics':compact,'completion_losses':js(O/'adverse-rows.json'),'strict_large_slowdowns':[],'adverse_paired_limit_quality_rows':adverse,'adverse_rows_causes':'Unknown; no per-name server activation or inner timing logs; do not infer load or method causality from cached-versus-later arms.','limitations':['Unverified infeasibility ball_mk4_15 counts finished but remains unverified.','Reference/tolerance classification does not verify original feasibility, exact optimality or certificates.','Historical48-pinned noise is contextual, not24-auto variability.','Full1609 primary declaration;41 prospective syntactic leads are not actual native activation.','Pre-run local activation does not establish server activation.','Server dependency lock/executables/cache files/full logs absent; available unrelated local lock does not reproduce metadata recipes.','Nominal16000MB memory metadata is not enforced by the Discopt worker as a memory cap.','Both arms overrun nominal60s and incur watchdog kills; uncapped wall/process costs retained.','Inherited whole-solve nodes and imperfect convex-cut diagnostic counters cannot establish pure method-work savings.'],'discrepancies':{'scientific_output_discrepancies':[],'concurrent_documentation_change':change_note,'corrected_interpretations':['Use rounded CSV protocol means separately from raw-precision summary means.','Treat both post55s flips as borderline losses, without deleting losses.','Do not replace primary cohort by41 leads or claim server activation.','Do not equate local dependency lock with the absent server lock.','Do not interpret memory_mb metadata as an enforced Discopt process cap.']},'preservation':c['preservation'],'commands':{'independent':'python3 -B '+str(O/'independent_audit.py'),'comparison':'python3 -B '+str(O/'compare_outputs.py'),'finalization':'python3 -B '+str(O/'finalize_review.py'),'calculator_full':c['full']['commands'],'calculator_raw_leads':c['raw-leads']['commands']},'artifacts_sha256':{p.name:sha(p.read_bytes()) for p in O.iterdir() if p.is_file() and p.name not in ['review.json','review-receipt.json']}}
save('review.json',review)
finalreceipt={'recommendation':'OFF','DATA_verdict':'PASS','accepted_decision':False,'baseline':ready['exact_base'],'candidate':ready['exact_head'],'workflow_run':40995788260,'bound_files':{p.name:sha(p.read_bytes()) for p in O.iterdir() if p.is_file() and p.name!='review-receipt.json'}}
save('review-receipt.json',finalreceipt)
print(json.dumps({'verdict':review['verdict'],'recommendation':review['recommended_judgment'],'review_md_sha256':sha((O/'review.md').read_bytes()),'review_json_sha256':sha((O/'review.json').read_bytes()),'quality_adverse_rows':len(adverse),'all_class_adverse_quality_union':compact['all_class_adverse_quality_union'],'local_activation_checks':len(local),'OFF_instances':len(off),'input_hashes':len(hashes),'review_receipt_sha256':sha((O/'review-receipt.json').read_bytes())},indent=2))
