"""Small exact equal-capacity shared-product/category proof and replay.

For fixed binary selectors and state endpoint, concavity puts an activity
minimum at a box/single-balance vertex: full capacities, at most one partial,
and zeros. A separately concave shared-state quadratic puts its minimum at an
endpoint. The producer enumerates roles; replay computes the lower bound by
an independent dynamic program. No numerical proposal has proof authority.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from ._scope import (
    Captured, Refusal, Work, capture, check_authority, check_canonical,
    check_captured, check_point, evaluate, feasible, parse, root,
)


@dataclass(frozen=True)
class Block:
    x: int
    y: int
    binary: int
    weight: Q
    cap: Q
    shift: Q
    root_cost: Q
    linear: Q
    product_cost: Q
    charge: Q


@dataclass(frozen=True)
class Data:
    z: int
    lower: Q
    upper: Q
    state: tuple
    capacity: Q
    resource: Q
    cardinality: int
    blocks: tuple


@dataclass(frozen=True)
class Certificate:
    source: Captured
    data: Data
    omitted: tuple
    endpoints: tuple
    normalized_floor: Q
    core_point: tuple
    original_point: tuple | None
    authority: str


@dataclass(frozen=True)
class Preparation:
    """Proposal only: existing owning finalizers retain publication authority.

