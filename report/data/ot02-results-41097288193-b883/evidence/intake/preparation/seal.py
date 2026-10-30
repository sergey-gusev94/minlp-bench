#!/usr/bin/env python3
"""Verify retained inputs and seal exact preliminary packet membership."""
import datetime
import hashlib
import json
from pathlib import Path

P = Path(__file__).resolve().parents[1]
B = P.parents[1]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n')

def main():
    # Retain the sole nonzero exploratory read query, which did not execute a checker.
    save(P / 'preparation/failures/unavailable-read-path.json', {
        'operation': 'read-only rg over the former JC04 intake report, a guessed provenance path, and OT02 preflight review',
        'missing_path': str(B / 'native-pilots/scip-jc04/benchmark-41048856763/analysis/source-provenance.json'),
        'returncode': 2,
        'stderr': 'rg: guessed analysis/source-provenance.json: No such file or directory (os error 2)',
        'resolution': 'Read the existing JC04 preparation/intake-report.md and immutable OT02 preflight review. No input depended on the absent path.',
        'native_or_scientific_execution': False})
    original_phrase = '**PRELIMINARY / UNACCEPTED — completed-run data preparation only.** No official DATA review, ROOT performance judgment, admission, speed recommendation, new experiment, report publication or code change is made by this packet. The shared three-component report still contains its queued snapshot; ROOT owns later integration, full-report checks and publication. Two fresh official whole-DATA reviews and ROOT judgment remain pending.'
    final_phrase = '**PRELIMINARY / UNACCEPTED — completed-run data preparation only.** No official DATA review, ROOT performance judgment, admission, speed recommendation, new experiment, shared-report publication or solver-code change is made by this packet. The published-report/proposal inputs supplied to this task contain the queued snapshot for this run; this task makes no shared-report changes. ROOT owns later results integration, full-report checks and publication. Two fresh official whole-DATA reviews and ROOT judgment remain pending.'
    history = P / 'preparation/history'
    source = (P / 'preparation/render.py').read_text()
    assert final_phrase in source
    if not (history / 'render-r1-reconstructed-preimage.py').exists():
        (history / 'render-r1-reconstructed-preimage.py').write_text(source.replace(final_phrase, original_phrase))
    report = (P / 'intake/report.md').read_text()
    assert final_phrase in report
    if not (history / 'report-r1-reconstructed-preimage.md').exists():
        (history / 'report-r1-reconstructed-preimage.md').write_text(report.replace(final_phrase, original_phrase))
    (P / 'preparation/REPORT-CORRECTION.md').write_text(
        'The preliminary report opening was clarified to describe the immutable published-report/proposal inputs supplied to this task, '
        'rather than assert the state of a concurrently edited shared report. No shared report was inspected as mutable authority or changed. '
        'The former helper and generated text are retained as exact reconstructed preimages of that single wording edit.\n')
    canonical_manifest = P / 'canonical-manifest.json'
    assert sha(canonical_manifest.read_bytes()) == '122fbf317e1ee323c86f816d6c2970687d0e01f7bae76da86cc1d6be2a3dd534'
    canonical = json.loads(canonical_manifest.read_text())['files']
    actual = {}
    for name, expected in canonical.items():
        data = (P / 'canonical' / name).read_bytes()
        actual[name] = {'sha256': sha(data), 'bytes': len(data)}
        assert actual[name] == expected, name
    assert set(canonical) == {p.name for p in (P / 'canonical').iterdir()}
    save(P / 'intake/canonical-verification.json', {'original_manifest_sha256': sha(canonical_manifest.read_bytes()),
        'five_originals_unchanged': True, 'all_members': actual, 'matches_downloaded_artifact_archive': True})
    pin = json.loads((P / 'intake/pinned-inputs.json').read_text())
    mismatches = []
    for path, expected in pin['local_inputs'].items():
        source = Path(path)
        if not source.is_file():
            mismatches.append({'path': path, 'reason': 'missing'})
            continue
        data = source.read_bytes()
        if sha(data) != expected['sha256'] or len(data) != expected['bytes']:
            mismatches.append({'path': path, 'reason': 'changed'})
    all_actual_external = set()
    for relative in ['native-pilots/scip-ot02-source-r2', 'native-pilots/scip-ot02-source-r2-root-preflight',
                     'native-pilots/scip-ot02-source-r2-root-dispatch']:
        all_actual_external.update(str(path) for path in (B / relative).rglob('*') if path.is_file())
    assert all_actual_external == set(pin['local_inputs'])
    assert not mismatches, mismatches
    for item in pin['git_inputs']:
        data = (P / item['copy']).read_bytes()
        assert sha(data) == item['sha256'] and len(data) == item['bytes'], item['copy']
    save(P / 'intake/external-input-verification.json', {
        'all_immutable_local_inputs_unchanged': len(pin['local_inputs']),
        'exact_external_membership_unchanged': True, 'pinned_git_copies_unchanged': len(pin['git_inputs']),
        'source_preflight_dispatch_inputs_modified': False, 'mismatches': mismatches})
    protected = json.loads((B / 'preserved-worktree.json').read_text())
    protected_errors = []
    for relative, expected in protected['files'].items():
        source = Path(protected['root']) / relative
        if not source.is_file() or sha(source.read_bytes()) != expected:
            protected_errors.append(relative)
    save(P / 'intake/protected-file-verification.json', {
        'reference': str(B / 'preserved-worktree.json'), 'reference_sha256': sha((B / 'preserved-worktree.json').read_bytes()),
        'protected_files': len(protected['files']), 'unchanged': len(protected['files']) - len(protected_errors),
        'changed_or_missing': protected_errors, 'writes_outside_assigned_intake': False})
    assert len(protected['files']) == 476 and not protected_errors, protected_errors
    recipe = json.loads((P / 'intake/build-context/recipe-reconciliation.json').read_text())
    assert sha(Path(recipe['local_frozen_lock']).read_bytes()) == recipe['local_frozen_lock_sha256']
    assert sha((P / 'intake/build-context/local-scip-deps.lock').read_bytes()) == recipe['local_frozen_lock_sha256']
    arithmetic = json.loads((P / 'intake/arithmetic.json').read_text())
    assert arithmetic['raw_records_classified'] == 3218 and arithmetic['independent_csv_fields_checked_including_names'] == 27353
    assert arithmetic['preliminary_rule_arithmetic']['clear_net_finished'] == 0
    assert not arithmetic['candidate_only_wrong_identities'] and not arithmetic['candidate_only_error_identities']
    assert not arithmetic['preliminary_rule_arithmetic']['full_ratio_at_most_1_01']
    assert arithmetic['preliminary_rule_arithmetic']['official_vote'] is None
    assert arithmetic['preliminary_rule_arithmetic']['ROOT_judgment'] is None
    assert arithmetic['preliminary_rule_arithmetic']['admission'] is False
    for name in ['README.md', 'intake/report.md', 'intake/official-DATA-review-brief.md']:
        text = (P / name).read_text()
        assert 'PRELIMINARY' in text or 'unaccepted intake' in text
        assert '\x00' not in text
    save(P / 'intake/final-checks.json', {
        'status': 'PRELIMINARY_UNACCEPTED', 'canonical_five_unchanged': True, 'canonical_archive_members_verified': True,
        'independent_all3218_raw_classification': True, 'independent_all27353_CSV_fields': True,
        'independent_summary_all_fields': True, 'normal_harness_exact_CSV_summary_full_report': True,
        'normal_full_and_singleton_calculator': True, 'all1609_exact_BASE_objects_and_lines': True,
        'all1609_workflow_progress_records': True, 'all_adverse_and_favorable_registers_present': True,
        'all802_any_limit_and800_both_limit_rows_retained': True, 'all_wrong_error_identities_investigated': True,
        'all_immutable_inputs_and476_user_files_unchanged': True, 'readable_report_readback': True,
        'official_DATA_review': False, 'ROOT_performance_judgment': False, 'actual_report_integration': False,
        'source_math_producer_or_checker_execution': False, 'native_solve_or_build': False,
        'children': 0, 'server_dispatch_or_watch': False, 'shared_report_or_source_mutation': False,
        'PR_or_default_or_baseline_or_tag_mutation': False, 'speed_recommendation': None})
    excluded = {'seal.json', 'ready.json'}
    files = {}
    for source in sorted(P.rglob('*')):
        if source.is_file() and str(source.relative_to(P)) not in excluded:
            data = source.read_bytes()
            files[str(source.relative_to(P))] = {'sha256': sha(data), 'bytes': len(data)}
    seal = {'schema': 1, 'status': 'SEALED_PRELIMINARY_UNACCEPTED',
            'scope': 'Exact local completed-run preparation only; no official DATA vote, admission, performance judgment or speed recommendation.',
            'run': 41097288193, 'files': files,
            'self_control_exclusions': ['seal.json', 'ready.json'],
            'self_control_exclusion_reason': 'The seal cannot hash itself. Ready points to the seal; ROOT receives both final hashes separately.',
            'canonical_five_unchanged': True, 'external_source_preflight_dispatch_inputs_unchanged': True,
            'protected_user_files_unchanged': 476}
    save(P / 'seal.json', seal)
    ready = {'schema': 1, 'status': 'SEALED_PRELIMINARY_UNACCEPTED',
             'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'run': 41097288193, 'ready_for_ROOT_results_report_preparation': True,
             'seal': 'seal.json', 'seal_sha256': sha((P / 'seal.json').read_bytes()),
             'payload_files': len(files), 'report': 'intake/report.md', 'report_sha256': sha((P / 'intake/report.md').read_bytes()),
             'review_brief': 'intake/official-DATA-review-brief.md',
             'canonical_five_unchanged': True, 'protected_files_unchanged': 476,
             'actual_report_integration_reviewed': False, 'official_DATA_vote': None,
             'ROOT_performance_judgment': None, 'admission': False, 'speed_recommendation': None,
             'solver_and_shared_report_changes': False, 'native_execution': False, 'children': 0,
             'remaining_gate': 'ROOT complete-results report integration/build/readback; fresh required whole-report/DATA reviews; separate ROOT judgment.'}
    save(P / 'ready.json', ready)
    # Final exact closure readback, including explicit membership (never broad basename exclusions).
    actual_names = {str(path.relative_to(P)) for path in P.rglob('*') if path.is_file()}
    assert actual_names == set(files) | excluded
    assert all(sha((P / name).read_bytes()) == entry['sha256'] and (P / name).stat().st_size == entry['bytes']
               for name, entry in files.items())
    assert sha((P / 'seal.json').read_bytes()) == ready['seal_sha256']
    print(json.dumps({'status': ready['status'], 'payload_files': len(files), 'seal_sha256': ready['seal_sha256'],
                      'ready_sha256': sha((P / 'ready.json').read_bytes()), 'canonical_originals_unchanged': 5,
                      'immutable_local_inputs_unchanged': len(pin['local_inputs']), 'protected_user_files_unchanged': 476}))

if __name__ == '__main__':
    main()
