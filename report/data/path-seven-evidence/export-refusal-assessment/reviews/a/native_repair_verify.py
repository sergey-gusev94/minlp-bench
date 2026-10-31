"""Independent repaired producer-to-native regression; no synthetic callback query."""
from pathlib import Path
from fractions import Fraction
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
import types

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
HEAD = 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
BINARY = Path('/home/sgusev/work/minlp-theory-speed-20261030/export-refusal-assessment/repair/candidate.abi3.so')
assert hashlib.sha256(BINARY.read_bytes()).hexdigest() == '9390e874d757cb9ffa9d0c5ff9221718758f77a17fd640888c4443838dde2b3d'
spec = importlib.util.spec_from_file_location('discopt._rust', BINARY)
rust = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = rust
spec.loader.exec_module(rust)
from discopt import Model
from discopt._relax.spatial_producer import build_spatial_kernel_spec
book = types.ModuleType('frozen_review_book')
book_bytes = subprocess.check_output(['git', '-C', str(REPO), 'show', HEAD + ':python/discopt/_relax/book_cuts.py'])
exec(compile(book_bytes, HEAD + ':book_cuts.py', 'exec'), book.__dict__)

model = Model('independent-fixed-equality-source')
variables = [model.continuous('x' + str(i), lb=3, ub=2.0**550) for i in range(5)]
model.minimize(sum(v**2 for v in variables) + sum(variables[0] * v for v in variables[1:]))
for v in variables:
    model.subject_to(v == 3)
    for _ in range(4):
        model.subject_to(v**2 >= 0)
source = build_spatial_kernel_spec(model)
assert source is not None
separator = book.make_separator(source)
assert separator is not None
calls = []
def callback(query):
    calls.append([float(v) for v in query])
    return separator(query)
options = dict(max_nodes=1, cut_rounds_root=0, run_obbt=False, time_limit_s=10)
start = time.perf_counter()
rows_seen = []
original_callback = callback
def callback(query):
    rows = original_callback(query)
    rows_seen.append(rows)
    return rows
native_result = rust.solve_spatial_tree_py(**{k: v for k, v in source.items() if not k.startswith('meta_')}, **options, book_cut_callback=callback)
assert rows_seen == [[]]
assert native_result['status'] == 'optimal'
assert native_result['bound'] <= 81
assert abs(native_result['incumbent'] - 81) < 1e-10
outcome = dict(status=native_result['status'], objective=native_result['incumbent'], bound=native_result['bound'], node_count=native_result['node_count'], callback_rows=rows_seen)
elapsed = time.perf_counter() - start
assert len(calls) == 1
assert calls[0][:5] == [3.0] * 5
assert calls[0][5:] == [9.0 - 2.0**-49] * 9
assert source['global_hi'][:5].tolist() == [2.0**550] * 5
assert all(float(v) < 10 for v in source['global_hi'][5:])

# Authenticate the Python sources actually imported by this observation.
loaded = {}
for module in list(sys.modules.values()):
    path = getattr(module, '__file__', None)
    if not path or not path.endswith('.py') or '/site-packages/discopt/' not in path:
        continue
    path = Path(path)
    rel = 'python/discopt/' + str(path).split('/site-packages/discopt/', 1)[1]
    expected = subprocess.check_output(['git', '-C', str(REPO), 'show', BASE + ':' + rel])
    assert path.read_bytes() == expected, rel
    loaded[rel] = hashlib.sha256(expected).hexdigest()
for name in ('python/discopt/_relax/spatial_producer.py', 'python/discopt/_relax/uniform_relax.py', 'python/discopt/_relax/convexity/interval.py', 'python/discopt/_relax/convexity/interval_eval.py'):
    assert name in loaded
    assert subprocess.check_output(['git', '-C', str(REPO), 'show', HEAD + ':' + name]) == subprocess.check_output(['git', '-C', str(REPO), 'show', BASE + ':' + name])
result = dict(
    reviewer='/root/reach_review_a', source_head=HEAD, source_base=BASE,
    book_source_sha256=hashlib.sha256(book_bytes).hexdigest(),
    binary=str(BINARY), binary_sha256=hashlib.sha256(BINARY.read_bytes()).hexdigest(),
    native_options=options, actual_callback_queries=calls, elapsed_s=elapsed,
    incoming_original_upper='2^550', native_square_product_upper=source['global_hi'][5:].tolist(),
    imported_python_sources_sha256=loaded,
    route='direct authentic producer plus native root callback; not default Model.solve',
    rows_returned=False, **outcome,
)
(HERE / 'native-repair-verification.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
print(json.dumps({k: v for k, v in result.items() if k != 'imported_python_sources_sha256'}, indent=2))
