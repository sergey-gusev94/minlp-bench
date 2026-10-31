from pathlib import Path
import collections
import hashlib
import json

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
S = B / 'upstream-fixes/discopt-certified-affine-r2'
O = B / 'discopt-affine-report-integration-20261031/private-intake'
checks = 0


def check(value, label):
    global checks
    checks += 1
    if not value:
        raise AssertionError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads((S / 'MANIFEST.json').read_text())['payload_files']
selected = json.loads((P / 'selected-originals.json').read_text())
omitted = json.loads((P / 'omitted-declared-originals.json').read_text())
scope = json.loads((P / 'intake-scope.json').read_text())
full = json.loads((P / 'recovered/source-packet/custody/payload-index.json').read_text())['entries']
late = json.loads((P / 'recovered/source-packet/custody/late-index.json').read_text())['entries']
indexed = dict(full)
indexed.update(late)
selected_declared = {name.removeprefix('source-packet/'): value
                     for name, value in selected.items() if name.startswith('source-packet/')
                     and name.removeprefix('source-packet/') in manifest}
check(not set(selected_declared).intersection(omitted), 'selected/omitted are disjoint')
check(set(selected_declared).union(omitted) == set(manifest), 'complete declared coverage')
by_class = collections.defaultdict(lambda: {'files': 0, 'bytes': 0})
for name, digest in manifest.items():
    item = indexed[name]
    check(item['type'] == 'file' and item['sha256'] == digest, 'indexed declaration ' + name)
    represented = selected_declared.get(name, omitted.get(name))
    check(represented['sha256'] == digest and represented['bytes'] == item['bytes'], 'represented declaration ' + name)
    if name in omitted:
        check(omitted[name]['status'] == 'LOCAL_ONLY_INDEXED_NOT_PHYSICALLY_REHASHED_HERE', 'explicit omission ' + name)
        category = omitted[name]['class']
        by_class[category]['files'] += 1
        by_class[category]['bytes'] += item['bytes']
check(dict(by_class) == scope['omitted_classes'], 'complete omitted-class totals')

a = json.loads((S / 'reviews/source25-a/receipt.json').read_text())
snapshot_bindings = []
for name, expected in a['evidence_sha256'].items():
    path = Path(name)
    if sha(path) != expected:
        snapshot = S / 'history' / (path.name + '.as-reviewed-source25')
        check(snapshot.is_file() and sha(snapshot) == expected, 'unchanged reviewer-A snapshot ' + name)
        key = 'source-packet/' + str(snapshot.relative_to(S))
        check(key in selected and selected[key]['sha256'] == expected, 'portable reviewer-A snapshot ' + name)
        snapshot_bindings.append({'live_control': name, 'unchanged_reviewed_snapshot': str(snapshot), 'sha256': expected})
    else:
        check(True, 'reviewer-A current control binding ' + name)
check(len(snapshot_bindings) == 5, 'five disclosed snapshot bindings')
b = json.loads((S / 'reviews/source25-b/receipt.json').read_text())
snapshot_b = []
for item in b['evidence_read_or_authenticated']:
    path = Path(item['path'])
    if sha(path) != item['sha256']:
        snapshot = S / 'history' / (path.name + '.as-reviewed-source25')
        check(snapshot.is_file() and sha(snapshot) == item['sha256'], 'unchanged reviewer-B snapshot ' + item['path'])
        check('source-packet/' + str(snapshot.relative_to(S)) in selected, 'portable reviewer-B snapshot ' + item['path'])
        snapshot_b.append({'live_control': str(path), 'unchanged_reviewed_snapshot': str(snapshot), 'sha256': item['sha256']})
    else:
        check(True, 'reviewer-B current control binding ' + item['path'])
check(len(snapshot_b) == 5, 'five reviewer-B snapshot bindings')

result = {'verdict': 'PASS', 'checks': checks, 'complete_declared_payloads': len(manifest),
          'full_index_entries': len(full), 'late_index_entries': len(late),
          'portable_declared_payloads': len(selected_declared), 'local_only_declared_payloads': len(omitted),
          'reviewer_A_unchanged_snapshot_bindings': snapshot_bindings,
          'reviewer_B_unchanged_snapshot_bindings': snapshot_b, 'heavy_archive_physical_rehash': False, 'omitted_classes': dict(by_class)}
with (O / 'supplement-result-r2.json').open('x') as stream:
    json.dump(result, stream, indent=2)
    stream.write('\n')
print(json.dumps({key: value for key, value in result.items() if key not in ['reviewer_A_unchanged_snapshot_bindings', 'omitted_classes']}))
