from pathlib import Path
import collections, hashlib, json, os, shutil, stat, subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'bt11-dc02-ROOT-record-preservation-20261031'
N = Path('report/data/bt11-dc02-actual-integration-20261031')
META = N / 'ROOT-record'
ROOTS = {
    'ROOT-integration': B / 'bt11-dc02-integration-20261031',
    'actual-review': B / 'bt11-dc02-actual-review-20261031',
}
BORROW = [R / N,
          R / 'report/data/bt11-laminar-derivative-screening/packet',
          R / 'report/data/dc02-ordered-scalar-guard-network/packet',
          R / 'report/data/bt11-dc02-proposal-support',
          R / 'report/data/correction-dc10-actual-integration-20261031/work-remaining.json',
          R / 'report/data/correction-dc10-actual-integration-20261031/root-integration.json']


def sha(p):
    value = hashlib.sha256()
    with p.open('rb') as f:
        for data in iter(lambda: f.read(4 * 1024 * 1024), b''):
            value.update(data)
    return value.hexdigest()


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


def snapshot(roots):
    result = {}; aliases = collections.defaultdict(list)
    for label, root in roots.items():
        for p in walk(root):
            st = p.lstat(); rel = p.relative_to(root).as_posix()
            name = label if rel == '.' else label + '/' + rel
            item = {'mode': stat.S_IMODE(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if stat.S_ISREG(st.st_mode):
                item.update(kind='file', bytes=st.st_size, sha256=sha(p))
                aliases[(st.st_dev, st.st_ino)].append(name)
            elif stat.S_ISDIR(st.st_mode):
                item['kind'] = 'directory'
            elif stat.S_ISLNK(st.st_mode):
                item.update(kind='symlink', target=os.readlink(p))
            else:
                raise RuntimeError('Unsupported source type: ' + str(p))
            result[name] = item
    return result, sorted(sorted(v) for v in aliases.values() if len(v) > 1)


def original(name):
    label, _, rel = name.partition('/')
    return ROOTS[label] / rel


def protected():
    values = json.loads((B / 'preserved-worktree.json').read_text())['files']
    staged = set(subprocess.check_output([
        'git', '-C', str(R), 'diff', '--cached', '--name-only', '-z'
    ]).decode().split('\0'))
    for name, expected in values.items():
        assert sha(R / name) == expected and name not in staged, name
    return {'files': len(values), 'exact': True, 'UNSTAGED': True,
            'global_report_or_index_immobility_required': False}


def main():
    assert not (O / 'candidate').exists(), 'Never overwrite a prior capture'
    assert not (R / N / 'ROOT-record-originals').exists()
    assert not (R / META).exists()
    log = (O / 'activity.log').open('w')
    def note(message):
        log.write(message + '\n'); log.flush()
    dump(O / 'protected-entry.json', protected())
    entries, aliases = snapshot(ROOTS)
    note('Captured all frozen ROOT work and actual-review originals')
    available = {}
    for root in BORROW:
        assert root.exists(), root
        assert root.is_relative_to(R / 'report/data')
        for p in walk(root):
            if p.is_file() and not p.is_symlink():
                available.setdefault((p.stat().st_size, sha(p)), p.relative_to(R).as_posix())
    stored = {}; storage = {}; reused = {}
    for name, item in entries.items():
        if item['kind'] != 'file':
            continue
        key = (item['bytes'], item['sha256'])
        if key in available:
            target = available[key]; kind = 'existing_immutable_report_data'
            reused[target] = {'bytes': key[0], 'sha256': key[1]}
        else:
            if key not in stored:
                assert key[0] <= 32 * 1024 * 1024, name
                suffix = ''.join(original(name).suffixes)[-36:]
                target = (N / 'ROOT-record-originals' / (key[1] + suffix)).as_posix()
                out = O / 'candidate' / target
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original(name), out); os.chmod(out, 0o644)
                assert sha(out) == key[1]
                stored[key] = target
            target = stored[key]; kind = 'new_candidate_file'
        storage[name] = {'target': target, 'storage': kind,
                         'bytes': item['bytes'], 'sha256': item['sha256']}
    note('Resolved bytes using immutable data targets and unmatched unique copies')
    limits = ['uid/gid', 'atime/ctime', 'ACL/xattrs', 'sparse extents',
              'inode identity', 'unknown external hardlink aliases']
    dump(O / 'inventory.json', {'schema': 1, 'source_roots': {k: str(v) for k, v in ROOTS.items()},
        'source_locator_role': 'Advisory origin only; published recovery uses Git-relative storage targets',
        'entries': entries, 'known_alias_groups': aliases,
        'portable_metadata': ['mode', 'nanosecond mtime', 'path/type', 'symlink target', 'known aliases'],
        'not_promised': limits})
    dump(O / 'storage-map.json', {'schema': 1, 'files': storage,
        'borrowed_source_prefixes': [p.relative_to(R).as_posix() for p in BORROW],
        'borrowed_live_main_chapters_README_or_PDF': False,
        'new_unique_files': len(stored), 'reused_unique_files': len(reused)})
    recovery = O / 'reconstruction'; recovery.mkdir()
    for name, item in entries.items():
        if item['kind'] == 'directory':
            (recovery / name).mkdir(parents=True, exist_ok=True)
    followers = {name: group[0] for group in aliases for name in group[1:]}
    for name, item in entries.items():
        target = recovery / name
        if item['kind'] == 'file' and name not in followers:
            loc = storage[name]
            src = R / loc['target'] if loc['storage'] == 'existing_immutable_report_data' else O / 'candidate' / loc['target']
            assert src.stat().st_size == item['bytes'] and sha(src) == item['sha256']
            shutil.copyfile(src, target)
        elif item['kind'] == 'symlink':
            os.symlink(item['target'], target)
    for name, leader in followers.items():
        os.link(recovery / leader, recovery / name)
    for name, item in sorted(entries.items(), key=lambda pair: pair[0].count('/'), reverse=True):
        target = recovery / name
        if item['kind'] != 'symlink':
            os.chmod(target, item['mode'])
        os.utime(target, ns=(item['mtime_ns'], item['mtime_ns']), follow_symlinks=False)
    actual, actual_aliases = snapshot({k: recovery / k for k in ROOTS})
    assert actual == entries and actual_aliases == aliases, 'Full reconstruction differs'
    after, after_aliases = snapshot(ROOTS)
    assert after == entries and after_aliases == aliases, 'Frozen source changed'
    for target, item in reused.items():
        assert (R / target).stat().st_size == item['bytes'] and sha(R / target) == item['sha256']
    dump(O / 'protected-exit.json', protected())
    counts = collections.Counter(x['kind'] for x in entries.values())
    result = {'status': 'PASS_COMPLETE_FRESH_DATA_RECONSTRUCTION', 'files': counts['file'],
        'directories': counts['directory'], 'symlinks': counts['symlink'], 'known_alias_groups': len(aliases),
        'logical_original_bytes': sum(x.get('bytes', 0) for x in entries.values()),
        'new_unique_files': len(stored), 'new_stored_bytes': sum(k[0] for k in stored),
        'reused_unique_immutable_files': len(reused), 'all_original_paths_bytes_and_portable_metadata': True,
        'frozen_sources_unchanged': True, 'reused_storage_reverified': True,
        'absolute_local_sources_required_after_publication': False, 'derived_reconstruction_excluded': True,
        'no_saved_program_native_solver_or_scientific_execution': True,
        'no_new_SOURCE_DATA_math_whole_report_or_native_vote': True, 'protected_exact_UNSTAGED': 476}
    dump(O / 'reconstruction.json', result)
    note('Complete fresh data reconstruction, source recheck and protection checks PASS')
    log.close()
    (O / 'ROOT-APPLY.md').write_text('''This is data preservation for frozen ROOT work and its accepted affected review. It supplies no mathematical, SOURCE, DATA, whole-report, performance or native-release vote.

Verify ready.json, SEAL.json, MANIFEST.json and every listed byte with fresh data-only hashing. Do not execute preserve.py or stored programs. APPLICATION-MANIFEST.json gives exact create-only candidate copies and four separately copied acyclic controls. Reused immutable report/data files are required recovery inputs; verify their exact hashes/sizes from the storage map before application or publication. No live main, chapter, wrapper, README or live PDF is borrowed.

inventory.json covers every physical original in both frozen roots, including failed partial postimages/history, scripts, logs, checks, rendered pages, the captured actual PDF and final dispositions. storage-map.json gives each regular original a Git-relative immutable target and hash. Unmatched contents are stored once under ROOT-record-originals; repeated logical paths retain independent metadata and alias identities. Modes, nanosecond mtimes, paths/types, symlink targets and known within-snapshot aliases are preserved. No uid/gid, atime/ctime, ACL/xattr, sparse-extent, inode or unknown-external-alias promise is made.

A complete fresh data-only reconstruction checked every original path, byte, declared metadata field and known alias, then rechecked both frozen roots and every reused immutable target unchanged. reconstruction/ is a derived check tree and is excluded from application. Its entire content is recoverable from the inventory and published storage targets, without the original absolute local roots.

Installed manifest resolution is explicit: MANIFEST.json members named candidate/<Git-relative-path> resolve to that path from the report repository root. Other ordinary root artifact names resolve inside report/data/bt11-dc02-actual-integration-20261031/ROOT-record/. APPLICATION-MANIFEST.json preserves the exact source-to-target mapping. The four final controls retain their stated ROOT-record targets. Thus the installed manifest is a logical source inventory, not a claim that an extra candidate directory exists beside it.

Only ROOT may apply or publish this handoff. Check target absences and every reused immutable byte; refuse conflicts rather than refreshing guards. Copy candidate operations and the four controls, not reconstruction/. Keep all 476 protected files exact and UNSTAGED. Legitimate unrelated report/index changes are permitted. No shared write, Git mutation, native/scientific program, solver, build, experiment or child occurred.
''')
    names = ['TASK.md', 'preserve.py', 'incidents.md', 'activity.log', 'protected-entry.json',
             'protected-exit.json', 'inventory.json', 'storage-map.json', 'reconstruction.json', 'ROOT-APPLY.md']
    for name in names:
        target = O / 'candidate' / META / name
        target.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(O / name, target)
    operations = []
    for p in sorted((O / 'candidate').rglob('*')):
        if p.is_file():
            target = p.relative_to(O / 'candidate').as_posix()
            assert not (R / target).exists(), target
            operations.append({'source': p.relative_to(O).as_posix(), 'target': target,
                'bytes': p.stat().st_size, 'sha256': sha(p), 'require_absent': True})
    controls = {name: (META / name).as_posix() for name in
                ['APPLICATION-MANIFEST.json', 'MANIFEST.json', 'SEAL.json', 'ready.json']}
    dump(O / 'APPLICATION-MANIFEST.json', {'operations': operations,
        'referenced_existing_immutable_files': reused, 'controls_copied_separately': controls,
        'derived_reconstruction_excluded': True, 'no_shared_mutations_performed': True})
    payload = [p for p in O.rglob('*') if p.is_file() and 'reconstruction' not in p.relative_to(O).parts
               and p not in [O/'MANIFEST.json', O/'SEAL.json', O/'ready.json']]
    manifest = {'files': {p.relative_to(O).as_posix(): {'bytes': p.stat().st_size, 'sha256': sha(p)} for p in sorted(payload)},
        'exact_self_controls': ['MANIFEST.json', 'SEAL.json', 'ready.json'],
        'derived_tree': 'reconstruction/', 'derived_tree_authority': ['inventory.json', 'reconstruction.json']}
    dump(O / 'MANIFEST.json', manifest)
    seal = {'status': 'SEALED_COMPLETE_ROOT_RECORD', 'manifest_sha256': sha(O/'MANIFEST.json'),
        'application_manifest_sha256': sha(O/'APPLICATION-MANIFEST.json'), 'inventory_sha256': sha(O/'inventory.json'),
        'storage_map_sha256': sha(O/'storage-map.json'), 'reconstruction_sha256': sha(O/'reconstruction.json'),
        'no_new_scientific_SOURCE_DATA_whole_report_vote': True}
    dump(O / 'SEAL.json', seal)
    ready = dict(result, ready_for_root_apply=True, actual_report_integration_reviewed=False,
        manifest_sha256=sha(O/'MANIFEST.json'), seal_sha256=sha(O/'SEAL.json'),
        application_manifest_sha256=sha(O/'APPLICATION-MANIFEST.json'), application_operations=len(operations))
    dump(O / 'ready.json', ready)
    for name, item in manifest['files'].items():
        assert sha(O/name) == item['sha256'] and (O/name).stat().st_size == item['bytes']
    assert sha(O/'MANIFEST.json') == seal['manifest_sha256']
    print(json.dumps(ready))


if __name__ == '__main__':
    main()
