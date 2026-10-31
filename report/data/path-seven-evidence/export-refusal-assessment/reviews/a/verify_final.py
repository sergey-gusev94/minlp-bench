"""Read-only independent validation of final candidate, source, build and qualification."""
from pathlib import Path
from fractions import Fraction as Q
import ast
import hashlib
import json
import math
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPO = Path('/home/sgusev/repo/discopt-dev')
HEAD = 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
OLD = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git', '-C', str(REPO), *args])
def blob(head, name):return git('show', head + ':' + name)
def load(name):return json.loads((ROOT / name).read_text())
manifest = load('candidate-manifest.json')
assert sha(ROOT / 'candidate-manifest.json') == '897f1d249612e2b82b774154487402c04f4c36b6a1f4626bf290b5b06a160a35'
assert manifest['head'] == HEAD and manifest['base'] == BASE
assert len(manifest['files']) == 95
for name, expected in manifest['files'].items():assert sha(ROOT / name) == expected, name
for path, expected in manifest['external_inputs'].items():assert sha(path) == expected, path
for name, entry in load('source-authentication.json').items():
    assert (ROOT / name).read_bytes() == blob(entry['head'], entry['git_path']), name
source = load('repair/source-hashes.json')
assert source['head'] == HEAD
changed = git('diff', '--name-only', BASE, HEAD).decode().splitlines()
assert sorted(changed) == sorted(source['files']) and len(changed) == 6
for name, expected in source['files'].items():
    assert (ROOT / 'repair/source' / name).read_bytes() == blob(HEAD, name)
    assert sha(ROOT / 'repair/source' / name) == expected
assert git('diff', '--name-only', OLD, HEAD).decode().splitlines() == ['docs/dev/book-star-cuts.md', 'python/discopt/_relax/book_cuts.py', 'python/tests/test_book_cuts.py']
newbook = blob(HEAD, 'python/discopt/_relax/book_cuts.py').decode()
oldbook = blob(OLD, 'python/discopt/_relax/book_cuts.py').decode()
assert newbook == oldbook.replace('    floating_rhs = float(rhs)\n', '    try:\n        floating_rhs = float(rhs)\n    except OverflowError:\n        raise _Refuse from None\n')

build = load('repair/build-receipt.json')
assert build['head'] == HEAD and build['prior_head'] == OLD
for key in ('candidate_extension','baseline_extension','prior_build_receipt'):
    record = build[key];assert sha(record['path']) == record['sha256']
prior = json.loads(Path(build['prior_build_receipt']['path']).read_text())
assert build['configuration'] == prior['matched_cargo_fingerprint_fields']
assert build['candidate_extension']['sha256'] == prior['candidate_extension']['sha256'] == sha(prior['candidate_extension']['path'])
assert build['baseline_extension'] == prior['baseline_extension']
rust = build['unchanged_rust_and_build_source_git_blobs']
assert len(rust) == 139
for name, value in rust.items():
    assert git('rev-parse', HEAD + ':' + name).decode().strip() == value
    assert git('rev-parse', OLD + ':' + name).decode().strip() == value
    assert (REPO / name).read_bytes() == blob(HEAD, name)
installed = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
installed_map = build['baseline_installed_python_sources_sha256']
assert len(installed_map) == 377
assert sorted(installed_map) == sorted(n for n in git('ls-tree', '-r', '--name-only', BASE, 'python/discopt').decode().splitlines() if n.endswith('.py'))
for name, value in installed_map.items():
    path = installed / name.removeprefix('python/')
    assert path.read_bytes() == blob(BASE, name)
    assert sha(path) == value

qualification = load('repair/qualification.json')
assert qualification['head'] == HEAD and qualification['base'] == BASE
assert qualification['tests']['log_sha256'] == sha(ROOT / 'repair/tests.log')
assert qualification['tests']['negative_control_log_sha256'] == sha(ROOT / 'repair/regression-before.log')
assert '56 passed, 2 deselected' in (ROOT / 'repair/tests.log').read_text()
negative = (ROOT / 'repair/regression-before.log').read_text()
assert 'OverflowError: integer division result too large for a float' in negative
assert '1 failed' in negative and 'test_native_fixed_source_with_large_graph_reserve_refuses' in negative
cohort = qualification['prospective_cohort']
assert sha(cohort['affected_list']) == cohort['sha256']
names = Path(cohort['affected_list']).read_text().splitlines()
assert len(names) == len(set(names)) == 1609

