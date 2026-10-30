#!/usr/bin/env python3
"""Read-only checks of storage, copied control subjects and exact Git blob bytes."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess

COMMIT = '636ec0144a52910bc9a98f7e78457dd47e7ba715'
REPOSITORY = 'sergey-gusev94/minlp-bench'
PREFIX = 'report/data/jc04-official-DATA-41048856763'
JUDGMENT_SHA = 'c6002425b2dedf3da25dfa026ae13f11c046141b1d985cda1e3e6db5c443e959'
CANDIDATE = '8cb2898625bb82136e9276f7037ace461912f7fb'
BASELINE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
RUN = '41048856763'


def require(test, detail):
    if not test:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_text())


def safe_relative(name):
    path = PurePosixPath(name)
    require(not path.is_absolute() and path.as_posix() == name and
            all(p not in ('', '.', '..') for p in path.parts), 'Unsafe relative path: ' + name)
    return path


def local_path(root, published):
    safe_relative(published)
    require(published.startswith(PREFIX + '/'), 'Path outside transport prefix: ' + published)
    path = root / published[len(PREFIX) + 1:]
    require(path.is_file() and not path.is_symlink(), 'Missing regular payload: ' + published)
    require(root.resolve() in path.resolve().parents, 'Payload escapes root: ' + published)
    return path


def verify_bytes(data, expected, label):
    require(len(data) == expected['bytes'] and sha(data) == expected['sha256'], 'Byte mismatch: ' + label)


class GitBlobs:
    def __init__(self, repo):
        self.repo = repo
        raw = subprocess.check_output(['git', '-C', str(repo), 'ls-tree', '-r', '-z', COMMIT])
        self.tree = {}
        for entry in raw.split(b'\0'):
            if entry:
                meta, name = entry.split(b'\t', 1)
                mode, kind, oid = meta.decode().split()
                if kind == 'blob':
                    self.tree[name.decode()] = (mode, oid)
        self.process = subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'],
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.cache = {}

    def verify(self, reference):
        require(reference['repository'] == REPOSITORY and reference['commit'] == COMMIT,
                'Wrong Git repository identity or commit')
        name = safe_relative(reference['path']).as_posix()
        require(self.tree.get(name) == (reference['mode'], reference['blob']), 'Git tree mismatch: ' + name)
        require(reference['mode'] in ('100644', '100755'), 'Git symlink or unsupported mode: ' + name)
        oid = reference['blob']
        if oid not in self.cache:
            self.process.stdin.write((oid + '\n').encode())
            self.process.stdin.flush()
            header = self.process.stdout.readline().decode().split()
            require(len(header) == 3 and header[:2] == [oid, 'blob'], 'Invalid Git blob header')
            remaining = size = int(header[2])
            h = hashlib.sha256()
            while remaining:
                block = self.process.stdout.read(min(remaining, 1048576))
                require(bool(block), 'Truncated Git blob')
                remaining -= len(block)
                h.update(block)
            require(self.process.stdout.read(1) == b'\n', 'Invalid Git blob delimiter')
            self.cache[oid] = (size, h.hexdigest())
        require(self.cache[oid] == (reference['bytes'], reference['sha256']), 'Git blob content mismatch: ' + name)

    def close(self):
        self.process.stdin.close()
        require(self.process.wait() == 0, 'Git reader failed')


def verify(root, repo):
    root = root.resolve()
    transport = read_json(root / 'transport.json')
    require(transport['published_commit'] == COMMIT and transport['published_repository'] == REPOSITORY,
            'Wrong transport subject')
    require(transport['omissions'] == [], 'Transport omits original files')
    package = transport['package_files']
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    require(actual == set(package) | {'transport.json'}, 'Physical package closure differs')
    for name, expected in package.items():
        path = local_path(root, PREFIX + '/' + safe_relative(name).as_posix())
        verify_bytes(path.read_bytes(), expected, name)
    controls = read_json(root / 'role-controls.json')
    groups = {role: {} for role in ('a', 'b', 'ROOT', 'release')}
    physical_paths = set()
    actions = Counter()
    git = GitBlobs(repo)
    try:
        for entry in transport['files']:
            group, original = entry['group'], entry['original_path']
            safe_relative(original)
            require(group in groups and original not in groups[group], 'Duplicate or unknown original')
            groups[group][original] = entry
            require(entry['source_kind'] == 'regular-file', 'Unexpected symlink source; explicit new treatment required')
            action = entry['action']
            actions[action] += 1
            if action == 'immutable-published-Git-reference':
                reference = entry['reference']
                expected_prefix = 'published/' if group == 'a' else 'published636/' if group == 'b' else None
                require(expected_prefix is not None and original.startswith(expected_prefix), 'Git ref outside copied publication')
                require(reference['path'] == original[len(expected_prefix):], 'Wrong Git prefix translation')
                git.verify(reference)
                require((entry['original_sha256'], entry['original_bytes']) ==
                        (reference['sha256'], reference['bytes']) ==
                        (entry['stored_sha256'], entry['stored_bytes']), 'Git decoded identity differs')
            else:
                require(action in ('copy', 'gzip'), 'Unknown transport action')
                published = entry['published_path']
                require(published not in physical_paths, 'Physical payload used for multiple original files')
                physical_paths.add(published)
                stored = local_path(root, published).read_bytes()
                verify_bytes(stored, {'sha256': entry['stored_sha256'], 'bytes': entry['stored_bytes']}, published)
                decoded = gzip.decompress(stored) if action == 'gzip' else stored
                verify_bytes(decoded, {'sha256': entry['original_sha256'], 'bytes': entry['original_bytes']}, original)
                if action == 'gzip':
                    require(stored[4:8] == b'\0\0\0\0', 'Gzip timestamp is not deterministic zero')
        require(len(transport['files']) == 24853, 'Wrong complete original count')
        judgment_control = controls['ROOT_judgment']
        require(judgment_control['sha256'] == JUDGMENT_SHA, 'Wrong ROOT judgment identity')
        for role_control in controls['roles'].values():
            for control in role_control.values():
                verify_bytes(local_path(root, control['path']).read_bytes(), control, control['path'])
        for key in ('ROOT_judgment', 'ROOT_verification_script', 'original_review_release', 'original_review_task'):
            control = controls[key]
            verify_bytes(local_path(root, control['path']).read_bytes(), control, key)
        judgment = read_json(local_path(root, judgment_control['path']))
        require(judgment['official_DATA_accepted'] is True and judgment['ROOT_performance_judgment'] == 'OFF'
                and judgment['judgment_override'] is False and judgment['registry_admission_pending'] is True,
                'ROOT recorded authority or judgment changed')
        require((judgment['source'], judgment['baseline'], judgment['run'], judgment['published_report_commit']) ==
                (CANDIDATE, BASELINE, RUN, COMMIT), 'Wrong ROOT exact source subject')
        require(judgment['exact_candidate_options'] == {'separating/sharedscalar/enabled': 'TRUE'}, 'Wrong exact option')
        identities = set()
        for role, members, output_name in [('a', 22336, 'output-manifest.json'), ('b', 2509, 'outputs-manifest.json')]:
            role_controls = controls['roles'][role]
            role_map = groups[role]
            manifest = read_json(local_path(root, role_controls['complete_output_manifest']['path']))
            excluded = {output_name, 'receipt.json'}
            require(set(manifest['excluded_to_avoid_self_reference']) == excluded, 'Original manifest exclusions differ')
            require(len(manifest['files']) == members and set(role_map) == set(manifest['files']) | excluded,
                    'Original manifest closure differs: ' + role)
            require(len(role_map) == members + 2, 'Role original file count differs')
            for original, expected in manifest['files'].items():
                entry = role_map[original]
                require(entry['entry_kind'] == 'sealed-output' and
                        (entry['original_sha256'], entry['original_bytes']) == (expected['sha256'], expected['bytes']),
                        'Sealed original differs: ' + role + '/' + original)
            for name in excluded:
                require(role_map[name]['entry_kind'] == 'self-excluded-control', 'Undeclared control exclusion')
            row = next(row for row in judgment['reviews'] if row['role'] == role)
            identities.add(row['identity'])
            for label, bound in [('receipt', 'receipt'), ('review_md', 'review'), ('review_json', 'structured_review'),
                                 ('complete_output_manifest', 'output_manifest')]:
                control = role_controls[label]
                require(control['sha256'] == row[bound]['sha256'], 'ROOT binding differs')
                entry = role_map[PurePosixPath(control['path']).name]
                require(entry['action'] == 'copy' and entry['published_path'] == control['path'] and
                        (entry['original_sha256'], entry['original_bytes']) == (control['sha256'], control['bytes']),
                        'Role control not an exact uncompressed copy')
            receipt = read_json(local_path(root, role_controls['receipt']['path']))
            require(receipt['terminal'] is True and receipt['verdict'] == 'PASS' and receipt['full_scope'] is True
                    and receipt['conditions'] == [] and receipt['independent_recommendation'] == 'OFF'
                    and receipt['numerical_default'] == 'OFF' and receipt['override'] is False,
                    'Original recorded vote differs')
            manifest_binding = receipt['output_manifest' if role == 'a' else 'outputs_manifest']
            require(manifest_binding['sha256'] == role_controls['complete_output_manifest']['sha256'] and
                    manifest_binding['bytes'] == role_controls['complete_output_manifest']['bytes'], 'Receipt manifest binding differs')
            for label in ('review_md', 'review_json'):
                require(receipt[label]['sha256'] == role_controls[label]['sha256'] and
                        receipt[label]['bytes'] == role_controls[label]['bytes'], 'Receipt review binding differs')
            identity = receipt['reviewer'] if role == 'a' else receipt['reviewer']['agent']
            require(identity == row['identity'], 'Reviewer identity differs')
            expected_actions = transport['role_counts'][role]['actions']
            require(dict(sorted(Counter(e['action'] for e in role_map.values()).items())) == expected_actions,
                    'Role action counts differ')
        require(identities == {'/root/jc04_official_data_a', '/root/jc04_official_data_b'}, 'Wrong independent recorded identities')
        require(set(groups['ROOT']) == {'ROOT-judgment.json', 'verify-and-judge.py'} and
                set(groups['release']) == {'ROOT-release.json', 'task.txt'}, 'Original ROOT/release closure differs')
        for group in ('ROOT', 'release'):
            for name, entry in groups[group].items():
                require(entry['action'] == 'copy' and entry['published_path'] == PREFIX + '/' + group + '/' + name,
                        'ROOT/release controls must be exact uncompressed copies')
        release = read_json(root / 'release/ROOT-release.json')
        require((release['candidate'], release['baseline'], release['run'], release['report_commit']) ==
                (CANDIDATE, BASELINE, RUN, COMMIT) and release['task_sha256'] == controls['original_review_task']['sha256'],
                'Original release subject or task binding differs')
        require(transport['symlink_scope']['observed_original_symlinks'] == 0, 'Symlink scope differs')
        return {'status': 'PASS', 'scope': 'Lossless storage and exact copied controls only',
                'original_files': len(transport['files']), 'role_original_files': {'a': 22338, 'b': 2511},
                'transport_actions': dict(sorted(actions.items())), 'unique_Git_blobs': len(git.cache),
                'physical_files': len(actual), 'new_authority': False, 'analysis_native_or_scientific_reruns': 0}
    finally:
        git.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True, help='Local Git object database containing the immutable report commit')
    parser.add_argument('--data-root', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    print(json.dumps(verify(args.data_root, args.repo), sort_keys=True))
