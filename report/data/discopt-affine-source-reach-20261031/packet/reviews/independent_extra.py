"""Independent fixture/cost/context checks using only fresh reviewer code/data."""
from pathlib import Path
from fractions import Fraction as F
import csv
import hashlib
import itertools
import json
import math
import subprocess

from independent_read import BASE, OUT, RawReader, join, polynomial, affinity, total_domain, verify_model, same, CHECKS, lift, digest


def leaves(t):
    op, args, line = t
    if op == 'number':
        return [args]
    if op == 'variable':
        return []
    if op == 'defined':
        return leaves(args[1])
    return [q for ch in args for q in leaves(ch)]


fixture_results = []
for item in json.loads((BASE / 'checks/adverse-fixtures.json').read_text()):
    name = item['name']
    data = item['nl_text'].encode()
    if item.get('expected') == 'refusal':
        refused = False
        try:
            raw = RawReader(data).read()
            polynomial(join(raw.objective, raw.gradient))
        except (ValueError, AssertionError):
            refused = True
        same(refused, True, name + ' independent unsupported/domain refusal')
        fixture_results.append(dict(name=name, outcome='REFUSED'))
        continue
    if 'decoded' in item:
        summary = verify_model(Path('synthetic-schema.nl'), data=data, document=item['decoded'])
        fixture_results.append(dict(name=name, outcome='ALL_SCHEMA_FIELDS_MATCH', source_rows=summary['source_rows'], native_rows=summary['native_rows']))
        continue
    raw = RawReader(data).read()
    objective = join(raw.objective, raw.gradient)
    p = polynomial(objective)
    same(None if p is None else str(p), item['expected_polynomial'], name + ' independent exact polynomial')
    same(total_domain(objective), item['total_domain'], name + ' independent whole-child domain')
    same(affinity(objective) is not None, item['native_structural_affine'], name + ' independent structural extraction')
    fixture_results.append(dict(name=name, outcome='MATCH'))

costs = {r['name']: r for r in json.loads((BASE / 'source-costs.json').read_text())}
for source in json.loads((BASE / 'source-selection.json').read_text())['sources']:
    name = source['name']
    raw = RawReader((BASE / source['path']).read_bytes()).read()
    d = json.loads((BASE / 'decoded' / (name + '.json')).read_text())
    trees = [join(raw.objective, raw.gradient)] + [join(raw.rows.get(i, ('number', F(0), None)), raw.jac.get(i, [])) for i in range(raw.m)]
    ps = [polynomial(t) for t in trees]
    row_coefs = [q for p in ps[1:] for monomial, q in p.items() if monomial]
    final = [q for p in ps if p is not None for q in p.values()]
    leaf = [q for t in trees for q in leaves(t)]
    widths = []
    for j in d['integer_indices']:
        b = d['variables'][j]
        widths.append(None if b['lower'] is None or b['upper'] is None else max(0, math.floor(F(b['upper'])) - math.ceil(F(b['lower'])) + 1))
    rhs = [F(r['rhs']) - ps[1 + r['source_row']].get((), 0) for r in d['native_row_map']]
    c = costs[name]
    fields = dict(source_bytes=len((BASE / source['path']).read_bytes()), n=raw.n, source_rows=raw.m, token_expression_nodes=raw.tokens,
                  materialized_tree_nodes_without_CSE=d['materialized_tree_nodes'], affine_row_nonzeros=len(row_coefs), original_columns_identity=True,
                  strict_row_coefficients_and_reduced_rhs_export=all(lift(str(float(q))) == q for q in row_coefs + rhs),
                  tiny_nonzero_row_coefficients=[str(q) for q in row_coefs if 0 < abs(q) <= F.from_float(1e-12)],
                  minimum_nonzero_row_coefficient=str(min(map(abs, row_coefs))) if row_coefs else None,
                  finite_structural_bound_guard=all(v is None or abs(F(v)) < 10**19 for b in raw.vb for v in [b['lower'], b['upper']]),
                  open_structural_sides=sum(v is None for b in d['variables'] for v in [b['lower'], b['upper']]),
                  max_leaf_numerator_bits=max((abs(q.numerator).bit_length() for q in leaf), default=0),
                  max_leaf_denominator_bits=max((q.denominator.bit_length() for q in leaf), default=0),
                  all_leaf_native_range=all(abs(q.numerator) < 2**126 and q.denominator < 2**126 for q in leaf),
                  max_final_polynomial_numerator_bits=max((abs(q.numerator).bit_length() for q in final), default=0),
                  max_final_polynomial_denominator_bits=max((q.denominator.bit_length() for q in final), default=0),
                  strict_expanded_objective_coefficients_export=None if ps[0] is None else all(lift(str(float(q))) == q for q in ps[0].values()),
                  raw_original_objective_affine_offset_export='unavailable: original objective is not affine',
                  integer_widths_from_original_box=widths,
                  cartesian_integer_assignments_before_rows=math.prod(widths) if all(w is not None for w in widths) else None)
    for key, value in fields.items():
        if key == 'tiny_nonzero_row_coefficients':
            same(sorted(c[key]), sorted(value), name + ' cost ' + key)
        else:
            same(c[key], value, name + ' cost ' + key)
    assert c['native_cumulative_work_payload_deadline_outcome'].startswith('UNKNOWN; not executed;')

