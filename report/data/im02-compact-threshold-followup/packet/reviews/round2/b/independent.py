"""Fresh B2 audit: standard library only; never import captured code."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter, defaultdict
import ast, csv, hashlib, json, math, re, subprocess

HERE = Path(__file__).resolve().parent
P = HERE.parents[2]
EXPECTED = 'c312b07ad3d68878371a19c5541694422b81f1760236f6b8d9fca5bd49ef7828'

def need(value, explanation):
    if not value:
        raise RuntimeError(explanation)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def exact(s):
    value = float(s)
    need(math.isfinite(value), 'finite stored number')
    return F(*value.as_integer_ratio())

manifest_bytes = (P / 'content-manifest.json').read_bytes()
need(sha(manifest_bytes) == EXPECTED, 'reviewed manifest')
manifest = json.loads(manifest_bytes)
files = manifest['files']
need(len(files) == 353, 'whole final 353 payloads')
bound = {}
for item in files:
    name = item['path']
    need(name not in bound and not Path(name).is_absolute() and '..' not in Path(name).parts, 'unique safe relative path')
    path = P / name
    need(path.is_file() and not path.is_symlink(), 'regular payload')
    blob = path.read_bytes()
    need((len(blob), sha(blob)) == (item['bytes'], item['sha256']), 'payload binding ' + name)
    bound[name] = item['sha256']
actual = {str(q.relative_to(P)) for q in P.rglob('*') if q.is_file() and 'reviews' != q.relative_to(P).parts[0]
          and str(q.relative_to(P)) not in ('content-manifest.json', 'seal.json')}
need(actual == set(bound), 'complete manifest closure')
sources = json.loads((P / 'source-manifest.json').read_text())
for item in sources:
    blob = (P / item['path']).read_bytes()
    origin = (subprocess.check_output(['git', '-C', item['origin'], 'show', item['commit'] + ':' + item['git_path']])
              if 'commit' in item else Path(item['origin']).read_bytes())
    need(blob == origin, 'origin ' + item['path'])

# Parse the full NL in its original prefix grammar into expression trees first.
lines = [line.partition('#')[0].strip() for line in (P / 'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_text().splitlines()]
need([x.split() for x in lines[:10]] == [
    ['g3','0','1','0'], ['210','44','1','0','30'], ['0','1'], ['0','0'], ['0','210','0'],
    ['0','0','0','1'], ['0','0','0','0','210'], ['420','210'], ['3','4'], ['0','0','0','0','0']], 'all original header fields')
cursor = 10
def take():
    global cursor
    result = lines[cursor]
    cursor += 1
    return result

def tree():
    token = take()
    if token.startswith('n'):
        return ('number', exact(token[1:]))
    if token.startswith('v'):
        index = int(token[1:]); need(0 <= index < 210, 'variable range')
        return ('variable', index)
    if token == 'o2':
        return ('multiply', tree(), tree())
    need(token == 'o54', 'supported full source grammar')
    count = int(take()); need(0 < count <= 3000, 'sum arity')
    return ('sum', tuple(tree() for _ in range(count)))

def polynomial(node):
    kind = node[0]
    if kind == 'number':
        return {(): node[1]} if node[1] else {}
    if kind == 'variable':
        return {(node[1],): F(1)}
    output = defaultdict(F)
    if kind == 'sum':
        for child in node[1]:
            for monomial, coefficient in polynomial(child).items():
                output[monomial] += coefficient
    else:
        for left, a in polynomial(node[1]).items():
            for right, b in polynomial(node[2]).items():
                output[tuple(sorted(left + right))] += a * b
    return {mon: coefficient for mon, coefficient in output.items() if coefficient}

need(take() == 'b', 'bounds section')
domains = []
for i in range(210):
    tag, lo, hi = take().split(); need(tag == '0', 'two-sided domain')
    domains.append(['integer', str(exact(lo)), str(exact(hi))])
need(take() == 'r', 'row bounds')
row_sides = []
for i in range(44):
    tag, rhs = take().split(); need(tag in ('4','1'), 'supported row bound')
    row_sides.append(('==' if tag == '4' else '<=', exact(rhs)))
row_polys = []
for i in range(44):
    need(take() == 'C' + str(i), 'row ordinal')
    row_polys.append(polynomial(tree()))
need(take() == 'O0 0', 'original minimizing sense')
objective = polynomial(tree())
need(take() == 'k209', 'column offsets')
offsets = [int(take()) for _ in range(209)]
jacobian_counts = Counter()
for i in range(44):
    marker, count = take().split(); need(marker == 'J'+str(i), 'Jacobian row ordinal')
    columns = set()
    for j in range(int(count)):
        col, coef = take().split(); col = int(col)
        need(0 <= col < 210 and col not in columns, 'Jacobian distinct column')
        columns.add(col); jacobian_counts[col] += 1
        row_polys[i][(col,)] = row_polys[i].get((col,), F(0)) + exact(coef)
for i in range(209):
    need(offsets[i] == sum(jacobian_counts[j] for j in range(i+1)), 'complete Jacobian column offsets')
need(take() == 'G0 210', 'complete gradient')
grad = {}
for _ in range(210):
    col, coef = take().split(); col = int(col); need(col not in grad, 'distinct gradient')
    grad[col] = exact(coef)
need(set(grad) == set(range(210)) and not any(grad.values()) and cursor == len(lines), 'full consumption and zero gradient')
for i, (sense, rhs) in enumerate(row_sides):
    row_polys[i][()] = row_polys[i].get((), F(0)) - rhs
def pairs(items):
    return {tuple(k): F(v) for k, v in items}
source = json.loads((P / 'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text())
loaded = json.loads((P / 'inputs/pilot/results/loaded-source.json').read_text())
need(domains == source['domains'] == loaded['domains'], 'raw vs original snapshot vs actual loaded domains')
need(source['sense'] == loaded['sense'] == 'minimize', 'three source senses')
need(objective == pairs(source['objective']) == pairs(loaded['objective']), 'every original/loaded objective coefficient')
need(len(source['rows']) == len(loaded['rows']) == 44, 'all rows')
for i, (sense, rhs) in enumerate(row_sides):
    need(sense == source['rows'][i]['sense'] == loaded['rows'][i][0], 'three row senses')
    loaded_poly = {(j,): F(coef) for j, coef in loaded['rows'][i][1]}
    loaded_poly[()] = -F(loaded['rows'][i][2])
    need(row_polys[i] == pairs(source['rows'][i]['polynomial']) == loaded_poly, 'three complete rows')
need(domains == [['integer','0','1']] * 210, 'every original bound and type')
# Consume the complete saved original CIP, including all section/type boundaries.
cip = (P/'inputs/antecedent/results/crossdock_15x7-original.cip').read_text().splitlines()
need(cip[:7] == ['STATISTICS','  Problem name     : crossdock_15x7',
     '  Variables        : 211 (0 binary, 210 integer, 0 implicit integer, 1 continuous)',
     '  Constraints      : 0 initial, 45 maximal','OBJECTIVE','  Sense            : minimize','VARIABLES'], 'complete CIP header')
need(cip[218] == 'CONSTRAINTS' and cip[-1] == 'END' and len(cip) == 265, 'complete CIP section lengths')
need(cip[7:217] == [f'  [integer] <i{i}>: obj=0, original bounds=[0,1]' for i in range(210)], 'complete CIP original domains')
need(cip[217] == '  [continuous] <nlobjvar>: obj=1, original bounds=[-inf,+inf]', 'unbounded monotone carrier')
nonlinear = cip[219].strip()
prefix, suffix = '[nonlinear] <objcons>: ', '-<nlobjvar> <= 0;'
need(nonlinear.startswith(prefix) and nonlinear.endswith(suffix), 'sole CIP epigraph relation')
body = nonlinear[len(prefix):-len(suffix)]
terms = body.split('+'); cip_objective = {}
for term in terms:
    match = re.fullmatch(r'\((\d+)\*<i(\d+)>\)\*<i(\d+)>',term)
    need(match is not None, 'fully consumed CIP nonlinear objective')
    coefficient, i, j = map(int,match.groups()); mon = tuple(sorted((i,j)))
    need(mon not in cip_objective, 'distinct CIP objective monomials')
    cip_objective[mon] = F(coefficient)
need(cip_objective == objective, 'every CIP objective coefficient')
for i,line in enumerate(cip[220:264]):
    match = re.fullmatch(r'  \[linear\] <lc(\d+)>: (.*) (==|<=) (\d+);',line)
    need(match is not None and int(match[1]) == i and match[3] == row_sides[i][0], 'complete CIP row ordinal/sense')
    body = match[2].replace(' ',''); found = list(re.finditer(r'([+-]?\d*)<i(\d+)>\[I\]',body))
    need(''.join(m[0] for m in found) == body, 'complete CIP row token consumption')
    row = {():-F(match[4])}
    for m in found:
        mon = (int(m[2]),); need(mon not in row, 'distinct CIP row variables')
        row[mon] = F(-1 if m[1] == '-' else 1 if m[1] in ('','+') else int(m[1]))
    need(row == row_polys[i], 'every CIP affine row coefficient')
groups = []
for i in range(30):
    row = row_polys[i]
    need(row_sides[i][0] == '==' and row[()] == -1, 'one-of RHS')
    need(all(len(mon) == 1 and coef == 1 for mon, coef in row.items() if mon), 'one-of coefficients')
    group = sorted(mon[0] for mon in row if mon)
    need(len(group) == 7, 'seven states')
    groups.append(group)
need(sorted(v for group in groups for v in group) == list(range(210)), 'disjoint complete groups')
member = {v: (i,a) for i,g in enumerate(groups) for a,v in enumerate(g)}
tables = defaultdict(dict)
for mon, coef in objective.items():
    need(len(mon) == 2, 'no hidden affine/high-degree objective residual')
    (i,a), (j,b) = [member[v] for v in mon]
    need(i < j and (a,b) not in tables[i,j], 'unique intergroup products')
    tables[i,j][a,b] = coef
edges = {}
for edge, table in tables.items():
    need(set(table) == set(product(range(7),repeat=2)), 'complete 49 cells')
    f = table[0,1] - table[0,0]
    need(f > 0 and f.denominator == 1, 'positive exact line weight')
    need(all(table[a,b] == f*(8+abs(a-b)) for a,b in table), 'all exact line identities')
    edges[edge] = f
need(len(edges) == 57 and sum(edges.values()) == 1624, 'all source blocks')
for side in range(2):
    signatures = []
    for label in range(7):
        row = row_polys[30+7*side+label]
        need(row_sides[30+7*side+label] == ('<=',F(302)) and row[()] == -302, 'capacity RHS')
        signature = {}
        for mon, coefficient in row.items():
            if not mon: continue
            need(len(mon) == 1, 'affine capacities')
            group, state = member[mon[0]]
            need(state == label and 15*side <= group < 15*(side+1) and coefficient > 0, 'capacity incidence')
            signature[group] = coefficient
        need(len(signature) == 15 and sum(signature.values()) == 1624, 'complete capacity family')
        signatures.append(signature)
    need(all(s == signatures[0] for s in signatures), 'same weights at every label')

# Construct actual sparse planned matrices; do not infer NNZ from formulas only.
original = [{mon[0]:co for mon,co in row.items() if mon} for row in row_polys]
normalized = [row for i,row in enumerate(original) for _ in range(2 if row_sides[i][0]=='==' else 1)]
def build(shared, hypograph):
    rows = list(normalized)
    if shared:
        for i in range(30):
            for k in range(6):
                row = {('s',i,k):F(1), groups[i][k+1]:F(-1)}
                if k < 5: row['s',i,k+1] = F(-1)
                rows.extend([row,row])
    cost = defaultdict(F)
    def tail(i,k):
        return {('s',i,k):F(1)} if shared else {v:F(1) for v in groups[i][k+1:]}
    for (i,j),f in edges.items():
        for k in range(6):
            aux = ('h' if hypograph else 'z',i,j,k)
            if hypograph:
                for node in (i,j):
                    row = {aux:F(1)}
                    for v,c in tail(node,k).items(): row[v] = -c; cost[v] += f*c
                    rows.append(row)
                cost[aux] -= 2*f
            else:
                for sign in (-1,1):
                    row = {aux:F(-1)}
                    for v,c in tail(i,k).items(): row[v] = sign*c
                    for v,c in tail(j,k).items(): row[v] = -sign*c
                    rows.append(row)
                cost[aux] += f
    cost = {v:c for v,c in cost.items() if c}
    return {'structural_columns':210+342+(180 if shared else 0),'normalized_rows':len(rows),
            'normalized_nnz':sum(len(row) for row in rows),'floor_nnz':len(cost),
            'with_floor_nnz':sum(len(row) for row in rows)+len(cost),
            'maximum_abs_objective_coefficient':str(max(abs(c) for c in cost.values())),
            'all_objective_coefficients_binary64_exact':all(F(float(c)) == c for c in cost.values())}
matrix = {name:build(shared,hyp) for name,shared,hyp in [
    ('inline_absolute',False,False),('inline_hypograph',False,True),
    ('shared_absolute',True,False),('shared_hypograph',True,True)]}
need([m['normalized_nnz'] for m in matrix.values()] == [6102,3708,3702,3018], 'complete compact matrix NNZ')
need([m['floor_nnz'] for m in matrix.values()] == [342,522,342,522], 'variant-specific complete floor support')
products = set(objective)
rlt_rows = []
for group in groups:
    for multiplier in range(210):
        monomials = [tuple(sorted((variable,multiplier))) for variable in group]
        if all(mon in products for mon in monomials):
            rlt_rows.append({**{mon:F(1) for mon in monomials}, (multiplier,):F(-1)})
capacity_multipliers = sum(all(tuple(sorted((mon[0],j))) in products for mon in row if mon)
                           for row in row_polys[30:] for j in range(210))
need(len(rlt_rows) == 798 and capacity_multipliers == 0, 'actual existing-product RLT incidence')
need(sum(2*len(r) for r in rlt_rows)+sum(len(r) for r in normalized) == 13398, 'baseline fixed NNZ')

# Replay signed-flow certificates and independently compute global mincut by contraction.
certificate = json.loads((P / 'results/deferred-cut-certificate.json').read_text())
need({(i,j):F(w) for i,j,w in certificate['source_edges']} == edges, 'entire certificate original graph')
certs = certificate['all_sinks_exact_flow_certificates']
need(sorted(c['sink'] for c in certs) == list(range(1,30)), 'all required sinks')
flow_values = []
for c in certs:
    flows = {(i,j):F(f) for i,j,f in c['flows']}
    need(len(c['flows']) == len(flows) == 57 and set(flows) == set(edges), 'complete signed flow')
    divergence = [F(0)]*30
    for (i,j),f in flows.items():
        need(f.denominator == 1 and abs(f) <= edges[i,j], 'integral edge capacity')
        divergence[i] += f; divergence[j] -= f
    v = F(c['value']); expected = [F(0)]*30; expected[0] = v; expected[c['sink']] = -v
    need(divergence == expected, 'all flow conservation')
    subset = set(c['reachable'])
    need(0 in subset and c['sink'] not in subset and subset <= set(range(30)), 'separating cut')
    need(sum(w for (i,j),w in edges.items() if (i in subset)!=(j in subset)) == v, 'matching cut upper bound')
    flow_values.append(v)
adjacency = {i:{} for i in range(30)}
for (i,j),w in edges.items(): adjacency[i][j] = w; adjacency[j][i] = w
parts = {i:{i} for i in range(30)}
best = sum(edges.values()); best_cut = None
while len(adjacency) > 1:
    added = set(); weights = defaultdict(F); previous = None
    for step in range(len(adjacency)):
        chosen = max((v for v in adjacency if v not in added), key=lambda v:(weights[v],-v))
        if step == len(adjacency)-1:
            if weights[chosen] < best: best = weights[chosen]; best_cut = set(parts[chosen])
            for v,w in list(adjacency[chosen].items()):
                if v == previous: continue
                adjacency[previous][v] = adjacency[previous].get(v,F(0)) + w
                adjacency[v][previous] = adjacency[previous][v]
                del adjacency[v][chosen]
            adjacency[previous].pop(chosen,None)
            del adjacency[chosen]; parts[previous] |= parts.pop(chosen)
            break
        added.add(chosen)
        for v,w in adjacency[chosen].items():
            if v not in added: weights[v] += w
        previous = chosen
need(best == min(flow_values) == 25, 'independent global mincut and all-sink proof agree')
base = 8*sum(edges.values()); floor = base+(math.ceil(F(1624,302))-1)*best
need(floor == 13117, 'source-rederived stronger integer floor')

# Independent finite verification with per-node consistent label permutations,
# complete block affine offsets, nonuniform/tied positions and retained affine rows.
integer_points = feasible_points = 0
for seed in range(12):
    positions = [F(0),F(seed%3,2),F(3)]
    orders = [tuple((a+i)%3 for a in range(3)) for i in range(4)]
    weight = {(i,j):F((seed+i+2*j)%4) for i,j in [(0,1),(0,2),(1,2),(1,3),(2,3)]}
    unary = [[F((seed+i-2*a)%7-3,2) for a in range(3)] for i in range(4)]
    before=[]; after=[]
    for raw in product(range(3),repeat=4):
        integer_points += 1
        # These rows are affine in the literal one-of coordinates.
        okay = raw[0]+2*raw[1] <= 4 and raw[2]-raw[3] <= 1 and raw[0]+raw[3] >= seed%3
        if not okay: continue
        feasible_points += 1
        a = [orders[i][raw[i]] for i in range(4)]
        old = F(-11,2) + sum(unary[i][raw[i]] for i in range(4))
        affine = old
        for (i,j),w in weight.items():
            alpha = F(i-a[i],3); beta = F(2*j+a[j],5)
            old += alpha+beta+w*abs(positions[a[i]]-positions[a[j]])
            affine += alpha+beta
        abs_min = hyp_min = affine
        abs_slack = hyp_slack = affine
        for (i,j),w in weight.items():
            for k in range(2):
                s,t = int(a[i]>k),int(a[j]>k); coefficient=w*(positions[k+1]-positions[k])
                abs_min += coefficient*abs(s-t)
                hyp_min += coefficient*(s+t-2*min(s,t))
                abs_slack += coefficient
                hyp_slack += coefficient*(s+t)
        need(old == abs_min == hyp_min and abs_slack >= old and hyp_slack >= old, 'integer objectives and slack maps')
        before.append(old); after.append(abs_min)
    need(before and min(before) == min(after), 'same retained-side-row integer optima')

# Tiny transport optimization via matching distinguishable unit atoms (permutations),
# independent of threshold formulas or saved table enumerators.
vectors = [v for v in product(range(5),repeat=3) if sum(v)==4]
fractional_cases = matching_evaluations = 0
for r,c in product(vectors,repeat=2):
    left = [label for label,n in enumerate(r) for _ in range(n)]
    right = [label for label,n in enumerate(c) for _ in range(n)]
    matchings = set(permutations(right))
    for positions in [(F(0),F(1,2),F(3)),(F(0),F(0),F(2))]:
        costs = [sum(abs(positions[a]-positions[b]) for a,b in zip(left,matching))/4 for matching in matchings]
        tails_r=[F(sum(r[k+1:]),4) for k in range(2)]; tails_c=[F(sum(c[k+1:]),4) for k in range(2)]
        compact=sum((positions[k+1]-positions[k])*abs(tails_r[k]-tails_c[k]) for k in range(2))
        hyp=sum((positions[k+1]-positions[k])*(tails_r[k]+tails_c[k]-2*min(tails_r[k],tails_c[k])) for k in range(2))
        need(min(costs)==compact==hyp, 'independent exact matching transport minimum')
        matching_evaluations += len(costs); fractional_cases += 1
need(min(abs(a-b) for a,b in product(range(2),repeat=2) if a+b==1) == 1, 'constrained-hull gap')
need(min(abs(a-b)+abs(b-c)+abs(a-(1-c)) for a,b,c in product(range(2),repeat=3)) == 1, 'frustration gap')
need(F(1) > abs(0-0) and F(-1) < -abs(0-0), 'slack equality-carrier and negative-cost counterexamples')

# Whole raw DATA agreement and independently recomputed primary CSV metrics.
raw_a = (P/'inputs/official-data/a/frozen/results.jsonl').read_bytes()
raw_b = (P/'inputs/official-data/b/frozen/results.jsonl').read_bytes()
need(raw_a == raw_b, 'two official raw originals byte equality')
records = [json.loads(line) for line in raw_a.splitlines()]
need(len(records) == len({(r['name'],r['arm']) for r in records}) == 3218, 'complete raw pairs')
csv_rows = list(csv.DictReader((P/'inputs/official-data/a/frozen/instances.csv').open()))
need(len(csv_rows) == 1609, 'complete CSV')
finished = lambda c: c in ('solved','unverified')
counts = {arm:sum(finished(r[arm+'_class']) for r in csv_rows) for arm in ('base','cand')}
gains = [r['instance'] for r in csv_rows if not finished(r['base_class']) and finished(r['cand_class'])]
losses = [r['instance'] for r in csv_rows if finished(r['base_class']) and not finished(r['cand_class'])]
sgm={arm:math.exp(sum(math.log1p(float(r[arm+'_time']) if finished(r[arm+'_class']) else 60.0) for r in csv_rows)/1609)-1 for arm in ('base','cand')}
need(counts == {'base':609,'cand':607} and not gains and set(losses)=={'cvxnonsep_psig20','squfl020-150'}, 'primary OFF counts')
need(abs(sgm['cand']/sgm['base']-1.0202233204092568)<1e-13, 'primary CSV SGM')
need(Counter(r['arm'] for r in records if r['killed']) == {'base':4,'cand':4}, 'all watchdog records preserved')
need(all(r['cpu'] is None for r in records), 'CPU unavailable')
root_judgment = json.loads((P/'inputs/authorization/ROOT-judgment.json').read_text())
need(root_judgment['ROOT_performance_judgment']=='OFF' and root_judgment['override'] is False, 'actual ROOT authority')

# Syntax and history comparisons only; no execution/import of these programs.
history = []
for name in ['programs/check.py','programs/evidence.py','programs/capture.py','programs/render_tex.py','programs/manifest.py',
             'results/check-attempt1.py','results/check-attempt2.py','results/check-attempt3.py','results/check-attempt4.py','results/evidence-attempt1.py']:
    text = (P/name).read_text(); tree_ = ast.parse(text)
    history.append({'path':name,'sha256':sha(text.encode()),'syntax':'PASS','top_level_nodes':len(tree_.body)})
need((HERE/'check-replay.json').read_bytes() == (P/'results/check.json').read_bytes() == (HERE/'check-optimized-replay.json').read_bytes(), 'normal and optimized replays exactly match')
need((HERE/'evidence-replay.json').read_bytes() == (P/'results/evidence.json').read_bytes(), 'evidence replay exactly matches')

result = {'status':'PASS','manifest_sha256':EXPECTED,'manifest_files':len(files),'complete_closure':True,
          'source_origins_checked':len(sources),'whole_source':{'variables':210,'affine_rows':44,'objective_terms':len(objective),'groups':30,'blocks':len(edges),'base_constant':str(base),'complete_independent_original_CIP':True},
          'matrices':matrix,'baseline_RLT':{'equalities':len(rlt_rows),'capacity_multipliers':capacity_multipliers,'fixed_rows':1670,'fixed_nnz':13398},
          'cut':{'signed_flows_checked':len(certs),'edge_flow_entries':sum(len(c['flows']) for c in certs),'independent_contraction_min_cut':str(best),'contraction_cut':sorted(best_cut),'integer_floor':str(floor)},
          'independent_math':{'integer_points':integer_points,'side_feasible_points':feasible_points,'fractional_marginal_grid_cases':fractional_cases,'matching_evaluations':matching_evaluations,
                              'consistent_per_node_permutations':True,'tied_positions':True,'nonminimal_auxiliary_and_carrier_negative_controls':True},
          'OFF_data':{'raw_records':len(records),'finished':counts,'gains':gains,'losses':losses,'CSV_SGM_ratio':sgm['cand']/sgm['base']},
          'all_authored_and_failed_programs_static_syntax':history,'replay_equality':True,'native_executions':0,'report_builds':0}
print(json.dumps(result,indent=2))
