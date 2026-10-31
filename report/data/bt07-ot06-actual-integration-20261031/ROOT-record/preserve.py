from pathlib import Path
import collections, hashlib, json, os, shutil, stat, subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'bt07-ot06-ROOT-record-preservation-20261031'
N = Path('report/data/bt07-ot06-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'proposal': B / 'report-bt07-ot06-proposal-20261031',
    'native-preflight': B / 'bt07-ot06-root-preflight-20261031/independent',
    'ROOT-integration': B / 'bt07-ot06-integration-20261031',
    'custody-task': B / 'bt07-ot06-custody-task-20261031',
    'actual-review-task': B / 'bt07-ot06-actual-review-task-20261031',
}
EXCLUDED = {'reconstruction', 'application-dryrun'}
BORROW = [R / 'report/data/bt07-ot06-proposal-20261031', R / N / 'ROOT-controls']
for name in ['work-remaining.json', 'ROOT-application.json']:
    if (R / N / name).is_file():
        BORROW.append(R / N / name)


def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for data in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(data)
    return h.hexdigest()


def dump(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def walk(root):
    yield root
    if root.is_dir() and not root.is_symlink():
        for base, dirs, files in os.walk(root, followlinks=False):
            dirs.sort(); files.sort()
            for name in dirs + files:
                yield Path(base) / name


def item_for(p):
    st = p.lstat()
    item = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
    if stat.S_ISREG(st.st_mode):
        item.update(kind='file', bytes=st.st_size, sha256=sha(p))
    elif stat.S_ISDIR(st.st_mode):
        item['kind'] = 'directory'
    elif stat.S_ISLNK(st.st_mode):
        item.update(kind='symlink', target=os.readlink(p))
    else:
        raise RuntimeError('Unsupported input type: ' + str(p))
    return item, st


def snapshot(roots, apply_source_exclusions):
    included = {}; excluded = {}; inodes = collections.defaultdict(list)
    for label, root in roots.items():
        for p in walk(root):
            rel = p.relative_to(root)
            name = label if rel.as_posix() == '.' else label + '/' + rel.as_posix()
            item, st = item_for(p)
            omit = (apply_source_exclusions and label == 'proposal' and rel.parts
                    and rel.parts[0] in EXCLUDED)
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


def protect():
    values = json.loads((B / 'preserved-worktree.json').read_text())['files']
    staged = set(subprocess.check_output([
        'git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'
    ]).decode().split('\0'))
    for name, expected in values.items():
        assert sha(R / name) == expected and name not in staged, name
    return {'files': len(values), 'exact': True, 'UNSTAGED': True,
            'unrelated_report_or_index_immobility_required': False}


def main():
    assert not (O / 'candidate').exists(), 'Do not overwrite a prior candidate'
    assert not (R / N / 'ROOT-record-originals').exists()
    assert not (R / META).exists()
    log = (O / 'activity.log').open('w')
    def note(message):
        log.write(message + '\n'); log.flush()
    dump(O / 'protected-entry.json', protect())
    included, excluded, aliases = snapshot(ROOTS, True)
    note('Inventoried all named frozen roots and exact declared derived exclusions')
    available = {}
    for root in BORROW:
        assert root.exists(), root
        assert root.is_relative_to(R / 'report/data')
        assert 'actual-review' not in root.relative_to(R).parts
        for p in walk(root):
            if p.is_file() and not p.is_symlink():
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
    note('Assigned Git-relative immutable storage to every included regular original')
    scope = {
        'surviving_originals_only': True,
        'excluded_derived_prefixes': ['proposal/reconstruction/', 'proposal/application-dryrun/'],
        'exclusions_are_not_additional_originals': True,
        'running_actual_review_output_included_or_read': False,
        'actual_review_preserved_separately_by_ROOT_after_completion': True,
        'BT07_missing_r3_r4_generated_originals_recovered': False,
        'BT07_limitation': 'Earlier generated result originals remain lost; existing labeled reconstructions and limitations are preserved as such.',
    }
    dump(O / 'inventory.json', {'schema': 1, 'source_roots': {k: str(v) for k, v in ROOTS.items()},
        'origin_locator_role': 'Advisory only; recovery uses Git-relative storage targets',
        'entries': included, 'known_alias_groups': aliases, 'scope': scope,
        'portable_metadata': ['mode', 'nanosecond mtime', 'path/type', 'symlink target', 'known within-capture aliases'],
        'not_promised': ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'inode identity', 'sparse extents', 'unknown external aliases']})
    dump(O / 'excluded-derived.json', {'scope': scope, 'entries_not_stored_or_reconstructed': excluded})
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage,
        'new_targets': sorted(new_targets),
        'borrowed_roots': [p.relative_to(R).as_posix() for p in BORROW],
        'borrowed_live_main_chapters_README_or_PDF': False,
        'new_unique_files': len(stored), 'reused_unique_files': len(reused)})
    recovery = O / 'reconstruction'; recovery.mkdir()
    for name, item in included.items():
        if item['kind'] == 'directory':
            (recovery / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}
    for name, item in included.items():
        target = recovery / name
        if item['kind'] == 'file' and name not in followers:
            loc = storage[name]
            src = O / 'candidate' / loc['target'] if loc['target'] in new_targets else R / loc['target']
            assert src.stat().st_size == loc['bytes'] and sha(src) == loc['sha256']
            shutil.copyfile(src, target)
        elif item['kind'] == 'symlink':
            os.symlink(item['target'], target)
    for name, leader in followers.items():
        os.link(recovery / leader, recovery / name)
    for name, item in sorted(included.items(), key=lambda pair: pair[0].count('/'), reverse=True):
        p = recovery / name
        if item['kind'] != 'symlink':
            os.chmod(p, item['mode'])
        os.utime(p, ns=(item['mtime_ns'], item['mtime_ns']), follow_symlinks=False)
    recovered, no_exclusions, recovered_aliases = snapshot({k: recovery / k for k in ROOTS}, False)
    assert not no_exclusions and recovered == included and recovered_aliases == aliases
    after, excluded_after, aliases_after = snapshot(ROOTS, True)
    assert after == included and excluded_after == excluded and aliases_after == aliases
    for target, value in reused.items():
        assert (R / target).stat().st_size == value['bytes'] and sha(R / target) == value['sha256']
    dump(O / 'protected-exit.json', protect())
    counts = collections.Counter(x['kind'] for x in included.values())
    omitted = collections.Counter(x['kind'] for x in excluded.values())
    result = {'status': 'PASS_COMPLETE_FRESH_INCLUDED_DATA_RECONSTRUCTION',
        'included_files': counts['file'], 'included_directories': counts['directory'], 'included_symlinks': counts['symlink'],
        'known_alias_groups': len(aliases), 'included_logical_bytes': sum(x.get('bytes', 0) for x in included.values()),
        'excluded_derived_files': omitted['file'], 'excluded_derived_directories': omitted['directory'],
        'new_unique_files': len(stored), 'new_stored_bytes': sum(k[0] for k in stored),
        'reused_unique_immutable_files': len(reused), 'every_included_path_byte_and_declared_metadata': True,
        'frozen_sources_and_exclusions_unchanged': True, 'all_reused_targets_reverified': True,
        'absolute_local_source_required_for_recovery': False, 'scope': scope,
        'saved_program_native_solver_science_external_actions_or_children': False,
        'protected_exact_UNSTAGED': 476, 'new_review_approval_vote': False}
    dump(O / 'reconstruction.json', result)
    note('Full included reconstruction, frozen-source/target checks and protection checks PASS')
    log.close()
    (O / 'ROOT-APPLY.md').write_text('''This handoff preserves surviving frozen preparation for BT07/OT06. It is not a review and supplies no mathematical, SOURCE, DATA, whole-report, performance or release approval.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and all listed bytes with fresh data-only hashing. Do not run preserve.py or any stored program. Copy only the exact create-only candidate operations and four separately mapped acyclic controls after checking absences and every required reused immutable target.

inventory.json covers the named frozen proposal, independent native preflight, ROOT integration, custody-task and actual-review-task roots. Only the proposal's declared reconstruction/ and application-dryrun/ trees are excluded as derived non-originals; excluded-derived.json indexes their exact captured scope and metadata. The running actual review's mutable output was neither read nor captured. ROOT will preserve that separate output after completion. Every surviving included input, task, failure/history, script, candidate, render, readback and postimage is retained.

BT07's missing r3/r4 generated result originals remain lost. This transport preserves the existing labeled reconstructions and disclosures; it does not recover or authenticate the missing originals. Complete preservation means the explicitly included surviving physical inputs, not absent historical files or excluded scratch reconstructions.

storage-map.json maps each included regular original to exactly target, bytes and sha256, with a Git-relative immutable storage target. APPLICATION-MANIFEST.json separately maps each reused path to its expected bytes and hash. Unmatched contents are stored once under ROOT-record-originals, with independent original path metadata retained. The inventory preserves mode, nanosecond mtime, path/type, symlink target and known within-capture aliases. It promises no uid/gid, atime/ctime, ACL/xattr, inode identity, sparse extents or unknown external aliases.

A fresh complete data-only reconstruction verified every included path, byte, declared metadata field and alias, followed by complete unchanged-source/exclusion and reused-target checks. The output reconstruction/ is derived and excluded from application. After publication, recovery needs the immutable Git-relative targets and inventory, not the original absolute local roots. No live main, chapter, wrapper, README or live PDF is a borrowed storage target.

Installed manifest resolution: candidate/<Git-relative-path> members resolve from the report repository root. Other ordinary root artifact names resolve under report/data/bt07-ot06-actual-integration-20261031/ROOT-record/. The application manifest retains the exact source-to-target mapping, and the four final controls have explicit targets there. No extra candidate directory beside the installed manifest is implied.

Keep all 476 protected report originals exact and UNSTAGED. ROOT may legitimately change other report/index state. There was no shared write, Git mutation, old saved program execution, native/scientific/solver/build/harness action, remote/experiment query or child agent. ROOT owns application, actual review acceptance and publication.
''')
    names = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'inventory.json',
             'excluded-derived.json', 'storage-map.json', 'reconstruction.json',
             'protected-entry.json', 'protected-exit.json', 'ROOT-APPLY.md']
    for name in names:
        out = O / 'candidate' / META / name
        out.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(O / name, out)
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
        'no_shared_mutations_performed': True})
    payload = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts
               and p not in [O/'MANIFEST.json', O/'SEAL.json', O/'ready.json']]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': sha(p)} for p in sorted(payload)},
        'exact_self_controls': ['MANIFEST.json', 'SEAL.json', 'ready.json'],
        'derived_output_tree': 'reconstruction/', 'derived_tree_authority': ['inventory.json', 'reconstruction.json']}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_SURVIVING_INCLUDED_ROOT_RECORD', 'manifest_sha256': sha(O/'MANIFEST.json'),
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
