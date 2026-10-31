from pathlib import Path
import collections, hashlib, json, os, shutil, stat, subprocess, traceback

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'final-three-DATA-ROOT-record-preservation-20261031'
N = Path('report/data/final-three-DATA-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'proposal': B / 'report-final-three-jc10-dc05-dc09-proposal-20261031',
    'private-preflight': B / 'final-three-root-preflight-20261031/independent',
    'ROOT-integration': B / 'final-three-DATA-integration-20261031',
    'official-DATA-A': B / 'official-data-reviews/scip-allocation-correction-41167673425-a-r1',
    'official-DATA-B': B / 'official-data-reviews/scip-allocation-correction-41167673425-b-r1',
    'review-A-ROOT-intake': B / 'scip-correction-review-A-root-intake-20261031',
    'report-task': B / 'final-three-report-task-20261031',
    'official-DATA-tasks': B / 'scip-correction-official-DATA-tasks-41167673425',
    'actual-review-task': B / 'final-three-DATA-actual-review-task-20261031',
    'preservation-task': B / 'final-three-DATA-ROOT-preservation-task-20261031',
}
BORROW = [R / 'report/data/final-three-jc10-dc05-dc09-20261031', R / N / 'ROOT-controls', R / N / 'official-DATA']
EXPECT = {
    ('preservation-task', 'TASK.md'): '45a118b3431a7b3f692e5f8d26fcea190255d72ce4ffd0cf4f68f65f18c93191',
    ('private-preflight', 'output-manifest.json'): 'ca43930bf15af047756b6af034a3ff7287c6ddfa9dc71b908c8bdff37f76c357',
    ('private-preflight', 'receipt.json'): '16b321588a34f85b86a7810b23e655b2168789ebac2a9aabf08b3c86dcab8a14',
}
LIMIT = 32 * 1024 * 1024


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def walk(root):
    yield root
    if stat.S_ISDIR(root.lstat().st_mode):
        for base, directories, files in os.walk(root, followlinks=False):
            directories.sort(); files.sort()
            for name in directories + files:
                yield Path(base) / name


