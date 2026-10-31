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
O = B / 'four-family-correction-ROOT-record-preservation-20261031'
N = Path('report/data/four-family-correction-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'proposal-dc03-dc06': B / 'report-dc03-dc06-proposal-20261031',
    'proposal-dc04-dc07': B / 'report-dc04-dc07-proposal-20261031',
    'proposal-scip-correction': B / 'report-scip-correction-results-41167673425',
    'preflight-dc03-dc06': B / 'dc03-dc06-root-preflight-20261031/independent',
    'preflight-dc04-dc07': B / 'dc04-dc07-root-preflight-20261031/independent',
    'preflight-scip-correction': B / 'scip-correction-results-root-preflight-20261031/independent',
    'ROOT-integration': B / 'four-family-correction-integration-20261031',
    'intake-tasks': B / 'four-family-correction-intake-tasks-20261031',
    'actual-review-tasks': B / 'four-family-correction-actual-review-tasks-20261031',
    'preservation-task': B / 'four-family-correction-ROOT-preservation-task-20261031',
}
BORROW = [R / 'report/data' / name for name in (
    'dc03-dc06-evidence-20261031', 'dc04-feasible-affine-low-cycle-grids',
    'dc07-certified-scenario-grouping-completion', 'dc04-dc07-proposal-support',
    'scip-allocation-correction-41167673425', 'four-family-correction-actual-integration-20261031/ROOT-controls')]
TASK_SHA = 'ab48913814b76d893d4a9ae9609a2d06058258cf9c06ab937952440369f00a14'
LIMIT = 32 * 1024 * 1024


def sha(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1048576), b''):
            value.update(block)
    return value.hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def walk(root):
    yield root
    if stat.S_ISDIR(root.lstat().st_mode):
        for base, directories, files in os.walk(root, followlinks=False):
            directories.sort()
            files.sort()
            for name in directories + files:
                yield Path(base) / name


