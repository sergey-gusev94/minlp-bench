"""Protected exact steady branch of recognized_solve1613/closed_form1586.

No numerical conditional solver, price proposal, or old whole-chain extractor
is called. Complete canonical source data are replayed before issuing authority.
"""
from dataclasses import dataclass
from fractions import Fraction as Q

from ._scope import (
    Captured, Refusal, Work, capture, check_authority, check_canonical,
    check_captured, check_point, evaluate, feasible, parse,
)
from .products import Preparation


@dataclass(frozen=True)
class ChainData:
    stages: int
    blocks: tuple
    resource: Q
    cardinality: int
    weights: tuple
    charges: tuple
    constant: Q


@dataclass(frozen=True)
class SteadyCertificate:
    source: Captured
    data: ChainData
    normalized_floor: Q | None
    point: tuple | None
    authority: str


def recognize_chain(source, work):
    v, m = len(source.domains), len(source.rows)
    n = 3 * (m - 2) - 2 * v
    if not 1 <= n <= 8 or (v - 4*n) % (3*n):
        raise Refusal("complete half-power chain count gate")
    stages = (v - 4*n) // (3*n)
    if not 2 <= stages <= 7:
        raise Refusal("bounded half-power stage count")
    binaries = {i for i, (_, kind, _, _) in enumerate(source.domains) if kind == "binary"}
    if len(binaries) != n:
        raise Refusal("chain selector coverage")
    rows, production, used = [], {}, set()
    for rid, (sense, expression) in enumerate(source.rows):
        p, roots = parse(expression, source.domains, work)
        if sense == ">=":
            p, roots, sense = {k: -c for k, c in p.items()}, {k: -c for k, c in roots.items()}, "<="
        rows.append((p, roots, sense))
        if sense == "==" and len(roots) == len(p) == 1:
            (k, shift), pc = next(iter(roots.items()))
            key, yc = next(iter(p.items()))
            if len(key) != 1 or shift or -pc/yc != 2 or k == key[0] or k in production:
                raise Refusal("production equation shape")
            production[k] = key[0]
            used.add(rid)
    if (len(production) != n*(stages+1) or len(set(production.values())) != len(production)
            or set(production) & set(production.values())):
        raise Refusal("all production rows covered")
    by_y = {y: k for k, y in production.items()}
    edges, incoming = {}, set()
    for rid, (p, roots, sense) in enumerate(rows):
        if rid in used or sense != "==" or roots or len(p) != 4 or any(len(key) != 1 for key in p):
            continue
        lin = {key[0]: c for key, c in p.items()}
        candidates = []
        for y in set(lin) & set(by_y):
            k, scale = by_y[y], -lin[y]
            if lin.get(k) != -Q(3, 4)*scale:
                continue
            nexts = [j for j in lin if j != k and j in production and lin[j] == scale]
            controls = [j for j in lin if j not in production and j not in by_y and j not in binaries and lin[j] == scale]
            if len(nexts) == len(controls) == 1:
                candidates.append((k, nexts[0], controls[0]))
        if len(candidates) != 1:
            continue
        k, nxt, control = candidates[0]
        if k in edges or nxt in incoming:
            raise Refusal("chain fork/merge")
        edges[k] = (nxt, control)
        incoming.add(nxt)
        used.add(rid)
    starts = sorted(set(production) - incoming)
    if len(starts) != n or len(edges) != n*stages:
        raise Refusal("chain topology coverage")
    blocks, selectors, thetas = [], set(), set()
    for start in starts:
        capitals, controls = [start], []
        while capitals[-1] in edges:
            nxt, c = edges[capitals[-1]]
            if nxt in capitals:
                raise Refusal("cyclic chain")
            capitals.append(nxt)
            controls.append(c)
        if len(controls) != stages:
            raise Refusal("uniform complete chain length")
        terminals, epigraphs = [], []
        for rid, (p, roots, sense) in enumerate(rows):
            if rid in used:
                continue
            if sense == "==" and not roots and set(p) - {()} == {(capitals[-1],)} | {(b,) for b in binaries if (b,) in p}:
                bs = [b for b in binaries if (b,) in p]
                scale = p.get((capitals[-1],), Q(0))
                if len(bs) == 1 and scale and p[(bs[0],)] == 7*scale and p.get((), 0) == -16*scale:
                    terminals.append((rid, bs[0]))
            if sense == "<=" and len(p) == 1 and set(roots) == {(c, Q(0)) for c in controls}:
                key, coefficient = next(iter(p.items()))
                if len(key) == 1 and coefficient < 0 and all(value == coefficient for value in roots.values()):
                    epigraphs.append((rid, key[0]))
        if len(terminals) != 1 or len(epigraphs) != 1:
            raise Refusal("terminal and epigraph full coverage")
        (trid, b), (erid, theta) = terminals[0], epigraphs[0]
        if b in selectors or theta in thetas:
            raise Refusal("chain shared private role")
        selectors.add(b)
        thetas.add(theta)
        used.update((trid, erid))
        blocks.append((tuple(capitals), tuple(controls), tuple(production[k] for k in capitals), b, theta))
    cardinality, resource = None, None
    firsts = {block[1][0] for block in blocks}
    for rid, (p, roots, sense) in enumerate(rows):
        if rid in used:
            continue
        lin = {key[0]: c for key, c in p.items() if len(key) == 1}
        if roots or sense != "<=" or set(p) - {()} != {(i,) for i in lin} or not lin or len(set(lin.values())) != 1:
            raise Refusal("uncovered original chain row")
        scale = next(iter(lin.values()))
        if scale <= 0:
            raise Refusal("chain coupling sign")
        rhs = work.q(-p.get((), Q(0))/scale)
        if set(lin) == selectors and cardinality is None:
            if rhs.denominator != 1 or not 0 <= rhs <= n:
                raise Refusal("chain cardinality")
            cardinality = int(rhs)
        elif set(lin) == firsts and resource is None and rhs > 0:
            resource = rhs
        else:
            raise Refusal("extra chain coupling")
        used.add(rid)
    if cardinality is None or resource is None or len(used) != len(rows):
        raise Refusal("all original chain rows required")
    roles = [j for ks, cs, ys, b, theta in blocks for j in ks+cs+ys+(b, theta)]
    if sorted(roles) != list(range(v)):
        raise Refusal("all original chain variables required")
    for ks, cs, ys, b, theta in blocks:
        for indices, minimum_upper in ((ks, 64), (cs, 63), (ys[1:-1], 16)):
            if any(source.domains[j][1] != "continuous" or source.domains[j][2] != 1 or source.domains[j][3] < minimum_upper for j in indices):
                raise Refusal("corrected chain domain invariant")
        if (source.domains[ys[0]][1:] != ("continuous", Q(8), Q(8))
                or source.domains[ys[-1]][1:] != ("continuous", Q(6), Q(8))
                or source.domains[b][1:] != ("binary", Q(0), Q(1))
                or source.domains[theta][1:] != ("continuous", Q(-100*stages), Q(0))):
            raise Refusal("chain endpoint/selector/epigraph domains")
    p, roots = parse(source.objective, source.domains, work)
    sign = Q(1) if source.sense == "minimize" else Q(-1)
    p = {key: work.q(sign*value) for key, value in p.items()}
    if roots or any(key and (len(key) != 1 or key[0] not in thetas | selectors) for key in p):
        raise Refusal("chain objective coverage")
    weights = tuple(p.get((block[4],), Q(0)) for block in blocks)
    charges = tuple(p.get((block[3],), Q(0)) for block in blocks)
    if any(w <= 0 for w in weights):
        raise Refusal("positive epigraph weights required")
    return ChainData(stages, tuple(blocks), resource, cardinality, weights, charges, p.get((), Q(0)))


