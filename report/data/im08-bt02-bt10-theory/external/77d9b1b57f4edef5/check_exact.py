"""Read-only exact LI schema/fixture replay; no optimizer or numerical proposal."""
from fractions import Fraction as F
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOPIC = 'research-20261026-bound-tightening'
FP = TOPIC + '/reviews/inputs/retained-coupled-floor-projection-r1/check_exact.py'
CP = TOPIC + '/reviews/inputs/retained-coupled-protection-r1/model.py'
PRIMAL = TOPIC + '/reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json'


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def source_check(root):
    pins = {}
    for line in (HERE / 'sources.sha256').read_text().splitlines():
        expected, name = line.split('  ', 1)
        assert name not in pins
        actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
        assert actual == expected, ('source hash', name, actual)
        pins[name] = expected
    data = json.loads((HERE / 'dependencies.json').read_text())
    for role in ('mathematical_dependencies', 'runtime_sources', 'comparison_sources'):
        for item in data[role]:
            assert pins[item['source']] == item['sha256']
    return len(pins)


def activity(r, point):
    return sum((c * point[j] for j, c in r['a'].items()), F(0))


def rebuild(fp, m, qs, qboxes, upper, clip):
    bounds = [(F(0), upper[j]) if j not in qs else qboxes[j]
              for j in range(len(m['raw']['bounds']))]
    changed = {}
    for w, product in m['products'].items():
        q, y = product['q'], product['y']
        l, u = bounds[q]
        a, b = bounds[y]
        assert 0 <= l <= u <= 1 and a == 0 and b >= 0
        if clip:
            bounds[w] = (F(0), min(bounds[w][1], u * b))
        specs = [('ll', [(w, -1), (q, a), (y, l)], l*a),
                 ('uu', [(w, -1), (q, b), (y, u)], u*b),
                 ('lu', [(w, 1), (q, -b), (y, -l)], -l*b),
                 ('ul', [(w, 1), (q, -a), (y, -u)], -u*a)]
        for tag, terms, rhs in specs:
            r = fp.row('mc:' + str(w) + ':' + tag, terms, rhs)
            changed[r['id']] = r
    assert len(changed) == 4612
    rows = [changed.get(r['id'], r) for r in m['rows']]
    return bounds, rows


def replay(bounds, rows, point):
    assert len(point) == len(bounds)
    for j, (lo, hi) in enumerate(bounds):
        assert lo <= point[j] <= hi, ('box', j)
    for r in rows:
        residual = activity(r, point) - r['b']
        assert residual == 0 if r['eq'] else residual <= 0, r['id']


