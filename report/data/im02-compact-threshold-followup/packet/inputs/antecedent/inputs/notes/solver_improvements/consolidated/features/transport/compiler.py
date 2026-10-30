"""Source-bound centering, transport and sparse rectangular Monge compilation."""
from fractions import Fraction as F
from .model import Block, Group, Model, Plan, Refusal, Row, Source, Work, add, polynomial, rational
from .hall import projection, verify_projection

FORMS = ('center', 'transport_full', 'transport_sparse', 'ordered_metric', 'monge')


def groups_of(source, work):
    candidates = []
    for index, row in enumerate(source.rows):
        work.check()
        poly = dict(row.polynomial)
        coefficients = {mon[0]: value for mon, value in poly.items() if mon}
        if row.sense != '==' or not coefficients or len(set(coefficients.values())) != 1:
            continue
        count = -poly.get((), F(0)) / next(iter(coefficients.values()))
        if 2 <= len(coefficients) <= 16 and count.denominator == 1 and 0 <= count <= len(coefficients):
            candidates.append(Group(index, tuple(sorted(coefficients)), int(count)))
    used, groups = set(), []
    for group in sorted(candidates, key=lambda group: (len(group.indices), group.row)):
        if not used.intersection(group.indices):
            groups.append(group); used.update(group.indices)
    return tuple(groups)


def _base(source):
    obj = dict(source.objective)
    linear = [obj.get((i,), F(0)) + obj.get((i, i), F(0)) for i in range(len(source.names))]
    pairs = {(i, j): value for mon, value in source.objective if len(mon) == 2 for i, j in [mon] if i != j}
    return linear, pairs, obj.get((), F(0))


def _matrix(matrix):
    if not 1 <= len(matrix) <= 64 or not 1 <= len(matrix[0]) <= 64 or any(len(row) != len(matrix[0]) for row in matrix):
        raise Refusal('bounded rectangular matrix required')
    return tuple(tuple(rational(value) for value in row) for row in matrix)


def center(matrix, a, b):
    matrix = _matrix(matrix)
    if type(a) is not int or type(b) is not int or not 0 <= a < len(matrix) or not 0 <= b < len(matrix[0]):
        raise Refusal('centering anchor range')
    p = tuple(row[b] for row in matrix)
    q = tuple(value - matrix[a][b] for value in matrix[a])
    residual = tuple((i, j, value - p[i] - q[j]) for i, row in enumerate(matrix)
                     for j, value in enumerate(row) if value - p[i] - q[j])
    return p, q, residual


def metric(matrix):
    matrix = _matrix(matrix)
    r = len(matrix)
    if r < 2 or any(len(row) != r for row in matrix):
        raise Refusal('ordered metric requires a common square label order')
    gaps = []
    for i in range(r - 1):
        for j in range(r - 1):
            delta = matrix[i][j] + matrix[i+1][j+1] - matrix[i][j+1] - matrix[i+1][j]
            if (i != j and delta) or (i == j and delta > 0):
                raise Refusal('not a nonnegative ordered line metric')
            if i == j:
                gaps.append(-delta / 2)
    positions = [F(0)]
    for gap in gaps:
        positions.append(positions[-1] + gap)
    p = tuple(matrix[i][0] - positions[i] for i in range(r))
    q = tuple(matrix[0][j] - positions[j] - p[0] for j in range(r))
    return p, q, tuple(gaps)


def monge(matrix):
    matrix = _matrix(matrix)
    if len(matrix) < 2 or len(matrix[0]) < 2 or any(len(row) != len(matrix[0]) for row in matrix):
        raise Refusal('rectangular label matrix required')
    curvature = []
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0]) - 1):
            delta = matrix[i][j] + matrix[i+1][j+1] - matrix[i][j+1] - matrix[i+1][j]
            if delta > 0:
                raise Refusal('positive mixed curvature cannot use a convex epigraph')
            if delta:
                curvature.append((i, j, delta))
    return (tuple(row[0] for row in matrix),
            tuple(value - matrix[0][0] for value in matrix[0]), tuple(curvature))