def _checked(model, proof, work):
    if type(proof) is not SteadyCertificate:
        raise Refusal("typed steady-chain certificate required")
    source = capture(model, work)
    check_captured(proof.source, source, work)
    data = recognize_chain(source, work)
    _check_data(proof.data, data, work)
    check_authority(proof.authority, ("exact_optimum", "infeasible"), work)
    if proof.normalized_floor is not None:
        check_canonical(proof.normalized_floor, Q(0), work)
    if proof.point is not None:
        check_point(proof.point, len(source.domains), work)
    work.check()
    if source != proof.source:
        raise Refusal("complete chain source changed")
    work.check()
    if data != proof.data:
        raise Refusal("canonical chain data changed")
    work.check()
    n, stages = len(data.blocks), data.stages
    if data.resource < n:
        # Every original first control is >=1; their sum cannot be <=B<n.
        if proof.authority != "infeasible" or proof.normalized_floor is not None or proof.point is not None:
            raise Refusal("chain resource contradiction payload")
        result = Preparation("infeasible", certificate=proof)
    else:
        if data.resource < 4*n:
            raise Refusal("steady attainer outside resource cap; priced/face branch unported")
        # Telescoping and 2sqrt(k)-k/4 <=4 give sum(c)<=4T+7b.
        # Cauchy gives sum(sqrt(c))<=sqrt(T(4T+7b)). Verify selector
        # dominance by signed squaring, never by a floating square root.
        if data.cardinality:
            for w, charge in zip(data.weights, data.charges):
                lhs = work.q(charge + 2*stages*w)
                if lhs < 0 or work.q(lhs*lhs) < work.q(w*w*stages*(4*stages+7)):
                    raise Refusal("selector dominance not proved")
        floor = work.q(data.constant - 2*stages*sum(data.weights, Q(0)))
        if proof.authority != "exact_optimum" or type(proof.normalized_floor) is not Q or proof.normalized_floor != floor:
            raise Refusal("steady-chain floor/authority mismatch")
        if not feasible(source, proof.point, work):
            raise Refusal("steady witness violates complete original model")
        sign = Q(1) if source.sense == "minimize" else Q(-1)
        if work.q(sign*evaluate(source.objective, proof.point, work)) != floor:
            raise Refusal("steady witness does not attain independent floor")
        result = Preparation("exact_optimum", sign*floor, proof.point, proof)
    if capture(model, work) != source:
        raise Refusal("chain source changed during replay")
    work.check()
    return result