bound is in original objective sense (upper bound for maximize). A bound-only
result has no original point. No native model fixing or result replacement is
authorized merely by constructing this object.
    """
    authority: str
    bound: Q | None = None
    point: tuple | None = None
    certificate: object = None
    reason: str = ""


def _omitted(indices, count, work):
    work.check()
    if type(indices) is not tuple or len(indices) > 8:
        raise Refusal("at most eight explicit omitted row indices required")
    for i in indices:
        work.check()
        if type(i) is not int or i.bit_length() > 6 or not 0 <= i < count:
            raise Refusal("bounded exact omitted row index required")
    if tuple(sorted(set(indices))) != indices:
        raise Refusal("at most eight sorted distinct explicit omitted row indices required")
    return indices


def recognize(source, omitted, work):
    """Derive theorem data afresh from every original domain/row/objective."""
    omitted = _omitted(omitted, len(source.rows), work)
    domains = source.domains
    n = (len(domains) - 1) // 3
    if not 1 <= n <= 8 or len(domains) != 3 * n + 1 or len(source.rows) - len(omitted) != 2 * n + 2:
        raise Refusal("shared-product complete shape")
    binaries = {i for i, (_, kind, lo, hi) in enumerate(domains) if kind == "binary"}
    if len(binaries) != n or any(domains[i][2:] != (0, 1) for i in binaries):
        raise Refusal("full binary selector domains required")
    poly, roots = parse(source.objective, domains, work)
    sign = Q(1) if source.sense == "minimize" else Q(-1)
    poly = {key: work.q(sign * value) for key, value in poly.items()}
    roots = {key: work.q(sign * value) for key, value in roots.items()}
    if len(roots) != n:
        raise Refusal("one nonzero positive sqrt cost per activity required")
    activities = {}
    for (x, shift), coefficient in roots.items():
        if x in binaries or x in activities or coefficient <= 0 or domains[x][2] != 0:
            raise Refusal("concave nonnegative activity role")
        activities[x] = (shift, coefficient)
    rows = []
    for i, (sense, expression) in enumerate(source.rows):
        p, r = parse(expression, domains, work)
        if r:
            raise Refusal("only polynomial original rows supported")
        if i in omitted:
            if any(len(key) > 1 for key in p):
                raise Refusal("omitted rows must be affine")
            continue
        if sense == ">=":
            p, sense = {key: -value for key, value in p.items()}, "<="
        rows.append((p, sense))
    used, products, states = set(), {}, set()
    for rid, (p, sense) in enumerate(rows):
        quad = [key for key in p if len(key) == 2]
        lin = [key for key in p if len(key) == 1]
        if sense != "==" or len(p) != 2 or len(quad) != 1 or len(lin) != 1:
            continue
        key, y = quad[0], lin[0][0]
        xs = [i for i in key if i in activities]
        if len(xs) != 1 or p[key] != -p[(y,)]:
            continue
        x = xs[0]
        z = key[1] if key[0] == x else key[0]
        if (x in products or y in binaries or y in activities or z in binaries
                or z in activities or y == z or y in products.values()):
            raise Refusal("aliased product roles")
        products[x] = y
        states.add(z)
        used.add(rid)
    if len(products) != n or len(states) != 1:
        raise Refusal("shared product row coverage")
    z = next(iter(states))
    selectors, activation = set(), {}
    for rid, (p, sense) in enumerate(rows):
        if rid in used or sense != "<=" or len(p) != 2 or any(len(key) != 1 for key in p):
            continue
        xx = [key[0] for key in p if key[0] in activities and p[key] > 0]
        bb = [key[0] for key in p if key[0] in binaries and p[key] < 0]
        if len(xx) != 1 or len(bb) != 1:
            continue
        x, b = xx[0], bb[0]
        if x in activation or b in selectors:
            raise Refusal("duplicate activation role")
        activation[x] = (b, work.q(-p[(b,)] / p[(x,)]))
        selectors.add(b)
        used.add(rid)
    all_roles = [z] + [i for x in sorted(activities) for i in (x, products[x], activation[x][0])] if len(activation) == n else []
    if selectors != binaries or sorted(all_roles) != list(range(len(domains))):
        raise Refusal("complete original variable role coverage")
    cardinality, balance = None, None
    for rid, (p, sense) in enumerate(rows):
        if rid in used:
            continue
        keys = set(p) - {()}
        if sense == "<=" and keys == {(b,) for b in binaries} and len({p[key] for key in keys}) == 1:
            scale = p[next(iter(keys))]
            if scale <= 0 or cardinality is not None:
                raise Refusal("cardinality sign/coverage")
            value = work.q(-p.get((), Q(0)) / scale)
            if value.denominator != 1 or not 0 <= value <= n:
                raise Refusal("integral cardinality")
            cardinality = int(value)
        elif sense == "==" and keys == {(x,) for x in activities} and balance is None:
            if all(p[key] < 0 for key in keys):
                p = {key: -value for key, value in p.items()}
            if not all(p[key] > 0 for key in keys):
                raise Refusal("positive resource weights")
            balance = (p, -p.get((), Q(0)))
        else:
            raise Refusal("extra or unsupported original row")
        used.add(rid)
    if len(used) != len(rows) or cardinality is None or balance is None:
        raise Refusal("full original core row coverage")
    state = tuple(poly.pop((z,) * degree, Q(0)) for degree in range(3))
    if state[2] > 0:
        raise Refusal("state must be affine or concave quadratic")
    if any(len(key) != 1 or key[0] not in set(activities) | set(products.values()) | binaries for key in poly):
        raise Refusal("unaccounted objective term")
    lower, upper = domains[z][2:]
    blocks = []
    capacities = set()
    weights, resource = balance
    for x in sorted(activities):
        work.check()
        y, (b, limit) = products[x], activation[x]
        cap = min(limit, domains[x][3])
        if cap <= 0:
            raise Refusal("positive effective capacity required")
        yl, yu = domains[y][2:]
        if yl > min(Q(0), cap * lower) or yu < max(Q(0), cap * upper):
            raise Refusal("product bounds restrict the endpoint theorem")
        weight = weights[(x,)]
        capacities.add(work.q(weight * cap))
        shift, coefficient = activities[x]
        blocks.append(Block(x, y, b, weight, cap, shift, coefficient,
                            poly.get((x,), Q(0)), poly.get((y,), Q(0)), poly.get((b,), Q(0))))
    if len(capacities) != 1:
        raise Refusal("unequal weighted capacities")
    capacity = next(iter(capacities))
    if not 0 <= resource <= cardinality * capacity:
        raise Refusal("resource outside supported feasible core")
    work.check()
    return Data(z, lower, upper, state, capacity, resource, cardinality, tuple(blocks))


# full, partial, used selector. Empty selectors remain essential for signed charges.
_COUNTS = {"off": (0, 0, 0), "empty": (0, 0, 1), "full": (1, 0, 1), "partial": (0, 1, 1)}


def _counts(data):
    full = int(data.resource // data.capacity)
    residual = data.resource - full * data.capacity
    return full, int(residual > 0), residual


def _costs(data, z, work):
    _, partial, residual = _counts(data)
    rows = []
    for block in data.blocks:
        amounts = {"off": Q(0), "empty": Q(0), "full": block.cap}
        if partial:
            amounts["partial"] = work.q(residual / block.weight)
        row = {}
        for role, x in amounts.items():
            value = work.q(block.root_cost * root(block.shift + x, work))
            value = work.q(value + (block.linear + block.product_cost * z) * x)
            row[role] = work.q(value + (block.charge if role != "off" else Q(0)))
        rows.append(row)
    state = work.q(data.state[0] + data.state[1] * z + data.state[2] * z * z)
    return rows, state


def _enumerate(rows, data, work):
    f, p, _ = _counts(data)
    best = None
    for roles in product(*(tuple(row) for row in rows)):
        work.check()
        if roles.count("full") != f or roles.count("partial") != p or sum(role != "off" for role in roles) > data.cardinality:
            continue
        value = Q(0)
        for row, role in zip(rows, roles):
            value = work.q(value + row[role])
        if best is None or value < best[0]:
            best = (value, roles)
    if best is None:
        raise Refusal("no complete category assignment")
    return best


def _independent_floor(rows, data, work):
    """Forward dynamic program; does not call the producer's enumeration."""
    full, partial, _ = _counts(data)
    states = {(0, 0, 0): Q(0)}
    for row in rows:
        next_states = {}
        for (f, p, k), value in states.items():
            for role, cost in row.items():
                work.check()
                df, dp, dk = _COUNTS[role]
                key = f + df, p + dp, k + dk
                if key[0] > full or key[1] > partial or key[2] > data.cardinality:
                    continue
                candidate = work.q(value + cost)
                if key not in next_states or candidate < next_states[key]:
                    next_states[key] = candidate
        states = next_states
    values = [v for (f, p, _), v in states.items() if (f, p) == (full, partial)]
    if not values:
        raise Refusal("incomplete category domain")
    return min(values)


