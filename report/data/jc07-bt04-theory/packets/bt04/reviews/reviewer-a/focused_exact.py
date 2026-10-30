"""Independent finite checks for BT04; no solver or authoritative output writes."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
import importlib.util
import json
import random
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('bt04_math', BASE / 'check_exact.py')
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def source_rows():
    """Decode OSiL independently and replay every audit polynomial/domain."""
    ns = '{os.optimizationservices.org}'
    doc = ET.parse(BASE / 'inputs/retained/genpooling_lee2.osil').getroot()
    data = doc.find(ns + 'instanceData')
    vs = list(data.find(ns + 'variables'))
    cs = list(data.find(ns + 'constraints'))
    rows = [defaultdict(F) for _ in cs]
    def expand(node):
        return [F(x.text) + j * F(x.get('incr', '0'))
                for x in node for j in range(int(x.get('mult', '1')))]
    matrix = data.find(ns + 'linearConstraintCoefficients')
    starts = list(map(int, expand(matrix.find(ns + 'start'))))
    vals = expand(matrix.find(ns + 'value'))
    ri = matrix.find(ns + 'rowIdx')
    ids = list(map(int, expand(ri if ri is not None else matrix.find(ns + 'colIdx'))))
    for outer, (a, b) in enumerate(zip(starts, starts[1:])):
        for pos in range(a, b):
            row, col = (ids[pos], outer) if ri is not None else (outer, ids[pos])
            rows[row][(col,)] += F(float(vals[pos]))
    for q in data.find(ns + 'quadraticCoefficients'):
        pair = tuple(sorted((int(q.get('idxOne')), int(q.get('idxTwo')))))
        rows[int(q.get('idx'))][pair] += F(float(q.get('coef', '1')))
    audit = json.loads((BASE / 'source-audit.json').read_text())
    assert len(audit['domains']) == len(vs) == 53
    assert len(audit['rows']) == len(cs) == 92
    assert sorted(x['retained_column'] for x in audit['domains']) == list(range(53))
    assert sorted(x['retained_row'] for x in audit['rows']) == list(range(92))
    for domain in audit['domains']:
        v = vs[domain['retained_column']]
        assert F(domain['lo']) == F(float(v.get('lb', '0')))
        assert F(domain['hi']) == F(float(v.get('ub', '1' if v.get('type') == 'B' else 'inf')))
        assert domain['type'] == {'C': 'continuous', 'B': 'binary'}[v.get('type', 'C')]
    for record in audit['rows']:
        j = record['retained_row']; node = cs[j]; row = dict(rows[j])
        lo, hi = node.get('lb', '-INF'), node.get('ub', 'INF')
        if lo == hi:
            sense = '=='; rhs = F(float(lo))
        elif lo == '-INF':
            sense = '<='; rhs = F(float(hi))
        else:
            assert hi == 'INF'; sense = '<='; rhs = -F(float(lo))
            row = {k: -v for k, v in row.items()}
        row[()] = -rhs
        actual = {tuple(t['monomial']): F(t['coefficient']) for t in record['polynomial_minus_rhs']}
        if sense == '==':
            assert actual == row or actual == {k: -v for k, v in row.items()}
        else:
            assert record['sense'] == sense and actual == row
    objective = { (int(c.get('idx')),): F(float(c.text))
                 for c in data.find(ns + 'objectives')[0] }
    assert objective == {tuple(x['monomial']): F(x['coefficient']) for x in audit['objective']}
    for j in range(22, 31):
        assert rows[j] == {k: -v for k, v in rows[j + 9].items()}
    return {'domains': 53, 'rows': 92, 'objective_terms': len(objective), 'sign_pairs': 9}


def cut_checks():
    """Hoffman subset inequalities are independent of augmenting-path code."""
    rng = random.Random(104004)
    count = 0
    for case in range(400):
        n = 2 + case % 4
        arcs = []
        for _ in range(1 + case % 8):
            u, v = rng.sample(range(n), 2)
            lo = F(rng.randrange(-4, 4), 3)
            hi = lo + F(rng.randrange(5), 3)
            arcs.append((u, v, lo, hi))
        has_bad_cut = False
        for mask in range(1 << n):
            S = {v for v in range(n) if mask >> v & 1}
            outgoing = sum((lo for u, v, lo, hi in arcs if u in S and v not in S), F(0))
            incoming = sum((hi for u, v, lo, hi in arcs if u not in S and v in S), F(0))
            has_bad_cut |= outgoing > incoming
        witness, error = candidate.circulation(arcs)
        assert (witness is None) == has_bad_cut
        if error:
            assert F(error['cut_deficit']) > 0
        count += 1
    return count


def tree_checks():
    """Integral incidence polytopes permit exact integer-lattice enumeration."""
    rng = random.Random(204004)
    checks = feasible_cases = infeasible_cases = 0
    shapes = [[(0, 0), (0, 1), (1, 1)],
              [(0, 0), (0, 1), (0, 2), (1, 2)],
              [(0, 0), (1, 1)]]
    for case in range(100):
        edges = shapes[case % 3]
        I = [(F(-rng.randrange(3)), F(rng.randrange(3))) for _ in edges]
        pools = {p for p, t in edges}; terms = {t for p, t in edges}
        M = {p: F(rng.randrange(-2, 3)) for p in pools}
        R = {t: (F(-rng.randrange(3)), F(rng.randrange(3))) for t in terms}
        feasible = [values for values in product(*(range(int(lo), int(hi) + 1) for lo, hi in I))
                    if all(sum(values[i] for i, (q, t) in enumerate(edges) if q == p) == mass for p, mass in M.items())
                    and all(lo <= sum(values[i] for i, (p, q) in enumerate(edges) if q == t) <= hi for t, (lo, hi) in R.items())]
        g = [F(rng.randrange(-2, 3)) for _ in edges]
        base, flow, star, projections = candidate.flags(edges, I, M, R, g)
        assert base == bool(feasible)
        feasible_cases += bool(feasible); infeasible_cases += not feasible
        for i in range(len(edges)):
            assert flow[i] == any(v[i] == g[i] for v in feasible)
            if feasible:
                assert projections[i] == (F(min(v[i] for v in feasible)), F(max(v[i] for v in feasible)))
            checks += 1
        for p in pools:
            assert star[p] == any(all(v[i] == g[i] for i, (q, t) in enumerate(edges) if q == p) for v in feasible)
            checks += 1
    return {'cases': 100, 'feasible': feasible_cases, 'infeasible': infeasible_cases, 'singleton_checks': checks}


if __name__ == '__main__':
    print(json.dumps({'source_rows': source_rows(), 'signed_cut_networks': cut_checks(),
                      'enumerated_forests': tree_checks(), 'status': 'PASS'}, indent=2))
