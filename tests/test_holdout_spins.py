from itertools import product
from math import prod
from random import Random

from holdout.spins import _autocorrelation, generate


def test_added_energy_is_a_pair_of_mirrored_lag_squares():
    # Two length-four windows, two lags each. Exactly one pair gets extra weight.
    delta = _autocorrelation('autocorr_bern05-04', Random(2))
    vectors = list(product((0, 1), repeat=5))
    actual = [sum(c * prod(x[i] for i in term) for term, c in delta.items()) for x in vectors]

    def energy(x, lag):
        s = [1 - 2 * v for v in x]
        return sum(sum(s[i] * s[i + lag] for i in range(start, start + 4 - lag)) ** 2
                   - (4 - lag) ** 2 for start in (0, 1))

    assert actual in [[energy(x, lag) for x in vectors] for lag in (1, 2)]


def test_tournament_increases_cut_weight_without_adding_linear_terms():
    # Only edge (2,3) can change because the linear terms on 0 and 1 cancel.
    fixed = (b'C0\no54\n6\no2\no2\nn2\nv0\nv1\n'
             b'o16\no2\no2\nn2\nv1\nv2\no16\no2\no2\nn2\nv3\nv0\n')
    edge = b'o16\no2\no2\nn2\nv2\nv3\no2\nn2\nv2\no2\nn2\nv3\n'
    doubled = b'o16\no2\no2\nn4\nv2\nv3\no2\nn3\nv2\no2\nn3\nv3\n'
    assert generate('sporttournament', fixed + edge, Random(1)) == fixed + doubled
