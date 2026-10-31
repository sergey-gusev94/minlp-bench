from pathlib import Path
import collections, hashlib, json, os, shutil, stat, subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'im09-ot03-ROOT-record-preservation-20261031'
N = Path('report/data/im09-ot03-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'proposal': B / 'report-im09-ot03-proposal-20261031',
    'native-preflight': B / 'im09-ot03-root-preflight-20261031/independent',
    'ROOT-integration': B / 'im09-ot03-integration-20261031',
    'custody-task': B / 'im09-ot03-custody-task-20261031',
    'actual-review-task': B / 'im09-ot03-actual-review-task-20261031',
}
BORROW_ROOTS = [R / 'report/data/im09-affine-norm-cycle-shortcut',
                R / 'report/data/ot03-regional-augmented-lagrangian-floors',
                R / N / 'ROOT-controls']


def sha(p):
    result = hashlib.sha256()
    with p.open('rb') as f:
        for data in iter(lambda: f.read(4 * 1024 * 1024), b''):
            result.update(data)
    return result.hexdigest()


def dump(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def walk(root):
    yield root
    if stat.S_ISDIR(root.lstat().st_mode):
        for base, dirs, files in os.walk(root, followlinks=False):
            dirs.sort(); files.sort()
            for name in dirs + files:
                yield Path(base) / name


def entry(p):
    st = p.lstat()
    value = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
    if stat.S_ISREG(st.st_mode):
        value.update(kind='file', bytes=st.st_size, sha256=sha(p))
    elif stat.S_ISDIR(st.st_mode):
        value['kind'] = 'directory'
    elif stat.S_ISLNK(st.st_mode):
        value.update(kind='symlink', target=os.readlink(p))
    else:
        raise RuntimeError('Unsupported physical input type: ' + str(p))
    return value, st


def snapshot(roots, source_exclusion):
    included = {}; excluded = {}; inodes = collections.defaultdict(list)
    for label, root in roots.items():
        for p in walk(root):
            rel = p.relative_to(root)
            name = label if rel.as_posix() == '.' else label + '/' + rel.as_posix()
            item, st = entry(p)
            omit = source_exclusion and label == 'proposal' and rel.parts and rel.parts[0] == 'recovery'
            if omit:
                excluded[name] = item
            else:
                included[name] = item
                if item['kind'] == 'file':
                    inodes[(st.st_dev, st.st_ino)].append(name)
    aliases = sorted(sorted(group) for group in inodes.values() if len(group) > 1)
    return included, excluded, aliases


def original(name):
    label, _, relative = name.partition('/')
    return ROOTS[label] / relative


def protected():
    values = json.loads((B / 'preserved-worktree.json').read_text())['files']
    staged = set(subprocess.check_output([
        'git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'
    ]).decode().split('\0'))
    for name, expected in values.items():
        assert sha(R / name) == expected and name not in staged, name
    return {'files': len(values), 'exact': True, 'UNSTAGED': True,
            'unrelated_ROOT_report_or_index_immobility_required': False}


def main():
    assert not (O / 'candidate').exists(), 'Do not overwrite a prior capture'
    assert not (R / N / 'ROOT-record-originals').exists()
    assert not (R / META).exists()
    log = (O / 'activity.log').open('w')
    def note(message):
        log.write(message + '\n'); log.flush()
    dump(O / 'protected-entry.json', protected())
    included, excluded, aliases = snapshot(ROOTS, True)
    assert included['proposal/component/data']['kind'] == 'symlink'
    assert included['proposal/component/data']['target'] == '../proposed/report/data'
    note('Captured all named frozen inputs; only proposal/recovery is excluded')
    candidates = set()
    for root in BORROW_ROOTS:
        assert root.exists() and root.is_relative_to(R / 'report/data'), root
        for p in walk(root):
            if stat.S_ISREG(p.lstat().st_mode):
                candidates.add(p)
    applied = json.loads((ROOTS['ROOT-integration'] / 'composed-application.json').read_text())
    for operation in applied['operations']:
        relative = Path(operation['target'])
        if relative.parts[:2] == ('report', 'data') and 'actual-review' not in relative.parts:
            p = R / relative
            if p.exists() and stat.S_ISREG(p.lstat().st_mode):
                candidates.add(p)
    available = {}
    for p in sorted(candidates):
        assert p.is_relative_to(R / 'report/data')
        assert 'actual-review' not in p.relative_to(R).parts
        available.setdefault((p.stat().st_size, sha(p)), p.relative_to(R).as_posix())
    stored = {}; storage = {}; reused = {}
    for name, item in included.items():
        if item['kind'] != 'file':
            continue
        key = (item['bytes'], item['sha256'])
        if key in available:
            target = available[key]
            reused[target] = {'bytes': key[0], 'sha256': key[1]}
        else:
            if key not in stored:
                assert key[0] <= 32 * 1024 * 1024, name
                suffix = ''.join(original(name).suffixes)[-36:]
                target = (N / 'ROOT-record-originals' / (key[1] + suffix)).as_posix()
                p = O / 'candidate' / target
                p.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), p); os.chmod(p, 0o644)
                assert sha(p) == key[1]
                stored[key] = target
            target = stored[key]
        storage[name] = {'target': target, 'bytes': key[0], 'sha256': key[1]}
    new_targets = set(stored.values())
    scope = {
        'all_included_surviving_physical_originals': True,
        'only_source_exclusion': 'proposal/recovery/',
        'source_exclusion_is_derived_verification_not_an_additional_original': True,
        'terminal_controls_included': True,
        'proposal_component_data_preserved_as_link_without_following': True,
        'running_actual_review_output_read_or_captured': False,
        'ROOT_preserves_actual_review_separately_after_completion': True,
        'original_proposal_custody_archive_metadata_scope_unchanged': True,
    }
    dump(O / 'inventory.json', {'schema': 1, 'source_roots': {k: str(v) for k, v in ROOTS.items()},
        'origin_locators_are_not_recovery_dependencies': True, 'entries': included,
        'known_alias_groups': aliases, 'scope': scope,
        'portable_metadata': ['path/type', 'bytes', 'mode', 'nanosecond mtime', 'symlink target', 'known within-capture aliases'],
        'not_promised': ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'original inode', 'sparse extents', 'unknown external aliases']})
    dump(O / 'excluded-derived.json', {'scope': scope, 'entries_not_stored_or_reconstructed': excluded})
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage, 'new_targets': sorted(new_targets),
        'borrowed_source_prefixes': [p.relative_to(R).as_posix() for p in BORROW_ROOTS],
        'additional_borrow_candidates': 'Only already applied immutable report/data targets from the frozen composed application',
        'borrowed_live_main_chapters_wrappers_README_or_PDF': False})
    note('Resolved every included regular original to immutable Git-relative bytes')
    recovery = O / 'reconstruction'; recovery.mkdir()
    for name, item in included.items():
        if item['kind'] == 'directory':
            (recovery / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}
    for name, item in included.items():
        p = recovery / name
        if item['kind'] == 'file' and name not in followers:
            loc = storage[name]
            src = O / 'candidate' / loc['target'] if loc['target'] in new_targets else R / loc['target']
            assert src.stat().st_size == loc['bytes'] and sha(src) == loc['sha256']
            shutil.copyfile(src, p)
        elif item['kind'] == 'symlink':
            os.symlink(item['target'], p)
    for name, leader in followers.items():
        os.link(recovery / leader, recovery / name)
    for name, item in sorted(included.items(), key=lambda pair: pair[0].count('/'), reverse=True):
        p = recovery / name
        if item['kind'] != 'symlink':
            os.chmod(p, item['mode'])
        os.utime(p, ns=(item['mtime_ns'], item['mtime_ns']), follow_symlinks=False)
    actual, no_exclusions, actual_aliases = snapshot({k: recovery / k for k in ROOTS}, False)
    assert not no_exclusions and actual == included and actual_aliases == aliases
    after, excluded_after, aliases_after = snapshot(ROOTS, True)
    assert after == included and excluded_after == excluded and aliases_after == aliases
    for target, item in reused.items():
        assert (R / target).stat().st_size == item['bytes'] and sha(R / target) == item['sha256']
    dump(O / 'protected-exit.json', protected())
    counts = collections.Counter(x['kind'] for x in included.values())
    omitted = collections.Counter(x['kind'] for x in excluded.values())
    result = {'status': 'PASS_COMPLETE_FRESH_INCLUDED_DATA_RECONSTRUCTION',
        'included_files': counts['file'], 'included_directories': counts['directory'], 'included_symlinks': counts['symlink'],
        'known_alias_groups': len(aliases), 'included_logical_bytes': sum(x.get('bytes', 0) for x in included.values()),
        'excluded_derived_files': omitted['file'], 'excluded_derived_directories': omitted['directory'],
        'excluded_derived_symlinks': omitted['symlink'], 'new_unique_files': len(stored),
        'new_stored_bytes': sum(k[0] for k in stored), 'reused_unique_immutable_files': len(reused),
        'all_included_paths_bytes_and_declared_metadata': True, 'component_data_symlink_restored_exactly': True,
        'frozen_sources_and_exclusions_unchanged': True, 'all_reused_targets_reverified': True,
        'absolute_local_sources_required_after_publication': False, 'scope': scope,
        'old_program_native_science_solver_build_remote_or_children': False,
        'protected_exact_UNSTAGED': 476, 'new_review_approval_vote': False}
    dump(O / 'reconstruction.json', result)
    note('Complete fresh reconstruction, exact link and source/protection checks PASS')
    log.close()
    (O / 'ROOT-APPLY.md').write_text('''This is preservation of frozen IM09/OT03 preparation, not a review. It supplies no mathematical, SOURCE, DATA, whole-report, performance or release approval.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and every listed byte using fresh data-only hashing. Do not run preserve.py or any stored program. Copy only exact create-only candidate operations and four separately mapped acyclic controls after verifying target absences and all reused immutable hashes/sizes.

inventory.json includes every surviving physical input in the proposal, independent native preflight, ROOT integration, custody-task and actual-review-task roots. Only proposal/recovery/ is excluded as a declared derived verification tree; excluded-derived.json records its exact scope. Terminal controls are included, despite their own acyclic self exclusions. The running actual review output was neither read nor captured and will be preserved separately by ROOT after completion.

The proposal's component/data symlink is preserved as the link text ../proposed/report/data, without following or flattening it. A fresh complete data-only reconstruction verified all included paths/types/bytes/modes/nanosecond mtimes, link targets and known aliases, then reverified all frozen inputs, exclusions and reused targets. The output reconstruction/ is derived and excluded from application. It is fully bound by the inventory and reconstruction receipt.

storage-map.json maps logical regular inputs to exactly target, bytes and sha256, with Git-relative immutable targets. Reused references in APPLICATION-MANIFEST.json are a dictionary path -> {bytes,sha256}. Unmatched contents are stored once under ROOT-record-originals; independent logical path metadata remains in the inventory. No live main, chapter, wrapper, README or live PDF is borrowed. Recovery after publication requires no original absolute local source root.

The portable scope is mode, nanosecond mtime, path/type, bytes, symlink target and known within-capture aliases. It promises no uid/gid, atime/ctime, ACL/xattr, original inode, sparse extents or unknown external aliases. The byte-exact original proposal custody/archive retains its own separately recorded metadata scope; this transport does not rewrite or weaken those original records.

Installed manifest resolution is explicit: candidate/<Git-relative-path> members resolve from the report repository root; other ordinary root artifact names resolve under report/data/im09-ot03-actual-integration-20261031/ROOT-record/. The application manifest preserves the exact source-to-target mapping and the four final control targets. No extra candidate directory beside the installed manifest is implied.

Keep all 476 protected originals exact and UNSTAGED. ROOT may legitimately change unrelated report/index state. There was no shared write, Git mutation, old stored program execution/import, native/scientific/solver/build/harness action, remote or experiment query, or child. ROOT owns application, actual review acceptance and publication.
''')
    meta_names = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'inventory.json',
                  'excluded-derived.json', 'storage-map.json', 'reconstruction.json',
                  'protected-entry.json', 'protected-exit.json', 'ROOT-APPLY.md']
    for name in meta_names:
        p = O / 'candidate' / META / name
        p.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(O / name, p)
    operations = []
    for p in sorted((O / 'candidate').rglob('*')):
        if p.is_file():
            target = p.relative_to(O / 'candidate').as_posix()
            assert not (R / target).exists(), target
            assert p.stat().st_size <= 32 * 1024 * 1024
            operations.append({'source': p.relative_to(O).as_posix(), 'target': target,
                               'bytes': p.stat().st_size, 'sha256': sha(p), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in
                ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    dump(O / 'APPLICATION-MANIFEST.json', {'operations': operations,
        'referenced_existing_immutable_files': reused, 'controls_copied_separately': controls,
        'derived_output_reconstruction_excluded': True, 'source_scope': scope,
        'shared_mutations_performed': False})
    payload = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts
               and p not in [O/'MANIFEST.json', O/'SEAL.json', O/'ready.json']]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': sha(p)} for p in sorted(payload)},
        'exact_self_controls': ['MANIFEST.json', 'SEAL.json', 'ready.json'],
        'derived_output_tree': 'reconstruction/', 'derived_tree_authority': ['inventory.json', 'reconstruction.json']}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_INCLUDED_IM09_OT03_ROOT_RECORD', 'manifest_sha256': sha(O/'MANIFEST.json'),
        'application_manifest_sha256': sha(O/'APPLICATION-MANIFEST.json'), 'inventory_sha256': sha(O/'inventory.json'),
        'storage_map_sha256': sha(O/'storage-map.json'), 'reconstruction_sha256': sha(O/'reconstruction.json'),
        'excluded_scope_sha256': sha(O/'excluded-derived.json'), 'new_review_approval_vote': False}
    dump(O / 'SEAL.json', seal)
    ready = dict(result, ready_for_root_apply=True, actual_report_integration_reviewed=False,
        manifest_sha256=sha(O/'MANIFEST.json'), seal_sha256=sha(O/'SEAL.json'),
        application_manifest_sha256=sha(O/'APPLICATION-MANIFEST.json'), application_operations=len(operations))
    dump(O / 'ready.json', ready)
    for name, item in manifest['files'].items():
        assert (O/name).stat().st_size == item['bytes'] and sha(O/name) == item['sha256']
    assert sha(O/'MANIFEST.json') == seal['manifest_sha256']
    print(json.dumps(ready))


if __name__ == '__main__':
    main()
