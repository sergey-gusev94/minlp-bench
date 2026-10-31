"""Fresh stdlib-only output sealing and final data-only preservation readback."""
import datetime
import hashlib
import json
import os
import pathlib
import subprocess

B = pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
O = B/'discopt-affine-correction-dispatch-20261031/independent-source'
P = B/'upstream-fixes/discopt-certified-affine-r2'

def sha(p):
    h=hashlib.sha256()
    with pathlib.Path(p).open('rb') as f:
        for x in iter(lambda:f.read(1024*1024),b''): h.update(x)
    return h.hexdigest()

def write(name,data):
    with (O/name).open('x') as f:
        f.write(data if isinstance(data,str) else json.dumps(data,indent=2,sort_keys=True)+'\n')

a=json.loads((O/'audit-result-r3.json').read_bytes())
assert a['verdict']=='PASS'
same={p:sha(p)==h for p,h in a['input_hashes'].items()}
entry=json.loads((P/'entry-state.json').read_bytes())
rest=json.loads((P/'publication/restoration.json').read_bytes())
links={p:os.readlink(p)==target for p,target in entry['links'].items()}
extension={p:sha(pathlib.Path(p).resolve())==rest['extension_sha256'] for p in entry['links']}
old_ready=B/'upstream-fixes/discopt-certified-affine/ready.json'
old_ok=sha(old_ready)=='3aa5425bc9788fbd2826717f961d878964f746423a9d6a6c4cb67fbd85a163fa'
pres=json.loads((B/'preserved-worktree.json').read_bytes())
protected={n:sha(pathlib.Path(pres['root'])/n)==h for n,h in pres['files'].items()}
staged=subprocess.check_output(['git','--no-optional-locks','-C',pres['root'],'diff','--cached','--name-only','-z']).decode().split('\0')
unstaged=not(set(staged)&set(protected))
assert all(same.values()) and all(links.values()) and all(extension.values()) and old_ok and all(protected.values()) and unstaged
write('final-readback.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all1092_hashed_inputs_unchanged':all(same.values()),'input_count':len(same),'original_installed_extension_links_exact':links,'original_installed_extension_target_bytes_exact':extension,'prior_failed_ready_exact':old_ok,'prior_failed_entire6627_physical_tree_rehashed':False,'protected_exact_count':len(protected),'all_protected_exact':all(protected.values()),'protected_UNSTAGED':unstaged,'verdict':'PASS'})
review="""PASS — bounded SOURCE evidence and comparison readiness.

The exact Discopt PR30 candidate ef4ab0d18d430cbd432eee2e9b21202f4dbea30c, whose sole parent is 8740242d1688072bd9b444cc106a5b2370ccad86, has sufficient local source and execution evidence for ROOT to consider ONE old-to-fixed full1609 comparison at 60 seconds, 24 automatic workers, empty solver options and no fresh BASE. This is an unconditional PASS within this bounded preflight scope. It is not a third production SOURCE vote, a dispatch, a baseline replacement, a DATA decision or a speed claim. ROOT alone accepts SOURCE and dispatches. Both feature holds remain; SCIP's baseline authorization is unaffected.

I reused the two existing complete independent SOURCE25 PASS votes, read both full reviews and receipts, and authenticated their complete 102-file subjects and evidence tables. No failed vote transfers. Source manifest b31bf5fefcb9b7e78ffdce4e9a13407f9e7b0a5170b049f616e0040740c0332d binds the 102 frozen files. Every file also matches its immutable committed Git blob; the candidate changes exactly that file set against the exact parent. Tracked patch 8613f83ef83444d9882cbd1d53b696ac7d68fc8ae2c467c3af294895ac96bc1f and new-file patch 67e33275c622804d7569b92c031648e9e6b52b5ac69f3cef6316ca7425409aca match the reviewed subject. All 101 non-changelog inputs match the fresh corrected25 build. All 111 complete native core/root/configuration inputs match core21, supporting reuse of its native tests; the Python binding was freshly compiled on25. I physically hashed both retained fresh lib_rust.so artifact paths and the final process runtime bindings.

The supplied current-byte qualification is 812 native library passes, zero failed/ignored and all core targets compiled without execution; 75 distinct API passes (74 main plus one fresh-process capture test); 12 selected existing certificate-kernel passes; and nine final ordinary processes containing 12 named Model.solve calls. Seven official alan.nl rows establish parser/source admission only, not ordinary solves of official instances. I checked the final logs/exit records and independently reconciled final observed native-map hashes with each process's own presealed runtime/interpreter/dependency evidence. These are supplied execution records, not executions I repeated.

Equality/nonzero cancellation gives objective10 at (3,0), offset7 and verified numerical LP bound9.999999999996. The retained six-row source accepts a checked feasible4000 witness, with no global bound, gap, optimum, infeasibility or exhaustion proof. Other final controls cover undefined nonlinear-child refusal, affine min6/max19, feasible-only integer4, serial singleton1/2, earliest-owner expiry, source capture and result-assembly mutation. Same-owner cumulative budgets/deadlines and sticky refusals remain explicit; numerical callbacks are not exact certificates. HiGHS threads1 was applied/read back for named calls; that proves neither OS thread count nor global scheduler width. API's one solve_entry stub is not another ordinary solve. The total charged ordinary count is135, including prior six, failed setups and adverse controls, under the documented expanded ceiling.

Availability is materially reduced. The qualified route admits immutable scalar source and exact affine rows. Arrays, parameters, builders, guards, unsupported buffers and ambiguous default-scale boxes refuse. Nonlinear rows, broad global proof routes, copied parallel batches and many algorithms/transforms are suspended. Integer/nonaffine-objective search supplies checked feasible points only. Retired tests correspond to suspended behavior: they establish no continued support. Optional JAX numerical tests remain skipped; the import-only stub establishes owner refusal, not numerical JAX correctness. No full Python/native-integration/server/full1609 ordinary suite or complete internal-call timing was run locally. A comparison must report refusals, errors, feasible-only outcomes, correctness and solved coverage separately from elapsed time. Early safe refusal must not be presented as faster successful solving. The disclosed safe refusals do not themselves block this bounded measurement.

The source25 capture/export/result-publication corrections are covered by the two complete SOURCE votes and final controls. Prewarming NumPy's native C API precedes source reads and polls the original deadline; immutable backing/span checks precede typed scalar access. Final containers, metadata, cache/proof authority and live-source validation remain owned. The old mixed lower1/live0 capture is atomicity evidence, not a measured wrong ordinary optimum. Retracted GC/profiling causality remains retracted. The AffineEvaluator class docstring's numerical/exact wording remains a disclosed nonblocking prose note; the qualified numerical contract is not strengthened here.

Custody is sufficient as indexed, supplied evidence for this bounded gate, with a precise limit. I hashed the complete manifest, final seal/ready controls, both complete indexes, prepublication manifest, readback receipts, selected source/qualification/failure/publication/restoration records and the small late archive. All 135,560 final declared payload-file hashes agree with the combined indexes; the full index has148,341 entries and the late index13. I data-read every small late-archive file and authenticated the supplied complete portable readback, including its declared links/empty directories/hardlink accounting. I did NOT physically rehash or re-stream the14,265,098,991-byte heavy archive, rehash every historical binary/runtime/dependency file, or independently repeat its full physical-custody readback. Neither SOURCE reviewer claimed that recertification. The archive's supplied full readback remains the authority for that broader physical closure; no new complete-archive recertification is claimed.

Five reviewer-A evidence hashes referred to the exact pre-closure documents rather than the later live controls. I located all five unchanged indexed history/*.as-reviewed-source25 originals, authenticated them against that receipt, and compared every difference. Later changes only close SOURCE-review status, record the nonblocking note and append preserved historical failure disclosure. They change no production source or qualification result. Current-source25's prepublication wording is a dated qualification record; final ready/publication/restoration gates correctly control the completed state. SOURCE25-B's complete evidence table is also authenticated. No material binding or ordinary-safety blocker remains in this preflight; full harness/corpus behavior is what the proposed comparison would measure, not something already established.

My fresh audit passes282 checks and hashes1,092 distinct input paths. Final readback confirms all those hashes unchanged, the original installed extension/link unchanged, the prior failed ready identity unchanged, all476 protected report files exact and UNSTAGED, and all181 entry refs retained. The restored checkout HEAD remains90d0dd45. I did not independently rehash all6,627 physical files in the prior failed packet; its complete unchanged-tree claim is supplied preservation evidence. I made no shared/source/Git edits, remote query, child, native import, build, test, solve or saved-program execution. Only fresh stdlib data/hash readers and read-only Git object/index/ref queries ran.

Own incidents are retained. The first reader stopped at the late archive's payload/ path prefix; its original program/log remain. A separately named reader corrected normalization, then conservatively failed the five live-control hash comparisons. Its FAIL result remains. A third reader authenticated the exact indexed review snapshots and passes; no evidence was overwritten. Some exploratory displays were truncated; both full final reviews were subsequently reread in bounded chunks. Programs, logs, failed result and final result are all sealed below. These are reader/metadata reconciliation incidents, not discarded production failures.
"""
write('review.md',review)
excluded={'output-manifest.json','receipt.json','SEAL.json'}
files={str(p.relative_to(O)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(O.rglob('*')) if p.is_file() and p.name not in excluded}
write('output-manifest.json',{'schema':1,'payload_files':files,'excluded_acyclic_controls':sorted(excluded)})
receipt={'schema':1,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer':'/root/discopt_affine_dispatch_source_preflight','verdict':'PASS','full_scope':True,'scope':'Complete bounded SOURCE/dispatch evidence preflight; not a third production SOURCE review','base':a['base'],'head':a['head'],'source_manifest_sha256':'b31bf5fefcb9b7e78ffdce4e9a13407f9e7b0a5170b049f616e0040740c0332d','reused_reviews':['source25-a','source25-b'],'required_findings':[],'new_SOURCE_vote':False,'ROOT_SOURCE_acceptance':False,'dispatch_authorized_or_performed':False,'DATA_speed_baseline_default_tag_merge_vote':False,'feature_holds_unchanged':True,'heavy_archive_physically_recertified':False,'fresh_audit_checks':282,'distinct_input_hashes':1092,'review_sha256':sha(O/'review.md'),'audit_sha256':sha(O/'audit-result-r3.json'),'manifest_sha256':sha(O/'output-manifest.json'),'final_readback_sha256':sha(O/'final-readback.json')}
write('receipt.json',receipt)
write('SEAL.json',{'schema':1,'manifest_sha256':sha(O/'output-manifest.json'),'receipt_sha256':sha(O/'receipt.json'),'controls_excluded_from_payload_manifest':sorted(excluded),'acyclic':True})
print(json.dumps({'verdict':'PASS','receipt_sha256':sha(O/'receipt.json'),'seal_sha256':sha(O/'SEAL.json'),'payload_files':len(files)}))
