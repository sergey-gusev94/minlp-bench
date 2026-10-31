"""Small exact checks for the pump-moment note; no optimization or model edits.

All source files are read-only. Output stays beside this script. Only the
Python standard library is required.
"""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GMS = ROOT / "research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms"
OSIL = ROOT / "research-20260929/publication/minlplib-status/pages/models/osil/waterno2_06.osil"
EXPS = [(i, j) for i in range(4) for j in range(4 - i)]


def det(matrix):
    a = [list(row) for row in matrix]
    result = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            result = -result
        p = a[i][i]
        result *= p
        for j in range(i + 1, len(a)):
            scale = a[j][i] / p
            for k in range(i + 1, len(a)):
                a[j][k] -= scale * a[i][k]
    return result


def principal_minors(matrix):
    return [det([[matrix[i][j] for j in ix] for i in ix])
            for size in range(1, len(matrix) + 1)
            for ix in combinations(range(len(matrix)), size)]


def interval_matrices(y, low, high):
    h = [[y[i + j] for j in range(4)] for i in range(4)]
    k = [[-y[i + j + 2] + (low + high) * y[i + j + 1]
          - low * high * y[i + j] for j in range(3)] for i in range(3)]
    return h, k


def verify_interval_formula():
    # Exact illustrative hyperbola w^2-q^2=1, t=w+q.
    atoms = [(F(2), F(2, 5)), (F(3), F(3, 5))]
    y = [sum(weight * t ** (i - 3) for t, weight in atoms) for i in range(7)]
    assert y[3] == 1
    for i, j in EXPS:
        actual = sum(weight * ((t - 1 / t) / 2) ** i
                     * ((t + 1 / t) / 2) ** j for t, weight in atoms)
        # Expand the Laurent polynomial with binomial convolution.
        p = {0: F(1)}
        for factor in [{1: F(1, 2), -1: F(-1, 2)}] * i + [
                {1: F(1, 2), -1: F(1, 2)}] * j:
            out = {}
            for e, coef in p.items():
                for f, value in factor.items():
                    out[e + f] = out.get(e + f, F(0)) + coef * value
            p = out
        mapped = sum(coef * y[e + 3] for e, coef in p.items())
        assert actual == mapped
    h, k = interval_matrices(y, F(2), F(3))
    minors = principal_minors(h) + principal_minors(k)
    assert min(minors) >= 0
    # Homogeneous zero-mode and a single-point interval.
    z = [F(0)] * 7
    assert all(value == 0 for mat in interval_matrices(z, F(2), F(3))
               for row in mat for value in row)
    yp = [F(2) ** i for i in range(7)]
    hp, kp = interval_matrices(yp, F(2), F(2))
    assert min(principal_minors(hp) + principal_minors(kp)) >= 0
    return {"coordinates_checked": len(EXPS), "principal_minors_checked": len(minors),
            "normalization_y3": str(y[3]), "moment_vector": list(map(str, y))}


