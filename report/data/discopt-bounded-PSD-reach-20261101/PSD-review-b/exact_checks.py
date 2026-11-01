"""Independent retained-matrix diagnostic. No saved program is imported."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import ast
import csv
import hashlib
import json
import math

OUT = Path(__file__).resolve().parent
PACK = Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/live-next-wave-20261101/bounded-PSD-reach')
LIMIT = (1 << 126)-1
BITS = 0
OPS = 0

def check_int(n):
    global BITS
    assert abs(n) <= LIMIT, 'fixed-range intermediate exceeded'
    BITS = max(BITS, abs(n).bit_length())
    return n

def rational(n, d=1):
    check_int(n)
    check_int(d)
    assert d
    return F(n, d)

def q(pair):
    n, d = map(int, pair)
    a = rational(n, d)
    assert d > 0 and (a.numerator, a.denominator) == (n, d)
    return a

def add(a, b):
    global OPS
    OPS += 1
    an = check_int(a.numerator*b.denominator)
    bn = check_int(b.numerator*a.denominator)
    d = check_int(a.denominator*b.denominator)
    return rational(check_int(an+bn), d)

def mul(a, b):
    global OPS
    OPS += 1
    return rational(a.numerator*b.numerator, a.denominator*b.denominator)

def sub(a, b):
    return add(a, -b)

def total(values):
    a = F(0)
    for b in values:
        a = add(a, b)
    return a

def pair(a):
    return [str(a.numerator), str(a.denominator)]

def export(a):
    assert a.denominator & (a.denominator-1) == 0
    n = abs(a.numerator)
    while n and n % 2 == 0:
        n //= 2
    assert n.bit_length() <= 53
    f = float(a)
    assert math.isfinite(f) and F.from_float(f) == a
    return f.hex()

def read(rel):
    return json.loads((PACK/rel).read_bytes())

def eval_ast(decoded, x):
    """Evaluate every saved node in topological order, including original rows."""
    vals = []
    for k, node in enumerate(decoded['nodes']):
        assert all(isinstance(a, int) and 0 <= a < k for a in node['args'])
        ys = [vals[a] for a in node['args']]
        op = node['op']
        if op == 'n':
            v = q(node['value'])
        elif op == 'v':
            v = x[node['value']]
        elif op in ['0', '54']:
            v = total(ys)
        elif op == '1':
            assert len(ys) == 2
            v = sub(*ys)
        elif op == '2':
            assert len(ys) == 2
            v = mul(*ys)
        elif op == '16':
            assert len(ys) == 1
            v = -ys[0]
        elif op == '5':
            assert len(ys) == 2 and ys[1] == 2
            v = mul(ys[0], ys[0])
        else:
            raise AssertionError(op)
        vals.append(v)
    return vals

def eval_form(form, x):
    vals = [q(form['d'])]
    vals.extend(mul(q(c), x[j]) for j, c in form['c'])
    vals.extend(mul(mul(q(h), x[i]), x[j]) for i, j, h in form['h'])
    return total(vals)

def quadratic(Q, x):
    # Full symmetric bilinear expansion, distinct from a monomial h sum.
    return total(mul(mul(v, x[i]), x[j]) for (i, j), v in Q.items())

def negative_minor(Q, cross, diag):
    # Choose the last obstruction, independently of the author's first-entry rule.
    if cross:
        i, j = cross[-1]
        det = sub(mul(Q.get((i,i), F(0)), Q.get((j,j), F(0))), mul(Q[i,j], Q[j,i]))
        assert det < 0
        return [i, j], det
    i = [j for j in diag if Q[j,j] < 0][-1]
    assert Q[i,i] < 0
    return [i], Q[i,i]

def source_checks():
    results = read('source-results.json')
    oldrows = read('inputs/DD/source-bound-table.json')
    byname = {r['name']:r for r in oldrows}
    bindings = {r['name']:r for r in read('input-bindings.json')['original_bindings']}
    rows = []
    for record in results:
        name = record['name']
        old = read('inputs/DD/results/'+name+'.json')
        dec = read('inputs/DD/decoded/'+name+'.json')
        a = old['analysis']
        form = a['objective_form']
        n = dec['n']
        assert record['inherited_source_table'] == byname[name]
        assert old['sha256'] == record['source_sha256'] == bindings[name]['sha256']
        assert record['n'] == old['n'] == n
        assert record['original_rows'] == old['original_m'] == dec['m']
        assert dec['sense'] == old['sense'] == record['sense'] == 'min'
        assert a['all_source_children_total_in_proposed_grammar'] and a['affine_rows_authority']
        assert len(dec['types']) == len(dec['vbounds']) == n
        assert len(dec['rows']) == len(a['row_results']) == dec['m']
        upper = {}
        for i,j,h in form['h']:
            assert 0 <= i <= j < n and (i,j) not in upper
            h = q(h)
            assert h
            upper[i,j] = mul(F(2), h) if i == j else h
        assert list(upper) == sorted(upper)
        assert [[i,j,pair(v)] for (i,j),v in upper.items()] == a['Q_upper'] == record['Q_upper']
        assert record['d'] == form['d'] and record['c'] == form['c']
        Q = dict(upper)
        Q.update({(j,i):v for (i,j),v in upper.items() if i != j})
        cross = [(i,j) for i,j in upper if i < j]
        diag = [i for i,j in upper if i == j]
        assert record['cross_pairs'] == len(cross) and record['diagonal_support'] == len(diag)
        if cross:
            assert not diag and not form['c'] and q(form['d']) == 0
            assert record['all_diagonal_zero']
        else:
            assert diag and any(Q[i,i] < 0 for i in diag)
        # Check every published coefficient and strict shifted-side export.
        exports = a['Q_c_d_export']['value']
        assert exports['d_hex'] == export(q(form['d']))
        assert exports['c_hex'] == [[j, export(q(c))] for j,c in form['c']]
        assert exports['Q_upper_hex'] == [[i,j,export(v)] for (i,j),v in upper.items()]
        delta = [Q.get((i,i),F(0)) for i in range(n)]
        for i,j in cross:
            delta[i] = sub(delta[i], abs(Q[i,j]))
            delta[j] = sub(delta[j], abs(Q[i,j]))
        assert [pair(v) for v in delta] == a['delta']
        assert [export(v) for v in delta] == a['delta_export']['value']
        for slot in a['physical_rows']:
            rf = a['row_results'][slot['source_row']]['form']
            assert not rf['h']
            rb = dec['rbounds'][slot['source_row']]
            k = 'lo' if slot['sense'] == '>=' else 'hi'
            if slot['sense'] == '==':
                assert rb['lo'] == rb['hi']
            shifted = sub(q(rb[k]), q(rf['d']))
            assert pair(shifted) == slot['shifted_side']
            assert export(shifted) == slot['export']['value']['side_hex']
            assert slot['export']['value']['terms_hex'] == [[j,export(q(c))] for j,c in rf['c']]
        minor_indices, det = negative_minor(Q, cross, diag)
        own = [F(0)]*n
        own[minor_indices[0]] = F(1)
        if cross:
            i,j = minor_indices
            own[j] = F(-1 if Q[i,j] > 0 else 1)
        published = [F(0)]*n
        for i, v in record['negative_direction']:
            assert published[i] == 0
            published[i] = q(v)
        pv = quadratic(Q, published)
        ov = quadratic(Q, own)
        assert pv == q(record['negative_curvature']) < 0 and ov < 0
        # Direct h curvature is twice the homogeneous degree-two polynomial.
        assert total(mul(mul(mul(F(2),q(h)),published[i]),published[j]) for i,j,h in form['h']) == pv
        posv = None
        if cross:
            positive = published.copy()
            active = [i for i,v in enumerate(published) if v]
            assert len(active) == 2
            positive[active[-1]] *= -1
            posv = quadratic(Q, positive)
            assert posv == q(record['positive_curvature']) == -pv > 0
        # Fresh source second differences for both independent and author vectors.
        ast_samples = []
        for vector in [published, own]:
            values = []
            for x in [[F(0)]*n, vector, [-v for v in vector]]:
                nodes = eval_ast(dec, x)
                fv = nodes[dec['obj']]
                assert fv == eval_form(form, x)
                values.append(fv)
                for rr in a['row_results']:
                    assert nodes[dec['rows'][rr['source_row']]] == eval_form(rr['form'], x)
            assert sub(add(values[1],values[2]),mul(F(2),values[0])) == quadratic(Q,vector)
            ast_samples.append([pair(v) for v in values])
        assert ast_samples[0] == record['original_AST_values_at_zero_v_minus_v']
        psd = record['PSD_screen']
        assert psd['pivot_column'] == 0 and not psd['completed_pivots'] and not psd['elimination_columns']
        expected_status = 'zero-pivot-nonzero-row' if cross else 'negative-pivot'
        assert psd['status'] == expected_status
        if cross:
            j = psd['coupled_column']
            assert Q.get((0,0),0) == 0 and Q[0,j] == q(psd['off_diagonal']) != 0
        else:
            assert Q[0,0] == q(psd['pivot']) < 0
        # Closed-form audit of first-pivot counter charges; no saved driver replay.
        row0 = sum(i == 0 and j > 0 for i,j in upper)
        entries = len(upper)+n+row0
        cert = record['certificate_work_delta']
        assert cert == dict(ops=n+3, cumulative_modeled_entries=entries, cumulative_modeled_payload_bytes=entries*128)
        work = record['total_research_work']
        assert work['ops'] <= 1000000 and work['cumulative_modeled_entries'] <= 262144
        assert work['source_edges'] <= 65536 and work['max_integer_bits'] <= 126
        assert work['cumulative_modeled_payload_bytes'] == 128*work['cumulative_modeled_entries']
        finite = all(b['lo'] is not None and b['hi'] is not None for b in dec['effective'])
        bounded = finite and all(abs(q(b[k])) < 10**15 for b in dec['effective'] for k in ['lo','hi'])
        assert record['original_finite_box'] == finite and record['original_box_in_range'] == bounded
        assert record['actual_working_box'].startswith('UNKNOWN') and not record['production_seed']
        rows.append(dict(name=name, rank=record['rank'], source_sha256=record['source_sha256'], n=n, cross_pairs=len(cross), diagonal_support=len(diag), full_Q_entries=len(Q), principal_minor_indices=minor_indices, negative_principal_minor=pair(det), independent_direction=[[i,pair(v)] for i,v in enumerate(own) if v], independent_curvature=pair(ov), published_direction=record['negative_direction'], published_curvature=pair(pv), positive_curvature=pair(posv) if posv is not None else None, AST_values=ast_samples, strict_export='PASS', original_box_in_range=bounded, status=expected_status, certificate_charges=cert))
    assert len(rows) == 33 and sum(r['cross_pairs'] > 0 for r in rows) == 26
    csvrows = list(csv.DictReader((PACK/'source-bound-table.csv').open()))
    assert len(csvrows) == len(results)
    for c,r in zip(csvrows,results):
        for k,v in c.items():
            expected = r['PSD_screen']['status'] if k == 'PSD_status' else r[k]
            if isinstance(expected,list):
                assert ast.literal_eval(v) == expected
            else:
                assert v == str(expected)
    summary = read('summary.json')
    assert summary['certificate_total_ops'] == sum(r['certificate_work_delta']['ops'] for r in results) == 3495
    assert summary['total_research_ops'] == sum(r['total_research_work']['ops'] for r in results) == 536322
    assert summary['max_research_ops'] == max(r['total_research_work']['ops'] for r in results) == 43573
    assert summary['max_research_entries'] == max(r['total_research_work']['cumulative_modeled_entries'] for r in results) == 8083
    assert summary['max_integer_bits'] == max(r['total_research_work']['max_integer_bits'] for r in results) == 56
    assert max(r['certificate_work_delta']['cumulative_modeled_entries'] for r in results) == 904
    return rows

def selection_checks():
    sel = read('inputs/DD/selection.json')
    classified = [json.loads(line) for line in (PACK/'inputs/context/11-classification.jsonl').read_text().splitlines()]
    pop = [r for r in classified if r['classification'] == 'primal-only-numerical-search-route' and r['grammar']['objective_degree_upper_bound'] == 2]
    assert len(pop) == sel['population_count'] == 124
    ordered = sorted(pop,key=lambda r:r['name'])
    first = [r for r in ordered if r['historical_loss']][:20]
    taken = {r['name'] for r in first}
    expected = first + [r for r in ordered if r['name'] not in taken][:20]
    assert [r['name'] for r in expected] == [r['name'] for r in sel['selected']]
    old = read('inputs/DD/source-bound-table.json')
    kept = read('source-results.json')
    refused = read('inherited-refusals.json')
    assert len(old) == len(expected) == 40
    assert refused == [r for r in old if r['objective_grammar'] != 'pass']
    assert [r['name'] for r in kept] == [r['name'] for r in old if r['objective_grammar'] == 'pass']
    history = {r['instance']:r for r in map(json.loads,(PACK/'inputs/context/10-paired-normalized.jsonl').read_text().splitlines())}
    bound = read('input-bindings.json')['original_bindings']
    assert sum(r['history']['loss'] for r in bound) == 36
    for r in bound:
        assert r['history'] == history[r['name']]
    return dict(population=124, lexical_selected=40, historical_losses=36, unexamined=84, retained_forms=33, remaining_records=refused, source_selection_timing='recorded claim only; not independently attested', raw_NL_redecoded=False, archive_reopened=False, inherited_failures=['du-opt ASCII binary-reader exception', 'ex2_1_1 later row-side Fraction exception; matrix retained'], inherited_grammar_refusals=['alan','du-opt5','ex2_1_10','ex2_1_7','fac3'], inherited_budget_refusal='color_lab3_3x0')

def algebra_controls():
    # Reconstruct the three positive LDL certificates from their saved numbers.
    controls = read('certificate-controls.json')['checks']
    matrices = [[[F(2),F(1)],[F(1),F(2)]], [[F(1),F(2)],[F(2),F(4)]], [[F(0),F(0)],[F(0),F(1)]]]
    checks = []
    for c,Q in zip(controls,matrices):
        ps = [q(p) for p in c['result']['pivots']]
        L = [[F(i == j) for j in range(2)] for i in range(2)]
        for j, col in enumerate(c['result']['elimination_columns']):
            for i, val in col:
                L[i][j] = q(val)
        reconstructed = [[total(mul(mul(L[i][k],ps[k]),L[j][k]) for k in range(2)) for j in range(2)] for i in range(2)]
        assert reconstructed == Q and all(p >= 0 for p in ps)
        checks.append(dict(name=c['name'], exact_LDL_reconstruction=True))
    assert controls[3]['result']['status'] == 'zero-pivot-nonzero-row'
    assert controls[4]['result']['pivot'] == ['-3','1']
    assert F(1)-F(2)**2/F(1) == -3
    assert -(F(1)**2) < 0  # zero pivot coupling minor
    overflow = False
    try:
        add(F(LIMIT,2), F(-LIMIT,2))
    except AssertionError:
        overflow = True
    assert overflow
    assert controls[5]['result'] == 'Arithmetic' and controls[6]['result'] == 'Budget'
    Q = {(0,0):F(1), (0,1):F(2), (1,0):F(2), (1,1):F(4)}
    v = [F(2),F(-1)]
    assert quadratic(Q,v) == 0
    residual = dict(Q)
    residual[1,1] -= 2
    assert quadratic(residual,v) == -2
    # Scalar zero-curvature support cases, including irrelevant infinite sides.
    def support(g,lo,hi,x):
        if g == 0:
            return F(0)
        endpoint = lo if g > 0 else hi
        return None if endpoint is None else g*(endpoint-x)
    assert support(F(0),None,None,F(7)) == 0
    assert support(F(2),F(-3),None,F(1)) == -8
    assert support(F(-2),None,F(4),F(1)) == -6
    assert support(F(1),None,F(4),F(1)) is None
    assert support(F(-1),F(0),None,F(1)) is None
    return dict(positive_LDL=checks, zero_row_and_coupling=True, negative_Schur_pivot=True, unreduced_overflow_refused=True, entry_control='static audit: 262144 existing entries plus any positive reservation exceeds cap', clipped_D_counterexample=dict(Q=[[1,2],[2,4]], D=[0,2], v=[2,-1], Q_quadratic=0, residual_quadratic=-2), zero_curvature_box_support='finite and infinite endpoint cases PASS', controls_are_abstract_not_source_admissions=True)

def producer_checks():
    # Parse as data; do not import/execute solver.py.
    source = (PACK/'inputs/DD/source-data/solver.py').read_text()
    module = ast.parse(source)
    func = next(x for x in module.body if isinstance(x,ast.FunctionDef) and x.name == '_convex_qp_node_lower_bound')
    args = [a.arg for a in func.args.args+func.args.kwonlyargs]
    assert 'separable_curvature' not in args
    clipped = [a for a in ast.walk(func) if isinstance(a,ast.Assign) and any(isinstance(t,ast.Name) and t.id == 'D' for t in a.targets)]
    assert len(clipped) == 1 and 'maximum' in ast.unparse(clipped[0])
    calls = [c for c in ast.walk(func) if isinstance(c,ast.Call) and isinstance(c.func,ast.Name) and c.func.id == func.name]
    assert len(calls) == 1 and [kw.arg for kw in calls[0].keywords] == ['deadline']
    assert '_highs_solve_lp' in ast.get_source_segment(source,func)
    return dict(immutable_source='3af5f78725ad300f6a569a054a960e03374d55cd', source_sha256=hashlib.sha256(source.encode()).hexdigest(), current_D_is_clipped_DD=True, source_owned_D_argument_exists=False, recursive_calls=1, recursive_keywords=['deadline'], verified_LP_branch_present=True, native_or_backend_executed=False, proposed_D_zero_must_reach_actual_producer_and_recursion=True)

def main():
    rows = source_checks()
    source_bits = BITS
    selection = selection_checks()
    algebra = algebra_controls()
    producer = producer_checks()
    ready = read('ready.json')
    assert ready['decision'] == 'DEFER' and not ready['ready_for_code'] and ready['production_seed'] is None
    for k in ['native_admission_qualified','native_consumer_qualified','numerical_global_consumer_qualified','native_cost_qualified','performance_qualified','practical_baseline_ready','DATA_or_activation_qualified','future_pilot_designed']:
        assert ready[k] is False
    result = dict(status='PASS', scope='New PSD conclusions and affected contracts only; prior source decoding reused by hash binding', matrices=rows, selection=selection, algebra=algebra, producer=producer, independent_source_arithmetic_max_bits=source_bits, independent_checked_operations=OPS, counter_scope='reviewer arithmetic count, distinct from author research charges', totals=dict(matrices=33, cross_indefinite=26, diagonal_not_PSD=7, PSD_passes=0, original_boxes_in_range=sum(r['original_box_in_range'] for r in rows), cross_original_boxes_in_range=sum(r['original_box_in_range'] and r['cross_pairs'] > 0 for r in rows)), decision='DEFER', ready_for_code=False, no_native_solver_build_or_historical_execution=True)
    with (OUT/'exact-checks.json').open('x') as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    print(json.dumps(dict(status='PASS', totals=result['totals'], independent_source_arithmetic_max_bits=source_bits, independent_checked_operations=OPS)))

if __name__ == '__main__':
    main()
