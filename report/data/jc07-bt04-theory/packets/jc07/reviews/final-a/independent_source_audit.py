"""Independent primary-NL and saved-source evidence audit; no native imports."""
from collections import Counter
import csv
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(name):
    return json.loads((ROOT / name).read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# This reader is deliberately specific to this actual NL's prefix operators.
lines = [line.split('#')[0].strip() for line in
         (ROOT / 'source/ex2_1_8.nl').read_text().splitlines()]
assert lines[0] == 'g3 0 1 0'
assert list(map(int, lines[1].split())) == [24, 10, 1, 0, 10]
assert list(map(int, lines[6].split())) == [0, 0, 0, 0, 0]
at = 10
assert lines[at] == 'b'
at += 1
bounds = [list(map(Q, line.split()[1:])) for line in lines[at:at+24]]
assert all(line == '0 0 100' for line in lines[at:at+24])
at += 24
assert lines[at] == 'x9'
at += 10  # The nine supplied warm-start entries are not model constraints.
assert lines[at] == 'r'
totals = [Q(line.split()[1]) for line in lines[at+1:at+11]]
assert all(line.startswith('4 ') for line in lines[at+1:at+11])
at += 11
for i in range(10):
    assert lines[at:at+2] == [f'C{i}', 'n0']
    at += 2
assert lines[at] == 'O0 0'
at += 1


def add(polys):
    out = {}
    for poly in polys:
        for monomial, value in poly.items():
            out[monomial] = out.get(monomial, Q(0)) + value
    return {k: v for k, v in out.items() if v}


def expression():
    global at
    token = lines[at]
    at += 1
    if token.startswith('n'):
        return {(): Q(token[1:])}
    if token.startswith('v'):
        return {(int(token[1:]),): Q(1)}
    if token == 'o16':
        return {k: -v for k, v in expression().items()}
    if token == 'o2':
        left, right = expression(), expression()
        return add([{tuple(sorted(a+b)): x*y} for a, x in left.items()
                    for b, y in right.items()])
    assert token == 'o54', token
    count = int(lines[at])
    at += 1
    return add(expression() for _ in range(count))


objective = expression()
assert lines[at] == 'k23'
assert list(map(int, lines[at+1:at+24])) == list(range(2, 47, 2))
at += 24
rows = []
for i in range(10):
    header = lines[at].split()
    assert header[0] == f'J{i}'
    count = int(header[1])
    entries = [line.split() for line in lines[at+1:at+count+1]]
    rows.append({(int(index),): Q(value) for index, value in entries})
    at += count+1
assert lines[at] == 'G0 24'
assert [line.split() for line in lines[at+1:]] == [[str(i), '0'] for i in range(24)]
source = next(x for x in read('source/default-read-models.json') if x['name'] == 'ex2_1_8')
assert objective == {tuple(k): Q(v) for k, v in source['objective_min']}
assert source['original_sense'] == 'minimize'
assert all(v['type'] == 'continuous' and list(map(Q, v['bounds'])) == b
           for v, b in zip(source['variables'], bounds))
for i, (actual, side, row) in enumerate(zip(rows, totals, source['rows'])):
    expected_indices = range(4*i, 4*i+4) if i < 6 else range(i-6, 24, 4)
    assert actual == {(j,): Q(1) for j in expected_indices}
    assert row['sense'] == '=='
    assert {(): -side, **actual} == {tuple(k): Q(v) for k, v in row['polynomial']}
assert () not in objective and len(objective) == 48
assert all(len(k) == 1 or len(k) == 2 and k[0] == k[1] for k in objective)
assert all(objective[i, i] < 0 for i in range(24))
print('PASS: independently parsed complete primary NL: 24 continuous [0,100] variables, all 10 equality rows, all 48 objective terms, min sense, no constant/cross terms.')

names = (ROOT / 'inputs/harness/sets/full.txt').read_text().split()
metadata = {e['name']: e for e in csv.DictReader(
    (ROOT / 'inputs/harness/instancedata.csv').open(), delimiter=';')}
census = read('source/census.json')
assert names == [e['name'] for e in census]
assert len(names) == len(set(names)) == 1609
for entry in census:
    meta = metadata[entry['name']]
    selected = (meta['objtype'] == 'quadratic' and int(meta['nvars']) <= 60) or entry['name'].startswith('nvs')
    assert entry['selected'] == selected
    assert entry['nvars'] == meta['nvars'] and entry['objtype'] == meta['objtype']
    if selected:
        path = ROOT / 'source/selected-nl' / (entry['name']+'.nl')
        assert path.stat().st_size == entry['bytes'] and sha(path) == entry['sha256']
corpus = read('source/corpus-authentication.json')
assert corpus['official_count'] == 1609 and corpus['all_archive_members_match_local']
assert {e['name']: e['sha256'] for e in corpus['entries']} == {e['name']: e['sha256'] for e in census}
assert sha(ROOT / 'inputs/harness/instancedata.csv') == corpus['metadata_sha256']
models = read('source/default-read-models.json')
assert [e['name'] for e in models] == [e['name'] for e in census if e['selected']]
assert all(e['sha256'] == next(c['sha256'] for c in census if c['name'] == e['name']) for e in models)
hits = read('source/candidates.json')
assert hits == [h for e in models for h in e.get('hits', [])]
assert len(hits) == 88 and sum(h['residual_box_bound'] is not None for h in hits) == 64
assert Counter(h['name'] for h in hits) == {'ex2_1_8': 48, 'ex5_2_5': 12, 'nous1': 2, 'nous2': 2, 'slay04m': 24}
assert {h['name'] for h in hits if h['block_objective']} == {'ex2_1_8'}
assert len([e for e in models if 'failure' in e]) == 9
py = read('source/discopt-python-authentication.json')
rs = read('source/discopt-rust-authentication.json')
assert len(py['files']) == 377 and py['all_match']
assert all(e['matches'] and e['frozen_sha256'] == e['installed_sha256'] for e in py['files'])
assert len(rs['build_source_files']) == 139 and rs['all_build_inputs_match']
assert all(e['matches'] and e['frozen_sha256'] == e['build_source_sha256'] for e in rs['build_source_files'])
assert rs['wheel_extension_sha256'] == rs['installed_extension_sha256'] == read('source/discopt-observation.json')['rust_sha256']
certificate = read('source/lp-certificate.json')
assert len(certificate['primal']) == len(certificate['lower_dual']) == len(certificate['upper_dual']) == 48
assert len(certificate['inequality_dual']) == 116
print('PASS: full 1609-entry saved identity ledger, metadata selection, all 164 selected NL hashes, 88 match records/64 finite residuals, nine refusals and both authentication receipt entry lists cross-check.')
print('LIMIT: audit checks frozen receipts and retained bytes; no live native observer, archive download or independent toolchain rebuild was performed.')
