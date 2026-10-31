#!/usr/bin/env python3
"""Exact finite checks for quality-neutral PQ repairs; no optimizer."""
from fractions import Fraction as F
from itertools import product
from random import Random


def basis_coordinates(columns):
    """Independent-column basis and coordinates, via exact reduced elimination.

    A simple checker implementation, not the fastest complexity implementation.
    Each active pivot vector stores its representation in the original basis.
    """
    if not columns:
        return [], []
    d = len(columns[0])
    pivots, basis = {}, []
    coords = []
    for idx, column in enumerate(columns):
        assert len(column) == d
        v = list(map(F, column))
        rep = [F(0)] * len(basis)
        for pivot, (vec, oldrep) in sorted(pivots.items()):
            scale = v[pivot]
            if scale:
                v = [x-scale*y for x, y in zip(v, vec)]
                rep = [x+scale*y for x, y in zip(rep, oldrep)]
        p = next((j for j, value in enumerate(v) if value), None)
        if p is None:
            coords.append(rep)
            continue
        scale = v[p]
        # v/scale = (column - sum rep[k]*basis[k])/scale.
        newrep = [-x/scale for x in rep] + [1/scale]
        for oldpivot, (vec, oldrep) in list(pivots.items()):
            pivots[oldpivot] = (vec, oldrep + [F(0)])
        pivots[p] = ([x/scale for x in v], newrep)
        basis.append(idx)
        for old in coords:
            old.append(F(0))
        coords.append([F(j == len(basis)-1) for j in range(len(basis))])
    return basis, coords


def compiled_circuits(columns):
    """One normalized <=rank+1-support null vector per non-coloop column."""
    basis, coordinates = basis_coordinates(columns)
    rank = len(basis)
    circuits = [None] * len(columns)
    nonbasis = [i for i in range(len(columns)) if i not in basis]
    for i in nonbasis:
        h = {i: F(1)}
        for b, beta in zip(basis, coordinates[i]):
            if beta:
                h[b] = -beta
        circuits[i] = h
    for a, b in enumerate(basis):
        witness = next((i for i in nonbasis if coordinates[i][a]), None)
        if witness is None:
            continue
        beta = coordinates[witness][a]
        h = {b: F(1), witness: -1/beta}
        for t, other in enumerate(basis):
            if t != a and coordinates[witness][t]:
                h[other] = coordinates[witness][t]/beta
        circuits[b] = h
    return basis, coordinates, circuits


def repair(table, q, y, candidate, circuit):
    d = [q[candidate]*flow-value for flow, value in zip(y, table[candidate])]
    if not any(d):
        return [row[:] for row in table], d
    if circuit is None:
        return None, d
    ans = [row[:] for row in table]
    for row, coefficient in circuit.items():
        ans[row] = [value+coefficient*error for value, error in zip(ans[row], d)]
    return ans, d


def fiber(q, y, qlo=F(0), qhi=F(1), ylo=F(0), yhi=F(1)):
    return (max(qlo*y+ylo*q-qlo*ylo, qhi*y+yhi*q-qhi*yhi),
            min(qhi*y+ylo*q-qhi*ylo, qlo*y+yhi*q-qlo*yhi))


def assert_fibers(table, q, y):
    for i, row in enumerate(table):
        for j, value in enumerate(row):
            lo, hi = fiber(q[i], y[j])
            assert lo <= value <= hi, (i, j, value, lo, hi)


def moments(table, qualities):
    return [[sum(table[i][j]*signature[k] for i, signature in enumerate(qualities))
             for j in range(len(table[0]))] for k in range(len(qualities[0]))]


def test_compilation():
    rng = Random(1729)
    count = 0
    for d in range(1, 5):
        for n in range(1, 8):
            for _ in range(15):
                columns = [tuple(F(rng.randint(-3, 3)) for _ in range(d)) for i in range(n)]
                basis, coords, circuits = compiled_circuits(columns)
                r = len(basis)
                for i, column in enumerate(columns):
                    assert tuple(sum(coords[i][k]*columns[b][j] for k, b in enumerate(basis))
                                 for j in range(d)) == column
                    h = circuits[i]
                    other_rank = len(basis_coordinates(columns[:i]+columns[i+1:])[0])
                    assert (h is None) == (other_rank < r)
                    if h is not None:
                        assert h[i] == 1 and len(h) <= r+1
                        assert all(sum(coef*columns[k][j] for k, coef in h.items()) == 0 for j in range(d))
                    count += 1
    return count


