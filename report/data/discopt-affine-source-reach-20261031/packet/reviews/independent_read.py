"""Fresh reviewer reader; stdlib only. Does not import or execute any archived code.

Reads complete selected original NL streams independently and compares every
expression, coefficient, row side, bound, type, source slot and consumer map.
This is mathematical/source-data evidence, not native execution attestation.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import math
import subprocess
import zipfile

BASE = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
F = Fraction
UNARY = {15: 'abs', 16: 'neg', 37: 'tanh', 38: 'tan', 39: 'sqrt',
         40: 'sinh', 41: 'sin', 42: 'log10', 43: 'log', 44: 'exp',
         45: 'cosh', 46: 'cos', 47: 'atanh', 49: 'atan', 50: 'asinh',
         51: 'asin', 52: 'acosh', 53: 'acos'}
BINARY = {0: 'add', 1: 'sub', 2: 'mul', 3: 'div', 5: 'pow', 76: 'pow', 78: 'pow'}
CHECKS = []


def same(a, b, label):
    if a != b:
        raise AssertionError((label, str(a)[:500], str(b)[:500]))
    CHECKS.append(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lift(token):
    value = float(token)
    if not math.isfinite(value):
        raise ValueError('nonfinite leaf')
    return F(*value.as_integer_ratio())


def node(op, args, line=None):
    return (op, args, line)


def from_json(t):
    op = t['op']
    if 'opcode' in t:
        code = t['opcode']
        expected = BINARY.get(code, UNARY.get(code, {11: 'min', 12: 'max', 54: 'sum', 77: 'pow'}.get(code)))
        same(op, expected, 'recorded opcode and semantic operator')
    if op == 'number':
        same(lift(t['token']), F(t['q']), 'leaf exact token lift') if 'token' in t else None
        return node(op, F(t['q']), t.get('line'))
    if op == 'variable':
        return node(op, t['index'], t.get('line'))
    if op == 'defined':
        return node(op, (t['index'], from_json(t['children'][0])), t.get('line'))
    return node(op, tuple(from_json(c) for c in t.get('children', [])), t.get('line'))


def join(body, pairs):
    return node('sum', (body,) + tuple(node('mul', (node('number', q, line), node('variable', j, line)), line) for j, q, token, line in pairs))


def add(a, b, sign=1):
    if a is None or b is None:
        return None
    out = a.copy()
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, F(0)) + sign * coefficient
        if not out[monomial]:
            del out[monomial]
    return out


def multiply(a, b):
    if a is None or b is None:
        return None
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            key = tuple(sorted(ma + mb))
            out[key] = out.get(key, F(0)) + ca * cb
            if not out[key]:
                del out[key]
    return out


def polynomial(t):
    op, args, line = t
    if op == 'number':
        return {(): args} if args else {}
    if op == 'variable':
        return {(args,): F(1)}
    if op == 'defined':
        return polynomial(args[1])
    ch = [polynomial(c) for c in args]
    if op == 'sum':
        total = {}
        for term in ch:
            total = add(total, term)
        return total
    if op in ('add', 'sub'):
        return add(*ch, sign=-1 if op == 'sub' else 1)
    if op == 'neg':
        return None if ch[0] is None else {m: -c for m, c in ch[0].items()}
    if op == 'mul':
        return multiply(*ch)
    if op == 'div':
        if ch[1] is None or any(ch[1]):
            return None
        den = ch[1].get((), F(0))
        if not den:
            raise ValueError('zero denominator')
        return None if ch[0] is None else {m: c / den for m, c in ch[0].items()}
    if op == 'pow':
        if ch[1] is None or any(ch[1]):
            return None
        exponent = ch[1].get((), F(0))
        if exponent.denominator != 1 or not 0 <= exponent <= 8:
            return None
        answer = {(): F(1)}
        for unused in range(int(exponent)):
            answer = multiply(answer, ch[0])
        return answer
    return None


def affinity(t):
    op, args, line = t
    if op in ('number', 'variable'):
        return polynomial(t)
    if op == 'defined':
        return affinity(args[1])
    ch = [affinity(c) for c in args]
    if any(c is None for c in ch):
        return None
    if op in ('sum', 'add', 'sub', 'neg'):
        return polynomial(t)
    if op == 'mul' and (not any(ch[0]) or not any(ch[1])):
        return polynomial(t)
    if op == 'div' and not any(ch[1]) and ch[1].get((), 0):
        return polynomial(t)
    return None


def count(t):
    op, args, line = t
    return 1 if op in ('number', 'variable') else 1 + (count(args[1]) if op == 'defined' else sum(map(count, args)))


def domains(t):
    op, args, line = t
    children = [] if op in ('number', 'variable') else [args[1]] if op == 'defined' else args
    result = [r for c in children for r in domains(c)]
    if op in ('div', 'pow', 'sqrt', 'log', 'log10', 'tan', 'asin', 'acos', 'acosh', 'atanh'):
        result.append((op, line))
    return result


def total_domain(t):
    op, args, line = t
    if op in ('number', 'variable'):
        return True
    children = [args[1]] if op == 'defined' else args
    if not all(map(total_domain, children)):
        return False
    if op in ('defined', 'sum', 'add', 'sub', 'neg', 'mul', 'abs', 'sin', 'cos', 'atan', 'asinh', 'exp', 'sinh', 'cosh', 'tanh', 'min', 'max'):
        return True
    p = polynomial(children[1] if op in ('div', 'pow') else children[0])
    if p is None or any(p):
        return False
    q = p.get((), F(0))
    if op == 'pow':
        if q.denominator != 1:
            return False
        if 1 <= q <= 8:
            return True
        base = polynomial(children[0])
        return q == 0 and base is not None and not any(base) and base.get((), 0) != 0
    if op == 'div':
        return bool(q)
    return {'log': q > 0, 'log10': q > 0, 'sqrt': q >= 0, 'asin': -1 <= q <= 1, 'acos': -1 <= q <= 1, 'acosh': q >= 1, 'atanh': -1 < q < 1}.get(op, False)


class RawReader:
    def __init__(self, data):
        self.lines = data.decode().splitlines()
        self.header = [list(map(int, row.split('#')[0].split())) for row in self.lines[1:10]]
        self.n, self.m, self.no = self.header[0][:3]
        self.i = 10
        self.tokens = 0
        self.definitions = {}
        self.segments = []

    def take(self):
        i = self.i
        self.i += 1
        return self.lines[i].split('#')[0].strip(), i + 1

    def expression(self):
        text, line = self.take()
        self.tokens += 1
        tag, value = text[0], text[1:]
        if tag == 'n':
            return node('number', lift(value), line)
        if tag == 'v':
            index = int(value)
            if index < self.n:
                return node('variable', index, line)
            return node('defined', (index, self.definitions[index]), line)
        assert tag == 'o', (text, line)
        code = int(value)
        if code in BINARY:
            return node(BINARY[code], (self.expression(), self.expression()), line)
        if code in UNARY:
            return node(UNARY[code], (self.expression(),), line)
        if code == 77:
            return node('pow', (self.expression(), node('number', F(2), line)), line)
        assert code in (11, 12, 54), (code, line)
        size = int(self.take()[0])
        return node({11: 'min', 12: 'max', 54: 'sum'}[code], tuple(self.expression() for unused in range(size)), line)

    def pairs(self, size):
        result = []
        for unused in range(size):
            text, line = self.take()
            j, token = text.split()
            result.append((int(j), lift(token), token, line))
        return result

    def bounds(self, size):
        result = []
        for slot in range(size):
            text, line = self.take()
            words = text.split()
            code = int(words[0])
            vals = [str(lift(x)) for x in words[1:]]
            lo, hi = {0: (vals[0], vals[1]) if len(vals) == 2 else (None, None),
                      1: (None, vals[0]) if vals else (None, None),
                      2: (vals[0], None) if vals else (None, None),
                      3: (None, None), 4: (vals[0], vals[0]) if vals else (None, None)}[code]
            result.append(dict(slot=slot, code=code, lower=lo, upper=hi, line=line, raw=text))
        return result

    def read(self):
        self.rows, self.jac, self.gradient, self.initial, self.aux, self.defs = {}, {}, [], [], [], []
        self.vb, self.rb, self.objective = None, [], None
        while self.i < len(self.lines):
            text, line = self.take()
            if not text:
                continue
            tag, data = text[0], text[1:].split()
            self.segments.append(dict(tag=tag, line=line, record=text))
            if tag == 'O':
                same(int(data[0]), 0, 'raw objective index')
                self.sense = 'min' if data[1] == '0' else 'max'
                self.objective = self.expression()
            elif tag == 'C':
                self.rows[int(data[0])] = self.expression()
            elif tag in ('J', 'G'):
                pairs = self.pairs(int(data[1]))
                if tag == 'J':
                    self.jac[int(data[0])] = pairs
                else:
                    self.gradient = pairs
            elif tag == 'V':
                index, size, kind = map(int, data)
                pairs = self.pairs(size)
                tree = join(self.expression(), pairs)
                self.definitions[index] = tree
                self.defs.append((index, size, kind, pairs, tree, line))
            elif tag == 'b':
                self.vb = self.bounds(self.n)
            elif tag == 'r':
                self.rb = self.bounds(self.m)
            elif tag == 'x':
                self.initial.extend(self.pairs(int(data[0])))
            elif tag in ('k', 'd'):
                self.aux.append(dict(tag=tag, line=line, entries=[list(self.take()) for unused in range(int(data[0]))]))
            else:
                raise AssertionError(('unsupported raw segment', tag, line))
        same(self.i, len(self.lines), 'complete source cursor')
        assert self.objective is not None and self.vb is not None
        same(len(self.defs), sum(self.header[8]), 'complete definition count')
        return self


def pairs_json(pairs):
    return [dict(column=j, q=str(q), token=token, line=line) for j, q, token, line in pairs]


def verify_poly(t, document, label):
    p = polynomial(t)
    actual = document['polynomial']
    same(None if p is None else {tuple(x['columns']): F(x['q']) for x in actual}, p, label + ' all exact polynomial terms')
    same(document['degree'], None if p is None else max(map(len, p), default=0), label + ' degree')
    same(document['native_structural_affine'], affinity(t) is not None, label + ' structural native affinity')
    same([(d['op'], d['line']) for d in document['domain_obligations']], domains(t), label + ' all partial-domain positions')
    for x in actual or []:
        q = F(x['q'])
        same(x['strict_binary64_export'], lift(str(float(q))) == q, label + ' exact export flag')
        same(x['native_range_final'], abs(q.numerator) < 2**126 and q.denominator < 2**126, label + ' final-only range flag')
    return p


def verify_model(path, data=None, document=None):
    data = path.read_bytes() if data is None else data
    raw = RawReader(data).read()
    d = json.loads((BASE / 'decoded' / path.with_suffix('.json').name).read_text()) if document is None else document
    name = path.stem
    same(d['header'], raw.lines[:10], name + ' complete header')
    same((d['n'], d['m']), (raw.n, raw.m), name + ' dimensions')
    same(d['segments'], raw.segments, name + ' all segment records/order/lines')
    same(d['initial_point_entries'], pairs_json(raw.initial), name + ' all initial-point records')
    same(d['auxiliary_records'], raw.aux, name + ' complete auxiliary records')
    same(d['suffixes'], [], name + ' no suffixes')
    same(len(d['definitions']), len(raw.defs), name + ' all definitions')
    for a, b in zip(d['definitions'], raw.defs):
        index, size, kind, pairs, tree, line = b
        same((a['index'], a['k'], a['line'], a['pairs'], from_json(a['tree'])), (index, kind, line, pairs_json(pairs), tree), name + ' definition')
    nc, no, both = raw.header[3]
    nb, ni, nbi, nci, noi = raw.header[5]
    types = ['continuous'] * raw.n
    for j in range(raw.n - ni - nb, raw.n - ni):
        types[j] = 'binary'
    for j in range(raw.n - ni, raw.n):
        types[j] = 'integer'
    groups = [(0, both, nbi), (both, nc, nci)]
    groups.append((nc, no, noi) if no > nc else (max(nc, both), max(nc, both) + no - both, noi))
    for start, end, size in groups:
        for j in range(end - size, end):
            types[j] = 'integer'
    vars_ = []
    for j, (b, typ) in enumerate(zip(raw.vb, types)):
        b = b.copy()
        if typ == 'binary':
            b['lower'] = str(max(F(0), F(b['lower']))) if b['lower'] is not None else '0'
            b['upper'] = str(min(F(1), F(b['upper']))) if b['upper'] is not None else '1'
        b.update(type=typ, source_column=j, native_column=j,
                 finite_bound_guard=all(v is None or abs(F(v)) < 10**19 for v in (b['lower'], b['upper'])),
                 integer_lattice_binary=typ != 'continuous' and b['lower'] is not None and b['upper'] is not None and 0 <= math.ceil(F(b['lower'])) <= math.floor(F(b['upper'])) <= 1)
        vars_.append(b)
    same(d['variables'], vars_, name + ' every bound/type/column/guard/lattice map')
    same(d['integer_indices'], [j for j, typ in enumerate(types) if typ != 'continuous'], name + ' integer indices')
    same(len(d['rows']), raw.m, name + ' every source row slot')
    native, row_trees, row_polys = [], [], []
    for i in range(raw.m):
        a = d['rows'][i]
        body = raw.rows.get(i, node('number', F(0)))
        pairs = raw.jac.get(i, [])
        tree = join(body, pairs)
        row_trees.append(tree)
        same(a['source_row'], i, name + ' row source index')
        same(a['bounds'], raw.rb[i], name + ' row bounds')
        same(a['linear_pairs'], pairs_json(pairs), name + ' complete row linear pairs')
        same(a['nonlinear_tree'] is None, i not in raw.rows, name + ' row nonlinear presence')
        if i in raw.rows:
            same(from_json(a['nonlinear_tree']), body, name + ' complete nonlinear row tree')
        same(from_json(a['tree']), tree, name + ' complete joined row tree')
        p = verify_poly(tree, a, name + ' row ' + str(i))
        row_polys.append(p)
        b = raw.rb[i]
        sides = [('==', b['lower'])] if b['code'] == 4 else [('>=', b['lower']), ('<=', b['upper'])] if b['code'] == 0 else [('>=', b['lower'])] if b['code'] == 2 else [('<=', b['upper'])] if b['code'] == 1 else []
        for sense, rhs in sides:
            native.append(dict(native_row=len(native), source_row=i, sense=sense, rhs=rhs, source_body_constant=str(p.get((), 0) if p is not None else 0)))
    same(d['native_row_map'], native, name + ' all native row side maps')
    order = sorted(native, key=lambda r: r['sense'] != '==')
    same(d['standard_row_order'], [r['native_row'] for r in order], name + ' stable equality-first standard row order')
    for all_rows in (False, True):
        layout, column = [], raw.n
        for k, r in enumerate(order):
            active = all_rows or r['sense'] != '=='
            layout.append(dict(standard_row=k, native_row=r['native_row'], source_row=r['source_row'], sense=r['sense'], structural_rhs=str(F(r['rhs']) - F(r['source_body_constant'])), column=column if active else None, coefficient=('-1' if r['sense'] == '>=' else '1') if active else None, lower='0' if active else None, upper='0' if active and r['sense'] == '==' else None))
            column += int(active)
        same(d['logical_layouts']['all_rows' if all_rows else 'inequalities_only'], layout, name + ' complete logical layout ' + str(all_rows))
    objective = join(raw.objective, raw.gradient)
    same(d['objective']['sense'], raw.sense, name + ' objective sense')
    same(d['objective']['linear_pairs'], pairs_json(raw.gradient), name + ' all objective linear pairs')
    same(from_json(d['objective']['tree']), objective, name + ' entire objective tree')
    po = verify_poly(objective, d['objective'], name + ' objective')
    rows_affine = all(p is not None and max(map(len, p), default=0) <= 1 for p in row_polys)
    domain = total_domain(objective) and all(map(total_domain, row_trees))
    same(d['all_original_domains_proved'], domain, name + ' every original expression domain')
    whole = rows_affine and po is not None and max(map(len, po), default=0) <= 1 and domain
    same(d['all_rows_affine'], rows_affine, name + ' complete affine-row decision')
    same(d['whole_model_affine'], whole, name + ' complete model affinity')
    same(d['complete_decode'], True, name + ' decode flag')
    same(d['token_expression_nodes'], raw.tokens, name + ' source expression token count')
    same(d['materialized_tree_nodes'], count(objective) + sum(map(count, row_trees)), name + ' expanded source-data tree count')
    same(d['covered_nonempty_lines'], sum(bool(row.split('#')[0].strip()) for row in raw.lines[10:]), name + ' full nonempty line count')
    if document is None:
        same(d['source_binding']['sha256'], digest(path), name + ' original source hash')
    terms = [q for p in [po, *row_polys] if p is not None for q in p.values()]
    return dict(name=name, source_sha256=hashlib.sha256(data).hexdigest(), decoded_sha256=digest(BASE / 'decoded' / path.with_suffix('.json').name) if document is None else None, bytes=len(data), lines=len(raw.lines), n=raw.n, source_rows=raw.m, native_rows=len(native), integer_indices=d['integer_indices'], lattice_binary_columns=[v['slot'] for v in vars_ if v['integer_lattice_binary']], objective_degree=d['objective']['degree'], all_rows_affine=rows_affine, all_original_domains_proved=domain, whole_model_affine=whole, source_expression_tokens=raw.tokens, expanded_semantic_tree_nodes=d['materialized_tree_nodes'], complete_source_lines_consumed=True, definitions=len(raw.defs), suffixes=0, objective_domain_positions=domains(objective), exact_final_terms=len(terms), nonzero_terms_below_1e_12=sum(0 < abs(q) < F(1, 10**12) for q in terms), strict_final_export_failures=sum(lift(str(float(q))) != q for q in terms), final_range_failures=sum(not (abs(q.numerator) < 2**126 and q.denominator < 2**126) for q in terms))


def main():
    bindings = json.loads((BASE / 'input-bindings.json').read_text())
    for b in bindings:
        p = BASE / b['path']
        same(digest(p), b['sha256'], b['path'] + ' binding SHA256')
        same(len(p.read_bytes()), b['bytes'], b['path'] + ' binding bytes')
        if 'git_blob' in b:
            commit_path = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c:' + b['path'].removeprefix('inputs/candidate/')
            blob = subprocess.check_output(['git', '-C', '/home/sgusev/repo/discopt-dev', 'rev-parse', commit_path], text=True).strip()
            same(blob, b['git_blob'], b['path'] + ' immutable commit blob')
            captured = subprocess.check_output(['git', '-C', '/home/sgusev/repo/discopt-dev', 'cat-file', 'blob', blob])
            same(captured, p.read_bytes(), b['path'] + ' immutable Git object bytes')
    selection = json.loads((BASE / 'source-selection.json').read_text())['sources']
    header = json.loads((BASE / 'header-screen.json').read_text())
    archive = Path(header['archive_path'])
    same(digest(archive), header['archive_sha256'], 'entire 198689830-byte official zip SHA256')
    same(archive.stat().st_size, header['archive_bytes'], 'official zip byte count')
    full = [line.strip() for line in (BASE / 'inputs/harness/sets/full.txt').read_text().splitlines() if line.strip() and not line.startswith('#')]
    census = {r['name']: r for r in json.loads((BASE / 'inputs/provenance/prior-census.json').read_text())['files']}
    same(len(full), 1609, 'full source identities')
    same(len(header['headers']), 1609, 'all header records')
    same([r['name'] for r in header['headers']], full, 'full ordered header identity coverage')
    with zipfile.ZipFile(archive) as z:
        for r in header['headers']:
            with z.open(r['member']) as f:
                lines = [f.readline().decode().rstrip('\r\n') for unused in range(10)]
            same(lines, r['header'], r['name'] + ' complete ten-line primary header')
            same(z.getinfo(r['member']).file_size, r['uncompressed_bytes'], r['name'] + ' uncompressed size')
            v, c, objectives = map(int, lines[1].split('#')[0].split()[:3])
            nr, no = map(int, lines[2].split('#')[0].split()[:2])
            same((r['n'], r['m'], r['objectives'], r['nonlinear_rows_hint'], r['nonlinear_objectives_hint'], r['zero_nonlinearity_hint']), (v, c, objectives, nr, no, nr == 0 and no == 0), r['name'] + ' header classification')
            same(r['prior_source_sha256'], census[r['name']]['sha256'], r['name'] + ' prior census hash link')
        for s in selection:
            original = (BASE / s['path']).read_bytes()
            same(z.read(s['member']), original, s['name'] + ' complete official zip member bytes')
            same(hashlib.sha256(original).hexdigest(), s['sha256'], s['name'] + ' selection hash')
            same(census[s['name']]['sha256'], s['sha256'], s['name'] + ' prior authenticated census hash')
            same(full[s['full_set_index']], s['name'], s['name'] + ' full-set index')
    summaries = [verify_model(BASE / s['path']) for s in selection]
    for s in selection:
        d = json.loads((BASE / 'decoded' / (s['name'] + '.json')).read_text())
        same(d['source_binding'], s, s['name'] + ' complete source binding')
    one = json.loads((BASE / 'decoded/st_miqp1.json').read_text())
    reduced = {}
    for term in one['objective']['polynomial']:
        columns = term['columns']
        assert len(columns) <= 2 and (len(columns) != 2 or columns[0] == columns[1])
        target = tuple(columns[:1])
        reduced[target] = reduced.get(target, F(0)) + F(term['q'])
    same([str(reduced.get((j,), F(0))) for j in range(5)], ['92', '94', '95', '97', '195/2'], 'independent binary-square reduction coefficients')
    result = dict(status='PASS_SOURCE_DATA_COMPARISONS_ONLY', check_count=len(CHECKS), scope='all original bytes/records/ASTs/objective terms/rows/bounds/types/maps for all 12; ten-line headers for all1609; no native run/cost/completion attestation', header_count=len(header['headers']), zero_nonlinearity_hints=sum(x['zero_nonlinearity_hint'] for x in header['headers']), fully_decoded_count=len(summaries), whole_affine_count=sum(x['whole_model_affine'] for x in summaries), sources=summaries, binary_square_reduction={str(k): str(v) for k, v in reduced.items()}, ready_for_code=False, report_integration_reviewed=False)
    (OUT / 'independent-checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('sources', 'binary_square_reduction')}, indent=2))


if __name__ == '__main__':
    main()