with (BASE / 'inputs/corpus/instancedata.csv').open() as f:
    metadata = {r['name']: r for r in csv.DictReader(f, delimiter=';')}
for h in json.loads((BASE / 'header-screen.json').read_text())['headers']:
    for key, value in h['metadata'].items():
        same(value, metadata[h['name']][key], h['name'] + ' metadata ' + key)

context = json.loads((BASE / 'base-context.json').read_text())
proof = json.loads(Path(context['authorized_remote_proof']).read_text())
tree_entry = next(r for r in proof['selected_data_subtree']['tree'] if r['path'] == context['published_tree_entry'])
normalized = Path(context['normalized_source']).read_bytes()
git_blob = hashlib.sha1(b'blob ' + str(len(normalized)).encode() + b'\0' + normalized).hexdigest()
same(git_blob, tree_entry['sha'], 'normalized BASE context authenticated publication Git blob')
same(git_blob, context['published_git_blob'], 'normalized BASE declared Git blob')
same(hashlib.sha256(normalized).hexdigest(), context['sha256'], 'normalized context exact SHA256')
raw_data = Path(context['raw_source']).read_bytes()
same(hashlib.sha256(raw_data).hexdigest(), context['raw_sha256'], 'old BASE raw data SHA256')
raw_lines = raw_data.splitlines(keepends=True)
normalized_lines = normalized.splitlines(keepends=True)
same({r['name'] for r in context['sources']}, set(costs), 'exact12 BASE priority identities')
for r in context['sources']:
    line = normalized_lines[r['normalized_line'] - 1]
    same(hashlib.sha256(line).hexdigest(), r['normalized_line_sha256'], r['name'] + ' exact normalized line')
    data = json.loads(line)
    same(r['base'], {k: v for k, v in data.items() if k.startswith('base_')}, r['name'] + ' every old BASE field')
    old_line = raw_lines[data['base_line'] - 1]
    same(hashlib.sha256(old_line).hexdigest(), data['base_line_sha256'], r['name'] + ' raw line binding')
    same(old_line.decode(), r['raw_base_line_text'], r['name'] + ' complete raw line text')
    same(json.loads(old_line), r['raw_base_record'], r['name'] + ' complete raw record')
    same((json.loads(old_line)['name'], json.loads(old_line)['arm']), (r['name'], 'base'), r['name'] + ' old base source identity')

# The intended native overflow example uses normalized inputs, each in range.
denominator = 2**64
limit = 2**126 - 1
same(F(1, denominator) + F(-1, denominator), F(0), 'exact final cancellation')
same(denominator <= limit and denominator**2 > limit, True, 'normalized native add denominator overflows')
same(F.from_float(1e-13), F(3961408125713217, 39614081257132168796771975168), 'tiny exact binary64 lift')
same(F.from_float(float(F(1, 3))) == F(1, 3), False, 'strict affine coefficient export refuses1/3')
same(F.from_float(2.0**-126).denominator > limit, True, 'tiny binary64 native representation refusal')
same(abs(F(10**19)) < 10**19, False, 'strict finite-bound threshold')
source = json.loads((BASE / 'decoded/st_miqp1.json').read_text())
p = {tuple(t['columns']): F(t['q']) for t in source['objective']['polynomial']}
coefficients = [p.get((j,), 0) + p.get((j, j), 0) for j in range(5)]
for assignment in itertools.product((0, 1), repeat=5):
    original = sum(q * math.prod(assignment[j] for j in columns) for columns, q in p.items())
    linear = sum(q * assignment[j] for j, q in enumerate(coefficients))
    same(original, linear, 'binary assignment exact objective identity ' + str(assignment))
same(50 * F(1, 2)**2 + 42 * F(1, 2) == 92 * F(1, 2), False, 'continuous point refutes square reduction')
same(50 * F(2)**2 + 42 * F(2) == 92 * F(2), False, 'integer domain beyond1 refutes square reduction')

protected = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())
bad = [name for name, expected in protected['files'].items() if digest(Path(protected['root']) / name) != expected]
same(bad, [], 'all476 protected files unchanged')
staged = subprocess.check_output(['git', '-C', protected['root'], 'diff', '--cached', '--name-only', '-z']).decode().split('\0')
same(sorted(set(staged) & set(protected['files'])), [], 'no protected files staged')

result = dict(status='PASS_SCOPED_SOURCE_DATA_FIXTURE_COST_CHECKS', independent_checks=len(CHECKS), fixture_count=len(fixture_results), fixtures=fixture_results,
              source_cost_records=12, header_metadata_records=1609, old_BASE_context_records=12, old_BASE_role='Development priority only; no new data/performance vote',
              protected_file_count=len(protected['files']), protected_files_unchanged=True, protected_files_staged=[],
              native_budget_arithmetic_and_runtime_attestation=False, ready_for_code=False)
(OUT / 'independent-extra-checks.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k != 'fixtures'}, indent=2))