def _check_data(value, reference, work):
    work.check()
    if type(value) is not ChainData:
        raise Refusal("exact chain data required")
    check_canonical((value.stages, value.blocks, value.resource, value.cardinality,
                     value.weights, value.charges, value.constant),
                    (reference.stages, reference.blocks, reference.resource, reference.cardinality,
                     reference.weights, reference.charges, reference.constant), work)


def verify_steady_chain(model, proof, *, deadline):
    """Replay full original source, theorem hypotheses, floor, and attainer."""
    try:
        return _checked(model, proof, Work(deadline))
    except (TypeError, KeyError, AttributeError, OverflowError, ZeroDivisionError, RecursionError) as exc:
        raise Refusal("malformed detached chain proof: " + str(exc)) from exc


def prepare_steady_chain(model, *, deadline):
    """Explicit corrected-template preparation; no implicit priced fallback."""
    try:
        work = Work(deadline)
        source = capture(model, work)
        data = recognize_chain(source, work)
        if data.resource < len(data.blocks):
            proof = SteadyCertificate(source, data, None, None, "infeasible")
        else:
            point = [Q(0)]*len(source.domains)
            for ks, cs, ys, b, theta in data.blocks:
                for j in ks:
                    point[j] = Q(16)
                for j in cs:
                    point[j] = Q(4)
                for j in ys:
                    point[j] = Q(8)
                point[b], point[theta] = Q(0), Q(-2*data.stages)
            floor = work.q(data.constant - 2*data.stages*sum(data.weights, Q(0)))
            proof = SteadyCertificate(source, data, floor, tuple(point), "exact_optimum")
        return _checked(model, proof, work)
    except (Refusal, TypeError, KeyError, AttributeError, OverflowError, ZeroDivisionError, RecursionError) as exc:
        return Preparation("none", reason=str(exc))