def assert_native_fixture(q, y, table, bypass):
    assert len(q) == 3 and sum(q) == 1
    assert all(0 <= z <= 1 for z in q+y+bypass)
    assert_fibers(table, q, y)
    assert all(sum(table[i][j] for i in range(3)) == y[j] for j in range(3))
    assert y[0]+bypass[0] == y[1]+bypass[1] == 1
    assert y[2] == F(3, 5)
    assert F(1, 2)*table[1][0]+table[2][0] <= F(1, 4)
    assert F(1, 2)*table[1][1]+table[2][1]+bypass[1] >= F(3, 4)
    assert sum(map(sum, table)) <= 3
    assert sum(table[0])+bypass[0] <= 3
    assert sum(table[1]) <= 3
    assert sum(table[2])+bypass[1] <= 3
    assert all(sum(row) <= 3*q[i] for i, row in enumerate(table))
    objective = sum(map(sum, table))+2*sum(bypass)
    assert objective == F(13, 5)+sum(bypass) <= F(7, 2)
    return objective


def fixture():
    q = [F(1, 3)]*3
    y = [F(7, 10), F(7, 10), F(3, 5)]
    signatures = [(F(1), F(0)), (F(1), F(1, 2)), (F(1), F(1))]
    table = [[F(13, 40), F(1, 8), F(13, 60)],
             [F(1, 4), F(1, 4), F(1, 6)],
             [F(1, 8), F(13, 40), F(13, 60)]]
    assert_fibers(table, q, y)
    assert [sum(row) for row in table] == [F(2, 3)]*3
    assert moments(table, signatures) == [y, [F(1, 4), F(9, 20), F(3, 10)]]
    _, _, circuits = compiled_circuits(signatures)
    # The basis is sources 0 and 1; middle source's compiled alternative uses source2.
    repaired, delta = repair(table, q, y, 1, circuits[1])
    assert circuits[1] == {1: F(1), 2: F(-1, 2), 0: F(-1, 2)}
    assert delta == [F(-1, 60), F(-1, 60), F(1, 30)]
    assert_fibers(repaired, q, y)
    assert [sum(row) for row in repaired] == [F(2, 3)]*3
    assert moments(repaired, signatures) == moments(table, signatures)
    assert repaired[1] == [F(7, 30), F(7, 30), F(1, 5)]
    assert repaired != table
    b = [F(3, 10)]*2
    value = assert_native_fixture(q, y, table, b)
    assert assert_native_fixture(q, y, repaired, b) == value
    assert value == F(16, 5)
    assert sum(map(sum, repaired))+2*sum(b) == value
    assert value-F(31, 10) == F(1, 10)
    # A full root-LP optimum realizes the lower certificate bA+bB >=1/2.
    root_q, root_y = [F(1, 2), F(0), F(1, 2)], [F(3, 4), F(3, 4), F(3, 5)]
    root_w = [[F(1, 2), F(1, 4), F(3, 10)], [F(0)]*3,
              [F(1, 4), F(1, 2), F(3, 10)]]
    assert_fibers(root_w, root_q, root_y)
    assert moments(root_w, signatures) == [root_y, [F(1, 4), F(1, 2), F(3, 10)]]
    assert assert_native_fixture(root_q, root_y, root_w, [F(1, 4)]*2) == F(31, 10)
    # Original optimum p=1/4, source proportions (3/4,0,1/4).
    orig_q, orig_y = [F(3, 4), F(0), F(1, 4)], [F(1), F(1, 3), F(3, 5)]
    orig_w = [[a*b for b in orig_y] for a in orig_q]
    assert_fibers(orig_w, orig_q, orig_y)
    assert moments(orig_w, signatures) == [orig_y, [F(1, 4), F(1, 12), F(3, 20)]]
    assert F(1, 12)+F(2, 3) == F(3, 4)
    assert assert_native_fixture(orig_q, orig_y, orig_w, [F(0), F(2, 3)]) == F(49, 15)
    assert F(49, 15)-F(31, 10) == F(1, 6)
    # Exact univariate lower bound sampled on every 1/120 grid point.
    samples = 0
    for k in range(121):
        p = F(k, 120)
        if p == 0 or p == 1:
            bound = F(3, 4)
        else:
            bound = max(F(0), 1-F(1, 4)/p)+max(F(0), (F(3, 4)-p)/(1-p))
        assert bound >= F(2, 3)
        samples += 1
    # A nonseparable path-price perturbation has the explicitly charged drift.
    cost = [[F(0)]*3 for _ in range(3)]
    cost[1][0] = F(6)
    rho = sum(cost[i][j]*(repaired[i][j]-table[i][j]) for i in range(3) for j in range(3))
    assert rho == F(-1, 10)
    assert rho == sum(delta[j]*sum(circuits[1][i]*cost[i][j] for i in circuits[1]) for j in range(3))
    return samples


