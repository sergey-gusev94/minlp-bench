"""Verify archival bytes and seal the private application proposal."""
import gzip
import hashlib
import json
import pathlib
import shutil

P = pathlib.Path(__file__).resolve().parent
R = pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
S = pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-absolute-deadlines-followup')
NS = 'report/data/discopt-absolute-deadlines-followup'
OUT = P / 'apply' / NS
OWNER = 'report/chapters/discopt-clock-qualification.tex'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def ident(data):
    return {'sha256': sha(data), 'bytes': len(data)}

def js(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

for name in ['component', 'clock-status']:
    for source in sorted((P / 'build' / name).iterdir()):
        if source.suffix in ['.png', '.pdf', '.log', '.txt', '.json', '.stdout']:
            dest = OUT / 'document-preview' / name / source.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
shutil.copyfile(P / 'components/clock-status.tex', OUT / 'document-preview/clock-status/source-wrapper.tex')
shutil.copyfile(P / 'appends' / OWNER, OUT / 'document-preview/clock-status/append.tex')
for name in ['source-and-input-verification.json', 'preserved-worktree.json', 'protected-verification-before.json', 'component-build-results.json']:
    dest = OUT / 'proposal-evidence' / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(P / 'support' / name, dest)
shutil.copyfile(P / 'ROOT-APPLY.md', OUT / 'MIGRATION.md')
shutil.copyfile(P / 'attempt-history.md', OUT / 'proposal-attempt-history.md')

readback = {
    'status': 'PASS', 'reader': '/root/clock_followup_report_proposal',
    'model': 'inherited settings; no provider-signed runtime attestation claimed',
    'all_text_read': ['build/component/readback.txt', 'build/clock-status/readback.txt'],
    'all_rendered_pages_inspected': ['build/component/page-1.png', 'build/component/page-2.png', 'build/clock-status/page-1.png'],
    'component_pages': 2, 'short_status_pages': 1,
    'overfull_boxes': 0, 'undefined_references': 0, 'duplicate_labels_or_destinations': 0,
    'underfull_spacing_messages': 3,
    'visual_observations': 'All three pages are legible with no clipping or overlap. Long source/native identities and manifest paths wrap within the margins. The component has a spacious second page; its complete author text and custody qualification remain readable.',
    'actual_integration_reviewed': False,
    'scope': 'Private standalone document previews only, not the full main report or source qualification.',
}
js(P / 'support/readback-inspection.json', readback)
js(OUT / 'document-preview/readback-inspection.json', readback)
mapping = json.loads((OUT / 'copy-omission-manifest.json').read_text())
assert len(mapping['files']) == 93
for record in mapping['files']:
    data = (P / 'apply' / record['destination']).read_bytes()
    assert sha(data) == record['payload_sha256'] and len(data) == record['payload_bytes']
    decoded = gzip.decompress(data) if record['encoding'] == 'gzip-mtime-0' else data
    assert sha(decoded) == record['source_sha256'] and len(decoded) == record['source_bytes']
    assert decoded == pathlib.Path(record['source']).read_bytes()
assert (OUT / 'report-ready.tex').read_bytes() == (S / 'report-ready.tex').read_bytes()
actual_source_files = {str(p.relative_to(S)) for p in S.rglob('*') if p.is_file()}
assert actual_source_files == {x['source_relative'] for x in mapping['files']}
for record in mapping['complete_source_context']:
    data = (P / 'apply' / record['destination']).read_bytes()
    assert sha(data) == record['payload_sha256']
    decoded = gzip.decompress(data)
    assert sha(decoded) == record['source_sha256'] and len(decoded) == record['source_bytes']
prior = json.loads((OUT / 'antecedents/published-3db-inventory.json').read_text())
for record in prior['files']:
    assert sha((R / record['path']).read_bytes()) == record['sha256']
protected_data = (P / 'support/preserved-worktree.json').read_bytes()
protected = json.loads(protected_data)
assert len(protected['files']) == 476
for path, expected in protected['files'].items():
    assert sha((R / path).read_bytes()) == expected, path
protection = {'status': 'PASS', 'files': 476, 'all_match': True, 'inventory': ident(protected_data), 'scope': 'Only the explicit protected user inventory; no unchanged-entire-worktree requirement.'}
js(P / 'support/protected-verification-after.json', protection)
js(OUT / 'proposal-evidence/protected-verification-after.json', protection)
preimage = (P / 'preimages' / OWNER).read_bytes()
append = (P / 'appends' / OWNER).read_bytes()
preview = (P / 'preview' / OWNER).read_bytes()
assert preimage == (R / OWNER).read_bytes()
assert preview == preimage + append
assert append.count(b'Extended absolute-deadline repair: 30 October 2026.') == 1
assert b'\\input' not in append
assert b'\\input{report-ready.tex}' in (OUT / 'component.tex').read_bytes()
assert b'data/discopt-absolute-deadlines-followup/component.pdf' in append
assert (OUT / 'component.pdf').is_file()
newfiles = []
for file in sorted((P / 'apply').rglob('*')):
    if not file.is_file():
        continue
    relative = file.relative_to(P / 'apply').as_posix()
    assert relative.startswith(NS + '/')
    assert not (R / relative).exists() and not (R / relative).is_symlink(), relative
    newfiles.append({'source': file.relative_to(P).as_posix(), 'destination': relative, **ident(file.read_bytes()), 'must_not_exist': True, 'creation': 'exclusive-file-create'})
assert not (R / NS).exists()
application = {
    'schema': 1, 'published_report_commit': '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79',
    'target_root': str(R), 'new_namespace_absent_at_inspection': True,
    'additions': newfiles,
    'existing_file_appends': [{
        'destination': OWNER, 'operation': 'append-exact-bytes-once',
        'preimage_source': 'preimages/' + OWNER, 'preimage': ident(preimage),
        'append_source': 'appends/' + OWNER, 'append': ident(append),
        'result_preview': 'preview/' + OWNER, 'result': ident(preview),
        'preserve_complete_existing_prefix': True,
    }],
    'no_directory_overwrite': True,
    'scope': 'Only these individual new files and one exact EOF append. ROOT must preserve concurrent unrelated report work. No source/DATA/count/admission/advice/matrix/ledger/tranche/main-include/archive changes are authorized.',
    'actual_integration_reviewed': False,
}
js(P / 'application-manifest.json', application)
audit = {
    'status': 'PASS', 'all_original_payload_and_closeout_members': 93,
    'original_author_payload_members': 90, 'all_source_members_verified': True,
    'original_source_packet_enumeration_unchanged': True,
    'original_control_self_exclusions': ['payload-manifest.json', 'ready.json', 'seal-verification.json'],
    'old_published_references_verified': len(prior['files']),
    'protected_files': 476, 'all_protected_bytes_preserved': True,
    'new_destinations_checked_absent': len(newfiles),
    'exact_existing_owner_append_count': 1, 'existing_prefix_preserved': True,
    'author_leaf_byte_identical': True,
    'source_ready': ident((S / 'ready.json').read_bytes()),
    'component_pdf': ident((OUT / 'component.pdf').read_bytes()),
    'source_qualification_rerun': False, 'scientific_or_solver_code_executed': False,
    'native_build_or_benchmark': False, 'original_checker_run': False,
    'shared_report_edited': False, 'remote_or_branch_or_index_mutation': False,
    'actual_integration_reviewed': False,
    'scope': 'Private archival and document verification only. ROOT actual application/full-main readback/two fresh whole-actual reviews remain required.',
}
js(P / 'support/final-transport-inspection.json', audit)

# Exclude the two seal controls to avoid circular hashes, explicitly and only.
exclusions = ['proposal-manifest.json', 'ready_for_root_inspection.json']
files = {}
for file in sorted(P.rglob('*')):
    if file.is_file() and file.relative_to(P).as_posix() not in exclusions:
        files[file.relative_to(P).as_posix()] = ident(file.read_bytes())
js(P / 'proposal-manifest.json', {'schema': 1, 'files': files, 'self_exclusions': exclusions, 'scope': 'Every private proposal regular file except these two explicit seal controls. Original author self exclusions remain separately preserved in packet/.'})
receipt = {
    'schema': 1, 'status': 'READY_FOR_ROOT_INSPECTION',
    'ready_for_root_inspection': True, 'actual_integration_reviewed': False,
    'proposal_root': str(P),
    'published_report_commit': '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79',
    'published_report_gate_sha256': 'ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598',
    'source_head': '784f986e92b6b76f45c915d3fd928ce80c923100',
    'prior_qualified_head': 'fd23b5645440da93167f5a6f8bbbabe432548ac6',
    'source_ready': {'original_path': str(S / 'ready.json'), 'proposed_path': NS + '/packet/ready.json', **ident((S / 'ready.json').read_bytes())},
    'proposal_manifest': {'path': 'proposal-manifest.json', **ident((P / 'proposal-manifest.json').read_bytes())},
    'application_manifest': {'path': 'application-manifest.json', **ident((P / 'application-manifest.json').read_bytes())},
    'deliberate_self_exclusions': exclusions,
    'additions': len(newfiles), 'existing_eof_appends': 1,
    'protected_files': 476, 'protected_inventory_sha256': sha(protected_data),
    'component_builds': {'software_pages': 2, 'short_status_pages': 1, 'full_text_and_visual_readback': True, 'overfull': 0, 'undefined': 0, 'duplicate_labels': 0, 'underfull': 3},
    'all_original_90_payload_files_plus_3_controls_covered': True,
    'old_369_published_refs_and_full_seed_dispositions_preserved': True,
    'runtime_environment_copied': False, 'transitive_build_attestation_claimed': False,
    'shared_report_edited': False, 'scientific_solver_checker_test_benchmark_runs': False,
    'standalone_latex_document_builds_only': True,
    'code_or_DATA_or_performance_or_dispatch_authorized': False,
    'root_only_next_actions': ['inspect and apply exact additions/append', 'full main report build and full text/visual readback', 'two fresh whole-actual integration reviews', 'publication'],
}
js(P / 'ready_for_root_inspection.json', receipt)
print(json.dumps({'ready': ident((P / 'ready_for_root_inspection.json').read_bytes()), 'application': receipt['application_manifest'], 'proposal': receipt['proposal_manifest'], 'additions': len(newfiles), 'append': application['existing_file_appends'][0]['append'], 'component_pdf': audit['component_pdf']}))
