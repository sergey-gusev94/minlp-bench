"""Independent frozen-source arithmetic checks; no solver/native import or call."""
from fractions import Fraction as Q
from pathlib import Path
import ast
import hashlib
import json
import math
import subprocess
import types

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
PRIOR = ROOT.parent / 'book-star-cuts/discopt/improvement-investigation'
BOOK_HEAD = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
PATH_HEAD = '194824b56f31a1a73c34911c09d44d0a73b7a6cd'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git_bytes(head, path):
    return subprocess.check_output(['git', '-C', str(REPO), 'show', f'{head}:{path}'])


def module(head, path, name):
    data = git_bytes(head, path)
    result = types.ModuleType(name)
    exec(compile(data, f'{head}:{path}', 'exec'), result.__dict__)
    return result


def expect_overflow(thunk):
    try:
        thunk()
    except OverflowError as error:
        return {'exception': type(error).__name__, 'message': str(error)}
    raise AssertionError('frozen overflow not reproduced')


def main():
    prior_manifest = json.loads((PRIOR / 'candidate-manifest.json').read_text())
    for name, expected in prior_manifest['files'].items():
        assert sha((PRIOR / name).read_bytes()) == expected, name
    source_auth = json.loads((ROOT / 'source-authentication.json').read_text())
    for name, entry in source_auth.items():
        saved = (ROOT / name).read_bytes()
        assert sha(saved) == entry['sha256'], name
        assert saved == git_bytes(entry['head'], entry['git_path']), name
    book = module(BOOK_HEAD, 'python/discopt/_relax/book_cuts.py', 'independent_frozen_book')
    path = module(PATH_HEAD, 'python/discopt/_relax/path_cuts.py', 'independent_frozen_path')

    direct = expect_overflow(lambda: book._export(
        {1: Q(1), 0: Q(-6), -1: Q(9)}, [Q(3), Q(0)],
        {0: (-Q(10)**308, Q(10)**308), 1: (Q(0), Q(10)**616)}, {1}))

    # This is a pure callback probe only. Its query is close to the fixed graph,
    # but this script does not claim the spec came from a producer or native LP.
    n, nc = 5, 14
    spec = dict(
        n_orig=n, n_cols=nc,
        global_lo=[3.0]*n + [math.nextafter(9.0, -math.inf)]*9,
        global_hi=[2.0**550]*n + [math.nextafter(9.0, math.inf)]*9,
        integrality=[0]*nc,
        term_kind=[1]*n, term_i=list(range(n)),
        term_out=list(range(5, 10)), term_p=[2]*n,
        blf_w=list(range(10, 14)), blf_a_ptr=list(range(5)), blf_b_ptr=list(range(5)),
        blf_a_cols=[0]*4, blf_b_cols=[1, 2, 3, 4],
        blf_a_coeffs=[1]*4, blf_b_coeffs=[1]*4,
        blf_a_const=[0]*4, blf_b_const=[0]*4,
    )
    point = [3.0]*5 + [math.nextafter(9.0, -math.inf)]*5 + [9.0]*4
    sep = book.make_separator(spec)
    assert sep is not None
    callback = expect_overflow(lambda: sep(point))
    callback['native_producer_reach_from_this_check'] = 'NOT_CLAIMED'

    # Verify the author's separately recorded native query using immutable pure
    # production math. This is readback, not an independent native execution.
    native_result = json.loads((ROOT / 'fixed-source-550-result.json').read_text())
    assert native_result['factory_admitted'] is True
    assert native_result['exception'] == 'OverflowError'
    captured_spec = native_result['spec']
    captured_query = native_result['calls'][0]['query']
    assert captured_spec['global_hi'][:5] == [2.0**550]*5
    assert captured_query[:5] == [3.0]*5
    assert captured_query[5:] == [math.nextafter(9.0, -math.inf)]*9
    actual_query_overflow = expect_overflow(lambda: book.make_separator(captured_spec)(captured_query))

    # Independent path bound: every selected original endpoint is <1e19,
    # each graph endpoint is <1e38, and at most11 coefficients are exported.
    max_abs_rhs = Q(1) + Q(11) * Q(10)**38 / Q(2)**53
    assert math.isfinite(float(max_abs_rhs))
    assert max_abs_rhs < Q(2)**80
    test_ast = ast.parse(git_bytes(PATH_HEAD, 'python/tests/test_path_cuts.py'))
    fixture = next(node for node in test_ast.body if isinstance(node, ast.FunctionDef) and node.name == 'fixture')
    ns = {'F': Q}
    exec(compile(ast.Module(body=[fixture], type_ignores=[]), '<path fixture>', 'exec'), ns)
    pspec, px = ns['fixture']()
    assert path.make_separator(pspec)(px)
    pspec['global_hi'][:4] = [2.0**550]*4
    assert path.make_separator(pspec) is None

    result = {
        'reviewer': '/root/reach_review_b',
        'runtime_model': 'GPT gpt-6.1-sol',
        'prior_candidate_manifest_sha256': sha((PRIOR/'candidate-manifest.json').read_bytes()),
        'prior_bindings_verified': len(prior_manifest['files']),
        'source_object_bindings_verified': len(source_auth),
        'source_authentication_sha256': sha((ROOT/'source-authentication.json').read_bytes()),
        'book_head': BOOK_HEAD, 'path_head': PATH_HEAD,
        'direct_helper_overflow': direct,
        'independent_near_graph_pure_callback_overflow': callback,
        'author_native_query_pure_readback_overflow': actual_query_overflow,
        'author_native_result_sha256': sha((ROOT/'fixed-source-550-result.json').read_bytes()),
        'path_corrected_rhs_upper_bound': str(max_abs_rhs),
        'path_corrected_rhs_less_than_2_pow_80': True,
        'path_huge_source_refused': True,
        'native_calls': False, 'solver_package_imported': False,
        'production_edits': False, 'remote_actions': False,
        'limits': ['This check alone does not prove producer or native reach; it authenticates and replays author-recorded native query only.',
                   'Finite-square universal source bound requires equality-fixing exception handling.'],
    }
    (OUT/'independent-check-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