def snapshot(roots):
    entries = {}; aliases = collections.defaultdict(list)
    for label, root in roots.items():
        for path in walk(root):
            rel = path.relative_to(root).as_posix()
            name = label if rel == '.' else label + '/' + rel
            st = path.lstat()
            row = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                row.update(kind='file', bytes=st.st_size, sha256=sha(path))
                aliases[(st.st_dev, st.st_ino)].append(name)
            elif stat.S_ISDIR(st.st_mode): row['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode): row.update(kind='symlink', link_target=os.readlink(path))
            else: raise RuntimeError('Unsupported input type: ' + str(path))
            entries[name] = row
    return entries, sorted(sorted(group) for group in aliases.values() if len(group) > 1)


def original(name):
    label, _, rel = name.partition('/')
    return ROOTS[label] / rel


def protected():
    files = json.loads((B / 'preserved-worktree.json').read_text())['files']; assert len(files) == 476
    staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
    for path, expected in files.items(): assert sha(R / path) == expected and path not in staged, path
    return {'files': 476, 'exact': True, 'UNSTAGED': True, 'legitimate_unrelated_ROOT_changes_allowed': True}


def main():
    for (label, name), expected in EXPECT.items(): assert sha(ROOTS[label] / name) == expected
    assert not (O / 'candidate').exists(), 'Do not overwrite an earlier capture'
    assert not (R / META).exists() and not (R / N / 'ROOT-record-originals').exists()
    dump(O / 'protected-entry.json', protected())
    entries, aliases = snapshot(ROOTS)
    journal = (O / 'activity.log').open('w')
    journal.write('Captured all ten frozen current roots without source exclusions or recursive link following.\n'); journal.flush()
    freeze = json.loads((ROOTS['preservation-task'] / 'D-freeze.json').read_text())
    d_files = {name.removeprefix('ROOT-integration/'): row for name, row in entries.items() if name.startswith('ROOT-integration/') and row['kind'] == 'file'}
    assert len(freeze) == len(d_files) == 2179 and set(freeze) == set(d_files)
    for name, row in freeze.items(): assert row['bytes'] == d_files[name]['bytes'] and row['sha256'] == d_files[name]['sha256'], name
    maximum = max(row.get('bytes', 0) for row in entries.values())
    assert maximum <= LIMIT, 'Unexpected larger source needs a separate indexed lossless split'
    derived = sorted(name for name, row in entries.items() if row['kind'] == 'directory' and any(x in Path(name).name.lower() for x in ('reconstruct', 'recover', 'dryrun')))
    streams = {name: dict(row, observation_class='CURRENT_SURVIVING_STREAM', new_original_outer_seal_coverage_claim=False)
               for name, row in entries.items() if row['kind'] == 'file' and Path(name).suffix in ('.stdout', '.stderr')}
    authority = {
        'ROOT_judgment_copied_as_existing_data': json.loads((ROOTS['ROOT-integration'] / 'ROOT-SCIP-DATA-judgment.json').read_text()),
        'ROOT_judgment_source_sha256': sha(ROOTS['ROOT-integration'] / 'ROOT-SCIP-DATA-judgment.json'),
        'both_complete_official_DATA_original_roots_captured': True,
        'new_SOURCE_DATA_or_other_approval_vote_supplied': False,
        'existing_ROOT_DATA_accuracy_acceptance_is_not_source_reapproval_feature_admission_or_baseline_transition': True,
        'all_45_theory_bodies_remain_native_deferrals': True, 'both_feature_holds_remain': True,
        'all_current_records_keep_inherited_historical_status': True,
        'current_derived_directory_observations': derived,
        'derived_copies_promoted_to_historical_originals': False,
        'missing_first_pass_or_historical_streams_recovered_authenticated_or_waived': False,
        'inverse_task_draft_reconstruction_remains_labeled_not_authenticated_original': True,
        'terminal_streams_observed_current_without_new_older_outer_seal_claim': streams,
        'original_archive_metadata_scope_unchanged': True,
        'private_preflight_expected_manifest_and_receipt_verified': {name: expected for (label, name), expected in EXPECT.items() if label == 'private-preflight'},
        'D_freeze_regular_files_verified': 2179, 'D_freeze_sha256': sha(ROOTS['preservation-task'] / 'D-freeze.json'),
    }
    dump(O / 'historical-scope-and-current-streams.json', authority)
    available = {}
    for root in BORROW:
        assert root.is_relative_to(R / 'report/data') and stat.S_ISDIR(root.lstat().st_mode)
        for path in walk(root):
            if stat.S_ISREG(path.lstat().st_mode): available.setdefault((path.stat().st_size, sha(path)), path.relative_to(R).as_posix())
    stored = {}; storage = {}; reused = {}
    for name, row in entries.items():
        if row['kind'] != 'file': continue
        key = (row['bytes'], row['sha256'])
        if key in available:
            target = available[key]; reused[target] = {'bytes': key[0], 'sha256': key[1]}
        else:
            if key not in stored:
                target = (N / 'ROOT-record-originals' / (key[1] + ''.join(original(name).suffixes)[-36:])).as_posix()
                path = O / 'candidate' / target; path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), path); os.chmod(path, 0o644)
                assert path.stat().st_size == key[0] and sha(path) == key[1]
                stored[key] = target
            target = stored[key]
        storage[name] = {'target': target, 'bytes': key[0], 'sha256': key[1]}
    scope = {'all_current_surviving_input_paths_included': True, 'source_exclusions': [],
        'existing_source_derived_copies_included_as_current_derived_records': True,
        'all_original_controls_failures_program_versions_and_current_streams_included': True,
        'historical_missing_bytes_authenticated_or_waived': False,
        'new_original_outer_seal_coverage_for_late_streams': False,
        'running_actual_review_output_read_or_captured': False, 'ROOT_preserves_final_actual_review_separately': True,
        'original_archive_metadata_scope_not_extended': True}
    dump(O / 'inventory.json', {'schema': 1, 'source_roots': {label: str(path) for label, path in ROOTS.items()},
        'origin_locators_are_not_recovery_dependencies': True, 'entries': entries, 'known_alias_groups': aliases,
        'scope': scope, 'current_derived_directory_observations': derived,
        'portable_metadata': ['path/type', 'regular bytes', 'mode', 'nanosecond mtime', 'literal link target', 'known within-capture aliases'],
        'not_promised': ['original inode', 'uid/gid', 'atime/ctime', 'ACL/xattrs', 'sparse extents', 'unknown external aliases']})
    dump(O / 'excluded-derived.json', {'scope': scope, 'entries_not_stored_or_reconstructed': {}, 'own_output_reconstruction_is_not_a_new_original': True})
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage, 'new_targets': sorted(stored.values()),
        'borrowed_source_prefixes': [root.relative_to(R).as_posix() for root in BORROW],
        'no_other_borrow_roots_or_live_report_files': True, 'literal_links_recover_from_inventory': True})
    journal.write('Resolved all regular paths to deduplicated verified immutable Git-relative bytes.\n'); journal.flush()
    reconstruction = O / 'reconstruction'; reconstruction.mkdir()
    for name, row in entries.items():
        if row['kind'] == 'directory': (reconstruction / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}; new_targets = set(stored.values())
    for name, row in entries.items():
        path = reconstruction / name
        if row['kind'] == 'file' and name not in followers:
            loc = storage[name]; source = O / 'candidate' / loc['target'] if loc['target'] in new_targets else R / loc['target']
            assert source.stat().st_size == loc['bytes'] and sha(source) == loc['sha256']
            shutil.copyfile(source, path)
        elif row['kind'] == 'symlink': os.symlink(row['link_target'], path)
    for name, leader in followers.items(): os.link(reconstruction / leader, reconstruction / name)
    for name, row in sorted(entries.items(), key=lambda item: item[0].count('/'), reverse=True):
        path = reconstruction / name
        if row['kind'] != 'symlink': os.chmod(path, row['mode'])
        os.utime(path, ns=(row['mtime_ns'], row['mtime_ns']), follow_symlinks=False)
    assert snapshot({label: reconstruction / label for label in ROOTS}) == (entries, aliases)
    assert snapshot(ROOTS) == (entries, aliases)
    for target, row in reused.items(): assert (R / target).stat().st_size == row['bytes'] and sha(R / target) == row['sha256']
    dump(O / 'protected-exit.json', protected())
    counts = collections.Counter(row['kind'] for row in entries.values())
    receipt = {'status': 'PASS_FULL_FRESH_CURRENT_DATA_RECONSTRUCTION_WITH_NO_SOURCE_EXCLUSIONS',
        'included_files': counts['file'], 'included_directories': counts['directory'], 'included_symlinks': counts['symlink'],
        'included_logical_bytes': sum(row.get('bytes', 0) for row in entries.values()), 'known_alias_groups': len(aliases),
        'existing_derived_directory_observations': len(derived), 'excluded_source_paths': 0,
        'D_freeze_regular_files_verified': 2179, 'private_preflight_manifest_and_receipt_bindings_verified': True,
        'new_unique_files': len(stored), 'new_stored_bytes': sum(key[0] for key in stored), 'reused_unique_immutable_files': len(reused),
        'all_paths_types_bytes_modes_ns_mtimes_links_and_known_aliases_verified': True,
        'all_current_sources_and_reused_immutable_targets_unchanged': True,
        'maximum_logical_regular_file_bytes': maximum, 'source_splitting_required': False,
        'absolute_local_source_roots_required_after_publication': False, 'protected_exact_UNSTAGED': 476,
        'both_complete_official_DATA_originals_preserved': True, 'new_review_SOURCE_DATA_or_other_vote': False,
        'historical_limits_unchanged_and_missing_history_not_waived': True,
        'old_program_native_science_solver_build_remote_or_children': False, 'scope': scope}
    dump(O / 'reconstruction.json', receipt)
    journal.write('Complete fresh physical reconstruction and all metadata/alias/source/reused/protected checks PASS.\n'); journal.close()
    (O / 'ROOT-APPLY.md').write_text('''This preserves complete current final-three and official-DATA preparation. It is transport, not a review or new vote. ROOT retains adoption, affected-review acceptance and publication.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and every listed byte using fresh data-only hashing. Do not execute preserve.py or any stored program. Verify absent targets and every reused immutable hash/size, then copy only exact create-only application operations and the four separately mapped terminal controls.

All ten assigned frozen roots are captured without source exclusions: proposal, sealed private preflight, ROOT integration, both complete official DATA reviews, review-A ROOT intake, report task, official-DATA tasks, actual-review task and preservation task. The supplied private-preflight manifest and receipt bindings match. All 2,179 D-freeze regular files match. Current source-derived reconstruction copies remain CURRENT DERIVED; their presence does not authenticate historical originals. Every input control, failure, inert program version and current stream remains captured. The running actual-review output was neither read nor captured; ROOT preserves its completed output separately.

historical-scope-and-current-streams.json preserves ROOT's existing DATA accuracy judgment as data. It supplies no source reapproval, optional-feature admission or baseline transition. All 45 theory bodies remain native deferrals and both holds remain. Missing first-pass and historical streams stay missing and unwaived. Inverse task-draft reconstruction remains labeled rather than authenticated as an original. Current stdout/stderr records are separately bound observations with no new claim of older outer-seal coverage. No missing transcript is fabricated. Original archives keep their own separate metadata scope.

inventory.json records full paths/types/regular bytes/modes/nanosecond mtimes/literal link_target/known within-capture aliases. Symlinks are never followed recursively or flattened. No original inode, uid/gid, atime/ctime, ACL/xattr, sparse extent or unknown external alias promise is made. A fresh complete physical data-only reconstruction verified every included field, all frozen sources and reused targets. Its reconstruction/ output is derived and excluded from publication, not a new original.

storage-map.json.files maps every regular logical path to exactly target, bytes and sha256. Targets are Git-relative. Literal links recover from inventory, not regular byte objects. Equal content is stored once and logical metadata remains independent. Borrowing is restricted to the three assigned immutable report/data prefixes: the final-three payload, current integration ROOT-controls and official-DATA. No live main, chapters, wrappers, README or PDF was borrowed. Recovery after publication requires no original absolute local source root. Every new Git file is at most 32 MiB; no logical source required splitting.

Installed manifest resolution is explicit: candidate/<Git-relative-path> sources resolve from the report repository root after publication; ordinary root artifact names resolve under report/data/final-three-DATA-actual-integration-20261031/ROOT-record/. The exact application operations and four separately mapped terminal-control targets are authoritative. referenced_existing_immutable_files is a dictionary of Git-relative path to bytes and sha256. No installed candidate/ directory beside the manifest is implied.

Preserve all 476 protected originals exact and UNSTAGED. Legitimate ROOT inert metadata/index changes elsewhere are allowed. No saved program execution/import, native/solver/scientific/checker/calculator/producer/reproducer/recovery/build/harness/ROOT/review action, remote/server/status query, shared/Git write, child or new approval vote occurred.
''')
    metadata = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'inventory.json', 'excluded-derived.json',
        'storage-map.json', 'reconstruction.json', 'historical-scope-and-current-streams.json', 'protected-entry.json', 'protected-exit.json', 'ROOT-APPLY.md']
    for name in metadata:
        path = O / 'candidate' / META / name; path.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(O / name, path)
    operations = []
    for path in sorted((O / 'candidate').rglob('*')):
        if path.is_file():
            target = path.relative_to(O / 'candidate').as_posix()
            assert not (R / target).exists() and not (R / target).is_symlink(), target
            assert path.stat().st_size <= LIMIT
            operations.append({'source': path.relative_to(O).as_posix(), 'target': target, 'kind': 'file',
                'bytes': path.stat().st_size, 'sha256': sha(path), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    dump(O / 'APPLICATION-MANIFEST.json', {'operations': operations, 'controls_copied_separately': controls,
        'referenced_existing_immutable_files': reused, 'source_scope': scope, 'derived_own_output_reconstruction_excluded': True, 'shared_mutations_performed': False})
    final = {'MANIFEST.json', 'SEAL.json', 'ready.json'}
    members = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts and not (p.parent == O and p.name in final)]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': sha(p)} for p in sorted(members)},
        'exact_self_controls': sorted(final), 'derived_own_output_tree': 'reconstruction/', 'derived_tree_authority': ['inventory.json', 'reconstruction.json'], 'source_exclusions': []}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_CURRENT_COMPLETE_FINAL_THREE_DATA_ROOT_RECORD', 'manifest_sha256': sha(O / 'MANIFEST.json'),
        'application_manifest_sha256': sha(O / 'APPLICATION-MANIFEST.json'), 'inventory_sha256': sha(O / 'inventory.json'),
        'storage_map_sha256': sha(O / 'storage-map.json'), 'reconstruction_sha256': sha(O / 'reconstruction.json'),
        'historical_scope_sha256': sha(O / 'historical-scope-and-current-streams.json'), 'source_scope_sha256': sha(O / 'excluded-derived.json'), 'new_approval_vote': False}
    dump(O / 'SEAL.json', seal)
    ready = dict(receipt, ready_for_root_apply=True, actual_report_integration_reviewed=False, manifest_sha256=sha(O / 'MANIFEST.json'),
        application_manifest_sha256=sha(O / 'APPLICATION-MANIFEST.json'), seal_sha256=sha(O / 'SEAL.json'), application_operations=len(operations))
    dump(O / 'ready.json', ready)
    for name, row in manifest['files'].items(): assert (O / name).stat().st_size == row['bytes'] and sha(O / name) == row['sha256'], name
    assert sha(O / 'MANIFEST.json') == seal['manifest_sha256']
    print(json.dumps({name: ready[name] for name in ['ready_for_root_apply', 'included_files', 'included_directories', 'included_symlinks',
        'known_alias_groups', 'included_logical_bytes', 'new_unique_files', 'new_stored_bytes', 'reused_unique_immutable_files',
        'application_operations', 'manifest_sha256', 'application_manifest_sha256', 'seal_sha256']}))


if __name__ == '__main__':
    try: main()
    except Exception:
        error = traceback.format_exc(); failure = O / 'failed-attempt-1.json'; assert not failure.exists()
        dump(failure, {'traceback': error, 'candidate_not_overwritten': True, 'input_roots_not_mutated': True})
        raise