def native(root):
    fp = module('frozen_fp_for_li', root / FP)
    cp = module('frozen_cp_for_li', root / CP)
    m = cp.build()
    qs, nonq, schema = fp.validate_schema(root, cp, m)
    assert len(qs) == 174 and len(nonq) == 1363
    assert all(p['y'] not in m['products'] for p in m['products'].values())
    assert any(c < 0 for c in m['raw']['obj'].values())
    primal = json.loads((root / PRIMAL).read_text())
    point = list(map(F, primal['point']))
    fp.replay(m, point, qs)
    zero = [x if j in qs else F(0) for j, x in enumerate(point)]
    fixtures = []
    for name, factor, fixed, clip in [
            ('nominal', F(1), False, False),
            ('upper_halves_and_q_subboxes', F(1, 2), False, True),
            ('all_nonq_upper_zero_q_fixed', F(0), True, True)]:
        upper = {j: factor * m['raw']['bounds'][j][1] for j in nonq}
        boxes = {q: (point[q], point[q]) if fixed else
                 (point[q]/2, (1+point[q])/2) if factor != 1 else
                 m['raw']['bounds'][q] for q in qs}
        bounds, rows = rebuild(fp, m, qs, boxes, upper, clip)
        replay(bounds, rows, zero)
        assert fp.value(m, zero) == 0
        fixtures.append(dict(name=name, boxes=len(bounds), rows=len(rows),
                             rebuilt_planes=4612, section_objective='0'))
    # Supplied root is just a feasibility/regression witness, NOT an acquired
    # optimum for a new support direction. The universal result uses the schema.
    V = fp.value(m, point)
    assert V == F(primal['V']) < 0
    T, U = V/2, V/4
    transformed, alpha = fp.retarget(m, point, qs, T)
    assert alpha == F(1, 2)
    fp.replay(m, transformed, qs, T=T, U=U)
    assert all(transformed[q] == point[q] for q in qs)
    assert all(0 <= transformed[j] <= point[j] for j in nonq)
    strict = sum(transformed[j] < point[j] for j in nonq)
    assert strict > 0
    H = sum(len(r['a']) for r in m['rows'])
    return dict(matrix_fingerprint=cp.NOMINAL_SHA, fields=1537, q_fields=174,
                nonq_fields=1363, raw_rows=1957, affine_rows=804, products=1153,
                nominal_rows=5705, sparse_row_incidence=H,
                screened_q_directions=348, screened_nonq_lower_directions=1363,
                screened_total=1711, ordinary_total=3074,
                nonq_upper_directions_not_ruled_out=1363,
                actual_nonq_upper_improvement_claimed=False,
                upper_state_zero_section_fixtures=fixtures,
                supplied_root_regression=dict(alpha='1/2', old_value=str(V),
                    floor=str(T), upper_cutoff=str(U),
                    synthetic_geometric_regression=True,
                    original_validity_of_this_floor_claimed=False,
                    strict_nonq_coordinate_decreases=strict,
                    old_max_numerator_bits=max(abs(x.numerator).bit_length() for x in point),
                    old_max_denominator_bits=max(x.denominator.bit_length() for x in point),
                    scaled_max_numerator_bits=max(abs(x.numerator).bit_length() for x in transformed),
                    scaled_max_denominator_bits=max(x.denominator.bit_length() for x in transformed),
                    old_full_point_json_bytes=len(json.dumps(list(map(str, point)), separators=(',', ':')).encode()),
                    scaled_full_point_json_bytes=len(json.dumps(list(map(str, transformed)), separators=(',', ':')).encode()),
                    support_optimality_claimed=False),
                universal_basis='Frozen exhaustive raw/template audit plus LI3 symbolic inequalities; finite regressions are not the universal proof.')


def endpoint(rows, direction, point, prices):
    """Check an exact attaining primal and nonnegative raw-row lower dual.

    Every row is (coefficient vector, <= rhs). No solve or search is used.
    """
    d, point = list(map(F, direction)), list(map(F, point))
    for coefs, rhs in rows:
        assert sum((F(c)*v for c,v in zip(coefs,point)),F(0)) <= F(rhs)
    combined, rhs = [F(0)]*len(d), F(0)
    for index, price in prices.items():
        price=F(price);assert price>=0
        row, bound=rows[index]
        for j,c in enumerate(row):combined[j]+=price*F(c)
        rhs+=price*F(bound)
    assert combined == [-c for c in d]
    value=sum((c*v for c,v in zip(d,point)),F(0))
    assert value == -rhs
    return str(value)


def boxes(n):
    rows=[]
    for j in range(n):
        lo,hi=[0]*n,[0]*n;lo[j],hi[j]=-1,1
        rows.extend([(lo,0),(hi,1)])
    return rows


