"""Independent pure checks of the committed book repair and unchanged contracts."""
from fractions import Fraction as Q
from pathlib import Path
import ast
import hashlib
import json
import subprocess
import types
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
BEFORE = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
AFTER = 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'


def data(head, path):
    return subprocess.check_output(['git', '-C', str(REPO), 'show', f'{head}:{path}'])


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def load(head):
    mod = types.ModuleType('book_' + head[:8])
    exec(compile(data(head, 'python/discopt/_relax/book_cuts.py'), head, 'exec'), mod.__dict__)
    return mod


def main():
    paths = subprocess.check_output(
        ['git', '-C', str(REPO), 'diff', '--name-only', BASE, AFTER], text=True).splitlines()
    assert len(paths) == 6
    source_hashes = {p: sha(data(AFTER, p)) for p in paths}
    assert all('path_cuts' not in p for p in paths)
    for p in ('crates/discopt-core/src/bnb/spatial_tree.rs',
              'crates/discopt-python/src/spatial_bindings.rs',
              'python/discopt/solver.py'):
        assert data(BEFORE, p) == data(AFTER, p), p

    original = load(BEFORE)
    repaired = load(AFTER)
    before_ast = ast.parse(data(BEFORE, 'python/discopt/_relax/book_cuts.py'))
    after_ast = ast.parse(data(AFTER, 'python/discopt/_relax/book_cuts.py'))
    exports_before = next(n for n in before_ast.body if isinstance(n, ast.FunctionDef) and n.name == '_export')
    exports_after = next(n for n in after_ast.body if isinstance(n, ast.FunctionDef) and n.name == '_export')
    # Verify exact scope of production change, not merely the edited diff lines.
    assert len(exports_after.body) == len(exports_before.body)
    tries = [n for n in exports_after.body if isinstance(n, ast.Try)]
    assert len(tries) == 1
    t = tries[0]
    assert len(t.body) == len(t.handlers) == 1 and not t.orelse and not t.finalbody
    assert ast.unparse(t.handlers[0].type) == 'OverflowError'
    assert ast.unparse(t.handlers[0].body[0]) == 'raise _Refuse from None'
    exports_after.body[exports_after.body.index(t)] = t.body[0]
    assert ast.dump(before_ast) == ast.dump(after_ast)

    # A real author-recorded native query must be refused without a consequence.
    native = json.loads((ROOT / 'fixed-source-550-result.json').read_text())
    try:
        original.make_separator(native['spec'])(native['calls'][0]['query'])
    except OverflowError:
        pass
    else:
        raise AssertionError('old exporter did not reproduce the native query failure')
    sep = repaired.make_separator(native['spec'])
    assert sep(native['calls'][0]['query']) == []
    assert sep(native['calls'][0]['query']) == []

    # Preserve exact ordinary production row bytes and the one-shot lifetime.
    test_tree = ast.parse(data(AFTER, 'python/tests/test_book_cuts.py'))
    wanted = [n for n in test_tree.body if
              isinstance(n, ast.FunctionDef) and n.name == 'spec_and_maps' or
              isinstance(n, ast.Assign) and any(isinstance(a, ast.Name) and a.id == 'POINT' for a in n.targets)]
    ns = {'np': np}
    exec(compile(ast.Module(body=wanted, type_ignores=[]), '<fixture>', 'exec'), ns)
    spec, _ = ns['spec_and_maps']()
    old_rows = original.make_separator(spec)(ns['POINT'])
    new_rows = repaired.make_separator(spec)(ns['POINT'])
    assert len(old_rows) == len(new_rows) == 8
    assert old_rows == new_rows

    # Independent exact copositive leaf-minimum oracle, including hub boundaries.
    cases = 0
    for bands in repaired.BANDS:
        (a, b, c), roles = repaired._form(bands)
        for r in (Q(0), Q(1), Q(3, 2)):
            for s in (Q(j, 8) for j in range(81)):
                value = a*r*r + 2*b*r*s + c*s*s
                for d, e, f in roles:
                    z = max(Q(0), -(e*r+f*s)/d)
                    value += d*z*z + 2*(e*r+f*s)*z
                assert value >= 0
                cases += 1
    result = {
        'reviewer': '/root/reach_review_b', 'runtime_model': 'GPT gpt-6.1-sol',
        'head': AFTER, 'base': BASE, 'previous_book_head': BEFORE,
        'whole_changed_source_hashes': source_hashes,
        'production_change_is_exactly_one_conversion_catch': True,
        'owning_python_and_native_sources_unchanged_from_previous_book': True,
        'native_query_old_overflow_new_refusal': True,
        'one_shot_refusal': True,
        'ordinary_fixture_exact_rows_preserved': len(new_rows),
        'exact_copositive_leaf_minimum_cases': cases,
        'source_authentication_sha256': sha((ROOT/'source-authentication.json').read_bytes()),
        'author_native_result_sha256': sha((ROOT/'fixed-source-550-result.json').read_bytes()),
        'native_calls': False, 'solver_package_imported': False,
        'production_edits': False, 'remote_actions': False,
    }
    (OUT/'repaired-source-check-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
