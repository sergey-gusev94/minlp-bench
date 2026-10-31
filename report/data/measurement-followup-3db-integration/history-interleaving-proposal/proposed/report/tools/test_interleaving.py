"""NONAUTHORITATIVE fixture admissions after the real published R2 prefix.

All additional features, runs and votes are synthetic. No IM02/JC04 judgment.
The shared test fixture hydrates only demanded exact Git blobs before tests.
"""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import check_topic_report as checker
import decision_impact_table as impact
import measured_extension as ext
import source_history as history
import test_measured_extension as admissions
import test_source_history as successors


class InterleavingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Only setup hydrates files; production readers stay unmodified in tests.
        admissions.fixture(cls, history.INTERLEAVING_COMMIT)

    tearDownClass = classmethod(admissions.ExtensionTests.tearDownClass.__func__)
    read = admissions.ExtensionTests.read
    write = admissions.ExtensionTests.write
    ref = admissions.ExtensionTests.ref
    approve_descriptor = admissions.ExtensionTests.approve_descriptor
    valid_addition = admissions.ExtensionTests.valid_addition
    approve_history = successors.SourceHistoryTests.approve_history
    successor = successors.SourceHistoryTests.successor
    reseal_receipt = successors.SourceHistoryTests.reseal_receipt

    def capture(self, commit):
        # Frozen synthetic changes, with unchanged bytes from one exact commit.
        # Never fall back to live text (including a missing frozen dependency).
        self.snapshots[commit] = {p.relative_to(self.root).as_posix(): p.read_bytes()
                                 for p in self.originals if p.is_file()}

    def setUp(self):
        admissions.ExtensionTests.setUp(self)
        self.checkpoint.stop()
        self.old_matrix = copy.deepcopy(self.read(ext.REGISTRIES[2]))
        self.old_ledger = (self.root / ext.REGISTRIES[3]).read_bytes()
        self.old_history = self.read(history.DESCRIPTOR)
        self.valid_addition()
        self.fid = 'discopt-synthetic-extension'
        self.first = copy.deepcopy(self.read(ext.REGISTRIES[2])[-1])
        self.first_ref = copy.deepcopy(self.tranche['admissions'][-1]['acceptance'])
        self.first_source = copy.deepcopy(self.read(ext.REGISTRIES[1])['features'][-1])
        self.snapshots = {}
        self.capture('f' * 40)
        real = history.Snapshot
        owner = self
        class Frozen:
            def __init__(self, commit): self.files = owner.snapshots[commit]
            def __call__(self, name):
                ext.path_in(owner.root, name)
                if name in self.files: return self.files[name]
                return subprocess.check_output(['git', '--git-dir', owner.gitdir, 'show', history.INTERLEAVING_COMMIT + ':' + name])
            def json(self, name): return json.loads(self(name))
        self.snapshot_patch = patch.object(history, 'Snapshot', lambda root, commit: Frozen(commit) if commit in owner.snapshots else real(root, commit))
        self.snapshot_patch.start()
        self.history_pin = patch.object(history, 'HISTORY_SHA256', None)
        self.history_pin.start()
        self.chain = {'feature': self.fid, 'origin_commit': 'f' * 40, 'events': [], 'current': None}
        self.descriptor = {'schema': 3, 'chains': copy.deepcopy(self.old_history['chains']),
                           'positions': history.physical_positions(self.old_history, self.tranche | {'admissions': self.tranche['admissions'][:-1]}, 61, 72)}
        self.descriptor['positions'].append({'kind': 'first', 'feature': self.fid, 'matrix_index': 65, 'ledger_index': 76})
        self.approve_history()

    def tearDown(self):
        self.history_pin.stop()
        self.snapshot_patch.stop()
        admissions.ExtensionTests.tearDown(self)

    def add_successor(self, kind='source'):
        if self.chain not in self.descriptor['chains']:
            self.descriptor['chains'].append(self.chain)
        ref = self.successor(kind)
        self.descriptor['positions'].append({'kind': 'successor', 'acceptance': ref,
                                             'matrix_index': len(self.read(ext.REGISTRIES[2])) - 1,
                                             'ledger_index': len(ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())[1]) - 1})
        self.approve_history()

    def test_schema2_identity_and_noop_schema3_migration(self):
        # Restore the real captured report; compare full outputs, not just counts.
        for path, before in self.originals.items():
            if before is not None: path.write_bytes(before)
        ext.TRANCHE_SHA256 = self.empty_pin
        history.HISTORY_SHA256 = ext.digest((self.root / history.DESCRIPTOR).read_bytes())
        schema2 = checker.check(self.report)
        self.assertEqual((schema2['current']['master_performance_records'], schema2['current']['ledger_rows'],
                          schema2['current']['extension_measurements'], schema2['current']['successor_events']), (65, 76, 4, 1))
        self.descriptor = copy.deepcopy(self.old_history)
        self.descriptor['schema'] = 3
        self.descriptor['positions'] = history.physical_positions(self.old_history, self.read(ext.DESCRIPTOR), 61, 72)
        self.approve_history()
        self.assertEqual(checker.check(self.report), schema2)

    def test_first_after_r2_then_two_successors_preserve_published_prefix_and_counts(self):
        before = checker.check(self.report)['current']
        self.assertEqual((before['master_performance_records'], before['ledger_rows']), (66, 77))
        self.assertEqual(before['documents']['main'], {'topics': 23, 'solver_features': 44, 'current_recommendations': 44, 'on': 13, 'off': 31})
        self.add_successor();self.capture('e' * 40);self.add_successor()
        result = checker.check(self.report)['current']
        campaign = ext.load_campaign(self.report)
        self.assertEqual((result['master_performance_records'], result['ledger_rows'], result['successor_events'], result['extension_measurements']), (68, 79, 3, 7))
        self.assertEqual((result['documents']['main']['topics'], result['documents']['main']['solver_features']), (23, 44))
        self.assertEqual(self.read(ext.REGISTRIES[2])[:65], self.old_matrix)
        self.assertTrue((self.root / ext.REGISTRIES[3]).read_bytes().startswith(self.old_ledger))
        self.assertEqual(campaign['current_sources']['discopt-book-star-cuts']['candidate'], 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437')
        self.assertEqual(campaign['current_sources'][self.fid]['candidate'], 'c' * 40)
        output = self.root / 'interleaved-impact.tex'
        with patch.object(sys, 'argv', ['impact', str(self.root / ext.REGISTRIES[2]), '--topic-map', str(self.root / ext.REGISTRIES[0]), '--document', 'main', '--out', str(output)]): impact.main()
        self.assertEqual(output.read_text().count('SYNTHETIC EXTENSION ONLY'), 1)

    def test_judgment_adds_no_measurement_or_feature(self):
        self.add_successor('judgment')
        result = checker.check(self.report)['current']
        self.assertEqual((result['extension_measurements'], result['successor_events'], result['new_measured_implementations']), (5, 2, 4))

    def add_second_first(self, run='999998'):
        self.valid_addition(feature_name='synthetic-second', run=run, candidate='d' * 40)
        self.descriptor['positions'].append({'kind': 'first', 'feature': 'discopt-synthetic-second',
                                             'matrix_index': 66, 'ledger_index': 77})
        self.approve_history()

    def test_two_later_first_admissions_bind_both_physical_rows_under_unchanged_pins(self):
        self.add_second_first()
        self.assertEqual(checker.check(self.report)['current']['documents']['main']['solver_features'], 45)
        matrix = self.read(ext.REGISTRIES[2])
        ledger_bytes = (self.root / ext.REGISTRIES[3]).read_bytes()
        ledger_lines = ledger_bytes.splitlines(keepends=True)
        for change_matrix, change_ledger in ((True, False), (False, True), (True, True)):
            if change_matrix:
                rows = copy.deepcopy(matrix);rows[-2:] = rows[-2:][::-1]
                self.write(ext.REGISTRIES[2], rows)
            if change_ledger:
                rows = ledger_lines[:-2] + ledger_lines[-2:][::-1]
                self.write(ext.REGISTRIES[3], b''.join(rows))
            with self.subTest(matrix=change_matrix, ledger=change_ledger), self.assertRaisesRegex(ValueError, 'physical first row ownership'):
                checker.check(self.report)
            self.write(ext.REGISTRIES[2], matrix);self.write(ext.REGISTRIES[3], ledger_bytes)
        first, second = self.descriptor['positions'][-2:]
        first['feature'], second['feature'] = second['feature'], first['feature']
        self.tranche['admissions'][-2:] = self.tranche['admissions'][-2:][::-1]
        self.approve_descriptor();self.approve_history()
        with self.assertRaisesRegex(ValueError, 'physical first row ownership'): checker.check(self.report)

    def test_later_first_admissions_cannot_count_one_workflow_twice(self):
        self.add_second_first(run='999999')
        with self.assertRaisesRegex(ValueError, 'first admission requires unused measurement'):
            checker.check(self.report)

    def test_positions_reject_duplicates_unowned_rows_gaps_boolean_and_wrong_membership(self):
        original = copy.deepcopy(self.descriptor['positions'])
        variants = [original + [original[-1]], original[:-1], original[::-1]]
        for key, value in [('matrix_index', 64), ('ledger_index', 75), ('matrix_index', True), ('kind', 'unknown'), ('feature', 'discopt-book-star-cuts')]:
            change = copy.deepcopy(original);change[-1][key] = value;variants.append(change)
        for positions in variants:
            with self.subTest(positions=positions):
                self.descriptor['positions'] = positions;self.approve_history()
                with self.assertRaises(ValueError): ext.load_campaign(self.report)
        self.descriptor['positions'] = original

    def test_published_matrix_ledger_authority_gate_and_truncation_cannot_be_resealed(self):
        for name in (ext.REGISTRIES[2], ext.REGISTRIES[3], ext.DESCRIPTOR,
                     'report/data/next-theory-im02-integration/root-integration.json'):
            data = (self.root / name).read_bytes()
            if name == ext.REGISTRIES[2]:
                value = json.loads(data);value[64]['judgment_reason'] += ' FORGED';self.write(name, value)
            elif name == ext.DESCRIPTOR:
                value = json.loads(data);value['admissions'][0]['acceptance']['sha256'] = '0' * 64
                self.write(name, value)
                ext.TRANCHE_SHA256 = ext.digest((self.root / name).read_bytes())
            else: self.write(name, data.replace(b'PASS', b'FAIL', 1) if b'PASS' in data else data + b' ')
            with self.subTest(name=name), self.assertRaises(ValueError): ext.load_campaign(self.report)
            self.write(name, data)
        for chains in ([], [dict(self.old_history['chains'][0], events=[])]):
            self.descriptor['chains'] = chains;self.approve_history()
            with self.assertRaises(ValueError): ext.load_campaign(self.report)

    def test_forward_predecessor_and_current_backtracking_fail(self):
        self.add_successor()
        original = copy.deepcopy(self.descriptor['positions'])
        a, b = self.descriptor['positions'][-2:]
        self.descriptor['positions'][-2:] = [dict(b, matrix_index=65, ledger_index=76), dict(a, matrix_index=66, ledger_index=77)]
        self.approve_history()
        with self.assertRaisesRegex(ValueError, 'forward or out-of-order'): ext.load_campaign(self.report)
        self.descriptor['positions'] = original
        self.chain['current'] = self.first_ref;self.approve_history()
        with self.assertRaisesRegex(ValueError, 'ambiguous current'): ext.load_campaign(self.report)

    def test_wrong_source_and_frozen_body_forgery_fail(self):
        self.add_successor()
        self.snapshots['f' * 40][self.first_source['theory']] = b'FORGED frozen body'
        with self.assertRaisesRegex(ValueError, 'source layer hash'): ext.load_campaign(self.report)
        self.capture('f' * 40)  # current bodies cannot impersonate first-source bytes
        with self.assertRaisesRegex(ValueError, 'source layer hash'): ext.load_campaign(self.report)

    def test_snapshot_transport_missing_blob_never_reads_live(self):
        reader = history.Snapshot(self.root, history.INTERLEAVING_COMMIT)
        self.write('report/synthetic-present-live.txt', 'live only')
        with self.assertRaises(subprocess.CalledProcessError): reader('report/synthetic-present-live.txt')

    def test_independent_history_and_tranche_pins_still_refuse_unapproved_changes(self):
        history.HISTORY_SHA256 = '0' * 64
        with self.assertRaisesRegex(ValueError, 'unapproved successor'): ext.load_campaign(self.report)
        self.approve_history();ext.TRANCHE_SHA256 = '0' * 64
        with self.assertRaisesRegex(ValueError, 'unapproved tranche'): ext.load_campaign(self.report)


if __name__ == '__main__': unittest.main()
