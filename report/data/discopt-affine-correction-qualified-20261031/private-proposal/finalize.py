"""Fresh stdlib data guards, inventory and acyclic seal. No shared writes."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from prepare import B, D, O, P, R, digest, protected, save

HEAD = 'e6bcfbbc1733d0493b6a1c3e0c6917f325be32de'
assert subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD'], env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'}).decode().strip() == HEAD
save('protected-final.json', protected())
for p in (O / 'before').rglob('*'):
    if p.is_file():
        assert digest(p) == digest(R / p.relative_to(O / 'before'))
selected = json.loads((O / 'selected-originals.json').read_text())
for rec in selected.values():
    assert digest(Path(rec['original'])) == rec['sha256']
scope = json.loads((O / 'intake-scope.json').read_text())
recovery = json.loads((O / 'recovery-readback.json').read_text())
assert recovery['status'] == 'PASS' and recovery['members_recovered'] == 6694

build = O / 'build'
pdf = build / 'component.pdf'
stdout = (build / 'pass3.stdout').read_text()
assert not re.search(r'Warning|Overfull|Underfull|undefined', stdout)
assert 'Output written on component.pdf (5 pages,' in stdout
chapter_target = 'report/chapters/discopt-affine-correction-qualified.tex'
old_postimage = O / 'proposed' / chapter_target
shutil.copyfile(old_postimage, O / 'history/proposed-chapter-layout-v1.tex')
old_postimage.write_bytes((O / 'chapter.tex').read_bytes())
assert not (R / chapter_target).exists()
save('build-readback.json', {'scope': 'Private component only, same current report preamble/font/margins; actual integrated numbering/pagination not reviewed', 'pages': 5, 'final_pass': 3, 'latex_exit': 0, 'warnings_or_overfull_or_underfull_or_undefined_references': 0, 'preamble_from': {'path': str(R / 'report/main.tex'), 'sha256': digest(R / 'report/main.tex')}, 'preamble_input_sha256': digest(build / 'preamble/ot05-calibration.tex'), 'driver_sha256': digest(build / 'component.tex'), 'chapter_sha256': digest(O / 'chapter.tex'), 'pdf_sha256': digest(pdf), 'all_extracted_text_read': True, 'text_sha256': digest(build / 'component.txt'), 'every_final_added_chapter_page_visually_inspected': True, 'page_images': {f'page-{n}.png': digest(build / f'page-{n}.png') for n in range(1, 6)}, 'layout_issue': 'Initial unbreakable Python filenames overflowed; fixed in pass3; v1 source/PDF/text and all pass stdout/stderr retained', 'added_context_reference': 'Forward reference chap:discopt-affine-qualified-20261031 matches the unique new chapter label; actual integration pagination remains ROOT scope', 'actual_report_integration_reviewed': False})

preparation = json.loads((O / 'application-content.json').read_text())
operations = []
for rec in preparation['content_operations']:
    assert digest(R / rec['target']) == rec['preimage_sha256']
    assert digest(O / rec['postimage']) == rec['postimage_sha256']
    original = (O / 'before' / rec['target']).read_bytes()
    proposed = (O / rec['postimage']).read_bytes()
    assert proposed.replace(rec['addition_utf8'].encode(), b'', 1) == original
    operations.append(rec)
operations.append({'target': chapter_target, 'operation': 'new_file', 'precondition': 'ABSENT', 'postimage': str(old_postimage.relative_to(O)), 'postimage_sha256': digest(old_postimage)})
data_root = 'report/data/discopt-affine-correction-qualified-20261031'
assert not (R / data_root).exists()
data_files = [str(p.relative_to(O)) for p in sorted((O / 'portable').iterdir())]
data_files += ['ROOT-later-comparison-wrapper.json', 'recovery-readback.json', 'selected-originals.json', 'portable-members.json', 'intake-authentication.json', 'intake-scope.json', 'evidence-readback.json', 'protected-initial.json', 'protected-final.json', 'build-readback.json', 'PORTABILITY.md', 'INCIDENTS.md', 'NEW-PROGRAMS.md', 'INLINE-READERS.txt', 'prepare.py', 'reconcile.py', 'package.py', 'finalize.py', 'verify-final.py', 'build/component.pdf', 'build/component.txt', 'build/pass1.stdout', 'build/pass1.stderr', 'build/pass2.stdout', 'build/pass2.stderr', 'build/pass3.stdout', 'build/pass3.stderr', 'packaging.stdout', 'packaging.stderr']
for name in data_files:
    p = O / name
    assert p.stat().st_size <= 32 * 1024 * 1024
    operations.append({'target': data_root + '/' + name, 'operation': 'new_file', 'precondition': 'ABSENT', 'postimage': name, 'postimage_bytes': p.stat().st_size, 'postimage_sha256': digest(p)})
save('APPLICATION.json', {'schema': 1, 'private_proposal_only': True, 'shared_application_performed': False, 'expected_report_HEAD': HEAD, 'operations': operations, 'all_current_content_preserved': 'Three exact insertions only, one new chapter and one wholly new evidence directory. No removal or replacement of old bytes.', 'protected_contract': {'count': 476, 'status': 'EXACT_UNSTAGED', 'final_receipt_sha256': digest(O / 'protected-final.json')}, 'terminal_proposal_controls': 'MANIFEST.json, ready.json and SEAL.json remain private handoff controls; ROOT can retain them alongside its actual integration record. They are not circularly inserted into this application hash.', 'on_mismatch': 'Abort all dependent edits. Reconcile actual current content, preserve it and regenerate explicit guards. Never silently force a stale whole-file postimage.', 'ROOT_next': 'Verify complete private seal and application guards. Apply once. Build actual affected report and inspect changed pages; use one affected-parts review with unchanged reviews reused. ROOT owns integration and publication. No whole-report review or solver/registry/ledger/pin/baseline change. Do not monitor or redispatch from this proposal.'})

input_hashes = {str(p): digest(p) for p in [D / 'REPORT-PROPOSAL-TASK.md', D / 'ROOT-DISPATCH-SEAL.json', D / 'ROOT-DISPATCH-MANIFEST.json', P / 'ready.json', P / 'MANIFEST.json', P / 'source-review-25/files.json', D / 'ROOT-source-acceptance.json', D / 'dispatch-inputs.json', D / 'dispatch-receipt.json']}
parts = json.loads((O / 'portable/PARTS.json').read_text())
handoff = f'''Private report proposal only. No shared edits have been applied.

Verify `SEAL.json -> ready.json / MANIFEST.json -> all payload files` before use.
`APPLICATION.json` SHA256 `{digest(O / 'APPLICATION.json')}` is the final guarded
application. It supersedes only the draft chapter identity in the unchanged
preparation record `application-content.json`. Expected report HEAD is `{HEAD}`.
Three original files receive insertions only; the new chapter and evidence
directory require absence. Every postimage and new data file has an exact hash.
On any mismatch, stop and reconcile actual current content before new guards.
All 476 protected originals are exact and UNSTAGED in initial/final checks.

The five-page component is `build/component.pdf`, SHA256 `{digest(pdf)}`.
All text was read; all five pages were visually inspected; final LaTeX has no
warnings or box/reference errors. `build-readback.json` binds the evidence.
Actual report integration is unperformed and unreviewed. ROOT retains actual
build/page checks, ONE affected-parts review reusing unchanged reviews, and
publication. No repeated whole-report review is requested.

Portable data: 6,694 recovered members, 552,748,225 original/control bytes,
five <=32 MiB parts, aggregate SHA256 `{parts['archive_sha256']}`.
`portable/PARTS.json` binds each part. `recovery-readback.json` records a fresh
complete data-only byte recovery. Complete declared indexes are included;
heavy archives/historical runtimes remain local as detailed in `PORTABILITY.md`.
The 14,265,098,991-byte heavy tar was not independently rehashed here or by ROOT.
This is no whole-packet publication or complete remote-recovery claim.

The separate `ROOT-later-comparison-wrapper.json` preserves the original ready
flags and records ROOT's later comparison-only acceptance. Request accepted;
unique run correlation pending. Never redispatch. No results or new votes.
Both feature holds remain and SCIP exact-transition authorization is absent.
All measured/theory/matrix/ledger counts, advice, defaults, tags, epochs and pins
remain unchanged. No native/scientific execution, remote query or monitoring.

`NEW-PROGRAMS.md` and `INCIDENTS.md` disclose all fresh data/TeX work, the fixed
layout overflow, exploratory display limits and overwritten routine TeX scratch.
Original scientific/failure/source bytes remain in place; selected bytes and
omitted classes are exactly indexed. `recovered/` and the concatenated private
`packaging/portable.tar.gz` are local byte derivatives, not additional Git payloads.

Exact input hashes:

'''
handoff += '\n'.join(f'- `{p}`: `{h}`' for p, h in input_hashes.items()) + '\n'
(O / 'ROOT-APPLY.md').write_text(handoff)

payload = {}
for p in sorted(O.rglob('*')):
    if not p.is_file():
        continue
    rel = str(p.relative_to(O))
    if rel.startswith('recovered/') or rel in {'MANIFEST.json', 'ready.json', 'SEAL.json'}:
        continue
    payload[rel] = {'bytes': p.stat().st_size, 'sha256': digest(p)}
save('MANIFEST.json', {'schema': 1, 'scope': 'Complete private proposal outputs except explicitly indexed recovered-byte derivatives and terminal controls; portable publication scope is APPLICATION.json, not this entire physical directory.', 'payload_files': payload, 'selected_original_manifest_sha256': digest(O / 'selected-originals.json'), 'omitted_declared_manifest_sha256': digest(O / 'omitted-declared-originals.json'), 'recovered_derivative': {'directory': 'recovered/', 'index_receipt_sha256': digest(O / 'recovery-readback.json'), 'files': 6694, 'all_verified': True}, 'controls_excluded': ['MANIFEST.json', 'ready.json', 'SEAL.json'], 'original_inputs': input_hashes, 'no_whole_physical_source_packet_publication_claim': True})
save('ready.json', {'schema': 1, 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'status': 'PRIVATE_GUARDED_REPORT_PROPOSAL_AND_SEALED_HANDOFF_COMPLETE', 'task_completed': True, 'manifest_sha256': digest(O / 'MANIFEST.json'), 'application_sha256': digest(O / 'APPLICATION.json'), 'handoff_sha256': digest(O / 'ROOT-APPLY.md'), 'build_readback_sha256': digest(O / 'build-readback.json'), 'recovery_readback_sha256': digest(O / 'recovery-readback.json'), 'actual_report_integration_reviewed': False, 'actual_report_integration_performed': False, 'existing_SOURCE25_reviews_reused_unchanged': True, 'new_SOURCE_or_DATA_vote': False, 'both_feature_holds_remain': True, 'request_accepted_unique_run_correlation_pending': True, 'redispatch_or_monitoring_performed': False, 'baseline_default_tag_epoch_pin_advice_merge_or_registry_change': False, 'protected476_exact_UNSTAGED': True, 'portable_scope_members': 6694, 'heavy_archive_physically_rehashed': False, 'whole_physical_packet_published_or_remotely_recoverable': False, 'native_scientific_saved_packet_program_execution': False, 'fresh_data_and_LaTeX_tools_only': True, 'shared_writes_remote_queries_children': False, 'ROOT_retains': ['actual integration', 'one affected-parts review', 'publication']})
save('SEAL.json', {'schema': 1, 'graph': 'SEAL -> ready and MANIFEST -> payload; readiness is not a payload member; recovered bytes have a complete readback index', 'acyclic': True, 'ready_sha256': digest(O / 'ready.json'), 'manifest_sha256': digest(O / 'MANIFEST.json'), 'task_sha256': input_hashes[str(D / 'REPORT-PROPOSAL-TASK.md')]})
print(json.dumps({'status': 'SEALED_PRIVATE_HANDOFF', 'payload_files': len(payload), 'manifest_sha256': digest(O / 'MANIFEST.json'), 'ready_sha256': digest(O / 'ready.json'), 'seal_sha256': digest(O / 'SEAL.json'), 'application_sha256': digest(O / 'APPLICATION.json')}))
