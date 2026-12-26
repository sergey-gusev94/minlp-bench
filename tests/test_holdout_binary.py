import re
import struct
import unittest
from random import Random

from bench import DATA
from holdout.binary import generate


def variant(name):
    original = (DATA / 'nl' / f'{name}.nl').read_bytes()
    changed, _ = generate(name, original, Random(123))
    return original, changed


@unittest.skipUnless((DATA / 'nl/gasoil100.nl').exists(), 'requires pinned MINLPLib inputs')
class BinaryTest(unittest.TestCase):
    def test_same_observations_on_all_gasoil_grids(self):
        # Each measured value leads a six-term sum in a squared residual.
        observed = re.compile(rb'o6\0\0\0\x06\0\0\0n(.{8})v', re.S)
        series = []
        for name in ('gasoil100', 'gasoil200', 'gasoil400'):
            old, new = variant(name)
            self.assertEqual(observed.sub(b'', old), observed.sub(b'', new))
            self.assertEqual(len(observed.findall(new)), 40)
            self.assertNotEqual(observed.findall(old), observed.findall(new))
            series.append(observed.findall(new))
        self.assertEqual(series[0], series[1])
        self.assertEqual(series[0], series[2])

    def test_same_positive_risk_weights_in_both_constraints_and_all_formulations(self):
        coefficient = re.compile(rb'o\x02\0\0\0n(.{8})o\x05\0\0\0', re.S)
        scenarios = []
        for name in ('portfol_card', 'portfol_buyin', 'portfol_roundlot'):
            old, new = variant(name)
            self.assertEqual(coefficient.sub(b'', old), coefficient.sub(b'', new))
            weights = [struct.unpack('<d', x)[0] for x in coefficient.findall(new)]
            self.assertEqual(len(weights), 44)
            self.assertEqual(weights[:22], weights[22:])
            self.assertTrue(all(0 < w < 1 / 21 for w in weights))
            self.assertGreater(len(set(weights)), 1)
            scenarios.append(weights)
        self.assertEqual(scenarios[0], scenarios[1])
        self.assertEqual(scenarios[0], scenarios[2])

    def test_shortfall_keeps_return_equation_and_objective_in_sync(self):
        old, new = variant('portfol_shortfall050_68')
        row = new.index(struct.pack('<cii', b'J', 156, 52)) + 9
        objective = new.index(struct.pack('<cii', b'G', 0, 51)) + 9
        self.assertEqual(old[:row + 12], new[:row + 12])
        returns = list(struct.iter_unpack('<id', new[row + 12:objective - 9]))
        cost = list(struct.iter_unpack('<id', new[objective:]))
        self.assertEqual(cost, [(i, -x) for i, x in returns])
        self.assertEqual(cost[-1], (152, -1.0))  # cash
        self.assertNotEqual(old[objective:], new[objective:])

    def test_powerflow_prices_match_across_file_formats(self):
        from holdout import objectives

        for grid in ('2383wp', '2736sp'):
            name = 'powerflow' + grid
            data = (DATA / 'nl' / f'{name}p.nl').read_bytes()
            text, _ = objectives.generate(name + 'p', data, Random(123), {'objtype': 'linear'})
            expected = [float(row.split()[1]) for row in text.rsplit(b'\nG0 ', 1)[1].splitlines()[1:]]
            _, binary = variant(name + 'r')
            costs = [v for _, v in struct.iter_unpack('<id', binary[-12 * len(expected):])]
            self.assertEqual(expected, costs)
