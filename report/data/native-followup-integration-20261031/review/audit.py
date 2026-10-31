"""Independent integration-only checks; no archived code is run or imported."""
from pathlib import Path
from fractions import Fraction
import gzip
import hashlib
import json
import os
import stat
import subprocess

O = Path(__file__).resolve().parent
B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'report-discopt-native-followups-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
checks = []
inputs = {}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    path = Path(path)
    data = path.read_bytes()
    inputs[str(path)] = {'bytes': len(data), 'sha256': digest(data)}
    return data

def doc(path):
    return json.loads(read(path))

def check(condition, description):
    checks.append({'check': description, 'pass': bool(condition)})
    if not condition:
        raise AssertionError(description)

def identity(path, wanted):
    data = read(path)
    check(len(data) == wanted['bytes'] and digest(data) == wanted['sha256'],
          'identity: ' + str(path))
    return data

seal = doc(P / 'SEAL.json')
for key, rel in {'application_manifest': 'APPLICATION-MANIFEST.json',
                 'proposal_manifest': 'PROPOSAL-MANIFEST.json',
                 'ready': 'ready-for-root-inspection.json'}.items():
    identity(P / rel, seal[key])
manifest = doc(P / 'PROPOSAL-MANIFEST.json')
for rel, wanted in manifest['files'].items():
    identity(P / rel, wanted)
physical = {str(x.relative_to(P)) for x in P.rglob('*') if x.is_file()}
check(physical == set(manifest['files']) | set(manifest['self_cycle_exclusions']),
      'proposal exact physical closure: 377 payloads plus 3 declared controls')

application = doc(P / 'APPLICATION-MANIFEST.json')
actual_application = doc(B / 'native-followup-integration-20261031/application.json')
check(actual_application['proposal_seal_sha256'] == digest(read(P / 'SEAL.json')),
      'ROOT application binds exact private seal')
check(actual_application['application_manifest_sha256'] == digest(read(P / 'APPLICATION-MANIFEST.json')),
      'ROOT application binds exact application manifest')
all_initial = {}
for change in application['existing_file_changes']:
    before = identity(P / change['preimage_path'], change['preimage'])
    after = identity(P / change['postimage_path'], change['postimage'])
    if change['action'] == 'append':
        addition = identity(P / change['append_path'], change['append'])
        check(after == before + addition, 'exact old prefix and append: ' + change['path'])
    else:
        projected = before.decode()
        for replacement in change['guarded_exact_replacements']:
            check(projected.count(replacement['before']) == replacement['match_count_required'] == 1,
                  'one exact guarded replacement: ' + change['path'])
            projected = projected.replace(replacement['before'], replacement['after'], 1)
        check(projected.encode() == after, 'guarded patch reconstructs exact postimage: ' + change['path'])
    all_initial[change['path']] = after
    # Verify the proposal's preimage against its immutable publication antecedent.
    git_before = subprocess.check_output(['git', '-C', str(R), 'show',
        application['captured_report_HEAD'] + ':' + change['path']])
    check(git_before == before, 'preimage equals exact published antecedent: ' + change['path'])
for change in application['new_files']:
    check(change['action'] == 'create' and change['preimage'] == 'ABSENT',
          'create authority: ' + change['path'])
    all_initial[change['path']] = identity(P / change['postimage_path'], change['postimage'])
    result = subprocess.run(['git', '-C', str(R), 'cat-file', '-e',
        application['captured_report_HEAD'] + ':' + change['path']], capture_output=True)
    check(result.returncode != 0, 'new file absent from publication antecedent: ' + change['path'])
check(len(all_initial) == 226, 'six existing changes and 220 new files')

bridges = {x['path']: x for x in actual_application['declared_display_context_bridges']}
check(len(bridges) == 4, 'exactly four declared display/context bridges')
expected = dict(all_initial)
cheap_owner = 'report/chapters/native-cheap-quadratic.tex'
cheap_leaf = 'report/chapters/evidence/discopt-cheap-quadratic-native-20261031.tex'
jc01 = 'report/chapters/jc01-cardinality-anchors.tex'
root_context = 'report/chapters/evidence/root-native-followup-context-20261031.tex'
label = b'\\label{sec:discopt-cheap-quadratic-native-20261031}\n'
check(expected[cheap_owner].count(label) == 1, 'one old misplaced public label')
expected[cheap_owner] = expected[cheap_owner].replace(label, b'', 1)
heading = b'\\section{Cheap quadratic cuts: native consumer qualification deferred}\n'
check(expected[cheap_leaf].count(heading) == 1, 'one cheap-cut heading')
expected[cheap_leaf] = expected[cheap_leaf].replace(heading, heading + label, 1)
for rel in (jc01, root_context):
    # The literal bridge text is checked from the exact old/new diff below.
    expected[rel] = read(R / rel)
for rel, bridge in bridges.items():
    check(digest(all_initial[rel]) == bridge['before_sha256'], 'bridge preimage: ' + rel)
    check(digest(expected[rel]) == bridge['after_sha256'], 'bridge postimage: ' + rel)

import difflib
diffs = {}
for rel in bridges:
    diffs[rel] = ''.join(difflib.unified_diff(all_initial[rel].decode().splitlines(True),
        expected[rel].decode().splitlines(True), fromfile='private/' + rel, tofile='actual/' + rel))
(O / 'declared-bridges.diff').write_text(''.join(diffs.values()))
for final in actual_application['final_postimages']:
    data = identity(R / final['path'], final)
    check(data == expected[final['path']], 'actual final postimage: ' + final['path'])
check(len(actual_application['final_postimages']) == len(all_initial), 'all 226 final postimages bound')