def boundaries():
    out={}
    # b=-7/3; the general any-negative-component extension is symbolic.
    old=[([-1],'-1/2'),([1],1)]
    band=old+[([1],'3/4')]
    out['upper_support_and_negative_cone']=dict(
        old_min=endpoint(old,['-7/3'],[1],{1:'7/3'}),
        band_min=endpoint(band,['-7/3'],['3/4'],{2:'7/3'}),
        old_lower=endpoint(old,[1],['1/2'],{0:1}),
        band_lower=endpoint(band,[1],['1/2'],{0:1}))
    old=[([-1],1),([1],'-1/4')];band=old+[([-1],'1/2')]
    out['signed_nonq']=dict(old_min=endpoint(old,[1],[-1],{0:1}),
        band_min=endpoint(band,[1],['-1/2'],{2:1}))
    # x+y=1 as two inequalities; ordinary unit boxes; f=-y.
    old=boxes(2)+[([1,1],1),([-1,-1],-1),([0,-1],'-1/4')]
    band=old+[([0,1],'1/2')]
    out['nonzero_demand']=dict(old_min_x=endpoint(old,[1,0],[0,1],{0:1}),
        band_min_x=endpoint(band,[1,0],['1/2','1/2'],{5:1,7:1}))
    # Old min(q+x) can have positive y; b*z=0 under a strict retarget.
    old=boxes(3)+[([0,0,-1],'-1/4')];band=old+[([0,0,1],'1/2')]
    out['positive_nonq_exact_attainer']=dict(
        old_min=endpoint(old,[1,1,0],[0,0,1],{0:1,2:1}),
        band_min=endpoint(band,[1,1,0],[0,0,'1/2'],{0:1,2:1}))
    # Positive partner lower event y>=1 in x>=q+y-1, f=-x.
    old=boxes(3)+[([1,-1,1],1),([0,0,-1],-1),([0,-1,0],'-1/4')]
    band=old+[([0,1,0],'1/2')]
    out['positive_lower_bound_event']=dict(
        old_min_minus_q=endpoint(old,[-1,0,0],[1,1,1],{1:1}),
        band_min_minus_q=endpoint(band,[-1,0,0],['1/2','1/2',1],{6:1,7:1,9:1}))
    # q,z unit boxes, z<=q: changing U0 to U=-1/2.
    old=boxes(2)+[([-1,1],0)];new=old+[([0,-1],'-1/2')]
    out['changed_upper_cutoff']=dict(
        U0_q_lower=endpoint(old,[1,0],[0,0],{0:1}),
        Uminus_half_q_lower=endpoint(new,[1,0],['1/2','1/2'],{4:1,5:1}))
    # Same U=-1/2,T=-3/4: add z<=q, preserving both zero sections.
    old=boxes(2)+[([0,-1],'-1/2'),([0,1],'3/4')]
    new=old+[([-1,1],0)]
    out['changed_rows']=dict(
        old_q_lower=endpoint(old,[1,0],[0,'1/2'],{0:1}),
        added_row_q_lower=endpoint(new,[1,0],['1/2','1/2'],{4:1,6:1}))
    # x<=q,y<=1-q, f=-x-y,U=T=-1, then x upper1/2.
    old=boxes(3)+[([-1,1,0],0),([1,0,1],1),([0,-1,-1],-1),([0,1,1],1)]
    new=old+[([0,1,0],'1/2')]
    out['changed_nonq_upper']=dict(
        old_min_minus_q=endpoint(old,[-1,0,0],[1,1,0],{1:1}),
        changed_min_minus_q=endpoint(new,[-1,0,0],['1/2','1/2','1/2'],{7:1,8:1,10:1}))
    def retarget(f,z,T,U):
        assert T<=min(U,F(0)) and f<=U
        if f>=T:return z,F(1)
        assert f<0
        alpha=T/f;assert 0<=alpha<1
        return [alpha*v for v in z],alpha
    assert retarget(F(0),[F(0)],F(0),F(0))==([F(0)],F(1))
    assert retarget(F(-1),[F(1)],F(0),F(0))==([F(0)],F(0))
    assert retarget(F(-1),[F(1)],F(-1,2),F(-1,2))==([F(1,2)],F(1,2))
    out['boundary_parameters']=['T=0 negative point','value=0 kept','T=U<=0',
        'empty K implies empty band by subset','T>U may prune','T>0 not promised']
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path,
        help='Repository root; required if the checker copy is outside the repository.')
    parser.add_argument('--output', type=Path,
        help='Explicit capture destination; omitted means read-only comparison to checks.json.')
    args = parser.parse_args()
    if args.repo is None:
        args.repo = next((p for p in HERE.parents if (p / TOPIC).is_dir()), None)
        assert args.repo is not None, 'Pass --repo for a checker copy outside the repository'
    count = source_check(args.repo)
    report = dict(status='PASS', review_status='LI0-LI5 all 0/2',
                  source_pins_checked=count, native=native(args.repo), boundaries=boundaries())
    report['source_bytes_checked'] = sum((args.repo / line.split('  ',1)[1]).stat().st_size
        for line in (HERE / 'sources.sha256').read_text().splitlines())
    encoded = json.dumps(report, sort_keys=True, indent=2) + '\n'
    if args.output is not None:
        args.output.write_text(encoded)
    else:
        assert report == json.loads((HERE / 'checks.json').read_text())
    print(json.dumps(dict(status='PASS', source_pins=count,
                         screened=report['native']['screened_total'],
                         ordinary=report['native']['ordinary_total'],
                         boundary_groups=len(report['boundaries'])), sort_keys=True))


if __name__ == '__main__':
    main()