def _point(data, z, roles, size, work):
    _, _, residual = _counts(data)
    point = [Q(0)] * size
    point[data.z] = z
    for block, role in zip(data.blocks, roles):
        x = block.cap if role == "full" else work.q(residual / block.weight) if role == "partial" else Q(0)
        point[block.x], point[block.y], point[block.binary] = x, work.q(x * z), Q(role != "off")
    return tuple(point)


def _core(source, omitted):
    return Captured(source.identity, source.domains, source.sense, source.objective,
                    tuple(row for i, row in enumerate(source.rows) if i not in omitted))


def _preparation(proof):
    sign = Q(1) if proof.source.sense == "minimize" else Q(-1)
    return Preparation(proof.authority, sign * proof.normalized_floor, proof.original_point, proof)


def prepare(model, *, deadline, omitted_indices=()):
    """Opt-in pure proof preparation; refusal returns authority='none'."""
    try:
        work = Work(deadline)
        source = capture(model, work)
        data = recognize(source, omitted_indices, work)
        endpoints, best = [], None
        for z in sorted({data.lower, data.upper}):
            rows, state = _costs(data, z, work)
            cost, roles = _enumerate(rows, data, work)
            value = work.q(state + cost)
            endpoints.append((z, value))
            if best is None or value < best[0]:
                best = (value, _point(data, z, roles, len(source.domains), work))
        floor, point = best
        if not feasible(_core(source, omitted_indices), point, work):
            raise Refusal("core witness failed complete original core check")
        attained = feasible(source, point, work)
        authority = "exact_optimum" if attained else "lower_bound" if source.sense == "minimize" else "upper_bound"
        proof = Certificate(source, data, omitted_indices, tuple(endpoints), floor,
                            point, point if attained else None, authority)
        # No producer can publish its own unchecked floor.
        return _verify(model, proof, work)
    except (Refusal, TypeError, KeyError, AttributeError, OverflowError, ZeroDivisionError, RecursionError) as exc:
        return Preparation("none", reason=str(exc))


