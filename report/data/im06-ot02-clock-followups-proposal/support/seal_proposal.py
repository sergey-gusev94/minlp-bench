"""Seal the proposal's exact transport and document artifacts, without applying it."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import gzip
import hashlib
import json
import subprocess

OUT = Path(__file__).resolve().parents[1]
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT = '9b332a9fed93a04c11213296581c923cbefb78e5'
STAGE = 'report/data/im06-ot02-clock-followups-proposal'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def desc(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'sha256': sha(data)}

def dump(relative, value):
    (OUT / relative).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

protected_path = OUT / 'support/preserved-worktree.json'
protected = json.loads(protected_path.read_text())
assert sha(protected_path.read_bytes()) == '3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
assert len(protected['files']) == 476
for rel, expected in protected['files'].items():
    assert sha((Path(protected['root']) / rel).read_bytes()) == expected, rel
archives = json.loads((OUT / 'support/frozen-archive-identities.json').read_text())['archives']
for rel, expected in archives.items():
    assert desc(REPORT / rel) == {'bytes': expected['bytes'], 'sha256': expected['sha256']}

transport = []
for namespace in ['im06-chakra-native-readback', 'ot02-dyadic-dual-price', 'discopt-seed-deadline-implementation']:
    root = OUT / 'apply/report/data' / namespace
    manifest = json.loads((root / 'copy-omission-manifest.json').read_text())
    for entry in manifest['files']:
        path = OUT / 'apply' / entry['destination']
        assert desc(path) == {'bytes': entry['payload_bytes'], 'sha256': entry['payload_sha256']}
        data = path.read_bytes()
        if entry['encoding'] == 'gzip-mtime-0':
            assert data[4:8] == b'\x00\x00\x00\x00'
            data = gzip.decompress(data)
        assert len(data) == entry['source_bytes'] and sha(data) == entry['source_sha256']
    exclusion = manifest['excluded_roles']
    raw = (OUT / 'apply' / exclusion['destination']).read_bytes()
    assert sha(raw) == exclusion['payload_sha256']
    decoded = gzip.decompress(raw)
    assert sha(decoded) == exclusion['decoded_sha256']
    assert len(json.loads(decoded)['files']) == exclusion['members']
    transport.append({'namespace': namespace, 'scientific_and_closeout_members': manifest['scientific_and_closeout_members'],
                      'external_members': exclusion['members'], 'source_manifest_sha256': manifest['original_manifest']['sha256']})

splices = json.loads((OUT / 'support/append-splices.json').read_text())
for splice in splices:
    pre = (OUT / splice['preimage']).read_bytes()
    append = (OUT / splice['append']).read_bytes()
    assert sha(pre) == splice['preimage_sha256']
    assert sha(append) == splice['append_sha256']
    assert sha(pre + append) == splice['expected_result_sha256_if_exact_preimage']
    assert (OUT / 'preview' / splice['target']).read_bytes() == pre + append

author_bindings = []
for original, destination in [
    ('diagnostics/im06-chakra-native-readback/report-ready.tex', 'report/chapters/evidence/im06-chakra-native-readback.tex'),
    ('diagnostics/ot02-dyadic-dual-price/report-ready.tex', 'report/chapters/evidence/ot02-dyadic-dual-price.tex'),
    ('upstream-fixes/discopt-seed-deadline/report-ready.tex', 'report/data/discopt-seed-deadline-implementation/implementation.tex'),
]:
    source = OUT.parent / original
    dest = OUT / 'apply' / destination
    assert source.read_bytes() == dest.read_bytes()
    author_bindings.append({'original': str(source), 'destination': destination, **desc(dest), 'byte_identical': True})

builds = json.loads((OUT / 'support/component-build-results.json').read_text())
assert len(builds) == 4 and all(not b['forbidden_log_findings'] for b in builds)
assert sum(b['pages_rendered'] for b in builds) == 8
assert all(b['visual_inspection'].startswith('Author read every') for b in builds)
assert (OUT / 'apply/report/data/discopt-seed-deadline-implementation/component.pdf').read_bytes() == (OUT / 'build/clock-implementation/component.pdf').read_bytes()

dump('support/final-transport-inspection.json', {
    'status': 'PASS_TRANSPORT_AND_DOCUMENT_LAYOUT_ONLY',
    'scope': 'Author inspection of exact bytes and new document layouts; no independent scientific or actual-report review.',
    'original_transports': transport, 'author_leaf_bindings': author_bindings,
    'all_gzip_decodes_match_original_hashes': True,
    'protected_local_inventory_count': 476, 'protected_local_inventory_unchanged': True,
    'frozen_archive_sources_and_pdfs_unchanged': True,
    'new_document_previews': 4, 'pages_read_as_text_and_images': 8,
    'new_undefined_references': 0, 'new_overfull_boxes': 0, 'new_duplicate_labels_or_destinations': 0,
    'underfull_messages': {'im06': 4, 'ot02': 2, 'clock-status': 0, 'clock-implementation': 0},
    'original_scientific_programs_executed': [], 'native_test_checker_workflow_reruns': 0,
    'independent_reviews_of_this_proposal': 0,
    'ROOT_actual_integration_build_readback_two_reviews': 'pending',
})

additions = []
for path in sorted((OUT / 'apply').rglob('*')):
    if path.is_file():
        additions.append({'source': str(path.relative_to(OUT)),
                          'destination': str(path.relative_to(OUT / 'apply')),
                          'operation': 'add_new_file', **desc(path)})
dump('application-manifest.json', {
    'schema': 1, 'status': 'PRIVATE_PROPOSAL_NOT_APPLIED', 'preimage_commit': COMMIT,
    'append_splices': splices, 'new_files': additions,
    'new_files_count': len(additions), 'new_file_bytes': sum(x['bytes'] for x in additions),
    'author_leaf_bindings': author_bindings,
    'main_clock_scope': 'Short dated status and separate component link only; full implementation excluded from main include graph.',
    'support_staging_manifest': 'support-manifest.json', 'support_staging_prefix': STAGE,
    'support_closure': 'ready_for_root_inspection.json separately binds support-manifest.json, application-manifest.json and proposal-manifest.json; ROOT must stage all three manifests and the ready receipt with its actual integration evidence.',
    'unchanged_authorities': ['all 476 explicitly protected local files', 'engineering/heuristics archive PDFs and sources',
                              'scope/count registries', 'source/matrix/ledger/default/baseline/tag/experiment authorities'],
    'ROOT_gates_pending': ['format and actual entry scope assessment', 'dirty-batch additive splice reconciliation',
                          'actual combined report checker and build', 'full actual PDF text and visual readback',
                          'two fresh whole-actual integration reviews'],
    'future_native_production_releases': 'separate',
})

excluded = ['support-manifest.json', 'proposal-manifest.json', 'ready_for_root_inspection.json']
support_files = []
for path in sorted(OUT.rglob('*')):
    if not path.is_file() or path.is_relative_to(OUT / 'apply'):
        continue
    relative = str(path.relative_to(OUT))
    if relative in excluded:
        continue
    support_files.append({'source': relative, 'destination': STAGE + '/' + relative, **desc(path)})
dump('support-manifest.json', {
    'schema': 1, 'scope': 'Every proposal support, preimage, append, preview, build, rendered page and application instruction byte outside apply/.',
    'staging_prefix': STAGE, 'files': support_files, 'files_count': len(support_files),
    'self_excluded_controls': [{'source': rel, 'destination': STAGE + '/' + rel} for rel in excluded],
    'self_exclusion_closure': 'proposal-manifest.json binds this support manifest; ready_for_root_inspection.json binds the proposal/application/support manifests. ROOT outer staging must bind the exact ready and manifest bytes.',
})

all_files = []
for path in sorted(OUT.rglob('*')):
    if not path.is_file():
        continue
    relative = str(path.relative_to(OUT))
    if relative in ['proposal-manifest.json', 'ready_for_root_inspection.json']:
        continue
    all_files.append({'path': relative, **desc(path)})
dump('proposal-manifest.json', {
    'schema': 1, 'scope': 'Every proposal file except this manifest and the final ready receipt; no other self exclusion.',
    'self_excluded': ['proposal-manifest.json', 'ready_for_root_inspection.json'],
    'files': all_files, 'files_count': len(all_files), 'bytes': sum(x['bytes'] for x in all_files),
    'staging': {'application': 'application-manifest.json', 'support': 'support-manifest.json'},
})
dump('ready_for_root_inspection.json', {
    'schema': 1, 'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'status': 'READY_FOR_ROOT_INSPECTION_PRIVATE_APPEND_ONLY_PROPOSAL',
    'ready_for_root_inspection': True, 'actual_shared_report_edited': False,
    'published_preimage_commit': COMMIT,
    'proposal_manifest': {'path': 'proposal-manifest.json', **desc(OUT / 'proposal-manifest.json')},
    'application_manifest': {'path': 'application-manifest.json', **desc(OUT / 'application-manifest.json')},
    'support_manifest': {'path': 'support-manifest.json', **desc(OUT / 'support-manifest.json')},
    'instructions': {'path': 'ROOT-APPLY.md', **desc(OUT / 'ROOT-APPLY.md')},
    'proposal_manifest_files': len(all_files), 'application_new_files': len(additions),
    'existing_chapter_exact_appends': 3,
    'protected_inventory': {'path': 'support/preserved-worktree.json', 'sha256': sha(protected_path.read_bytes()), 'files': 476, 'all_match': True},
    'same_final_input_review_bindings_checked': True,
    'original_payload_manifests': transport,
    'author_leaf_bytes_unchanged': True,
    'IM06_ready_for_code': False, 'OT02_ready_for_code': False,
    'seed_repair': {'state': 'qualified open unmerged upstream PR at sealed checkpoint',
                    'PR': 'https://github.com/sergey-gusev94/discopt-dev/pull/28',
                    'head': 'fd23b5645440da93167f5a6f8bbbabe432548ac6',
                    'remaining_continuous_multistart_concern': 'outside completed repair and unassessed for further repair'},
    'new_standalone_component_builds': {'documents': 4, 'passes_each': 2, 'pages_text_and_visual_read': 8,
                                        'undefined': 0, 'overfull': 0, 'duplicate_labels_or_destinations': 0},
    'independent_review_of_this_proposal_claimed': False,
    'ROOT_actual_integration_build_readback_two_fresh_whole_actual_reviews': 'pending',
    'new_mathematical_families': 0, 'registered_performance_events': 0,
    'new_measurement_or_performance_advice': False,
    'frozen_archive_pdfs_edited_or_rebuilt': False,
    'scientific_native_test_checker_workflow_reruns': 0,
    'private_environment_corpus_or_native_binary_wholesale_copy': False,
    'remote_or_solver_or_authority_changes': False,
    'future_native_production_releases': 'separate ROOT decisions',
    'self_exclusion_closure': {'proposal_manifest_excludes_only': ['proposal-manifest.json', 'ready_for_root_inspection.json'],
                               'support_manifest_excluded_controls': excluded,
                               'stage_exact_ready_receipt_at': STAGE + '/ready_for_root_inspection.json',
                               'ROOT_outer_actual_manifest_must_bind_ready_and_all_three_manifests': True},
})

# Check final closure without changing the sealed file set.
manifest = json.loads((OUT / 'proposal-manifest.json').read_text())
for entry in manifest['files']:
    assert desc(OUT / entry['path']) == {'bytes': entry['bytes'], 'sha256': entry['sha256']}
expected_set = {x['path'] for x in manifest['files']} | {'proposal-manifest.json', 'ready_for_root_inspection.json'}
actual_set = {str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file()}
assert expected_set == actual_set
ready = json.loads((OUT / 'ready_for_root_inspection.json').read_text())
for key in ['proposal_manifest', 'application_manifest', 'support_manifest', 'instructions']:
    entry = ready[key]
    assert desc(OUT / entry['path']) == {'bytes': entry['bytes'], 'sha256': entry['sha256']}
print(json.dumps({'ready': desc(OUT / 'ready_for_root_inspection.json'),
                  'proposal_manifest': desc(OUT / 'proposal-manifest.json'),
                  'files': len(all_files), 'application_new_files': len(additions),
                  'support_files': len(support_files), 'payload_bytes': manifest['bytes']}, indent=2))
