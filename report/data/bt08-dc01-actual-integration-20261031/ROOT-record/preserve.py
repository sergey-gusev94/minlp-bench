from pathlib import Path
import collections
import hashlib
import json
import os
import shutil
import stat
import subprocess
import traceback

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'bt08-dc01-ROOT-record-preservation-20261031'
N = Path('report/data/bt08-dc01-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'proposal': B / 'report-bt08-dc01-proposal-20261031',
    'native-preflight': B / 'bt08-dc01-root-preflight-20261031/independent',
    'ROOT-integration': B / 'bt08-dc01-integration-20261031',
    'custody-task': B / 'bt08-dc01-ROOT-record-preservation-task-20261031',
    'actual-review-task': B / 'bt08-dc01-actual-review-task-20261031',
}
BORROW = [R / 'report/data/bt08-dc01-proposal-20261031', R / N / 'ROOT-controls']
EXCLUDED = ('validation/reconstructed', 'validation/preparation-reconstructed')
TASK_SHA = '0d9d2b45de9269a5f2fbc91a9e4d709e09b7b5ec37379acaea7fefb23a4281c4'
LIMIT = 32 * 1024 * 1024


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')


def walk(root):
    yield root
    if stat.S_ISDIR(root.lstat().st_mode):
        for base, directories, files in os.walk(root, followlinks=False):
            directories.sort()
            files.sort()
            for name in directories + files:
                yield Path(base) / name


