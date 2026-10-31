"""New stdlib-only final evidence records, no captured program execution."""
from pathlib import Path
import os,stat,json,hashlib
O=Path(__file__).parent;B=O.parent;P=O/'proposed';S='report/data/dc04-dc07-proposal-support'
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,b):p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(b)
def js(p,j):put(p,(json.dumps(j,indent=2)+'\n').encode())
release=[];recon=O/'reconstructed-ROOT-release';recon.mkdir()
for name in ['prepare_parallel_tasks.py','prepare_parallel_tasks.log','ROOT-disposition.md']:
    p=B/'im09-ot03-publication-20261031'/name;s=p.lstat();b=p.read_bytes();h=sha(b);obj=f'{S}/custody/objects/{h}'
    if not (P/obj).exists():put(P/obj,b);os.chmod(P/obj,0o444)
    e={'origin':str(p),'path':name,'type':'regular','bytes':len(b),'sha256':h,'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns,'object':obj,'alias':'release-'+name}
    release.append(e);q=recon/name;q.write_bytes((P/obj).read_bytes());os.chmod(q,e['mode']);os.utime(q,ns=(e['mtime_ns'],e['mtime_ns']))
    t=q.lstat();assert q.read_bytes()==p.read_bytes() and t.st_mtime_ns==s.st_mtime_ns and stat.S_IMODE(t.st_mode)==e['mode']
js(P/S/'custody/ROOT-release-index.json',{'scope':'Complete exact selected ROOT task release preparation and disposition originals, supplementary to main custody index. They are inert data, not executed here. Prior pair publication corpora are not duplicated.','entries':release,'fresh_data_only_reconstruction':str(recon),'verified':True,'limits':'No uid/gid/xattr/original-inode/external-alias guarantee. Distinct captured release entries were distinct regular files.'})
index=json.loads((P/S/'custody/index.json').read_bytes());normal=json.loads((O/'normalization.json').read_bytes())['components']
rows=[]
for e in index['entries']:
    if e['type']=='regular' and (len(Path(e['path']).parts)<=2 or e['path'].endswith('/review.md') or e['path'].endswith('/final-review.md')):
        rows.append('| '+e['group']+' / `'+e['path']+'` | ['+e['sha256'][:16]+'](custody/objects/'+e['sha256']+') | '+str(e['bytes'])+' |')
evidence='''# DC04/DC07 private report proposal evidence

This proposal is unapplied. Its parent is the saved published HEAD b458640466936c2764738b2d2366c9ae372c155a. ROOT owns actual adoption, build, affected review and publication. The two assigned bodies are complete and unchanged, with invertible standalone prefix/body/suffix. Current context and historical limits are outside each body. Both ports of each family remain DEFERRED/codefalse, both feature comparison holds remain, and native speed is unestablished.

The main [custody index](custody/index.json) contains every surviving physical entry from both full packets, both full independent ROOT intakes, the exact assigned task and ROOT intake, saved publication/task bindings, protected inventory and captured main/preamble/current candidate context. The [supplementary release index](custody/ROOT-release-index.json) retains ROOT's exact release preparation source/log and disposition. These are exact complete selected release records; unrelated prior-pair corpora are not copied. Original absolute path, type, byte count, SHA256, permission mode, nanosecond mtime, known within-capture aliases and link targets are recorded. Content objects are immutable regular byte leaves, deduplicated by SHA256, not another opaque archive. Each file is at most 32 MiB.

Fresh data-only reconstruction of every included original passed. The reconstructed originals are derived copies, not extra historical originals. Symlinks are reconstructed as symlinks without following or flattening them: DC04 reviews/b/inputs retains target ../../inputs and resolves to its frozen packet input tree. Modes/mtimes and known aliases are restored and compared. Portable custody makes no uid/gid, xattr, original-inode or external-alias guarantee. A stored program is inert evidence and must never be executed by this handoff.

DC04's result is the finite affine-grid certificate, paid network transfer and endpoint reduction. Its generic graded/FPT controller remains an unchanged unproved antecedent interface. Complete GAMS base-text maps retain unexpanded directives; lexical accounting is not executed semantics or native admission. Its 165,747 intake checks are mostly metadata/line/equation checks, not mathematical cases. The packet preserves prior candidates, its failed model scanner and all review preparation; this does not assert every transient compiler/raster scratch file ever survived.

DC07 checker-v1 source/result remain unauthenticated reconstructions from an edit command; its old hard-domain diagnostic was vacuous. There is no contemporaneous original digest or execution authentication for that reconstruction. Final mathematics, current original sources and final results are separately bound and do not rely on that test. No complete authenticated historical-original/execution claim is made, and mathematical acceptance does not cure history or waive a retention requirement. Original scenarios require one common first-stage state, uniform response identity and simultaneous cost/load selector. Hard-row/reserve/moment authority remains intact. Discopt's direct newsvendor scalar baseline is preferred for its complete source template; SCIP generated scenarios and an additive response proof are absent.

The four final scoped review texts and their final content-manifest bindings are retained in full, together with findings, failures, old candidates, maps and preparation. They are reused opinions, not new proof/SOURCE/DATA/whole-report/baseline/native votes. All complete separate solver/source/cost exposition is in each unchanged body. Current original source authentication is separately indexed; no mutable solver checkout was read and no saved checker, producer, recovery, native, scientific, harness or solver program was run/imported.

Own preparation is retained under preparation/ by the guarded application manifest, including failed scripts/logs, wrapper versions, all compiler-pass artifacts, final component PDFs, full text and every viewed page image. Derived reconstruction trees duplicate the indexed originals and are retained privately, not copied again into Git. Their fresh full verification records are retained. Terminal application/seal/ready/ROOT-APPLY controls form an acyclic chain and are explicitly copied by ROOT's final control instructions.

The application manifest permits only absent assigned chapter/body/custody/support paths plus an exact guarded main edit appending the two includes immediately before the appendix. Current candidate-entry replacements are separate UNAPPLIED guidance against the actual candidates[] schema, with exact entry preimages and body-leaf bindings. No registry, ledger, advice, measurement, source-epoch, pin, default, baseline or other family is edited. If main changed, ROOT must compose knowingly and retain the captured expectation; no stale expected hash may be silently refreshed. Pair-alone 38/7 and all-three-pairs-later 42/3 counts are guidance only.

The complete personal readback covers all 25 component pages (12 DC04 and 13 DC07, including TOC and appendix sentinels). Every new component page was read and visually inspected. Group-local helpers, all 28 label/anchor pairs, DC07 tags 1--17 and actual PDF destinations were checked. Local DC07 10pt text and identifier break opportunities fix the report-width layout without changing any body byte. Actual accumulated-report integration remains unreviewed.

## Indexed selected entry points

Every entry, including deeper history and full review preparation, is in the JSON index. Links below resolve to exact stored bytes; suffixes describe original types in the index, not executable authority.

| Original entry | Immutable bytes | Bytes |
| --- | --- | --- |
'''+ '\n'.join(rows)+'\n'
put(P/S/'EVIDENCE.md',evidence.encode())
put(O/'INCIDENTS.md',b'''# Preparation incidents and evidence limits

Initial discovery attempted to list the not-yet-created output directory; its absence was expected. Several combined exploratory displays were truncated by the output budget. Complete development, final reviews and intake limits were then read in focused calls; static code processed complete original bytes/maps. No raw physical output transcript existed for these displays and none is invented here.

prepare.py passed its authentication/custody/body preparation steps, then failed with KeyError: families because the actual registry container is candidates[]. Exact failed source and prepare-r1.log are retained. finish-prepare.py completed only the missing per-entry guidance using the actual schema. The separately authored reconstruction/static audit repeated complete authentication and checked every original capture; no stale check was bypassed.

DC07's initial report-width build had three overfull paragraphs. A local small (10pt) body setting fixed the long mathematical lines; a remaining source filename overflow was fixed with a group-local texttt/seqsplit helper. Earlier exact wrapper bytes and all pass1/pass2 artifacts remain in history. Final source body bytes were never altered. Final compiler logs have no overfull boxes or unresolved reference warnings. Underfull paragraph warnings remain harmless spacing observations and were visually inspected.

The first PDF bounding-box XML parse failed because pdftotext emitted a control character (0x01) for a mathematical glyph. Exact failed script and log are retained; original raw bbox output is retained. The corrected audit removes XML-forbidden controls only in its in-memory diagnostic parse, never from the source/PDF/raw extraction. Personal visual inspection confirms the mathematical glyph is displayed; the correction changes no report byte. The final audit also checks every literal identifier, full revision identifiers, labels/destinations, tags, TOC, appendix and helper/counter restoration.

Packet and intake histories retain their original failures and limitations, including DC04 moving-candidate integrity failures/model-scanner correction, DC07 reconstructed-v1/vacuous-test and truncated-discovery limits, reviewer B syntax failure and the two intakes' own incidents. No raw missing history, source or execution was manufactured. Complete surviving originals means exactly the indexed surviving capture, not complete authenticated historical originals for DC07 or every transient scratch state for DC04.

Only newly authored stdlib packaging/hash/static metadata code, read-only protected-index Git queries and ordinary LaTeX/PDF tools ran. No native speed, new SOURCE/DATA/math/whole-report or baseline vote; no child, remote/status/server/experiment, mutable solver read, shared/Git write or merge.
''')
put(O/'REVIEW.md',b'''# Bounded implementation and affected-contract inspection

PASS for complete private DC04/DC07 report preparation only. No actual shared-report integration is performed or reviewed. This is an implementation/readback inspection and reuse of the four existing final scoped mathematical/affected-contract opinions, not a new mathematical, SOURCE, DATA, whole-report, baseline or native release vote.

Both complete developments, improvement decisions, original model maps, separate Discopt/SCIP source and full cost dispositions, both final reviews for each family, intake reviews/limits/incidents and ROOT release conditions were read. Packet outer/content and intake manifests authenticate; all 37 complete selected solver leaves were freshly hashed and matched to their exact saved Git blob/tree membership. Complete recursive commit/tree authentication is reused from sealed intakes. All map entries are parsed; full DC04 physical lines, statement/equation identities and declared-variable references are checked without executing GAMS or archived programs. Counts are predominantly static accounting, never native mathematical experiments.

The unchanged bodies retain the complete theory-first exposition and each solver's distinct source, model-admission, consumer/export and cost gates. The local wrappers retain current preparation/history limits outside the science. DC04 does not certify its generic graded/FPT antecedent, broaden feasibility or promote lexical models to native admission. DC07 explicitly discloses its unauthenticated reconstructed checker-v1 and vacuous old test; final sources/results are separately bound. Common-state all-original completion, uniform response/simultaneous selector and hard-row/reserve/moment authority remain mandatory. Direct newsvendor and other simpler baselines remain; SCIP original generated scenarios/additive proof and total native payoff are unavailable.

Both exact standalone sources recompose from prefix/body/suffix. No body token rewriting or article-preamble import occurs. Actual report preamble and family-local helpers are used. Primitive secnumdepth assignment restores numbering; all 28 label/anchor pairs are locally namespaced and no body references require rewriting. All 17 tagged-equation destinations, full literal identifiers, TOC, normal chapter equation reset and appendix A/A.1 are checked. Neither body contains a table. All 25 final new component pages were personally read and visually inspected, with legible full content and no observed clipping/overlap. Full PDF text, every image and intermediate failures are retained. No unchanged accumulated-report build or proof re-audit ran.

Fresh complete data-only reconstruction and comparisons cover bytes/types/modes/nanosecond mtimes/known aliases/link targets for all included originals. Internal symlinks remain links. Custody has explicit uid/gid/xattr/inode/external-alias limits. Missing historical originals are not manufactured. Own preparation originals and failures are retained, with reconstructed duplicate trees identified as derived rather than extra originals. The application proposal is exact and guarded, main adds only assigned includes before appendix, and candidate replacements/counts remain unapplied guidance. Both solvers stay DEFERRED/codefalse under both holds. ROOT retains application, affected actual review/build/publication and every later native gate. Never merge.
''')
js(O/'execution-boundaries.json',{'writes_only':str(O),'children':0,'executed_classes':['new stdlib packaging/hash/static metadata scripts','read-only git --no-optional-locks diff --cached on protected exact paths','pdflatex -no-shell-escape','pdftotext','pdftoppm','pdfinfo'],'saved_program_execution_or_import':False,'mutable_solver_source_reads':False,'numerical_libraries':False,'native_builds_solves_tests':False,'remote_experiment_status_server':False,'checkout_shared_Git_index_ref_writes':False,'whole_report_build_or_new_proof_SOURCE_DATA_baseline_vote':False,'merge':False})
print('Final evidence, incident, affected-contract and ROOT-release custody records prepared.')
