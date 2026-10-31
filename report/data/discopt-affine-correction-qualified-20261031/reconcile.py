"""Fresh data-only reconciliation and private postimage preparation."""
import hashlib
import json
from pathlib import Path
from prepare import B, D, O, P, R, digest, save

a = json.loads((P / 'reviews/source25-a/receipt.json').read_text())
b = json.loads((P / 'reviews/source25-b/receipt.json').read_text())
assert a['verdict'] == b['verdict'] == 'PASS'
snapshots = {}
for name in ['failures.json', 'integration-contract.md', 'qualification-report.md', 'qualification/current-source25.json', 'review-fix-dispositions.md']:
    old = P / 'history' / (Path(name).name + '.as-reviewed-source25')
    expected = a['evidence_sha256'][str(P / name)]
    assert digest(old) == expected
    snapshots[name] = {'as_reviewed': str(old), 'sha256': expected, 'live_sha256': digest(P / name), 'role': 'Unchanged review authority; later live closure remains separate'}
q = json.loads((P / 'qualification/current-source25.json').read_text())
ordinary = {}
for name in q['ordinary']['final_processes']:
    text = (P / 'runs' / name / 'output.log').read_text()
    results = [json.loads(line[7:]) for line in text.splitlines() if line.startswith('RESULT ')]
    after = json.loads((P / 'runs' / name / 'after.json').read_text())
    assert after['exit_code'] == 0
    ordinary[name] = {'output_sha256': digest(P / 'runs' / name / 'output.log'), 'after': after, 'RESULT_records': results, 'complete_log_read': True}
failures = json.loads((P / 'failures.json').read_text())
save('evidence-readback.json', {'existing_votes_only': True, 'SOURCE25_A_receipt_sha256': digest(P / 'reviews/source25-a/receipt.json'), 'SOURCE25_B_receipt_sha256': digest(P / 'reviews/source25-b/receipt.json'), 'receipt_tables_parsed_completely': True, 'A_file_rows': len(a['files']), 'B_file_rows': len(b['files']), 'A_evidence_rows': len(a['evidence_sha256']), 'B_evidence_rows': len(b['evidence_read_or_authenticated']), 'five_history_snapshots': snapshots, 'final_ordinary_logs': ordinary, 'failure_entries_read': len(failures), 'failure_stages': [x['stage'] for x in failures], 'new_SOURCE_DATA_or_actual_report_vote': False})
wrapper = {'schema': 1, 'purpose': 'Dated later ROOT comparison-only acceptance/request wrapper; sealed source ready.json is unmodified', 'original_ready_sha256': digest(P / 'ready.json'), 'ROOT_source_acceptance_sha256': digest(D / 'ROOT-source-acceptance.json'), 'ROOT_dispatch_seal_sha256': digest(D / 'ROOT-DISPATCH-SEAL.json'), 'ROOT_dispatch_manifest_sha256': digest(D / 'ROOT-DISPATCH-MANIFEST.json'), 'request_inputs_sha256': digest(D / 'dispatch-inputs.json'), 'request_receipt_sha256': digest(D / 'dispatch-receipt.json'), 'request': json.loads((D / 'dispatch-inputs.json').read_text()), 'status': 'REQUEST_ACCEPTED_UNIQUE_RUN_CORRELATION_PENDING', 'run_id': None, 'do_not_redispatch': True, 'results_or_benefit': 'NOT_ESTABLISHED', 'both_feature_holds_remain': True, 'SCIP_exact_transition_authorization': False, 'baseline_default_tag_epoch_pin_advice_or_merge_change': False, 'new_SOURCE_or_DATA_vote': False}
save('ROOT-later-comparison-wrapper.json', wrapper)
target = 'report/chapters/discopt-affine-correction-qualified.tex'
proposed = O / 'proposed'
(proposed / target).parent.mkdir(parents=True, exist_ok=True)
(proposed / target).write_bytes((O / 'chapter.tex').read_bytes())
operations = []
def inserted(name, needle, addition, before=False):
    data = (O / 'before' / name).read_bytes()
    assert data.count(needle) == 1
    result = data.replace(needle, addition + needle if before else needle + addition)
    assert result.replace(addition, b'', 1) == data
    p = proposed / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(result)
    operations.append({'target': name, 'operation': 'exact_insert', 'preimage_sha256': hashlib.sha256(data).hexdigest(), 'postimage_sha256': digest(p), 'postimage': str(p.relative_to(O)), 'insert_before': before, 'anchor_utf8': needle.decode(), 'addition_utf8': addition.decode(), 'all_original_bytes_preserved_in_order': True})
inserted('report/main.tex', b'\\include{chapters/scip-correction-results-41167673425}\n', b'\\include{chapters/discopt-affine-correction-qualified}\n')
inserted('report/README.md', b'ROOT also places **new Discopt production feature comparisons on prospective hold**.\n', b'\nThe later [qualified exact-affine correction](chapters/discopt-affine-correction-qualified.tex)\nrecords PR30/source25 and ROOT\'s accepted comparison-only request; unique run\ncorrelation remains pending. It materially narrows supported models and proof\nroutes and establishes no speed result. The failed-attempt and continuation\nwording below is preserved as an earlier checkpoint. Both feature holds remain.\n\n')
inserted('report/chapters/evidence/root-adoption-context-20261031.tex', b'\\input{chapters/evidence/shared-core-correction-progress-20261031}', b'\\noindent\\textbf{Later Discopt checkpoint.}\nChapter~\\ref{chap:discopt-affine-qualified-20261031} records qualified SOURCE25\nand ROOT\'s accepted old-to-fixed comparison request, with unique run correlation\npending and material availability reduction. The progress component below is\nretained as dated history; its Discopt implementation/dispatch prerequisites\ndescribe the earlier checkpoint. Both feature holds remain.\n\n', before=True)
save('application-content.json', {'expected_report_HEAD': 'e6bcfbbc1733d0493b6a1c3e0c6917f325be32de', 'writes_performed_to_shared_report': False, 'content_operations': operations, 'new_chapter': {'target': target, 'precondition': 'ABSENT', 'postimage': 'proposed/' + target, 'sha256': digest(proposed / target)}, 'reconciliation': 'ROOT must verify HEAD, all exact preimages, target absence and protected476 exact/UNSTAGED before any write. Abort on mismatch. Reconcile current changes explicitly and regenerate new guards; never overwrite or regenerate stale shared files. Keep every existing byte in order. Integrate once, build the actual affected report, then perform one affected-parts review reusing unchanged reviews. No whole-report review or baseline/registry edit.'})
build = O / 'build'
build.mkdir()
main = (O / 'before/report/main.tex').read_text()
preamble = main.split('\\title{', 1)[0]
(build / 'preamble').mkdir()
(build / 'preamble/ot05-calibration.tex').write_bytes((O / 'before/report/preamble/ot05-calibration.tex').read_bytes())
(build / 'component.tex').write_text(preamble + '\n\\begin{document}\n\\input{../chapter.tex}\n\\end{document}\n')
print(json.dumps({'history_snapshots': len(snapshots), 'ordinary_processes': len(ordinary), 'failure_entries_read': len(failures), 'private_postimages': len(operations) + 1}))