def _block(source, groups, original, g, h, form, work):
    G, H = groups[g], groups[h]
    I, J = G.indices, H.indices
    B = tuple(tuple(original.get(tuple(sorted((i, j))), F(0)) for j in J) for i in I)
    before = sum(bool(value) for row in B for value in row)
    work.check()
    if not before or (form != 'center' and (G.cardinality != 1 or H.cardinality != 1)):
        return None
    if form in ('ordered_metric', 'monge'):
        try:
            p, q, extra = metric(B) if form == 'ordered_metric' else monge(B)
        except Refusal:
            return None
        size = sum(bool(value) for value in extra) if form == 'ordered_metric' else len(extra)
        if size >= before:
            return None
        if not size:
            return Block('affine', g, h, p, q)
        return Block('metric', g, h, p, q, gaps=extra) if form == 'ordered_metric' else Block('monge', g, h, p, q, curvature=extra)
    best = None
    for a in range(len(I)):
        for b in range(len(J)):
            p, q, residual = center(B, a, b)
            work.check()
            candidate = (len(residual), a, b)
            if best is None or candidate < best[0]:
                best = candidate, p, q, residual
    (size, a, b), p, q, residual = best
    if size >= before:
        return None
    if not residual:
        return Block('affine', g, h, p, q)
    if form == 'center':
        return Block('center', g, h, p, q, residual=residual, anchor=(a, b))
    if form == 'transport_full':
        return Block('full', g, h, p, q, residual=residual, anchor=(a, b))
    try:
        hall = projection(len(I), len(J), [(i, j) for i, j, _ in residual], _work=work)
    except Refusal as exc:
        if str(exc) != 'Hall cover exceeds budget':
            raise
        return None
    return Block('sparse', g, h, p, q, residual=residual, anchor=(a, b), projection=hall)


def _apply(block, groups, linear, pairs, work):
    G, H = groups[block.g], groups[block.h]
    I, J = G.indices, H.indices
    for i, value in zip(I, block.row_offsets):
        linear[i] += H.cardinality * value; work.check(linear[i])
    for j, value in zip(J, block.column_offsets):
        linear[j] += G.cardinality * value; work.check(linear[j])
    for i in I:
        for j in J:
            pairs.pop(tuple(sorted((i, j))), None)
    if block.kind == 'center':
        for i, j, value in block.residual:
            pairs[tuple(sorted((I[i], J[j])))] = value
    if block.kind == 'monge':
        for i, j, delta in block.curvature:
            for index in (*I[i+1:], *J[j+1:]):
                linear[index] += delta / 2; work.check(linear[index])


def compile_plan(source, *, form='monge', deadline=None):
    if type(source) is not Source or form not in FORMS:
        raise Refusal('declared Source and explicit transport form required')
    work = Work(deadline); source.revalidate(); work.check()
    groups = groups_of(source, work)
    linear, original, constant = _base(source)
    pairs, blocks = dict(original), []
    membership = {index: g for g, group in enumerate(groups) for index in group.indices}
    candidates = set()
    for i, j in original:
        work.check()
        if i in membership and j in membership and membership[i] != membership[j]:
            candidates.add(tuple(sorted((membership[i], membership[j]))))
    for g, h in sorted(candidates):
        block = _block(source, groups, original, g, h, form, work)
        if block is not None:
            blocks.append(block); _apply(block, groups, linear, pairs, work)
    plan = Plan(source.signature, form, groups, tuple(blocks), tuple(linear), constant,
                tuple((i, j, value) for (i, j), value in sorted(pairs.items())))
    verify_plan(source, plan, _work=work)
    return plan