def snapshot(roots, exclude_derived):
    included, excluded = {}, {}
    aliases = collections.defaultdict(list)
    for label, root in roots.items():
        for path in walk(root):
            rel = path.relative_to(root).as_posix()
            name = label if rel == '.' else label + '/' + rel
            st = path.lstat()
            row = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                row.update(kind='file', bytes=st.st_size, sha256=digest(path))
            elif stat.S_ISDIR(st.st_mode):
                row['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode):
                row.update(kind='symlink', target=os.readlink(path))
            else:
                raise RuntimeError('Unsupported physical path type: ' + str(path))
            omit = exclude_derived and label == 'proposal' and any(rel == x or rel.startswith(x + '/') for x in EXCLUDED)
            (excluded if omit else included)[name] = row
            if not omit and row['kind'] == 'file':
                aliases[(st.st_dev, st.st_ino)].append(name)
    return included, excluded, sorted(sorted(v) for v in aliases.values() if len(v) > 1)


def original(name):
    label, _, rel = name.partition('/')
    return ROOTS[label] / rel


def protect():
    files = json.loads((B / 'preserved-worktree.json').read_text())['files']
    assert len(files) == 476
    staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
    for path, sha in files.items():
        assert digest(R / path) == sha and path not in staged, path
    return {'files': 476, 'exact': True, 'UNSTAGED': True, 'unrelated_ROOT_changes_allowed': True}


def main():
    assert digest(ROOTS['custody-task'] / 'TASK.md') == TASK_SHA
    assert not (O / 'candidate').exists(), 'A prior capture must never be overwritten'
    assert not (R / META).exists() and not (R / N / 'ROOT-record-originals').exists()
    write_json(O / 'protected-entry.json', protect())
    included, excluded, aliases = snapshot(ROOTS, True)
    log = (O / 'activity.log').open('w')
    log.write('Captured all five frozen current roots, with only the two declared derived exclusions.\n')
    log.flush()

    freeze = json.loads((ROOTS['custody-task'] / 'D-freeze.json').read_text())
    frozen_files = {name.removeprefix('ROOT-integration/'): row for name, row in included.items() if name.startswith('ROOT-integration/') and row['kind'] == 'file'}
    assert len(freeze) == len(frozen_files) == 544 and set(freeze) == set(frozen_files)
    for name, row in freeze.items():
        assert row['bytes'] == frozen_files[name]['bytes'] and row['sha256'] == frozen_files[name]['sha256'], name

    outer = json.loads((ROOTS['proposal'] / 'MANIFEST.json').read_text())
    original_outer_paths = {row['path'] for row in outer['files']}
    late = {}
    for name in ('finish.stdout', 'finish.stderr'):
        assert name not in original_outer_paths
        late[name] = dict(included['proposal/' + name], current_observation_only=True, original_outer_seal_coverage=False)
    original_ready = json.loads((ROOTS['proposal'] / 'ready.json').read_text())
    assert original_ready['ready_for_root_inspection'] is False and original_ready['ready_for_code'] is False
    disposition = (ROOTS['ROOT-integration'] / 'ROOT-history-disposition.md').read_text()
    qualifications = {
        'original_proposal_ready_for_root_inspection': False,
        'strict_complete_own_history_compliance': False,
        'missing_initial_derived_text_or_interpass_aux_authenticated': False,
        'missing_history_waiver_supplied': False,
        'BT08_early_preview_limit_retained': True,
        'DC01_hash_anchored_checker_recovery_limit_retained': True,
        'ROOT_evidence_only_disposition': disposition,
        'both_topics_both_native_ports': 'DEFERRED',
        'this_artifact_ready_flag_applies_only_to_current_surviving_record_transport': True,
    }
    write_json(O / 'historical-scope-and-late-streams.json', {
        'qualifications': qualifications, 'late_streams': late,
        'original_outer_manifest_sha256': digest(ROOTS['proposal'] / 'MANIFEST.json'),
        'original_ready_sha256': digest(ROOTS['proposal'] / 'ready.json'),
        'ROOT_disposition_sha256': digest(ROOTS['ROOT-integration'] / 'ROOT-history-disposition.md'),
        'D_freeze_sha256': digest(ROOTS['custody-task'] / 'D-freeze.json'), 'D_freeze_files_verified': 544,
    })

    available = {}
    for root in BORROW:
        assert root.is_relative_to(R / 'report/data') and stat.S_ISDIR(root.lstat().st_mode)
        for path in walk(root):
            if stat.S_ISREG(path.lstat().st_mode):
                available.setdefault((path.stat().st_size, digest(path)), path.relative_to(R).as_posix())
    stored, storage, reused = {}, {}, {}
    for name, row in included.items():
        if row['kind'] != 'file':
            continue
        key = (row['bytes'], row['sha256'])
        if key in available:
            target = available[key]
            reused[target] = {'bytes': key[0], 'sha256': key[1]}
        else:
            if key not in stored:
                assert key[0] <= LIMIT, name
                suffix = ''.join(original(name).suffixes)[-36:]
                target = (N / 'ROOT-record-originals' / (key[1] + suffix)).as_posix()
                path = O / 'candidate' / target
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), path)
                os.chmod(path, 0o644)
                assert digest(path) == key[1]
                stored[key] = target
            target = stored[key]
        storage[name] = {'target': target, 'bytes': key[0], 'sha256': key[1]}
    scope = {
        'all_surviving_current_files_in_five_frozen_roots_included_except_declared_derived': True,
        'only_source_exclusions': ['proposal/' + x + '/' for x in EXCLUDED],
        'terminal_controls_and_late_streams_included': True,
        'late_streams_original_outer_seal_coverage_claimed': False,
        'historical_missing_bytes_authenticated_or_waived': False,
        'running_actual_review_output_read_or_captured': False,
        'ROOT_preserves_final_actual_review_separately': True,
        'original_archive_metadata_scope_not_extended': True,
    }
    write_json(O / 'inventory.json', {'schema': 1,
        'source_roots': {k: str(v) for k, v in ROOTS.items()},
        'origin_locators_are_not_recovery_dependencies': True,
        'entries': included, 'known_alias_groups': aliases, 'scope': scope,
        'portable_metadata': ['path/type', 'bytes', 'mode', 'nanosecond mtime', 'symlink target', 'known within-capture aliases'],
        'not_promised': ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'original inode', 'sparse extents', 'unknown external aliases']})
    write_json(O / 'excluded-derived.json', {'scope': scope, 'entries_not_stored_or_reconstructed': excluded})
    write_json(O / 'storage-map.json', {'schema': 1, 'files': storage,
        'new_targets': sorted(stored.values()), 'borrowed_source_prefixes': [p.relative_to(R).as_posix() for p in BORROW],
        'no_other_borrow_roots_or_live_report_files': True})

    reconstruction = O / 'reconstruction'
    reconstruction.mkdir()
    for name, row in included.items():
        if row['kind'] == 'directory':
            (reconstruction / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}
    new_targets = set(stored.values())
    for name, row in included.items():
        target = reconstruction / name
        if row['kind'] == 'file' and name not in followers:
            loc = storage[name]
            source = O / 'candidate' / loc['target'] if loc['target'] in new_targets else R / loc['target']
            assert source.stat().st_size == loc['bytes'] and digest(source) == loc['sha256']
            shutil.copyfile(source, target)
        elif row['kind'] == 'symlink':
            os.symlink(row['target'], target)
    for name, leader in followers.items():
        os.link(reconstruction / leader, reconstruction / name)
    for name, row in sorted(included.items(), key=lambda x: x[0].count('/'), reverse=True):
        path = reconstruction / name
        if row['kind'] != 'symlink':
            os.chmod(path, row['mode'])
        os.utime(path, ns=(row['mtime_ns'], row['mtime_ns']), follow_symlinks=False)
    rebuilt, nothing_excluded, rebuilt_aliases = snapshot({k: reconstruction / k for k in ROOTS}, False)
    assert rebuilt == included and not nothing_excluded and rebuilt_aliases == aliases
    assert snapshot(ROOTS, True) == (included, excluded, aliases)
    for target, row in reused.items():
        assert (R / target).stat().st_size == row['bytes'] and digest(R / target) == row['sha256']
    write_json(O / 'protected-exit.json', protect())
    counts = collections.Counter(row['kind'] for row in included.values())
    omitted = collections.Counter(row['kind'] for row in excluded.values())
    receipt = {
        'status': 'PASS_COMPLETE_FRESH_CURRENT_INCLUDED_DATA_RECONSTRUCTION',
        'included_files': counts['file'], 'included_directories': counts['directory'], 'included_symlinks': counts['symlink'],
        'known_alias_groups': len(aliases), 'included_logical_bytes': sum(row.get('bytes', 0) for row in included.values()),
        'excluded_derived_files': omitted['file'], 'excluded_derived_directories': omitted['directory'], 'excluded_derived_symlinks': omitted['symlink'],
        'new_unique_files': len(stored), 'new_stored_bytes': sum(key[0] for key in stored),
        'reused_unique_immutable_files': len(reused), 'D_freeze_files_verified': 544,
        'all_included_paths_types_bytes_modes_ns_mtimes_links_and_aliases_verified': True,
        'all_frozen_current_inputs_and_exclusions_unchanged': True, 'all_reused_immutable_targets_reverified': True,
        'absolute_local_sources_required_after_publication': False, 'protected_exact_UNSTAGED': 476,
        'no_new_review_or_SOURCE_DATA_mathematical_speed_release_authority': True,
        'no_old_program_native_science_solver_build_remote_or_children': True,
        'scope': scope, 'historical_qualifications': qualifications,
    }
    write_json(O / 'reconstruction.json', receipt)
    log.write('Reconstructed every included byte/path and portable metadata field; all frozen sources, exclusions, reused targets and 476 protected originals verified.\n')
    log.close()

    (O / 'ROOT-APPLY.md').write_text('''This is current-record preservation for BT08/DC01. It is not a review and supplies no mathematical, SOURCE, DATA, implementation, speed, baseline or release approval.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and every listed byte with fresh data-only hashing. Do not execute preserve.py or any stored program. Copy only the exact create-only application operations and the four separately mapped terminal controls, after checking absent targets and every reused immutable hash and size.

The five frozen inputs are the complete current proposal, independent preflight, ROOT integration, preservation-task and actual-review-task roots. Only proposal/validation/reconstructed/ and proposal/validation/preparation-reconstructed/ are excluded as declared derived trees. Their full observed metadata and hashes remain in excluded-derived.json. Terminal controls, source/task/history, failures, actual report PDF and all other surviving files are captured. The running actual-review output was neither read nor captured; ROOT preserves its final output separately.

This artifact is ready for transport of surviving current records only. The original proposal ready_for_root_inspection=false and strict own-history compliance=false remain exact and binding. Missing initial derived text and interpass auxiliary originals are not authenticated or waived. ROOT-history-disposition.md permits final evidence-only report integration; it does not grant other authority. The separate BT08 early-preview limit and DC01 hash-anchored checker-recovery limit remain. Both topics' solver ports stay deferred.

Late proposal finish.stdout and finish.stderr are included and separately bound by historical-scope-and-late-streams.json as current observations. They were outside the original proposal outer manifest. No original outer-seal coverage is claimed for those streams. Original historical custody/archive bytes retain their own separately recorded metadata scope without extension.

inventory.json records complete included path/type, regular bytes, mode, nanosecond mtime, link target and known within-capture aliases. Symlinks are inventoried and reconstructed without following or flattening. No uid/gid, atime/ctime, ACL/xattr, original inode, sparse extent or unknown external alias promise is made. The fresh complete data-only reconstruction verified all included fields, original inputs, exclusions and reused targets. The output reconstruction/ is derived and excluded from application.

storage-map.json maps each logical regular input to exactly target, bytes and sha256. All targets are Git-relative. Only the two assigned immutable report/data roots were eligible for borrowing; no live main, chapters, wrappers, README or live PDF was borrowed. Unmatched equal content is stored once under ROOT-record-originals; logical metadata remains independent. No absolute source root is required after publication.

Installed manifest resolution is explicit: a candidate/<Git-relative-path> source resolves from the report repository root after publication; an ordinary root artifact resolves under report/data/bt08-dc01-actual-integration-20261031/ROOT-record/. APPLICATION-MANIFEST.json records each exact source-to-target mapping and the four separately copied terminal-control targets. referenced_existing_immutable_files is a dictionary of Git-relative path to bytes and sha256. No installed candidate/ directory beside the manifest is implied.

All application targets must be absent, and every newly published Git file is at most 32 MiB. Preserve all 476 protected originals exact and UNSTAGED. Legitimate ROOT changes elsewhere are allowed. No shared write, Git mutation, stored program execution/import, native/solver/scientific/build/checker/producer/harness action, remote/experiment query or child occurred. ROOT retains application, affected-review acceptance and publication.
''')
    metadata = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'inventory.json', 'excluded-derived.json',
                'storage-map.json', 'reconstruction.json', 'historical-scope-and-late-streams.json',
                'protected-entry.json', 'protected-exit.json', 'ROOT-APPLY.md']
    for name in metadata:
        path = O / 'candidate' / META / name
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(O / name, path)
    operations = []
    for path in sorted((O / 'candidate').rglob('*')):
        if path.is_file():
            target = path.relative_to(O / 'candidate').as_posix()
            assert not (R / target).exists() and not (R / target).is_symlink(), target
            assert path.stat().st_size <= LIMIT
            operations.append({'source': path.relative_to(O).as_posix(), 'target': target,
                               'bytes': path.stat().st_size, 'sha256': digest(path), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    write_json(O / 'APPLICATION-MANIFEST.json', {'operations': operations, 'controls_copied_separately': controls,
        'referenced_existing_immutable_files': reused, 'derived_output_reconstruction_excluded': True,
        'source_scope': scope, 'shared_mutations_performed': False})
    final_names = {'MANIFEST.json', 'SEAL.json', 'ready.json'}
    members = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts and not (p.parent == O and p.name in final_names)]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': digest(p)} for p in sorted(members)},
                'exact_self_controls': sorted(final_names), 'derived_output_tree': 'reconstruction/',
                'derived_tree_authority': ['inventory.json', 'reconstruction.json']}
    write_json(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_CURRENT_BT08_DC01_ROOT_RECORD', 'manifest_sha256': digest(O / 'MANIFEST.json'),
            'application_manifest_sha256': digest(O / 'APPLICATION-MANIFEST.json'), 'inventory_sha256': digest(O / 'inventory.json'),
            'storage_map_sha256': digest(O / 'storage-map.json'), 'reconstruction_sha256': digest(O / 'reconstruction.json'),
            'historical_scope_sha256': digest(O / 'historical-scope-and-late-streams.json'),
            'excluded_scope_sha256': digest(O / 'excluded-derived.json'), 'new_review_approval_vote': False}
    write_json(O / 'SEAL.json', seal)
    ready = dict(receipt, ready_for_root_apply=True, actual_report_integration_reviewed=False,
                 manifest_sha256=digest(O / 'MANIFEST.json'), application_manifest_sha256=digest(O / 'APPLICATION-MANIFEST.json'),
                 seal_sha256=digest(O / 'SEAL.json'), application_operations=len(operations))
    write_json(O / 'ready.json', ready)
    for name, row in manifest['files'].items():
        assert (O / name).stat().st_size == row['bytes'] and digest(O / name) == row['sha256'], name
    assert digest(O / 'MANIFEST.json') == seal['manifest_sha256']
    print(json.dumps({k: ready[k] for k in ['ready_for_root_apply', 'included_files', 'included_directories', 'included_symlinks',
        'included_logical_bytes', 'excluded_derived_files', 'new_unique_files', 'new_stored_bytes', 'reused_unique_immutable_files',
        'application_operations', 'manifest_sha256', 'application_manifest_sha256', 'seal_sha256']}))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        error = traceback.format_exc()
        path = O / 'failed-attempt-1.json'
        assert not path.exists()
        write_json(path, {'failure': error, 'candidate_not_overwritten': True, 'original_inputs_not_mutated': True})
        raise
