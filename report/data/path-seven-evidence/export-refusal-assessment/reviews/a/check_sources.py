"""Independent immutable-source bindings and exact conditional bound checks."""
from pathlib import Path
import ast
import contextlib
from fractions import Fraction as Q
import hashlib
import io
import json
import math
import runpy
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
OLD = Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/improvement-investigation')
HEADS = dict(book='e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c', path='194824b56f31a1a73c34911c09d44d0a73b7a6cd')
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'

def blob(head, name):
    return subprocess.check_output(['git', '-C', str(REPO), 'show', head + ':' + name])

def sha(data):
    return hashlib.sha256(data).hexdigest()

manifest = json.loads((OLD / 'candidate-manifest.json').read_text())
assert len(manifest['files']) == 60
for name, expected in manifest['files'].items():
    assert sha((OLD / name).read_bytes()) == expected, name
seal = json.loads((OLD / 'seal.json').read_text())
assert sha((OLD / 'candidate-manifest.json').read_bytes()) == seal['candidate_manifest_sha256']
for entry in seal['independent_complete_reviews']:
    assert sha((OLD / entry['path']).read_bytes()) == entry['sha256']
for name, expected in seal['review_artifacts'].items():
    assert sha((OLD / name).read_bytes()) == expected

sources = {}
context = [
 'python/discopt/_relax/spatial_producer.py',
 'python/discopt/_relax/uniform_relax.py',
 'python/discopt/_relax/convexity/interval.py',
 'python/discopt/_relax/convexity/interval_eval.py',
 'python/discopt/_relax/milp_relaxation.py',
 'python/discopt/solvers/_root_presolve.py',
 'crates/discopt-core/src/bnb/spatial_kernel.rs',
 'crates/discopt-core/src/bnb/mccormick_patch.rs',
]
for lane, head in HEADS.items():
    changed = subprocess.check_output(['git', '-C', str(REPO), 'diff', '--name-only', BASE, head], text=True).splitlines()
    assert len(changed) == 6
    sources[lane] = {name: sha(blob(head, name)) for name in sorted(set(changed + context))}
    for name in context:
        assert blob(head, name) == blob(BASE, name), (lane, name)
    tree = ast.parse(blob(head, 'python/discopt/solver.py'))
    # Removing only the feature's attachment block recovers baseline solver AST.
    owner = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '_try_native_spatial_kernel')
    feature = 'DISCOPT_BOOK_CUTS' if lane == 'book' else 'DISCOPT_QUADRATIC_PATH_CUTS'
    nodes = [n for n in owner.body if isinstance(n, ast.If) and feature in ast.unparse(n.test)]
    assert len(nodes) == 1
    owner.body.remove(nodes[0])
    assert ast.dump(tree, include_attributes=False) == ast.dump(ast.parse(blob(BASE, 'python/discopt/solver.py')), include_attributes=False)

# A normalized coefficient lies in [-1,1]. Nearest-binary64 error is <=2^-53
# (a deliberately loose safe bound, including underflow). At most1024 columns.
eps = Q(1, 2**53)
conditional_book_bound = 1 + 1024 * eps * 2**1024
assert conditional_book_bound < 2**982
assert math.isfinite(float(conditional_book_bound))
path_bound = 1 + 11 * eps * 10**38
assert path_bound < 10**24
assert math.isfinite(float(path_bound))
probes = [Q(0), Q(1), Q(-1), Q(1, 3), Q(1, 9), Q(1, 2**1076), Q(1, 2**1074), Q(1) - Q(1, 2**54)]
for q in probes:
    assert abs(Q(float(q)) - q) <= eps

# Re-execute the already sealed fixture, without adding a new forged input.
out = io.StringIO()
with contextlib.redirect_stdout(out):
    runpy.run_path(str(OLD / 'numerical-limit/check_overflow.py'), run_name='__main__')
reproduction = json.loads(out.getvalue())
assert reproduction['status'] == 'REPRODUCED_UNCAUGHT_OVERFLOW'
assert reproduction['no_row_returned'] is True

result = dict(
 reviewer='/root/reach_review_a', model='gpt-6.1-sol',
 source_base=BASE, source_heads=HEADS, source_sha256=sources,
 sealed_investigation_manifest_sha256=seal['candidate_manifest_sha256'],
 sealed_candidate_file_count=60,
 old_review_bindings_verified=True,
 conditional_book_bound='1 +1024*2^-53*2^1024 <2^982',
 conditional_book_bound_requires='Incoming square-bearing original bounds agree with the interval-build box, or have magnitude<2^512 independently. Equality fixing prevents using finite auxiliary bounds alone as a blanket proof.',
 path_bound='1 +11*2^-53*10^38 <10^24',
 default_off_solver_ast_equal=True,
 sealed_overflow_fixture_reproduced=True,
 native_execution=False, solver_source_edits=False, remote_actions=False,
)
(HERE / 'check-results.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
print('PASS:60 sealed bindings, both source lanes, unchanged context, OFF AST and exact conditional/path bounds')