def verify_source_parametrization():
    # Laurent polynomials in t with coefficients in Q[lambda]/(lambda^2-r).
    # Keys are (power of t, power of lambda); the latter is always zero or one.
    a, b, c = map(F, ("34.92732674", "2.03724124", "-63.61644904"))
    h = F(129, 10)
    reports = []
    for count in (1, 2):
        d = 5 * count * count - c
        e = b / (2 * a)
        r = d / a + e * e
        delta = h / a

        def add(*polys):
            out = {}
            for p in polys:
                for key, value in p.items():
                    out[key] = out.get(key, F(0)) + value
            return {key: value for key, value in out.items() if value}

        def scale(p, factor):
            return {key: factor * value for key, value in p.items() if factor * value}

        def mul(p, z):
            out = {}
            for (i, j), u in p.items():
                for (s, t), v in z.items():
                    key = (i + s, (j + t) % 2)
                    out[key] = out.get(key, F(0)) + u * v * r ** ((j + t) // 2)
            return {key: value for key, value in out.items() if value}

        q = {(1, 1): 1 / (2 * r), (-1, 1): -delta / (2 * r)}
        w = {(1, 0): F(1, 2), (1, 1): -e / (2 * r),
             (-1, 0): delta / 2, (-1, 1): delta * e / (2 * r)}
        residual = add(scale(mul(w, w), a), scale(mul(q, w), b),
                       scale(mul(q, q), -d), {(0, 0): -h})
        assert not residual
        t_identity = add(w, scale(q, e), mul({(0, 1): F(1)}, q), {(1, 0): -F(1)})
        assert not t_identity
        qlo, qhi, wlo, whi = F(6, 25), F(29, 50), F(7, 10), F(1)
        corner = {(x, v): a * v * v + b * x * v - d * x * x - h
                  for x in (qlo, qhi) for v in (wlo, whi)}
        assert 2 * d * qlo - b * whi > 0
        assert 2 * a * wlo + b * qlo > 0
        if count == 1:
            assert corner[qlo, wlo] > 0 and corner[qhi, wlo] < 0 and corner[qhi, whi] > 0
        else:
            assert corner[qlo, wlo] < 0 and corner[qlo, whi] > 0 and corner[qhi, whi] < 0
        reports.append({"count": count, "lambda_squared": str(r),
                        "delta": str(delta), "head_identity_residual": "0",
                        "t_identity_residual": "0",
                        "source_corner_residuals": {f"q={x},w={v}": str(value)
                                                    for (x, v), value in corner.items()},
                        "source_fiber_monotonicity": "exact derivative signs passed"})
    return reports


def check_witness():
    a, b, c = map(F, ("34.92732674", "2.03724124", "-63.61644904"))
    aa, bb, cc, dd = map(F, ("17.4714791", "-39.98407808", "134.55943082", "-135.88441782"))
    q, low, high, h = F(2, 5), F(7, 10), F(9, 10), F(129, 10)
    g = lambda w: a * w * w + b * q * w + (c - 5) * q * q
    power = lambda w: aa * w ** 3 + bb * q * w * w + cc * q * q * w + dd * q ** 3
    weight_high = (h - g(low)) / (g(high) - g(low))
    atoms = [(q, low, 1 - weight_high), (q, high, weight_high)]
    assert 0 < weight_high < 1
    assert all(F(6, 25) <= x <= F(29, 50) and F(7, 10) <= w <= 1
               for x, w, weight in atoms)
    m = {(i, j): sum(weight * x ** i * w ** j for x, w, weight in atoms)
         for i, j in EXPS}
    eg = a * m[0, 2] + b * m[1, 1] + (c - 5) * m[2, 0]
    assert eg == h
    assert F(4) - F(41, 10) + 13 == h  # Native fixed initial levels.
    tariff = F("0.309838295393634")
    cap = F("42.066542469172")
    powers = [power(w) for x, w, weight in atoms]
    assert all(0 <= p <= tariff * cap for p in powers)
    costs = [p / tariff for p in powers]
    assert all(0 <= cost <= cap for cost in costs)
    # One pump runs. The other has q=0, eta=a*w^2, and legal big-M slack.
    assert all(-2000 <= a * w * w - (h + 5 * q * q) <= 1095
               for x, w, weight in atoms)
    # All box RLT inequalities through total degree three: products of box sides.
    # Each product is checked pointwise at both atoms, a stronger certificate
    # than testing the corresponding linear moment inequality alone.
    sides = [lambda x, w: x - F(6, 25), lambda x, w: F(29, 50) - x,
             lambda x, w: w - F(7, 10), lambda x, w: 1 - w]
    rlt_count = 0
    from itertools import combinations_with_replacement
    for degree in range(1, 4):
        for indices in combinations_with_replacement(range(4), degree):
            expectation = F(0)
            for x, w, weight in atoms:
                value = F(1)
                for side in indices:
                    value *= sides[side](x, w)
                assert value >= 0
                expectation += weight * value
            assert expectation >= 0
            rlt_count += 1
    cut = (F(33, 2) * (m[0, 1] - F(7, 10))
           - a * (m[0, 3] - F(7, 10) * m[0, 2])
           - b * (m[1, 2] - F(7, 10) * m[1, 1])
           - (c - 5) * (m[2, 1] - F(7, 10) * m[2, 0]))
    direct_cut = sum(weight * (F(33, 2) - g(w)) * (w - F(7, 10))
                     for x, w, weight in atoms)
    assert cut == direct_cut < 0
    physical_multiplier = (a * m[0, 3] + b * m[1, 2]
                           + (c - 5) * m[2, 1] - h * m[0, 1])
    assert physical_multiplier > 0
    # The same witness is in the exact *full box cubic hull*, since its full
    # retained moment vector has the explicit two-point representing measure.
    return {"high_weight": str(weight_high), "low_weight": str(1 - weight_high),
            "atoms": [[str(x), str(w), str(weight)] for x, w, weight in atoms],
            "moments": {f"m{i}{j}": str(v) for (i, j), v in m.items()},
            "expected_head_polynomial": str(eg), "head_values": [str(g(low)), str(g(high))],
            "power_values": list(map(str, powers)), "cost_values": list(map(str, costs)),
            "power_cap": str(tariff * cap), "box_RLT_products_checked": rlt_count,
            "head_band_cut_residual": str(cut), "head_band_cut_residual_decimal": float(cut),
            "fixed_head_w_multiplier_residual": str(physical_multiplier)}


def source_mapping():
    text = GMS.read_text()
    lines = text.splitlines()
    row_numbers = [44, 50, 75, 168, 174, 222, 228, 240, 246, 264, 282,
                   468, 498, 516, 564, 570, 618, 624, 684, 690, 720, 721,
                   900, 901, 902, 903, 924, 925, 926, 927] + list(range(1170, 1181))
    rows = {}
    for number in row_numbers:
        match = re.search(rf"^e{number}\.\..*?;", text, re.M | re.S)
        assert match, number
        rows[f"e{number}"] = {"line": text[:match.start()].count("\n") + 1,
                              "text": match.group(0)}
    ns = {"o": "os.optimizationservices.org"}
    tree = ET.parse(OSIL)
    selected = {"b44", "b50", "x146", "x147", "x148", "x149", "x170", "x171", "x172",
                "x224", "x225", "x254", "x266", "x362", "x374", "x392", "x398",
                "x434", "x435", "x464", "x542", "x764", "x765", "x766", "x767",
                "x768", "x794", "x795", "x796", "x797", "x798", "x836", "x926",
                "x927", "x938", "x939", "x986", "x987"}
    variables = {v.attrib["name"]: dict(v.attrib)
                 for v in tree.findall(".//o:variables/o:var", ns)
                 if v.attrib["name"] in selected}
    bounds = [{"line": i, "text": line} for i, line in enumerate(lines, 1)
              if any(re.search(rf"\b{re.escape(name)}\.(?:lo|up|fx)\b", line)
                     for name in selected)]
    assert variables["x542"]["lb"] == ".7"
    assert variables["x542"]["ub"] == "1"
    assert variables["x254"]["lb"] == variables["x254"]["ub"] == "4.1"
    assert variables["x266"]["lb"] == variables["x266"]["ub"] == "4"
    assert variables["x764"]["ub"] == "42.066542469172"
    for token in ("17.4714791", "39.98407808", "134.55943082", "135.88441782",
                  "0.309838295393634"):
        assert token in rows["e684"]["text"]
    return {"gams": str(GMS.relative_to(ROOT)), "gams_sha256": hashlib.sha256(GMS.read_bytes()).hexdigest(),
            "osil": str(OSIL.relative_to(ROOT)), "osil_sha256": hashlib.sha256(OSIL.read_bytes()).hexdigest(),
            "rows": rows, "variables": variables, "gams_bounds": bounds}


def main():
    result = {"status": "all exact assertions passed", "arithmetic": "fractions.Fraction",
              "scope": "station-D local moment witness and illustrative interval-moment map; no solver run",
              "witness": check_witness(), "interval_formula": verify_interval_formula(),
              "source_parametrization": verify_source_parametrization(),
              "source_mapping": source_mapping()}
    output = HERE / "checks.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(result["status"])
    print("full-box cubic witness: explicit two-atom distribution")
    print("box RLT products checked:", result["witness"]["box_RLT_products_checked"])
    print("head-band cut residual:", result["witness"]["head_band_cut_residual"])
    print("fixed-head multiplier residual:", result["witness"]["fixed_head_w_multiplier_residual"])
    print("interval PSD principal minors checked:", result["interval_formula"]["principal_minors_checked"])
    print("wrote", output.relative_to(ROOT))


if __name__ == "__main__":
    main()