def verify_plan(source, plan, *, deadline=None, _work=None):
    """Replay exact identities against ORIGINAL coefficients; do not rerun search.

    No supplied block, support graph or coefficient list is its own authority.
    Even full plans and empty affine blocks are tied to all source data.
    """
    work = _work or Work(deadline)
    if (type(source) is not Source or type(plan) is not Plan or plan.form not in FORMS
            or any(type(value) is not tuple for value in (plan.groups, plan.blocks, plan.linear, plan.pairs))):
        raise Refusal('source/plan type or form')
    source.revalidate(); work.check()
    groups = groups_of(source, work)
    if plan.source_signature != source.signature or plan.groups != groups:
        raise Refusal('stale source signature, rows, order or groups')
    if any(type(entry) is not tuple or len(entry) != 3
           or type(entry[0]) is not int or type(entry[1]) is not int
           or type(entry[2]) is not F for entry in plan.pairs):
        raise Refusal('immutable exact residual objective required')
    linear, original, constant = _base(source)
    pairs, seen = dict(original), set()
    allowed = {'center': ('center', 'affine'), 'transport_full': ('full', 'affine'),
               'transport_sparse': ('sparse', 'affine'), 'ordered_metric': ('metric', 'affine'),
               'monge': ('monge', 'affine')}[plan.form]
    for block in plan.blocks:
        work.check()
        if (type(block) is not Block or block.kind not in allowed
                or type(block.g) is not int or type(block.h) is not int
                or not 0 <= block.g < block.h < len(groups) or (block.g, block.h) in seen):
            raise Refusal('duplicate, invalid or unsupported source block')
        seen.add((block.g, block.h)); G, H = groups[block.g], groups[block.h]
        I, J = G.indices, H.indices
        if (any(type(value) is not tuple for value in (block.row_offsets, block.column_offsets,
                block.residual, block.anchor, block.gaps, block.curvature))
                or any(type(entry) is not tuple or len(entry) != 3
                       or type(entry[0]) is not int or type(entry[1]) is not int
                       or type(entry[2]) is not F for entry in (*block.residual, *block.curvature))):
            raise Refusal('immutable exact block record required')
        if plan.form != 'center' and (G.cardinality != 1 or H.cardinality != 1):
            raise Refusal('transport needs two one-of groups')
        B = tuple(tuple(original.get(tuple(sorted((i, j))), F(0)) for j in J) for i in I)
        p, q = block.row_offsets, block.column_offsets
        if (len(p) != len(I) or len(q) != len(J) or any(type(v) is not F for v in (*p, *q))):
            raise Refusal('source affine offset dimensions/types')
        if block.kind in ('center', 'full', 'sparse'):
            if len(block.anchor) != 2 or any(type(v) is not int for v in block.anchor):
                raise Refusal('source anchor')
            a, b = block.anchor
            if not 0 <= a < len(I) or not 0 <= b < len(J):
                raise Refusal('source anchor range')
            expected_p = tuple(B[i][b] for i in range(len(I)))
            expected_q = tuple(B[a][j] - B[a][b] for j in range(len(J)))
            expected_e = tuple((i, j, B[i][j] - expected_p[i] - expected_q[j])
                               for i in range(len(I)) for j in range(len(J))
                               if B[i][j] - expected_p[i] - expected_q[j])
            if (p, q, block.residual) != (expected_p, expected_q, expected_e) or block.gaps or block.curvature:
                raise Refusal('changed source residual coefficients or offsets')
            if block.kind == 'sparse':
                verify_projection(len(I), len(J), [(i, j) for i, j, _ in expected_e], block.projection, _work=work)
            elif block.projection is not None:
                raise Refusal('unexpected projection')
        elif block.kind == 'affine':
            if (block.anchor or block.residual or block.gaps or block.curvature or block.projection is not None
                    or any(B[i][j] != p[i] + q[j] for i in range(len(I)) for j in range(len(J)))):
                raise Refusal('invalid source affine block')
        elif block.kind == 'metric':
            if (len(I) != len(J) or len(block.gaps) != len(I)-1 or block.anchor or block.residual
                    or block.curvature or block.projection is not None
                    or any(type(v) is not F or v < 0 for v in block.gaps)):
                raise Refusal('metric domain or sign')
            positions = [F(0)]
            for gap in block.gaps:
                positions.append(positions[-1] + gap)
            if any(B[i][j] != p[i] + q[j] + abs(positions[i]-positions[j]) for i in range(len(I)) for j in range(len(J))):
                raise Refusal('metric identity differs from source')
        else:
            if block.anchor or block.residual or block.gaps or block.projection is not None:
                raise Refusal('unexpected Monge data')
            expected = []
            for i in range(len(I)-1):
                for j in range(len(J)-1):
                    delta = B[i][j]+B[i+1][j+1]-B[i][j+1]-B[i+1][j]
                    if delta > 0:
                        raise Refusal('positive source curvature')
                    if delta:
                        expected.append((i, j, delta))
            if (p != tuple(row[0] for row in B) or q != tuple(v-B[0][0] for v in B[0])
                    or block.curvature != tuple(expected)):
                raise Refusal('Monge identity differs from source')
        _apply(block, groups, linear, pairs, work)
    expected_pairs = tuple((i, j, value) for (i, j), value in sorted(pairs.items()))
    if plan.linear != tuple(linear) or plan.pairs != expected_pairs or plan.constant != constant:
        raise Refusal('compiled objective differs from source proof')
    if any(type(value) is not F for value in (*plan.linear, plan.constant)):
        raise Refusal('noncanonical exact objective')
    work.check()
    return True