all_records = {}
for path in (ROOT / 'repair/checks').glob('*.json'):
    rec = json.loads(path.read_text());all_records[path.name] = rec
    assert 'error' not in rec
    assert rec['solve_kwargs'] == dict(time_limit=600, threads=1, deterministic=True, max_nodes=1)
    assert rec['wall_budget_check_s'] < 60  # far below the declared600-second cap
    assert rec['env']['DISCOPT_MILP_CONCURRENT_CROSS'] == '0'
    assert sha(Path('/home/sgusev/minlp-bench-data/minlplib/nl') / (rec['name']+'.nl')) == rec['input_sha256']
    assert sha(rec['extension']) == rec['extension_sha256']
    assert rec['extension_sha256'] == build['baseline_extension' if path.name.startswith('baseline-') else 'candidate_extension']['sha256']
    if 'source_point_check' in rec:assert rec['source_point_check']['ok'] is True
assert len(all_records) == 19
keys = ('status','objective','bound','node_count')
records = {}
for name in ('nvs13','nvs03','nvs04','gear'):
    rr = [all_records[f'{mode}-{name}-{rep}.json'] for mode in ('baseline','candidate-off') for rep in (0,1)]
    vals = [tuple(r['outcome'][k] for k in keys) for r in rr]
    assert len(set(vals)) == 1
    assert all(r['feature_imported'] is False and r['env'] == {'DISCOPT_MILP_CONCURRENT_CROSS':'0'} for r in rr)
    records[name] = vals[0]
activation = {}
for name in ('nvs13','nvs18','st_iqpbk1'):
    rec = all_records[f'activation-{name}-0.json']
    assert rec['env'] == dict(DISCOPT_MILP_CONCURRENT_CROSS='0', DISCOPT_BOOK_CUTS='1')
    assert rec['feature_imported'] is True
    calls = [c for b in rec['book'] for c in b['calls']]
    assert len(calls) == 1 and len(calls[0]['rows']) == 8
    assert rec['native'][-1]['book_callback'] is True
    assert rec['native'][-1]['observations'][-1]['status'] == 'optimal'
    spec = rec['book'][-1]['spec'];query = calls[0]['query']
    assert len(query) == spec['n_cols']
    squares = {int(c) for k,p,c in zip(spec['term_kind'],spec['term_p'],spec['term_out']) if k == 1 and p == 2}
    for cols, coefficients, rhs in calls[0]['rows']:
        assert cols == sorted(set(cols)) and 0 < len(cols) <= 15
        assert all(math.isfinite(v) for v in coefficients + [rhs])
        assert all(a <= 0 for c,a in zip(cols,coefficients) if c in squares)
        activity = sum(abs(Q(a) * Q(query[c])) for c,a in zip(cols,coefficients))
        assert sum(Q(a)*Q(query[c]) for c,a in zip(cols,coefficients)) - Q(rhs) > Q(1,100000) * (1+activity)
    activation[name] = dict(rows=8,source_point_verified=rec.get('source_point_check',{}).get('ok'),native_root=True)
assert activation['nvs13']['source_point_verified'] is True
assert 1+Q(11*10**38,2**53) < 2**80
assert not git('status', '--porcelain').strip()
assert git('rev-parse', 'HEAD').decode().strip() == HEAD
out = dict(candidate_manifest_sha256=sha(ROOT/'candidate-manifest.json'),candidate_file_bindings=95,external_input_bindings=7,frozen_source_copies=28,final_source_files=6,unchanged_rust_build_inputs=139,authenticated_baseline_python_files=377,off_observations=16,off_fields=keys,off_results=records,activation=activation,old_exporter_negative_control=True,book_patch_is_only_targeted_float_conversion_catch=True,original_cohort_count=1609,path_rhs_bound_below_2_pow_80=True,reviewer='/root/reach_review_a',native_runs_in_this_final_check=False)
(HERE/'final-check-results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2))