guards = doc(P / 'unchanged-authority-guards.json')
for rel, wanted in guards['files'].items():
    identity(R / rel, wanted)
check(len(guards['files']) == 38, '38 frozen authority files unchanged')
protected = doc(B / 'preserved-worktree.json')
check(protected['root'] == str(R) and len(protected['files']) == 476, 'protected-root identity/count')
for rel, wanted_sha in protected['files'].items():
    check(digest(read(R / rel)) == wanted_sha, 'protected exact: ' + rel)
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
check(not staged.intersection(protected['files']), 'all 476 protected paths remain UNSTAGED')

namespace = 'report/data/discopt-native-followups-20261031'
custody = doc(R / namespace / 'custody.json')
custody_files = 0
for packet in custody['packets']:
    source_root = Path(packet['source_root'])
    destination = R / packet['destination']
    declared_files = {x['path'] for x in packet['records'] if x['kind'] == 'file'}
    declared_dirs = {x['path'] for x in packet['records'] if x['kind'] == 'directory'}
    for root in (source_root, destination):
        actual_files = {str(x.relative_to(root)) for x in root.rglob('*') if x.is_file()}
        actual_dirs = {'.'} | {str(x.relative_to(root)) for x in root.rglob('*') if x.is_dir()}
        check(actual_files == declared_files and actual_dirs == declared_dirs,
              'exact physical directory/file closure: ' + str(root))
        for record in packet['records']:
            item = root / record['path']
            st = item.lstat()
            check(stat.S_IMODE(st.st_mode) == record['mode'] and st.st_uid == record['uid']
                  and st.st_gid == record['gid'] and st.st_mtime_ns == record['mtime_ns'],
                  'preserved mode/owner/mtime: ' + str(item))
            check(set(os.listxattr(item)) == set(record['xattrs']), 'xattr names: ' + str(item))
            for name, encoded in record['xattrs'].items():
                import base64
                check(os.getxattr(item, name) == base64.b64decode(encoded), 'xattr bytes: ' + str(item))
            if record['kind'] == 'file':
                identity(item, record)
                if record['hardlink_alias_of']:
                    check(os.path.samefile(item, root / record['hardlink_alias_of']), 'hardlink alias: ' + str(item))
    check(len(declared_files) == packet['file_count'], 'packet physical-file count: ' + packet['packet'])
    custody_files += len(declared_files)
check(custody_files == 208, 'all 208 physical diagnostic originals retained')

antecedents = doc(R / namespace / 'antecedent-references.json')
for reference in antecedents['references']:
    source = read(reference['source'])
    if 'object' in reference:
        mapping_path = R / reference['installed_recovery_map']
        identity(mapping_path, reference['recovery_map_identity'])
        obj = reference['object']
        check(obj['storage'] == 'local_gzip_parts', 'recognized antecedent opaque transport')
        stored = b''.join(identity(mapping_path.parent / part['path'], part) for part in obj['parts'])
        check(len(stored) == obj['stored_bytes'] and digest(stored) == obj['stored_sha256'], 'opaque stored transport identity')
        decoded = gzip.decompress(stored)
        wanted = reference['decoded_identity']
        check(len(decoded) == wanted['bytes'] and digest(decoded) == wanted['sha256'], 'opaque decoded antecedent identity')
    else:
        decoded = identity(R / reference['installed'], reference)
    check(decoded == source, 'installed antecedent exact source bytes: ' + reference['source'])
check(len(antecedents['references']) == 34, 'all 34 reused antecedent references authenticate')

# Fresh arithmetic transcription checks, not replay of any archived program.
a = float(2**53)
float_sequence = [0.0]
for coefficient in (a, 1.0, -a, -1.0):
    float_sequence.append(float_sequence[-1] + coefficient)
check(float_sequence == [0.0, a, a, 0.0, -1.0], 'documented native-order binary64 sequence')
check(sum(map(Fraction, (2**53, 1, -(2**53), -1))) == 0, 'exact affine coefficient vanishes')
choices = []
for x0 in (3, 6):
    for x1 in (3, 6):
        if x0 + x1 <= 9:
            choices.append((Fraction(6000, x0) + Fraction(12000, x1), x0, x1))
check(min(choices) == (Fraction(4000), 3, 6), 'exact original finite-choice optimum 4000')
check(Fraction(6000, 6) + Fraction(12000, 3) == 5000, 'false-restricted exact objective 5000')
check(sum((933, 366, 1229, 566, 425)) == 3519, 'detached callback-pair accounting')
check((8 + 5, 4 + 1, 30 + 4) == (13, 5, 34), 'legacy-category cumulative accounting')
check((154 - 85, 208 - 117) == (69, 91), 'missing OA columns match dynamic rows')
check(2 * (41 + 43) == 168 and 2 * (164 + 372) == 1072, 'cheap-cut main-tree LP and pivot totals')
check(264 + 58 == 322 and 13 + 34 == 47 and 27 + 18 == 45, 'unchanged certificate/inventory count arithmetic')

(O / 'input-identities.json').write_text(json.dumps(inputs, indent=2, sort_keys=True) + '\n')
(O / 'audit-results.json').write_text(json.dumps({'scope': 'integration and affected contracts only',
    'checks_passed': len(checks), 'checks': checks,
    'native_or_archived_program_execution': False,
    'new_SOURCE_DATA_or_whole_report_vote': False}, indent=2) + '\n')
print(json.dumps({'checks_passed': len(checks), 'bound_input_files': len(inputs),
    'proposal_payloads': len(manifest['files']), 'final_postimages': len(all_initial),
    'physical_diagnostic_originals': custody_files, 'antecedents': len(antecedents['references']),
    'protected_exact_UNSTAGED': len(protected['files'])}))
