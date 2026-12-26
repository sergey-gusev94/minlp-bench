import re
from itertools import permutations
from random import Random

import pytest

from holdout.geometry import generate


def test_layout_changes_a_complete_flow():
    # Five unit-width facilities with flows 2 from 0 to 1 and 3 from 2 to 4.
    # The first pair supplies the width ratios. Only the second can change.
    data = (b"b\nr\n2 8\n1 1\nC0\no54\n14\n"
            b"o2\no2\nn4\nv1\nv4\no2\no2\nn4\nv2\nv5\no2\no2\nn4\nv3\nv6\n"
            b"o2\no2\nn6\nv1\nv3\no2\no2\nn6\nv4\nv6\no16\no2\no2\nn6\nv7\nv9\n"
            b"o2\nn-5\nv1\no2\nn-2\nv2\no2\nn-5\nv3\no2\nn-5\nv4\n"
            b"o2\nn-2\nv5\no2\nn-5\nv6\no2\nn3\nv7\no2\nn3\nv9\nC1\n")
    result, _ = generate("faclay5", data, Random(0))
    magnitudes = [float(v) for v in re.findall(rb"\nn(.*)\n", result)]
    flow = magnitudes[3] / 2
    assert flow != 3
    assert magnitudes == pytest.approx([4, 4, 4, 2 * flow, 2 * flow, 2 * flow,
                                        -2 - flow, -2, -2 - flow, -2 - flow,
                                        -2, -2 - flow, flow, flow])
    assert float(result.splitlines()[2][2:]) == pytest.approx(2 + 2 * flow)


def test_matrix_entry_weights_repeat_in_every_permutation():
    terms = ["o2\no2\n" + "".join(f"v{3 * i + j}\n" for i, j in enumerate(order))
             for order in permutations(range(3))]
    data = "".join(terms).encode()
    result, _ = generate("hadamard_3", data, Random(2))
    weights = re.findall(rb"o2\nn([^\n]+)\nv(\d+)\n", result)
    assert len(weights) == 6 and len(set(weights)) == 3
    assert {int(col) // 3 for _, col in weights} == {0, 1, 2}
    assert {int(col) % 3 for _, col in weights} == {0, 1, 2}
    assert re.sub(rb"o2\nn[^\n]+\n", b"", result) == data


def test_circle_clearance_expands_width_and_both_area_caps():
    data = (b"b\n0 .5 4.5\n0 .5 3.5\n0 0 5\n0 0 4\n0 .25 20\n0 0 20\n"
            b"r\n4 0\n1 -.5\n1 -.5\n1 0\nC0\no16\no2\nv2\nv3\nC1\nn0\n"
            b"J1 2\n0 1\n2 -1\nJ2 2\n1 1\n3 -1\nJ3 2\n0 1\n2 -1\nG0 1\n5 1\n")
    result, _ = generate("kall_circles_test", data, Random(0))
    lines = result.splitlines()
    width = float(lines[3].split()[-1])
    assert width > 5
    assert [float(row.split()[-1]) for row in lines[5:7]] == pytest.approx([width * 4] * 2)
    assert float(lines[9].split()[-1]) == pytest.approx(-.5 - (width - 5))
    assert lines[10:] == data.splitlines()[10:]


def test_both_signs_of_each_minor_get_the_same_weight():
    rows = b"".join(f"J{i} 1\n41 -1\n".encode() for i in range(30))
    data = b"J0 1\n41 1\n" + rows + b"G0 1\n41 1\n"
    result, _ = generate("orth_d4m6_pl", data, Random(2))
    bounds = re.findall(rb"41 -([^\n]+)", result)
    assert bounds[::2] == bounds[1::2]
    assert len(set(bounds)) == 15
    assert all(float(w) > 1 for w in bounds)
    assert result.startswith(b"J0 1\n41 1\n") and result.endswith(b"G0 1\n41 1\n")


def test_ellipsoid_clearances_allow_the_original_extreme_points():
    data = (b"b\n0 2 9\n0 2 9\n0 2 9\n3\n3\n"
            b"r\n4 0\n1 -1\n1 0\n1 0\nC0\no16\no2\no2\nv0\nv1\nv2\nC1\nn0\n"
            b"J1 2\n0 -1\n3 1\nJ2 2\n0 -1\n3 1\nJ3 2\n0 -1\n4 1\n")
    result, _ = generate("kall_ellipsoids_test", data, Random(0))
    width = float(result.splitlines()[1].split()[-1])
    center, first, second = map(float, re.findall(rb"J\d 2\n0 -([^\n]+)", result))
    assert center == 1 and first != second
    assert 9 < width * first < width and 9 < width * second < width


def test_point_rectangle_keeps_the_original_symmetry_bounds():
    data = b"b\n0 .5 1\n0 0 1\n0 0 1\n0 0 1\n3\nx1\n0 .5\nr\n"
    result, _ = generate("pointpack02", data, Random(1))
    lines = result.splitlines()
    assert lines[3] == lines[4] and float(lines[3].split()[-1]) > 1
    assert lines[:3] + lines[5:] == data.splitlines()[:3] + data.splitlines()[5:]