def snapshot(roots):
    result = {}
    inodes = collections.defaultdict(list)
    for label, root in roots.items():
        for path in walk(root):
            rel = path.relative_to(root).as_posix()
            name = label if rel == '.' else label + '/' + rel
            st = path.lstat()
            item = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                item.update(kind='file', bytes=st.st_size, sha256=sha(path))
                inodes[(st.st_dev, st.st_ino)].append(name)
            elif stat.S_ISDIR(st.st_mode):
                item['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode):
                item.update(kind='symlink', link_target=os.readlink(path))
            else:
                raise RuntimeError('Unsupported physical input type: ' + str(path))
            result[name] = item
    return result, sorted(sorted(names) for names in inodes.values() if len(names) > 1)


def original(name):
    label, _, relative = name.partition('/')
    return ROOTS[label] / relative


def protected():
    files = json.loads((B / 'preserved-worktree.json').read_text())['files']
    assert len(files) == 476
    staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
    for path, expected in files.items():
        assert sha(R / path) == expected and path not in staged, path
    return {'files': 476, 'exact': True, 'UNSTAGED': True, 'legitimate_unrelated_ROOT_changes_allowed': True}


def main():
    assert sha(ROOTS['preservation-task'] / 'TASK.md') == TASK_SHA
    assert not (O / 'candidate').exists(), 'Never overwrite an earlier capture'
    assert not (R / META).exists() and not (R / N / 'ROOT-record-originals').exists()
    dump(O / 'protected-entry.json', protected())
    records, aliases = snapshot(ROOTS)
    log = (O / 'activity.log').open('w')
    log.write('Captured all ten current frozen roots without exclusions and without following symbolic links.\n')
    log.flush()
    freeze = json.loads((ROOTS['preservation-task'] / 'D-freeze.json').read_text())
    d_files = {name.removeprefix('ROOT-integration/'): row for name, row in records.items() if name.startswith('ROOT-integration/') and row['kind'] == 'file'}
    assert len(freeze) == len(d_files) == 1809 and set(freeze) == set(d_files)
    for name, row in freeze.items():
        assert row['bytes'] == d_files[name]['bytes'] and row['sha256'] == d_files[name]['sha256'], name
    assert max(row.get('bytes', 0) for row in records.values()) <= LIMIT, 'Unexpected larger logical file requires a separate lossless split design'

    derived = [name for name, row in records.items() if row['kind'] == 'directory' and any(token in Path(name).name.lower() for token in ('reconstruct', 'recovery', 'dryrun', 'fresh-complete-proposal'))]
    readiness = {label: json.loads((ROOTS[label] / 'ready.json').read_text()) for label in (
        'proposal-dc03-dc06', 'proposal-dc04-dc07', 'proposal-scip-correction')}
    assert readiness['proposal-dc03-dc06']['historical_retention_complete'] is False
    assert readiness['proposal-dc03-dc06']['historical_task_fully_compliant'] is False
    assert readiness['proposal-dc03-dc06']['retention_exceptions_waived'] is False
    streams = {name: dict(row, observation_class='CURRENT_SURVIVING_STREAM', original_outer_seal_coverage_asserted_by_this_capture=False)
               for name, row in records.items() if row['kind'] == 'file' and name.startswith('proposal-') and Path(name).suffix in ('.stdout', '.stderr')}
    historical = {
        'source_readiness_records_copied_as_data_without_new_authority': readiness,
        'existing_derived_directory_observations': sorted(derived),
        'derived_directory_identification': 'Existing directory names identifying reconstruction, recovery, dryrun or fresh-complete-proposal records; none excluded',
        'existing_derived_copies_promoted_to_historical_originals': False,
        'all_input_records_observation_class': 'CURRENT_SURVIVING_RECORD; inherited historical status unchanged',
        'proposal_stdout_stderr_current_observations': streams,
        'late_or_other_current_streams_receive_no_new_original_outer_seal_claim': True,
        'DC03_DC06_initial_retention_losses_preserved': True,
        'DC07_untrusted_v1_boundaries_preserved': True,
        'source_runtime_heavy_capture_and_portability_limits_preserved_without_extension': True,
        'missing_history_manufactured_or_waived': False,
        'D_freeze_regular_files_verified': 1809,
        'D_freeze_sha256': sha(ROOTS['preservation-task'] / 'D-freeze.json'),
    }
    dump(O / 'historical-scope-and-current-streams.json', historical)
    available = {}
    for root in BORROW:
        assert root.is_relative_to(R / 'report/data') and stat.S_ISDIR(root.lstat().st_mode)
        for path in walk(root):
            if stat.S_ISREG(path.lstat().st_mode):
                available.setdefault((path.stat().st_size, sha(path)), path.relative_to(R).as_posix())
    stored, storage, reused = {}, {}, {}
    for name, row in records.items():
        if row['kind'] != 'file':
            continue
        key = (row['bytes'], row['sha256'])
        if key in available:
            target = available[key]
            reused[target] = {'bytes': key[0], 'sha256': key[1]}
        else:
            if key not in stored:
                suffix = ''.join(original(name).suffixes)[-36:]
                target = (N / 'ROOT-record-originals' / (key[1] + suffix)).as_posix()
                path = O / 'candidate' / target
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), path)
                os.chmod(path, 0o644)
                assert path.stat().st_size == key[0] and sha(path) == key[1]
                stored[key] = target
            target = stored[key]
        storage[name] = {'target': target, 'bytes': key[0], 'sha256': key[1]}
    scope = {
        'all_current_surviving_physical_input_paths_included': True,
        'source_exclusions': [], 'existing_source_derived_copies_included_as_current_derived_records': True,
        'terminal_controls_and_current_streams_included': True,
        'new_claim_of_original_outer_seal_coverage_for_streams': False,
        'historical_missing_bytes_authenticated_or_waived': False,
        'running_actual_review_outputs_read_or_captured': False,
        'ROOT_preserves_final_actual_reviews_separately': True,
        'original_historical_archive_metadata_scope_not_extended': True,
    }
    dump(O / 'inventory.json', {'schema': 1, 'source_roots': {label: str(path) for label, path in ROOTS.items()},
        'origin_locators_are_not_recovery_dependencies': True, 'entries': records, 'known_alias_groups': aliases,
        'scope': scope, 'current_derived_directory_observations': sorted(derived),
        'portable_metadata': ['path/type', 'regular bytes', 'mode', 'nanosecond mtime', 'literal link target', 'known within-capture aliases'],
        'not_promised': ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'original inode', 'sparse extents', 'unknown external aliases']})
    dump(O / 'excluded-derived.json', {'scope': scope, 'entries_not_stored_or_reconstructed': {},
        'own_output_reconstruction_is_derived_and_not_an_additional_original': True})
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage, 'new_targets': sorted(stored.values()),
        'borrowed_source_prefixes': [root.relative_to(R).as_posix() for root in BORROW],
        'no_other_borrow_roots_or_live_report_files': True,
        'literal_source_links_resolve_from_inventory_not_from_regular_byte_storage': True})
    log.write('Resolved every regular logical record to deduplicated immutable Git-relative bytes.\n')
    log.flush()
    reconstruction = O / 'reconstruction'
    reconstruction.mkdir()
    for name, row in records.items():
        if row['kind'] == 'directory':
            (reconstruction / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}
    new_targets = set(stored.values())
    for name, row in records.items():
        path = reconstruction / name
        if row['kind'] == 'file' and name not in followers:
            loc = storage[name]
            source = O / 'candidate' / loc['target'] if loc['target'] in new_targets else R / loc['target']
            assert source.stat().st_size == loc['bytes'] and sha(source) == loc['sha256']
            shutil.copyfile(source, path)
        elif row['kind'] == 'symlink':
            os.symlink(row['link_target'], path)
    for name, leader in followers.items():
        os.link(reconstruction / leader, reconstruction / name)
    for name, row in sorted(records.items(), key=lambda item: item[0].count('/'), reverse=True):
        path = reconstruction / name
        if row['kind'] != 'symlink':
            os.chmod(path, row['mode'])
        os.utime(path, ns=(row['mtime_ns'], row['mtime_ns']), follow_symlinks=False)
    assert snapshot({label: reconstruction / label for label in ROOTS}) == (records, aliases)
    assert snapshot(ROOTS) == (records, aliases)
    for target, row in reused.items():
        assert (R / target).stat().st_size == row['bytes'] and sha(R / target) == row['sha256']
    dump(O / 'protected-exit.json', protected())
    counts = collections.Counter(row['kind'] for row in records.values())
    receipt = {
        'status': 'PASS_FULL_FRESH_CURRENT_DATA_RECONSTRUCTION_WITH_NO_SOURCE_EXCLUSIONS',
        'included_files': counts['file'], 'included_directories': counts['directory'], 'included_symlinks': counts['symlink'],
        'included_logical_bytes': sum(row.get('bytes', 0) for row in records.values()),
        'known_alias_groups': len(aliases), 'existing_derived_directory_observations': len(derived),
        'excluded_source_paths': 0, 'D_freeze_regular_files_verified': 1809,
        'new_unique_files': len(stored), 'new_stored_bytes': sum(key[0] for key in stored),
        'reused_unique_immutable_files': len(reused),
        'all_paths_types_bytes_modes_ns_mtimes_links_and_known_aliases_verified': True,
        'all_current_sources_and_reused_immutable_targets_unchanged': True,
        'maximum_logical_regular_file_bytes': max(row.get('bytes', 0) for row in records.values()),
        'source_splitting_required': False,
        'absolute_local_source_roots_required_after_publication': False,
        'protected_exact_UNSTAGED': 476, 'scope': scope,
        'historical_limits_unchanged_and_missing_history_not_waived': True,
        'new_review_SOURCE_DATA_mathematical_speed_baseline_or_release_vote': False,
        'old_program_native_science_solver_build_remote_or_children': False,
    }
    dump(O / 'reconstruction.json', receipt)
    log.write('Fresh complete physical reconstruction, literal links, metadata, aliases, all source/reused bytes and 476 protected originals verified.\n')
    log.close()
    (O / 'ROOT-APPLY.md').write_text('''This is preservation of complete current four-family and SCIP-correction records. It is not a review and supplies no mathematical, SOURCE, DATA, implementation, speed, baseline or release authority.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and every listed byte using fresh data-only hashing. Do not execute preserve.py or any stored input program. Check that every application target is absent and every reused immutable reference still matches; then copy only the exact create-only operations and four separately mapped terminal controls.

All ten assigned frozen roots are captured without source exclusions: three proposals, three independent preflights, ROOT integration, intake tasks, actual-review tasks and the preservation task. D-freeze.json authenticates the 1,809 regular integration files; literal integration links are separately included in the current path/link inventory. All present reconstruction copies are preserved as CURRENT DERIVED records. They are not promoted to historical originals. Full controls, failure logs, inert program versions, source snapshots, historical records and actual archived PDFs remain captured.

historical-scope-and-current-streams.json preserves original readiness records, identifies existing derived-directory observations and separately records current stdout/stderr bytes. This capture grants no new original outer-seal coverage to late streams. DC03/DC06 initial loss and noncompliance flags, DC07 untrusted-v1 limits, missing fixtures and source/runtime/heavy-capture portability limits remain binding. No missing history is manufactured, authenticated or waived. Original historical custody/archive bytes retain their own separately recorded metadata scope. The running actual-review outputs were neither read nor captured; ROOT preserves final reviews separately.

inventory.json preserves path/type, regular bytes, mode, nanosecond mtime, literal link_target and known within-capture aliases. Links are never followed recursively or flattened. The portable scope promises no uid/gid, atime/ctime, ACL/xattr, original inode, sparse extents or unknown external aliases. A fresh complete physical reconstruction verified every included field and alias group, then reverified all frozen current inputs and borrowed immutable targets. Its output reconstruction/ is derived and excluded from application; it is not a new original.

storage-map.json.files maps each regular logical path to exactly target, bytes and sha256. All targets are Git-relative. Literal links resolve from inventory entries rather than byte-object targets. Equal regular content is stored once, while logical metadata remains independent. Only the six assigned immutable report/data roots were eligible for borrowing; no live main, chapters, wrappers, README or PDF was borrowed. Recovery after publication requires no absolute original source roots. Every newly published Git file is at most 32 MiB. No logical source required splitting.

Installed manifest resolution is explicit: candidate/<Git-relative-path> members resolve from the report repository root after publication; ordinary root artifact members resolve under report/data/four-family-correction-actual-integration-20261031/ROOT-record/. The exact source-to-target application operations and four separate terminal-control targets are authoritative. referenced_existing_immutable_files is a dictionary of Git-relative path to bytes and sha256. No installed candidate/ directory beside the manifest is implied. Application entries are regular inert objects and metadata; literal original links are represented explicitly in inventory, not flattened into objects.

Keep all 476 protected originals exact and UNSTAGED. Legitimate ROOT report/index changes elsewhere are allowed. There was no shared write, Git mutation, saved program execution/import, native/solver/scientific/checker/producer/reproducer/build/harness action, remote/server/status query or child. ROOT retains adoption, affected-review acceptance and publication.
''')
    metadata = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'inventory.json', 'excluded-derived.json',
                'storage-map.json', 'reconstruction.json', 'historical-scope-and-current-streams.json',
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
                'kind': 'file', 'bytes': path.stat().st_size, 'sha256': sha(path), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    dump(O / 'APPLICATION-MANIFEST.json', {'operations': operations, 'controls_copied_separately': controls,
        'referenced_existing_immutable_files': reused, 'source_scope': scope,
        'derived_own_output_reconstruction_excluded': True, 'shared_mutations_performed': False})
    final = {'MANIFEST.json', 'SEAL.json', 'ready.json'}
    members = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts and not (p.parent == O and p.name in final)]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': sha(p)} for p in sorted(members)},
        'exact_self_controls': sorted(final), 'derived_own_output_tree': 'reconstruction/',
        'derived_tree_authority': ['inventory.json', 'reconstruction.json'], 'source_exclusions': []}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_CURRENT_COMPLETE_FOUR_FAMILY_CORRECTION_ROOT_RECORD',
        'manifest_sha256': sha(O / 'MANIFEST.json'), 'application_manifest_sha256': sha(O / 'APPLICATION-MANIFEST.json'),
        'inventory_sha256': sha(O / 'inventory.json'), 'storage_map_sha256': sha(O / 'storage-map.json'),
        'reconstruction_sha256': sha(O / 'reconstruction.json'),
        'historical_scope_sha256': sha(O / 'historical-scope-and-current-streams.json'),
        'source_scope_sha256': sha(O / 'excluded-derived.json'), 'new_review_approval_vote': False}
    dump(O / 'SEAL.json', seal)
    ready = dict(receipt, ready_for_root_apply=True, actual_report_integration_reviewed=False,
        manifest_sha256=sha(O / 'MANIFEST.json'), application_manifest_sha256=sha(O / 'APPLICATION-MANIFEST.json'),
        seal_sha256=sha(O / 'SEAL.json'), application_operations=len(operations))
    dump(O / 'ready.json', ready)
    for name, row in manifest['files'].items():
        assert (O / name).stat().st_size == row['bytes'] and sha(O / name) == row['sha256'], name
    assert sha(O / 'MANIFEST.json') == seal['manifest_sha256']
    print(json.dumps({name: ready[name] for name in (
        'ready_for_root_apply', 'included_files', 'included_directories', 'included_symlinks', 'known_alias_groups',
        'included_logical_bytes', 'new_unique_files', 'new_stored_bytes', 'reused_unique_immutable_files',
        'application_operations', 'manifest_sha256', 'application_manifest_sha256', 'seal_sha256')}))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        error = traceback.format_exc()
        failure = O / 'failed-attempt-1.json'
        assert not failure.exists()
        dump(failure, {'traceback': error, 'candidate_not_overwritten': True, 'input_roots_not_mutated': True})
        raise
