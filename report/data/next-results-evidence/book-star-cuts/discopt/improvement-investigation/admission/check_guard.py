"""Pure proposal checks only. No solver imports, native run, or build."""
import ast
import hashlib
import json
import statistics
import time
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'source'

def load(path, name):
    module = types.ModuleType(name)
    exec(compile(path.read_text(), str(path), 'exec'), module.__dict__)
    return module

old = load(SOURCE / 'python/discopt/_relax/book_cuts.py', 'old')
new = load(HERE / 'book_cuts_proposed.py', 'new')
assert hashlib.sha256((SOURCE / 'python/discopt/_relax/book_cuts.py').read_bytes()).hexdigest() == 'cc10cba6487db6d3d7c4161faa5d2aa63c0d7f011f13d9799d544447e0b30f3f'

# Reuse only the existing source fixture definition and point, without its
# package/native imports. Plain lists obey the factory's sequence contract.
tree = ast.parse((SOURCE / 'python/tests/test_book_cuts.py').read_text())
body = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'spec_and_maps') or (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'POINT' for t in n.targets))]
class Arrays:
    @staticmethod
    def array(values, dtype=None):
        return list(values)
    @staticmethod
    def ones(n, dtype=None):
        return [1] * n
ns = {'np': Arrays}
exec(compile(ast.Module(body=body, type_ignores=[]), 'frozen_fixture', 'exec'), ns)

def impossible(n, nterm, nblf):
    pairs = [(0, j) for j in range(1, nblf + 1)]
    return dict(n_orig=n, n_cols=n+nterm+nblf,
                global_lo=[0.] * (n+nterm+nblf),
                global_hi=[10.] * (n+nterm+nblf),
                integrality=[0] * (n+nterm+nblf),
                term_kind=[1] * nterm, term_i=list(range(nterm)),
                term_out=list(range(n, n+nterm)), term_p=[2]*nterm,
                blf_w=list(range(n+nterm,n+nterm+nblf)),
                blf_a_ptr=list(range(nblf+1)), blf_b_ptr=list(range(nblf+1)),
                blf_a_cols=[i for i,j in pairs], blf_b_cols=[j for i,j in pairs],
                blf_a_coeffs=[1.] * nblf, blf_b_coeffs=[1.] * nblf,
                blf_a_const=[0.] * nblf, blf_b_const=[0.] * nblf)

results = {}
for name, spec in [('four_square_descriptors', impossible(32,4,4)),
                   ('three_edge_descriptors', impossible(32,5,3)),
                   ('no_edges', impossible(32,1,0))]:
    counts = []
    for module in (old,new):
        count = [0]
        q = module._q
        def observed(v):
            count[0] += 1
            return q(v)
        module._q = observed
        try:
            assert module.make_separator(spec) is None
        finally:
            module._q = q
        counts.append(count[0])
    assert counts == [64, 0]
    results[name] = {'same_refusal': True, 'old_dyadic_bound_conversions':counts[0], 'new_dyadic_bound_conversions': counts[1]}

# The original dimension/column caps still precede descriptor reads.
for s in ({'n_orig':33,'n_cols':33}, {'n_orig':5,'n_cols':1025}):
    assert old.make_separator(s) is None and new.make_separator(s) is None
results['existing_cap_short_circuit'] = True

# The admitted frozen native-point fixture has byte-for-byte identical rows
# with time made nonbinding. It tests behavior retained at the proof boundary.
spec, _ = ns['spec_and_maps']()
old.MAX_SECONDS = new.MAX_SECONDS = 1000.
old_rows = old.make_separator(spec)(ns['POINT'])
new_rows = new.make_separator(spec)(ns['POINT'])
assert old_rows and old_rows == new_rows
results['admitted_fixture_exported_rows_identical'] = len(old_rows)

# Repeated pure factory calls isolate this small setup saving. They are not
# a native route activation or whole-solver timing measurement.
spec = impossible(32,4,4)
bench = [[],[]]
for rep in range(9):
    for k,module in enumerate((old,new) if rep % 2 == 0 else (new,old)):
        index = 0 if module is old else 1
        t = time.perf_counter()
        for _ in range(1000):
            assert module.make_separator(spec) is None
        bench[index].append((time.perf_counter()-t)/1000)
results['pure_factory_benchmark_seconds_per_call'] = {
    'old_median': statistics.median(bench[0]),
    'new_median': statistics.median(bench[1]),
    'old_samples':bench[0], 'new_samples':bench[1],
    'synthetic_spec': {'n_orig':32,'term_descriptors':4,'blf_descriptors':4},
    'scope':'pure factory only; not solver/source activation or speed evidence',
}
(HERE / 'check-results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
