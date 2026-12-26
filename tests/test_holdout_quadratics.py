import math
import re
import struct
import unittest
from collections import defaultdict
from random import Random

from bench import DATA
from holdout.quadratics import generate


def variant(name):
    source = (DATA / 'nl' / f'{name}.nl').read_bytes()
    return source, generate(name, source, Random(123))


def partition_edges(data):
    rows = iter(data.split(b'\nO0 0\no54\n')[1].split(b'\nk')[0].splitlines())
    edges = defaultdict(dict)
    for _ in range(int(next(rows))):
        weight = 1
        for token in rows:
            if token == b'o16':
                weight = -weight
            elif token.startswith(b'n'):
                weight *= float(token[1:])
            elif token.startswith(b'v'):
                i, label = divmod(int(token[1:]), 3)
                j, other = divmod(int(next(rows)[1:]), 3)
                assert label == other
                edges[i, j][label] = weight
                break
    assert not list(rows)
    assert all(len(weights) == 3 and len(set(weights.values())) == 1 for weights in edges.values())
    return {edge: weights[0] for edge, weights in edges.items()}


@unittest.skipUnless((DATA / 'nl/kriging_peaks-full010.nl').exists(), 'requires pinned MINLPLib inputs')
class QuadraticTest(unittest.TestCase):
    def test_partition_edge_prices_match_all_labels(self):
        for name in ['graphpart_2pm-0044-0044', 'graphpart_3g-0234-0234', 'graphpart_clique-20']:
            with self.subTest(name=name):
                before, after = map(partition_edges, variant(name))
                self.assertEqual(before.keys(), after.keys())
                self.assertNotEqual(before, after)
                if 'pm-' in name:
                    self.assertCountEqual(before.values(), after.values())
                elif 'clique-' in name:
                    charges = {price - abs(i - j) for (i, j), price in after.items()}
                    self.assertEqual(len(charges), 1)
                    self.assertGreater(charges.pop(), 0)
                else:
                    self.assertTrue(all(before[e] * after[e] > 0 for e in before))

    def test_reduced_and_full_kernel_scales_agree(self):
        for size in ('010', '100'):
            source, full = variant('kriging_peaks-full' + size)
            _, reduced = variant('kriging_peaks-red' + size)
            self.assertNotEqual(source, full)
            scales = [float(x) for x in re.findall(rb'\nn(.+)\no5\n', full)]
            binary = re.findall(rb'n(.{8})o\x05\0\0\0', reduced, re.S)
            self.assertEqual(len(scales), 2 * int(size))
            self.assertEqual(scales, scales[:2] * int(size))
            self.assertEqual(binary, [struct.pack('<d', x) for x in scales] * 3)

    def test_pedigree_variants_share_merits_and_preserve_kinship(self):
        merits = []
        for name in ('pedigree_ex485', 'pedigree_ex485_2'):
            before, after = [x.split(b'\nG0 ') for x in variant(name)]
            self.assertEqual(before[0], after[0])
            self.assertNotEqual(before[1], after[1])
            merits.append(after[1])
        self.assertEqual(*merits)

    def test_sonet_changes_charges_without_changing_capacity(self):
        for path in (DATA / 'nl').glob('sonet*.nl'):
            source, result = variant(path.stem)
            if b'\nO0 0\nn-0\n' in source:
                self.assertEqual(source.split(b'\nG0 ')[0], result.split(b'\nG0 ')[0])
                before, after = [[float(row.split()[1]) for row in x.split(b'\nG0 ')[1].splitlines()[1:]]
                                 for x in (source, result)]
            else:
                self.assertEqual(source.split(b'\nO0 ')[0], result.split(b'\nO0 ')[0])
                self.assertEqual(source.split(b'\nk')[1], result.split(b'\nk')[1])
                before, after = [[float(c) for c in re.findall(rb'\nn(.+)', x.split(b'\nO0 ')[1])]
                                 for x in (source, result)]
            unit = math.gcd(*(int(2 * x) for x in before)) / 2
            self.assertTrue(all(x and x % unit == 0 for x in after))
            ratios = [b / a for a, b in zip(before, after, strict=True)]
            self.assertLess(0, min(ratios))
            self.assertLess(min(ratios), 1)
            self.assertGreater(max(ratios), 1)