def verify(model, proof, *, deadline):
    """Explicit checks survive -O. Rebuild source/data and verify every claim.

This checks a detached Certificate, not a native result object or a signature
alone. Invalid proofs raise Refusal and never authorize native publication.
    """
    try:
        return _verify(model, proof, Work(deadline))
    except (TypeError, KeyError, AttributeError, OverflowError, ZeroDivisionError, RecursionError) as exc:
        raise Refusal("malformed detached proof: " + str(exc)) from exc


def _verify(model, proof, work):
    if type(proof) is not Certificate:
        raise Refusal("typed detached certificate required")
    source = capture(model, work)
    check_captured(proof.source, source, work)
    # Derivation uses only the fresh source and explicitly validated indices.
    # No detached source/data equality occurs before all its leaves are safe.
    data = recognize(source, proof.omitted, work)
    _check_data(proof.data, data, work)
    check_authority(proof.authority, ("exact_optimum", "lower_bound", "upper_bound"), work)
    endpoint_count = 1 if data.lower == data.upper else 2
    check_canonical(proof.endpoints, ((Q(0), Q(0)),) * endpoint_count, work)
    check_canonical(proof.normalized_floor, Q(0), work)
    check_point(proof.core_point, len(source.domains), work)
    if proof.original_point is not None:
        check_point(proof.original_point, len(source.domains), work)
    work.check()
    if source != proof.source:
        raise Refusal("complete original source/identity changed")
    work.check()
    if data != proof.data:
        raise Refusal("canonical core data changed")
    work.check()
    expected = []
    for z in sorted({data.lower, data.upper}):
        rows, state = _costs(data, z, work)
        expected.append((z, work.q(state + _independent_floor(rows, data, work))))
    work.check()
    if tuple(expected) != proof.endpoints:
        raise Refusal("independent endpoint/category lower bound mismatch")
    work.check()
    floor = min(value for _, value in expected)
    if type(proof.normalized_floor) is not Q or floor != proof.normalized_floor:
        raise Refusal("claimed floor mismatch")
    if not feasible(_core(source, proof.omitted), proof.core_point, work):
        raise Refusal("core point violates an original domain or retained row")
    sign = Q(1) if source.sense == "minimize" else Q(-1)
    if work.q(sign * evaluate(source.objective, proof.core_point, work)) != floor:
        raise Refusal("core point does not attain independently verified floor")
    attained = feasible(source, proof.core_point, work)
    authority = "exact_optimum" if attained else "lower_bound" if sign == 1 else "upper_bound"
    if proof.authority != authority or proof.original_point != (proof.core_point if attained else None):
        raise Refusal("original feasibility/attainment authority mismatch")
    if capture(model, work) != source:
        raise Refusal("source changed during replay")
    work.check()
    return _preparation(proof)


def _check_data(value, reference, work):
    work.check()
    if type(value) is not Data:
        raise Refusal("exact shared-product data required")
    check_canonical((value.z, value.lower, value.upper, value.state, value.capacity,
                     value.resource, value.cardinality),
                    (reference.z, reference.lower, reference.upper, reference.state,
                     reference.capacity, reference.resource, reference.cardinality), work)
    if type(value.blocks) is not tuple or len(value.blocks) != len(reference.blocks):
        raise Refusal("detached block dimension mismatch")
    for block, expected in zip(value.blocks, reference.blocks):
        work.check()
        if type(block) is not Block:
            raise Refusal("exact shared-product block required")
        check_canonical((block.x, block.y, block.binary, block.weight, block.cap,
                         block.shift, block.root_cost, block.linear, block.product_cost, block.charge),
                        (expected.x, expected.y, expected.binary, expected.weight, expected.cap,
                         expected.shift, expected.root_cost, expected.linear, expected.product_cost,
                         expected.charge), work)