def test_boundaries():
    sig = [(F(1), F(0)), (F(1), F(1))]
    _, _, circ = compiled_circuits(sig)
    assert circ == [None, None]  # Neither moment column can be reproduced by the other.
    # Fibers, rather than moment identities alone, reject overlarge neutral movement.
    sig = [(F(1), F(0)), (F(1), F(1, 2)), (F(1), F(1))]
    _, _, cir = compiled_circuits(sig)
    q, y = [F(1, 3)]*3, [F(3, 4), F(3, 4), F(1, 2)]
    w = [[F(1, 3), F(1, 12), F(1, 4)],
         [F(1, 3), F(1, 3), F(0)],
         [F(1, 12), F(1, 3), F(1, 4)]]
    assert_fibers(w, q, y)
    v, _ = repair(w, q, y, 1, cir[1])
    assert v[0][0] == F(3, 8) > fiber(q[0], y[0])[1]
    # Omitting the row-margin premise changes a source total despite all terminal moments.
    q, y = [F(1, 3)]*3, [F(1, 2)]*2
    w = [[F(1, 4), F(1, 4)], [F(1, 12), F(1, 12)], [F(1, 6), F(1, 6)]]
    assert_fibers(w, q, y)
    v, delta = repair(w, q, y, 1, cir[1])
    assert moments(v, sig) == moments(w, sig)
    assert sum(delta) == F(1, 6)
    assert [sum(row) for row in v] != [sum(row) for row in w]
    # The old point obeys this source cap; the unchecked proposal does not.
    assert sum(w[1]) <= F(1, 4) < sum(v[1])
    # General ER2 replays this actual source-total delta and refuses PASS.
    assert sum(v[1]) == sum(w[1])+sum(delta)
    # A mass-only direction exists although complete quality signatures are full rank.
    mass_circuit = compiled_circuits([(F(1),), (F(1),)])[2][0]
    q2, y2 = [F(1, 2)]*2, [F(1, 2)]*2
    w2 = [[F(3, 10), F(1, 5)], [F(1, 5), F(3, 10)]]
    changed, change = repair(w2, q2, y2, 0, mass_circuit)
    assert_fibers(changed, q2, y2)
    assert [sum(row) for row in changed] == [sum(row) for row in w2]
    before_quality, after_quality = w2[1], changed[1]
    assert before_quality != after_quality
    assert all(F(0) <= z <= F(1, 2) for z in after_quality)
    # Broad raw quality ranges accept; an equality at the baseline rejects.
    assert after_quality[0] != before_quality[0]
    # A chosen joint set with donors disjoint from selected rows preserves both targets.
    sig4 = [(F(1), F(0)), (F(1), F(1, 3)), (F(1), F(2, 3)), (F(1), F(1))]
    q4, y4 = [F(1, 4)]*4, [F(1, 2)]*2
    w4 = [[F(1, 8), F(1, 8)], [F(7, 48), F(5, 48)],
          [F(5, 48), F(7, 48)], [F(1, 8), F(1, 8)]]
    h1 = {1: F(1), 0: F(-2, 3), 3: F(-1, 3)}
    h2 = {2: F(1), 0: F(-1, 3), 3: F(-2, 3)}
    v1, d1 = repair(w4, q4, y4, 1, h1)
    v2, d2 = repair(w4, q4, y4, 2, h2)
    joint = [[v1[i][j]+v2[i][j]-w4[i][j] for j in range(2)] for i in range(4)]
    assert joint[1] == joint[2] == [F(1, 8)]*2
    assert_fibers(joint, q4, y4)
    assert moments(joint, sig4) == moments(w4, sig4)
    assert [sum(row) for row in joint] == [sum(row) for row in w4]
    return 6


def main():
    print(f'PASS: {test_compilation()} exact column/circuit/coloop checks')
    print(f'PASS: positive PQ fixture, LP and original certificates, {fixture()} univariate grid checks')
    print(f'PASS: {test_boundaries()} boundary and chosen-joint-set fixtures')


if __name__ == '__main__':
    main()
