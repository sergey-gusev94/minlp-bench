from pathlib import Path
import collections, hashlib, json, os, shutil, stat, subprocess, time

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'bt11-dc02-preparation-preservation-20261031'
N = Path('report/data/bt11-dc02-actual-integration-20261031')
META = N / 'preparation-preservation'
ROOTS = {
    'proposal': B / 'report-bt11-dc02-proposal-20261031',
    'root-preflight': B / 'bt11-dc02-root-preflight-20261031',
}
BORROW = [
    R / 'report/data/bt11-laminar-derivative-screening/packet',
    R / 'report/data/dc02-ordered-scalar-guard-network/packet',
    R / 'report/data/bt11-dc02-proposal-support',
]


def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda: f.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def dump(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def paths(root):
    yield root
    for parent, dirs, files in os.walk(root, followlinks=False):
        dirs.sort()
        files.sort()
        for name in dirs + files:
            yield Path(parent) / name


def inventory():
    entries = {}
    inodes = collections.defaultdict(list)
    for label, root in ROOTS.items():
        for p in paths(root):
            st = p.lstat()
            relative = p.relative_to(root).as_posix()
            name = label if relative == '.' else label + '/' + relative
            item = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                item.update(kind='file', bytes=st.st_size, sha256=digest(p))
                inodes[(st.st_dev, st.st_ino)].append(name)
            elif stat.S_ISDIR(st.st_mode):
                item['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode):
                item.update(kind='symlink', target=os.readlink(p))
            else:
                raise RuntimeError('Unsupported original file type: ' + str(p))
            entries[name] = item
    aliases = sorted(sorted(group) for group in inodes.values() if len(group) > 1)
    return entries, aliases


def original(name):
    label, _, relative = name.partition('/')
    return ROOTS[label] / relative


def protect():
    authority = json.loads((B / 'preserved-worktree.json').read_text())['files']
    staged = set(subprocess.check_output([
        'git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'
    ]).decode().split('\0'))
    for name, expected in authority.items():
        assert digest(R / name) == expected, name
        assert name not in staged, name
    return {'protected_files': len(authority), 'exact': True, 'UNSTAGED': True,
            'whole_report_HEAD_or_index_immobility_claim': False}


def main():
    assert not (O / 'candidate').exists(), 'Do not overwrite an earlier candidate'
    assert not (R / N / 'preparation-originals').exists()
    assert not (R / META).exists()
    log = (O / 'activity.log').open('w')
    def note(value):
        log.write(value + '\n')
        log.flush()
    dump(O / 'protected-entry.json', protect())
    entries, aliases = inventory()
    note('Captured complete source inventory: ' + str(len(entries)) + ' entries')
    borrowed = {}
    for root in BORROW:
        assert root.is_dir(), root
        for p in paths(root):
            if p.is_file() and not p.is_symlink():
                key = (p.stat().st_size, digest(p))
                borrowed.setdefault(key, p.relative_to(R).as_posix())
    note('Authenticated immutable applied storage candidates: ' + str(len(borrowed)))
    storage = {}
    objects = {}
    reused = set()
    for name, item in entries.items():
        if item['kind'] != 'file':
            continue
        key = (item['bytes'], item['sha256'])
        if key in borrowed:
            target = borrowed[key]
            reused.add(target)
            location = {'target': target, 'storage': 'existing_immutable_report_file'}
        else:
            if key not in objects:
                assert item['bytes'] <= 32 * 1024 * 1024, name
                suffix = ''.join(original(name).suffixes)[-36:]
                target = (N / 'preparation-originals' / (item['sha256'] + suffix)).as_posix()
                out = O / 'candidate' / target
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), out)
                os.chmod(out, 0o644)
                assert digest(out) == item['sha256']
                objects[key] = target
            location = {'target': objects[key], 'storage': 'new_candidate_file'}
        storage[name] = dict(location, bytes=item['bytes'], sha256=item['sha256'])
    note('Resolved all original bytes: ' + str(len(reused)) + ' existing immutable files, '
         + str(len(objects)) + ' unmatched unique objects')
    frozen = {'schema': 1, 'source_roots': {k: str(v) for k, v in ROOTS.items()},
              'source_locator_role': 'Original locators only; recovery uses Git-relative storage targets',
              'entries': entries, 'known_alias_groups': aliases,
              'portable_metadata': ['mode', 'nanosecond mtime', 'path/type', 'symlink target', 'known within-snapshot hardlink aliases'],
              'not_promised': ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'sparse extents', 'inode identity', 'unknown external aliases']}
    dump(O / 'inventory.json', frozen)
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage,
         'borrowed_roots': [p.relative_to(R).as_posix() for p in BORROW],
         'mutable_live_main_chapter_wrapper_README_borrowed': False,
         'new_unique_objects': len(objects), 'existing_unique_files': len(reused)})
    recovery = O / 'reconstruction'
    assert not recovery.exists()
    recovery.mkdir()
    for name, item in entries.items():
        if item['kind'] == 'directory':
            (recovery / name).mkdir(parents=True, exist_ok=True)
    leaders = {name: group[0] for group in aliases for name in group[1:]}
    for name, item in entries.items():
        target = recovery / name
        if item['kind'] == 'file':
            if name in leaders:
                continue
            loc = storage[name]
            source = R / loc['target'] if loc['storage'] == 'existing_immutable_report_file' else O / 'candidate' / loc['target']
            assert digest(source) == loc['sha256'] and source.stat().st_size == loc['bytes']
            shutil.copyfile(source, target)
        elif item['kind'] == 'symlink':
            os.symlink(item['target'], target)
    for name, leader in leaders.items():
        os.link(recovery / leader, recovery / name)
    for name, item in sorted(entries.items(), key=lambda v: v[0].count('/'), reverse=True):
        p = recovery / name
        if item['kind'] != 'symlink':
            os.chmod(p, item['mode'])
        os.utime(p, ns=(item['mtime_ns'], item['mtime_ns']), follow_symlinks=False)
    recovered = {}
    recovered_inodes = collections.defaultdict(list)
    for label in ROOTS:
        root = recovery / label
        for p in paths(root):
            st = p.lstat(); rel = p.relative_to(root).as_posix()
            name = label if rel == '.' else label + '/' + rel
            item = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                item.update(kind='file', bytes=st.st_size, sha256=digest(p))
                recovered_inodes[(st.st_dev, st.st_ino)].append(name)
            elif stat.S_ISDIR(st.st_mode):
                item['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode):
                item.update(kind='symlink', target=os.readlink(p))
            else:
                raise RuntimeError('Unexpected recovered type')
            recovered[name] = item
    assert recovered == entries, 'Recovered file/directory/byte/metadata set differs'
    assert sorted(sorted(g) for g in recovered_inodes.values() if len(g) > 1) == aliases
    after, after_aliases = inventory()
    assert after == entries and after_aliases == aliases, 'Source roots changed'
    dump(O / 'protected-exit.json', protect())
    counts = collections.Counter(x['kind'] for x in entries.values())
    receipt = {'status': 'PASS_COMPLETE_FRESH_DATA_RECONSTRUCTION', 'files': counts['file'],
        'directories': counts['directory'], 'symlinks': counts['symlink'], 'known_alias_groups': len(aliases),
        'original_file_bytes': sum(x.get('bytes', 0) for x in entries.values()),
        'new_stored_unique_files': len(objects), 'new_stored_bytes': sum(k[0] for k in objects),
        'reused_unique_immutable_files': len(reused), 'every_original_path_byte_and_declared_metadata': True,
        'source_roots_unchanged': True, 'reconstruction_requires_absolute_local_sources': False,
        'saved_program_execution_or_import': False, 'new_scientific_SOURCE_DATA_whole_report_vote': False,
        'protected_exact_UNSTAGED': 476}
    dump(O / 'reconstruction.json', receipt)
    note('Fresh complete reconstruction and source recheck PASS')
    log.close()
    instructions = '''This is preparation preservation only, not mathematical, SOURCE, DATA, whole-report or release approval.

Verify ready.json, SEAL.json, MANIFEST.json, APPLICATION-MANIFEST.json and all listed bytes with fresh data-only hashing. Do not run preserve.py or any stored program to apply this handoff. ROOT owns actual application and publication.

The application manifest copies exact candidate files into absent report targets. The four acyclic controls are copied separately to the stated preparation-preservation prefix after their bindings verify. Existing immutable application files are required referenced bytes, not new copies. Verify every reused target hash and size before claiming this transport complete. Never borrow the live main, chapter, wrapper or README.

inventory.json records every logical original in the complete proposal and independent preflight, including recovery/recovery-v2 physical outputs, both custody generations, failed candidates, tasks, checks and controls. storage-map.json maps every regular original file to exact Git-relative bytes. Unmatched content is stored once under preparation-originals; repeated content retains separate original metadata in the inventory. Known aliases, paths, types, modes and nanosecond mtimes are retained. There is no uid/gid, atime/ctime, ACL/xattr, sparse-extent, inode-identity or unknown-external-alias promise.

A fresh complete data-only reconstruction verified every original path, byte, stated metadata field and known alias, then reverified both source trees unchanged. The private reconstruction tree is derived evidence and is excluded from application/publication. Its complete content is bound by the inventory and reconstruction receipt and can be independently recreated from published immutable targets and copied candidate bytes. No absolute local source path is required for recovery after publication.

Apply only after all target absences/bytes and referenced immutable application files authenticate. Preserve all476protected originals exact and UNSTAGED. ROOT may legitimately change other report or index state; this handoff supplies no global immobility requirement, staging action, solver experiment, baseline/tag/default move or merge.
'''
    (O / 'ROOT-APPLY.md').write_text(instructions.replace('all476protected', 'all 476 protected'))
    meta_names = ['inventory.json', 'storage-map.json', 'reconstruction.json', 'protected-entry.json',
        'protected-exit.json', 'activity.log', 'TASK.md', 'preserve.py', 'incidents.md', 'ROOT-APPLY.md']
    for name in meta_names:
        source = O / name; target = O / 'candidate' / META / name
        target.parent.mkdir(parents=True, exist_ok=True);shutil.copy2(source, target)
    operations = []
    for p in sorted((O / 'candidate').rglob('*')):
        if p.is_file():
            target = p.relative_to(O / 'candidate').as_posix()
            assert not (R / target).exists(), target
            operations.append({'source': p.relative_to(O).as_posix(), 'target': target,
                'bytes': p.stat().st_size, 'sha256': digest(p), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    app = {'schema': 1, 'operations': operations, 'referenced_existing_immutable_files': sorted(reused),
        'controls_copied_separately': controls, 'derived_reconstruction_tree_excluded': True,
        'shared_report_mutations_performed': False}
    dump(O / 'APPLICATION-MANIFEST.json', app)
    published = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts
                 and p.name not in ['MANIFEST.json', 'SEAL.json', 'ready.json']]
    # Only root controls are excluded; historical copies remain indexed.
    published = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts
                 and p not in [O/'MANIFEST.json', O/'SEAL.json', O/'ready.json']]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': digest(p)} for p in sorted(published)},
        'derived_tree': 'reconstruction/', 'derived_tree_authority': ['inventory.json', 'reconstruction.json'],
        'exact_self_controls': ['MANIFEST.json', 'SEAL.json', 'ready.json']}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_COMPLETE_PREPARATION_RECONSTRUCTION',
        'manifest_sha256': digest(O/'MANIFEST.json'), 'application_manifest_sha256': digest(O/'APPLICATION-MANIFEST.json'),
        'inventory_sha256': digest(O/'inventory.json'), 'storage_map_sha256': digest(O/'storage-map.json'),
        'reconstruction_sha256': digest(O/'reconstruction.json'), 'new_scientific_SOURCE_DATA_whole_report_vote': False}
    dump(O / 'SEAL.json', seal)
    ready = dict(receipt, ready_for_root_apply=True, actual_report_integration_reviewed=False,
        manifest_sha256=digest(O/'MANIFEST.json'), seal_sha256=digest(O/'SEAL.json'),
        application_manifest_sha256=digest(O/'APPLICATION-MANIFEST.json'), application_operations=len(operations))
    dump(O / 'ready.json', ready)
    for name, item in manifest['files'].items():
        assert digest(O/name) == item['sha256'] and (O/name).stat().st_size == item['bytes']
    print(json.dumps(ready))


if __name__ == '__main__':
    main()
