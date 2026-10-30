"""Small-cover Hall projection, closure and independent exact certificate checks."""
from itertools import combinations
from .model import Hall, Refusal, Work


def _edges(r, s, edges):
    if type(r) is not int or type(s) is not int or not 1 <= r <= 64 or not 1 <= s <= 64:
        raise Refusal('Hall dimensions')
    edges = tuple(sorted(set(edges)))
    if any(type(i) is not int or type(j) is not int or not 0 <= i < r or not 0 <= j < s for i, j in edges):
        raise Refusal('Hall edge domain')
    return edges


def _cover(r, s, edges, work):
    adjacency = {i: [] for i in range(r)}
    for i, j in edges:
        adjacency[i].append(j)
    mate = {}
    def augment(i, seen):
        work.check()
        for j in adjacency[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in mate or augment(mate[j], seen):
                mate[j] = i
                return True
        return False
    for i in range(r):
        augment(i, set())
    zr, zc = set(range(r)) - set(mate.values()), set()
    todo = list(zr)
    while todo:
        i = todo.pop()
        for j in adjacency[i]:
            work.check()
            if mate.get(j) == i or j in zc:
                continue
            zc.add(j)
            if j in mate and mate[j] not in zr:
                zr.add(mate[j]); todo.append(mate[j])
    return tuple(sorted(set(range(r)) - zr)), tuple(sorted(zc))


def _subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def _closed_cuts(r, s, edges, cr, cc, work):
    e = set(edges)
    neighbors = [{j for j in range(s) if (i, j) not in e} for i in range(r)]
    initial = []
    for subset in _subsets(cr):
        work.check()
        initial.append(set(subset))
    for missing in _subsets(cc):
        work.check()
        initial.append({i for i in range(r) if all((i, j) in e for j in missing)})
    cuts = set()
    for subset in initial:
        work.check()
        actual = set().union(*(neighbors[i] for i in subset))
        closed = {i for i in range(r) if neighbors[i] <= actual}
        if closed and len(actual) < s:
            cuts.add((tuple(sorted(closed)), tuple(sorted(actual))))
    keep = []
    for subset, neighborhood in sorted(cuts):
        redundant = False
        for other, right in cuts:
            work.check()
            if (subset, neighborhood) != (other, right) and set(subset) <= set(other) and set(right) <= set(neighborhood):
                redundant = True
                break
        if not redundant:
            keep.append((subset, neighborhood))
    return tuple(keep)


def projection(r, s, edges, *, max_cover=10, deadline=None, _work=None):
    work = _work or Work(deadline)
    if type(max_cover) is not int or not 0 <= max_cover <= 10:
        raise Refusal('Hall cover budget')
    e = _edges(r, s, edges)
    cr, cc = _cover(r, s, e, work)
    if len(cr) + len(cc) > max_cover:
        raise Refusal('Hall cover exceeds budget')
    return Hall(r, s, e, cr, cc, _closed_cuts(r, s, e, cr, cc, work))


def verify_projection(r, s, edges, packet, *, deadline=None, _work=None):
    """Check against caller's SOURCE-derived support, not packet-derived edges."""
    work = _work or Work(deadline)
    e = _edges(r, s, edges)
    if type(packet) is not Hall or (packet.rows, packet.columns, packet.edges) != (r, s, e):
        raise Refusal('Hall source support mismatch')
    cr, cc = packet.cover_rows, packet.cover_columns
    if (cr != tuple(sorted(set(cr))) or cc != tuple(sorted(set(cc)))
            or any(type(i) is not int or not 0 <= i < r for i in cr)
            or any(type(j) is not int or not 0 <= j < s for j in cc)
            or len(cr) + len(cc) > 10 or any(i not in cr and j not in cc for i, j in e)):
        raise Refusal('invalid support cover')
    if packet.cuts != _closed_cuts(r, s, e, cr, cc, work):
        raise Refusal('incomplete or changed Hall cut family')
    work.check()
    return True


def admits(a, b, packet):
    if len(a) != packet.rows or len(b) != packet.columns:
        raise Refusal('residual mass dimensions')
    return (all(value >= 0 for value in (*a, *b)) and sum(a) == sum(b)
            and all(sum(a[i] for i in subset) <= sum(b[j] for j in neighborhood)
                    for subset, neighborhood in packet.cuts))