def compile_model(source, plan, *, deadline=None):
    work = Work(deadline)
    verify_plan(source, plan, _work=work)
    if not plan.blocks:
        return Model(source.names, len(source.names), source.objective, source.rows, source.signature)
    names, rows = list(source.names), list(source.rows)
    obj = {(i,): value for i, value in enumerate(plan.linear) if value}
    if plan.constant:
        obj[()] = plan.constant
    for i, j, value in plan.pairs:
        obj[(i, j)] = value
    def variable():
        work.check()
        name = '_transport_' + str(len(names))
        if name in source.names or len(names) >= 16384:
            raise Refusal('auxiliary name or variable budget')
        names.append(name)
        return len(names)-1
    def row(sense, terms):
        work.check()
        if len(rows) >= 32768:
            raise Refusal('lift row budget')
        rows.append(Row(sense, polynomial(terms, len(names), 1)))
    for block in plan.blocks:
        I, J = plan.groups[block.g].indices, plan.groups[block.h].indices
        if block.kind in ('center', 'affine'):
            continue
        if block.kind in ('metric', 'monge'):
            terms = [(k, k, gap) for k, gap in enumerate(block.gaps) if gap] if block.kind == 'metric' else [(i, j, -delta/2) for i, j, delta in block.curvature]
            for i, j, weight in terms:
                h = variable()
                delta = {(index,): F(1) for index in I[i+1:]}
                delta.update({(index,): F(-1) for index in J[j+1:]})
                row('<=', [*delta.items(), ((h,), F(-1))])
                row('<=', [*((mon, -value) for mon, value in delta.items()), ((h,), F(-1))])
                add(obj, (h,), weight, work)
            continue
        E = {(i, j): value for i, j, value in block.residual}
        if block.kind == 'full':
            a, b = block.anchor
            W = {(i, j): variable() for i in range(len(I)) for j in range(len(J)) if i != a and j != b}
            for i in range(len(I)):
                if i != a:
                    row('<=', [*(( (W[i,j],), F(1)) for j in range(len(J)) if j != b), ((I[i],), F(-1))])
            for j in range(len(J)):
                if j != b:
                    row('<=', [*(( (W[i,j],), F(1)) for i in range(len(I)) if i != a), ((J[j],), F(-1))])
            row('<=', [((), F(1)), ((I[a],), F(-1)), ((J[b],), F(-1)), *(( (index,), F(-1)) for index in W.values())])
        else:
            W = {(i, j): variable() for i, j in sorted(E)}
            aa = [{(index,): F(1)} for index in I]
            bb = [{(index,): F(1)} for index in J]
            for (i, j), index in W.items():
                aa[i][(index,)] = F(-1); bb[j][(index,)] = F(-1)
            for i in sorted({i for i, j in E}):
                row('>=', aa[i])
            for j in sorted({j for i, j in E}):
                row('>=', bb[j])
            for subset, neighbors in block.projection.cuts:
                row('<=', [(mon, value) for i in subset for mon, value in aa[i].items()]
                    + [(mon, -value) for j in neighbors for mon, value in bb[j].items()])
        for (i, j), value in E.items():
            if (i, j) not in W:
                raise Refusal('source residual on anchor')
            add(obj, (W[i,j],), value, work)
    work.check()
    return Model(tuple(names), len(source.names), polynomial(obj, len(names)), tuple(rows), source.signature)
