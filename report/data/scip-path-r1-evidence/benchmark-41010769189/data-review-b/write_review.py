from pathlib import Path
import json,csv,hashlib,datetime,subprocess
from fractions import Fraction

O=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-theory-speed-20261030')
read=lambda n:json.loads((O/n).read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
write=lambda n,d:(O/n).write_text(json.dumps(d,indent=2)+'\n')
m=read('metrics.json');q=read('quality-summary.json');ad=read('adverse-summary.json');tm=read('timing.json');can=read('canary-investigation.json');loss=read('losses.json')
raw={(r['name'],r['arm']):r for r in map(json.loads,(O/'inputs/current/results.jsonl').read_text().splitlines())}
selfraw={(r['name'],r['arm']):r for r in map(json.loads,(O/'inputs/remote-self/results.jsonl').read_text().splitlines())}
rows=list(csv.DictReader((O/'inputs/current/instances.csv').open()))
assert not [r for r in rows if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
for n in ('base','cand'):assert sum(bool(r['killed']) for (name,a),r in raw.items() if a==n)==read('inputs/current/summary.json')['killed'][['base','cand'].index(n)]
noise_kills={a:[n for n,aa in selfraw if aa==a and selfraw[n,a]['killed']] for a in ('base','cand')}
feature_kills={a:[n for n,aa in raw if aa==a and raw[n,a]['killed']] for a in ('base','cand')}
union=sorted(set(sum(noise_kills.values(),[])+sum(feature_kills.values(),[])))
write('noise-process-comparison.json',{'own_self_kills':noise_kills,'feature_run_kills':feature_kills,'all_corresponding_rows':{n:{'self':{a:selfraw[n,a] for a in ('base','cand')},'feature':{a:raw[n,a] for a in ('base','cand')}} for n in union},'interpretation':'Same-profile self is contextual variation, not a waiver or causal counterfactual.'})
handoff=C/'handoffs/scip-path-data-41010769189.md'
(O/'inputs/review-brief.md').write_bytes(handoff.read_bytes())
metricsrows=[]
for key,label in [('full_csv','Full / CSV'),('affected_csv','Declared295 / CSV'),('full_raw','Full / raw'),('affected_raw','Declared295 / raw'),('self_full_csv','Own self full / CSV'),('self_affected_csv','Own self295 / CSV')]:
    v=m[key];metricsrows.append(f"| {label} | {v['finished']['base']} / {v['finished']['cand']} | {v['sgm'][0]:.12f} / {v['sgm'][1]:.12f} | {v['sgm_ratio']:.12f} | {v['both_finished']} | {v['both_finished_sgm_ratio']:.12f} |")
lossrows=[]
for r in loss:
    b,c=r['base'],r['cand'];lossrows.append(f"| {r['name']} | {r['in_prospective']} | {'borderline' if r['borderline'] else 'clear'} | {b['wall']:.9f} / {c['wall']:.9f} | {b['nodes']} / {c['nodes']} | {b['bound']} / {c['bound']} |")
wrongrows=[]
for n,item in can.items():
    if item['kind']=='wrong':
        s=item['unchanged_nonclock_signature'];ref=item['reference'];wrongrows.append(f"| {n} | {s['objective']} | {s['nodes']} | {ref['primalbound']} | {ref['dualbound']} | {item['actual_arms']['cand']['reason']} |")
errorrows=[]
for n,item in can.items():
    if item['kind']=='errors':
        s=item['unchanged_nonclock_signature'];reason='unsupported tanh reader' if n.startswith('ann_') else 'unsupported vararg reader' if n=='fuzzy' else 'LPERROR −6; unresolved numerical cause'
        errorrows.append(f"| {n} | {s['rc']} | {s['objective']} | {s['bound']} | {reason} |")
limitrows=[]
for label,k in [('Full','full'),('Declared295','affected')]:
    x=q[k];limitrows.append(f"| {label} | {x['instances']} | {x['with_reference']} | {x['incumbents']} | {x['incumbent_change']} | {x['bound_change']} |")
identity={'solver':'scip','feature':'scip-quadratic-path-cuts','candidate':'9db9517c01fca08d866fc548565f6a3dfd37fe5e','baseline':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','run':'41010769189','candidate_options':{'separating/pathcuts/enabled':'TRUE'},'pr':'https://github.com/sergey-gusev94/scip-dev/pull/31'}
evidence={n:{'path':str(R/'report/data/scip-quadratic-path-cuts/41010769189'/n),'sha256':sha(O/'inputs/current'/n)} for n in ('run.json','summary.json','instances.csv','report.md','results.jsonl')}
limits=['One candidate observation against cached BASE; same-profile self is not between-run uncertainty or a causal counterfactual','No server callback/row/route logs, original solution points, full ordinary stdout, executable hash, dependency lock or measured RSS in artifact','Local four-target applied rows and prospective syntax do not prove server activation; original census is nonexhaustive','Four inherited wrong flags and seven errors remain classified, with prior source/reference/tolerance explanations and unresolved LP errors; no global correctness proof','Finished graphpart candidate over60s remains uncapped; unfinished all charged60, hiding actual overrun/kill work','SCIP16000MB is an internal parameter, not independently verified actual memory or OS cap','Scalar-reference classification and gap-distance summaries are not original feasibility or proof-gap certificates','Frozen old SCIPa767 and Discopt results are not imported as current SCIP evidence']
decision={'numerical_default':'OFF','recommended_judgment':'OFF','override':False,'actual_root_acceptance':False,'net_finished':m['full_csv']['net_finished'],'full_csv_sgm_ratio':m['full_csv']['sgm_ratio'],'declared295_csv_sgm_ratio':m['affected_csv']['sgm_ratio'],'correctness_gate_scope':'No newly introduced wrong/error identity or changed inherited canary result; prior flags are retained, not independently exonerated','loss_gate_for_ON':'FAIL: all six completion-loss causes unresolved','reason':'Zero finish gains, six losses including four clear, negative declared net and ratios above ON limits. No evidence supports overriding numerical OFF.'}
review={'schema':1,'reviewer_id':'/root/scip_path_data_b','model':'gpt-6.1-sol','reasoning_effort':'ultra','model_metadata_basis':'Inherited native orchestration/runtime, no independent deployment introspection','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verdict':'PASS','verdict_scope':'Recorded DATA integrity, independent recomputation, identity/cache/reference/process/source-cohort authentication and qualified negative recommendation. Not root acceptance, production approval or global correctness.','independence':{'author_of_solver_or_data':False,'parallel_DATA_reviewer_consulted':False,'children':0},'identity':identity,'report_checkpoint':'a0234554e6d7906b4a3f6e89085dc95883e3253a','canonical_evidence':evidence,'actual_run':read('inputs/current/run.json'),'remote_profile':read('remote-profile-checks.json'),'source_authentication':{'input_inventory_sha256':sha(O/'source-inventory.json'),'qualification_authentication_sha256':sha(O/'qualification-authentication.json'),'qualification_ready_sha256':sha(O/'inputs/qualification/ready.json'),'whole_source_qualification_scope':'Antecedents authenticated; DATA role is not a fresh whole-production audit'},'independent_metrics':m,'quality':{k:{a:b for a,b in x.items() if not a.endswith('_names')} for k,x in q.items()},'adverse':ad,'completion_losses':loss,'large_slowdowns':[],'wrong':can,'process':{'feature_kills':feature_kills,'own_self_kills':noise_kills,'timing':tm,'full_corresponding_rows':'noise-process-comparison.json'},'decision':decision,'tool_verification':read('tool-verification.json'),'unresolved_causes':['All six completion losses','All360 directional adverse full paired-limit names and additional distance disclosures','Candidate-only25k kill against cachedBASE and full process overrun risks','Aggregate/subgroup and individual timing differences; no causal activation or cost attribution'],'discrepancies':[],'corrected_interpretations':['Own independent scalar reporting agrees exactly; expected raw versus roundedCSV differences are preserved','Same-profile selfCAND sixthkill is70k while current candidate additionalkill is25k; no self waiver','Initial optional source retrieval guessed nonexistent run_data.py; analyzer is standalone and captured fullcorrect source. Earlier shell searches used main cwd for reportdata then corrected to reportworktree. No input or numerical discrepancy.'],'limitations':limits,'writes_confined_to':str(O),'prohibited_actions_performed':False,'root_authority':'ROOT alone accepts and integrates; no merge/default/dispatch authority'}
write('review.json',review)
text=f'''**Independent SCIP path DATA review B — PASS for recorded evidence; recommend OFF.**

Reviewer `/root/scip_path_data_b`, GPT `gpt-6.1-sol`, ultra reasoning, inherited native orchestration metadata. I worked alone, started no children, and did not consult DATA reviewer A. This is a complete DATA integrity/calculation/source-profile/judgment review. It is not a fresh whole-production-code approval, original-point feasibility proof or actual root acceptance. All writes are confined here. No solver or native module was imported/run, no build, old mathematical/capture/checker suite, repository/index/PR/workflow mutation, dispatch, tag/default/baseline movement or merge occurred.

**Evidence and source identity.** Run [41010769189](https://github.com/sergey-gusev94/minlp-bench/actions/runs/41010769189) completed successfully at2026-10-30T06:31:24Z. I independently authenticated the workflow API, exact job inputs/log, source PR head/base and fresh artifact12959165914; all five inner files match both supplied download and canonical publication copies. The fresh own-self artifact12864305871 independently matches all four existing canonical self files and supplies its complete raw JSONL. ZIP hashes and exact identities are in [remote-artifact-verification.json](remote-artifact-verification.json).

Measured SCIP source is9db9517c01fca08d866fc548565f6a3dfd37fe5e, BASE is correctedAB5 ab5d7f0d7f94588f9112b5a2800e53da1a855bcf, sole feature option separating/pathcuts/enabled=TRUE, branchfeat/quadratic-path-cuts, [PR31](https://github.com/sergey-gusev94/scip-dev/pull/31) targeting baseline/corrected-20261028. The feature remains defaultOFF and unmerged. No historicala767 or Discopt source supplies current evidence. Seven immutable changed Git source files match the qualification manifest. All137 current qualification payloads,11 external bindings and both independent whole-source PASS receipts authenticate; those source reviews remain antecedents, not my new source-review votes. Native applied rows,24 deterministic OFF/default observations, limits and the unresolved Debug clock anomaly are preserved.

The actual profile is full1609/60s/24workers/automaticCPU placement/16000MB/shift1, emptyBASE options, nofreshBASE, hostdantzig.ecn.purdue.edu, harness255831890a6a446257916e8f9e2df039976a9456, resultsrecipeec76801e5129. ReusedBASE points to40779254550 with measured timestamp2026-10-28T20:51:00.895387. The own corrected self has exactly the same profile, recipe, baseline and harness; that timestamp equals its finished field. More strongly, every one of1609 currentBASE raw record objects equals the freshly downloaded selfBASE object exactly, including precise timing and output tails. Thus cache identity is established independently of self-noise timing. The remote executable/dependency lock is not supplied, so this does not attest each server binary.

The pinned reference CSV and NLZIP hashes match data/minlplib.sha256; all1609 local official NL bytes match the pinned ZIP and the declared census. Raw data contain3218 unique name/arm records, precisely one per official name per arm. I independently recomputed every raw classification/reason, scalar-reference string, status, objective, bound, node count, roundedwalltime and limitgap, and matched every CSV field. Fresh pinned reporting-code replay reproduces summary.json,instances.csv,report.md byte-for-byte. No original final solution vectors or full stdout can be reconstructed from these artifacts.

**Cohort and method.** The295 prospective names were declared at05:06:40Z, before the workflow and native pilot outcomes. I verified all1609 saved source-log hashes and independently parsed their original-reader states to recover exactly the declared criterion: at leastfour raw direct squares, or a mixed/nonbinary direct three-edge path with bounds ignored. The list is nonexhaustive prospective structure, not native activation, exact factory admission or all affected solves. Full1609 retains all side effects. Neither Discopt45 leads nor the four local activation names replace it. No server row/callback trace is available.

**Independent results.** Metrics were derived and saved before executing the report calculator or reading ROOT's analysis. Protocol score uses a1s shift and unfinished classes charged60s, with solved/unverified walls uncapped. CSV rounds walls to0.01s; raw means retain full precision. Do not overwrite either. My calculations agree with the official calculator and ROOT's numeric objects; raw summary agrees exactly. The calculator validates selected metadata but does not reauthenticate raw classes, source/cache, wrong/error attribution or paired-limit rows; those were checked independently here.

![Recorded full and declared outcomes](metrics.png)

| View / precision | Finished BASE / CAND | SGM seconds BASE / CAND | SGM ratio | Common finished | Common SGM ratio |
|---|---:|---|---:|---:|---:|
{chr(10).join(metricsrows)}

Full classes are solved798/792, unverified0/0, limit800/806, wrong4/4, error7/7. Declared295 has solved120/119, limit172/173, wrong3/3 and no unverified/errors. No completion gain exists. The own self has no completion flip. Full net−6 and declared net−1 are unfavorable independently of time ratios.

**Every completion loss.** There arefour clear andtwo borderline losses. The strict slowdown predicate CAND>2*BASE AND CAND−BASE>5s finds no name, using both exact-decimal CSV and full raw precision. That does not erase the six lost finishes. Allsix keep their BASE incumbent but lose the optimal finish/certificate; every cause remains unknown. The ordinary raw solver_time component, not model-process wall alone, rises to its reported limit. No missing server trace is replaced by a structural nonmatch claim.

| Lost instance | In295 | Class | BASE / CAND wall seconds | BASE / CAND nodes | BASE / CAND bound |
|---|---|---|---|---|---|
{chr(10).join(lossrows)}

blend480 andfo8 finish after55s inBASE and are borderline. cvxnonsep_pcon40, p_ball_30b_5p_3d_m, pedigree_ex485 andsqufl030-150persp are clear. Onlypedigree_ex485 is inside295. Declared membership is nonexhaustive, so outside membership cannot establish no activation. All incumbents match between arms to the supplied precision. Bounds weaken in objective sense, including the maximization blend480. Fewer nodes on these rows do not establish faster computation. The four local qualifier names all finish onserver, but no server activation can be authenticated; their raw rows are preserved in qualification-target-server-rows.json. No special selected-win subset is introduced.

**Wrong and error investigation.** Allfour wrong-class flags remain present in both arms; none is new. For each, exact status/objective/bound/nodes/return/kill tuple matches BOTH raw own-self arms individually. The accepted AB5 canary table at immutable report a023455 also confirms the identities and displayed values. The classification reasons are shown below; no flag is silently relabeled solved.

| Wrong-class case | Objective=bound botharms | Nodes botharms | Reference primal | Reference dual | Current reason |
|---|---:|---:|---:|---:|---|
{chr(10).join(wrongrows)}

The emfl saved primal lies below its saved dual; its reported bound exceeds the saved feasible reference by slightly more than the fixed tolerance. The otherthree reported values fall below the saved dual beyond tolerance. Existing accepted explanations involve reference or feasibility-tolerance mismatch and do not reconstruct original returned points. I do not independently prove those returned points or choose a new source attribution. The new source introduces no changed flagged canary result; inherited uncertainty remains. Correctness scope is no newly introduced wrong/error evidence, not solver-wide soundness.

Allseven errors also retain the same nonclock result tuple in both feature arms and both raw self arms. The actual14 retained output tails confirm the diagnostic categories:

| Error case | rc | Parsed incumbent | Parsed bound | Actual diagnostic |
|---|---:|---:|---:|---|
{chr(10).join(errorrows)}

The five reader failures may return0 while no native status/problem exists; they remain error, not successful solves. The two LP errors return255 with missing final status/nodes and inherited scalar progress values; their cause remains unresolved. Neither error count equality nor absence of new wrong flags proves global correctness. [canary-investigation.json](canary-investigation.json) contains every raw counterpart/reference/tolerance reason and [errors.json](errors.json) retains all tails.

**Every paired-limit adverse case.** Minimize objective sense before comparisons; use tolerance1e−6+1e−4*max(1,abs(BASE or reference)), finite/missing rules exactly as pinned harness. A lower minimization incumbent and higher minimization bound improve; a missing value is worse. The complete800 paired rows and all172 declared paired rows are preserved. Directional adverse union is360 full names and59 inside295. Separate strict increased gap-distance inventories contain368 and56; their union with directional names is383 and62. These are different disclosures, not contradictory counts. A better-than-reference incumbent can increase distance, and within-tolerance directional sameness can still change distance.

| View | Paired limits | Finite feasible refs | Incumbents BASE/CAND | Incumbent change | Bound change |
|---|---:|---:|---|---|---|
{chr(10).join(limitrows)}

Full mean final gap is0.646783187144/0.654513376026, primal-reference distance0.326066380144/0.333191883384, dual-reference distance0.510594467222/0.517613119513. Declared means are0.748185746796/0.757505683380,0.360338435946/0.375719607621,0.614456284647/0.621848546593. Final means use every pairedlimit; reference means use finite feasible references only. These distances are not proof gaps. All directional adverse values, favorable/unchanged/missing counterparts and increased-distance rows remain linked in paired-limit-rows.json,adverse-rows.md,gap-distance-rows.md. No causal explanation is asserted for any deterioration.

**Processes, memory and costs.** BASE hasfive hardkills, CANDsix, allreturn−9 with absent status/objective/bound/nodes/solver_time. Every original tail and both counterparts are in [process-rows.md](process-rows.md) and process.json. The shared five are saa_2,parabol_p,arki0018,radar-3000-10-a-8_lat_7,acopf_case13659pegase_qcqp. CAND additionally killsacopf_caseactivsg25k_qcqp at120.161525140s, where BASE already returnedtime_limit after118.159456667s with no incumbent/bound. This is adverse process evidence even without a finish flip. The own-self CAND's sixthkill isacopf_caseactivsg70k_qcqp, a different name; no self comparison waives the25k event or proves its cause. All original rows are preserved in noise-process-comparison.json.

The saa_2 warning rejects a stored initial candidate beforepresolving; it is not a published final feasible solution or infeasibility certificate. Symmetry/presolve tails for the other kills indicate where output stopped, not OOM, RSS or a feature cause. The watchdog targets120s, and wait/kill/reap can exceed that. SCMemory16000 is passed as SCIP's internal limits/memory parameter; no OSresident-memory cap or actual RSS is supplied. lp/threads andparallel/maxnthreads are1, distinct from24 simultaneous harness workers.

Recorded wall sums are54038.048018706/54846.076740172s, sums across concurrent processes rather than workflow elapsed orCPU. BASE has800 walls>60s; CAND807. CAND graphpart_3pm-0444-0444 finishes at60.160848722s (solver_time59.94s) and remainsuncapped inSGM; BASE finishes it at54.542224955s. All unfinished rows still score60, hiding their actual overruns. Solver_time exists for1597/1596 rows and sums53138.79/53793.90s. Recorded wall-minus-solver sums267.834801815/297.429337837s on those differing availability sets are descriptive, not a matched causal cost decomposition. Model read/startup, teardown, scheduling, parser precision and missing killed timing remain separate. No timing sweep or new solver run was performed.

**Decision.** The numerical default isOFF. Net−6 andfullCSVSGM1.034644198547 fail the ON conditions; declared net−1 andratio1.030460368562 do not rescue them. Allsix unexplained losses independently blockON. I recommendOFF withoutoverride, retaining this qualified negative measured result, all flags/adverse/process evidence and maintenance uncertainty. Root alone accepts and integrates it. No benchmark repeat is requested without a concrete source/cost diagnosis, fresh whole-source review and qualification. This review changes no default, baseline, branch or merge state.

**Reproduction and identity.** Run acquire.py, recompute.py andsupplement.py withpython−B from this directory; capture-time acquisition reads only the specified immutable/local inputs and writes here. Pinned reporting replay and calculator comparison are recorded in tool-verification.json. These are DATA programs, not solvers or a production parser. The initial optional source lookup guessed nonexistent run_data.py; analyze_run.py is standalone and its full correct bytes were captured. Initial reportdata searches used main'scwd then corrected to the reportworktree; those were retrieval mistakes, not numerical/input discrepancies. Full exact input/source/tool/declaration/reference/Git hashes are in source-inventory.json and qualification-authentication.json. receipt.json binds the final outputs without self-reference. All476 protectedfiles still match the original manifest. No original frozen packet was rewritten.
'''
(O/'review.md').write_text(text)
# Capture a complete final input index, including read-only remote/API and saved
# source objects, independently of the initial acquisition list.
inputs={str(p.relative_to(O)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted((O/'inputs').rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
write('final-input-index.json',{'files':inputs,'source_inventory_sha256':sha(O/'source-inventory.json'),'brief_source':str(handoff),'brief_sha256':sha(handoff),'bytecode_excluded':'Runtime .pyc is not source/data authority.'})
protected=read('inputs/preserved-worktree.json')['files']
for n,h in protected.items():assert sha(R/n)==h,n
write('final-preservation-check.json',{'files':len(protected),'all_hashes_match':True})
print('Readable and structured review written; PASS and OFF recommendation, root acceptance pending')
