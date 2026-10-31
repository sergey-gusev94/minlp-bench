"""Ledger-only moves use synthetic ROOT pins; no baseline is adopted here."""
import copy
import csv
import io
import unittest
from unittest.mock import patch

import measured_extension as ext
import source_history as history
import test_interleaving as interleaving
import test_measured_extension as admissions
import test_source_history as successors


class BaselineEventTests(unittest.TestCase):
    setUpClass = classmethod(interleaving.InterleavingTests.setUpClass.__func__)
    tearDownClass = classmethod(admissions.ExtensionTests.tearDownClass.__func__)
    read = admissions.ExtensionTests.read
    write = admissions.ExtensionTests.write
    ref = admissions.ExtensionTests.ref
    approve_descriptor = admissions.ExtensionTests.approve_descriptor
    valid_addition = admissions.ExtensionTests.valid_addition
    approve_history = successors.SourceHistoryTests.approve_history
    successor = successors.SourceHistoryTests.successor
    reseal_receipt = successors.SourceHistoryTests.reseal_receipt
    capture = interleaving.InterleavingTests.capture
    add_successor = interleaving.InterleavingTests.add_successor

    def setUp(self):
        interleaving.InterleavingTests.setUp(self)
        self.baseline_pin = patch.object(history, 'BASELINE_SHA256', None)
        self.baseline_pin.start()
        self.baselines = {'schema': 1, 'events': []}

    def tearDown(self):
        self.baseline_pin.stop()
        interleaving.InterleavingTests.tearDown(self)

    def approve_baselines(self):
        self.write(history.BASELINE_DESCRIPTOR, self.baselines)
        history.BASELINE_SHA256 = ext.digest((self.root / history.BASELINE_DESCRIPTOR).read_bytes())

    def move(self):
        old = ext.BASELINES['scip']
        new = 'b4a481d944097755c652877421d4d40ba043f3fa'
        tag = '94246651ae80fcfcb631fc4b68049caf3f1d30c7'
        prefix = 'report/data/synthetic-baseline/'
        authority = {
            'status': 'ROOT_ACCEPTS_EXACT_CORRECTED_SOURCE_FOR_BASELINE_TRANSITION_AND_NEW_SELF_NOT_FREEZE',
            'old_baseline_commit': old, 'new_baseline_commit': new,
            'old_annotated_tag_object': 'b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb',
            'completed_old_to_fixed_comparison': '41167673425',
            'baseline_frozen': False, 'feature_benchmarks_released': False}
        auth = self.ref(prefix + 'ROOT-adoption.json', authority)
        receipt = {
            'status': 'ACTUAL_REMOTE_ANNOTATED_BASELINE_MOVED_NOT_FROZEN',
            'recorded_UTC': '2026-10-31T21:24:42.271501+00:00',
            'old_commit': old, 'new_commit': new,
            'old_annotated_tag_object': authority['old_annotated_tag_object'],
            'new_annotated_tag_object': tag,
            'new_holding_branch': 'refs/heads/baseline/corrected-20261031',
            'old_holding_branch_preserved_at_AB5': True,
            'ROOT_adoption_sha256': auth['sha256'], 'old_to_fixed_run': '41167673425',
            'actual_push_atomic_and_expected_old_leases': True,
            'main_official_feature_heads_or_PR_merge_changed': False,
            'baseline_frozen': False, 'feature_comparisons_released': False,
            'remote_after': {'refs/tags/baseline': tag, 'refs/tags/baseline^{}': new,
                             'refs/heads/baseline/corrected-20261031': new}}
        ref = self.ref(prefix + 'actual-moved-receipt.json', receipt)
        row = dict(date='2026-10-31', solver='scip', kind='baseline', name='scip-baseline',
                   pr='', commit=new, baseline=old, runs='41167673425', outcome='moved',
                   chapter='chapters/baselines.tex',
                   note='SYNTHETIC move; self pending. Receipt: ' + ref['path'].removeprefix('report/') + '.')
        fields, rows = ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())
        self.append_row(fields, row)
        self.baselines['events'].append({'ledger_index': len(rows), 'ledger_sha256': ext.object_hash(row),
                                         'receipt': ref, 'authority': auth})
        self.approve_baselines()
        return row

    def append_row(self, fields, row):
        out = io.StringIO(newline='')
        csv.DictWriter(out, fields, lineterminator='\n').writerow(row)
        self.write(ext.REGISTRIES[3], (self.root / ext.REGISTRIES[3]).read_bytes() + out.getvalue().encode())

    def load(self):
        return history.load_history(self.report)

    def assert_feature_identity(self, before, after):
        for key in ('matrix', 'current_decisions', 'current_sources', 'source', 'mapping',
                    'accepted_receipts', 'successor_events', 'extension_measurements', 'pending'):
            self.assertEqual(before[key], after[key], key)
        self.assertEqual(before['ledger'], after['ledger'][:-1])
        self.assertEqual(after['baseline_context']['scip'], {
            'commit': 'b4a481d944097755c652877421d4d40ba043f3fa',
            'annotated_tag': '94246651ae80fcfcb631fc4b68049caf3f1d30c7', 'frozen': False})

    def test_appended_move_changes_only_ledger_and_source_context(self):
        before = self.load()
        self.move()
        self.assert_feature_identity(before, self.load())
        self.assertEqual(ext.BASELINES['scip'], 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')

    def test_gap_between_feature_events_preserves_physical_snapshot_prefixes(self):
        self.add_successor()
        self.move()
        self.capture('e' * 40)
        self.add_successor()
        result = self.load()
        self.assertEqual(result['extension_measurements'], 7)
        self.assertEqual(result['successor_events'], 3)
        self.assertEqual(result['current_decisions'][self.fid]['candidate'], 'c' * 40)
        self.assertEqual(self.descriptor['positions'][-1]['ledger_index'], 79)
        self.assertEqual(self.descriptor['positions'][-1]['matrix_index'], 67)
        snap = self.snapshots['e' * 40]
        before = snap[ext.REGISTRIES[3]]
        snap[ext.REGISTRIES[3]] = before.replace(b'SYNTHETIC move;', b'FORGED move;')
        with self.assertRaisesRegex(ValueError, 'snapshot ledger prefix'): self.load()
        # A later feature row cannot masquerade as a trailing baseline row.
        snap[ext.REGISTRIES[3]] = (self.root/ext.REGISTRIES[3]).read_bytes()
        with self.assertRaisesRegex(ValueError, 'snapshot ledger prefix'): self.load()
        snap[ext.REGISTRIES[3]] = before

    def test_gap_before_later_first_admission_projects_exact_rows(self):
        self.move()
        self.valid_addition(feature_name='synthetic-second', run='999998', candidate='d' * 40)
        self.descriptor['positions'].append({'kind': 'first', 'feature': 'discopt-synthetic-second',
                                             'matrix_index': 66, 'ledger_index': 78})
        self.approve_history()
        result = self.load()
        self.assertEqual(len(result['matrix']), 67)
        self.assertIn('discopt-synthetic-second', result['current_decisions'])

    def test_schema2_suffix_skips_pinned_baseline_gap(self):
        self.move()
        self.add_successor()
        # Pure ordering contract: schema2 generates the same physical positions.
        generated = history.physical_positions({'schema': 2, 'chains': self.descriptor['chains']},
                                                self.tranche, 61, 72, [77])
        # The original schema2 first-admissions-then-successors order is retained;
        # synthetic schema3 admits a later first after the published successor.
        self.assertEqual([p['ledger_index'] for p in generated], [72, 73, 74, 75, 76, 78])
        self.assertEqual([p['matrix_index'] for p in generated], list(range(61, 67)))

    def test_undeclared_or_unapproved_move_cannot_be_inferred_from_csv(self):
        self.move()
        pin = history.BASELINE_SHA256
        history.BASELINE_SHA256 = None
        with self.assertRaisesRegex(ValueError, 'unapproved baseline descriptor'): self.load()
        history.BASELINE_SHA256 = pin
        self.baselines['events'] = [];self.approve_baselines()
        with self.assertRaisesRegex(ValueError, 'physical event membership'): self.load()

    def test_wrong_descriptor_pin_or_schema_fails(self):
        self.move();history.BASELINE_SHA256 = '0' * 64
        with self.assertRaisesRegex(ValueError, 'unapproved baseline descriptor'): self.load()
        for value in (True, 2, '1'):
            self.baselines['schema'] = value;self.approve_baselines()
            with self.subTest(schema=value), self.assertRaisesRegex(ValueError, 'baseline descriptor schema'): self.load()

    def test_wrong_indices_types_extra_fields_and_row_hash_fail(self):
        self.move();original = copy.deepcopy(self.baselines)
        variants = [('ledger_index', True), ('ledger_index', -1), ('ledger_index', 76),
                    ('ledger_index', 78), ('ledger_sha256', '0' * 64), ('extra', 'unowned')]
        for key, value in variants:
            self.baselines = copy.deepcopy(original);self.baselines['events'][0][key] = value
            self.approve_baselines()
            with self.subTest(key=key, value=value), self.assertRaises(ValueError): self.load()

    def test_duplicate_event_declarations_or_physical_rows_fail(self):
        row = self.move();event = copy.deepcopy(self.baselines['events'][0])
        self.baselines['events'].append(event);self.approve_baselines()
        with self.assertRaisesRegex(ValueError, 'baseline physical index/order'): self.load()
        fields, rows = ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())
        self.append_row(fields, row)
        event['ledger_index'] = len(rows);self.approve_baselines()
        with self.assertRaisesRegex(ValueError, 'duplicate baseline event'): self.load()

    def test_tampered_bound_receipt_or_authority_fails(self):
        self.move()
        for role in ('receipt', 'authority'):
            path = self.baselines['events'][0][role]['path'];before = (self.root/path).read_bytes()
            self.write(path, before+b' ')
            with self.subTest(role=role), self.assertRaisesRegex(ValueError, 'bound input hash'): self.load()
            self.write(path, before)

    def test_resealed_request_frozen_flags_wrong_source_refs_and_authority_fail(self):
        self.move();entry = self.baselines['events'][0]
        original = self.read(entry['receipt']['path'])
        variants = [dict(original, status='MANDATORY_NEW_SCIP_BASELINE_SELF_REQUEST_ACCEPTED'),
                    dict(original, baseline_frozen=True), dict(original, new_commit='1'*40),
                    dict(original, old_commit='2'*40), dict(original, ROOT_adoption_sha256='0'*64),
                    dict(original, actual_push_atomic_and_expected_old_leases=1),
                    dict(original, remote_after={})]
        for receipt in variants:
            entry['receipt'] = self.ref(entry['receipt']['path'], receipt);self.approve_baselines()
            with self.subTest(receipt=receipt), self.assertRaises(ValueError): self.load()
        entry['receipt'] = self.ref(entry['receipt']['path'], original)
        authority = self.read(entry['authority']['path']);authority['new_baseline_commit'] = '3'*40
        entry['authority'] = self.ref(entry['authority']['path'], authority)
        changed = dict(original, ROOT_adoption_sha256=entry['authority']['sha256'])
        entry['receipt'] = self.ref(entry['receipt']['path'], changed);self.approve_baselines()
        with self.assertRaisesRegex(ValueError, 'baseline ROOT authority'): self.load()

    def test_resealed_wrong_row_identity_or_freeze_still_fails(self):
        self.move();entry = self.baselines['events'][0]
        data = (self.root/ext.REGISTRIES[3]).read_bytes()
        fields, rows = ext.ledger_bytes(data);old = rows[-1]
        # This test row has no embedded newlines; immutable prior bytes are reused.
        prefix = data[:data.rfind(b'2026-10-31,scip,baseline,scip-baseline')]
        for key, value in [('outcome','frozen'), ('name','unapproved'), ('solver','discopt'),
                           ('baseline','1'*40), ('runs','41243606306'), ('kind','feature'),
                           ('date','2026-10-30'), ('pr','https://example.test/unapproved')]:
            row = dict(old);row[key] = value
            self.write(ext.REGISTRIES[3], prefix);self.append_row(fields, row)
            entry['ledger_sha256'] = ext.object_hash(row);self.approve_baselines()
            with self.subTest(key=key), self.assertRaises(ValueError): self.load()

    def test_csv_tamper_fails_under_unchanged_pin(self):
        self.move();data = (self.root/ext.REGISTRIES[3]).read_bytes()
        self.write(ext.REGISTRIES[3], data.replace(b'SYNTHETIC move;', b'FORGED move;'))
        with self.assertRaisesRegex(ValueError, 'baseline row hash'): self.load()


class Schema2BaselineTests(unittest.TestCase):
    setUpClass = classmethod(admissions.ExtensionTests.setUpClass.__func__)
    tearDownClass = classmethod(admissions.ExtensionTests.tearDownClass.__func__)
    read = admissions.ExtensionTests.read
    write = admissions.ExtensionTests.write
    ref = admissions.ExtensionTests.ref
    approve_descriptor = admissions.ExtensionTests.approve_descriptor
    valid_addition = admissions.ExtensionTests.valid_addition
    capture = successors.SourceHistoryTests.capture
    approve_history = successors.SourceHistoryTests.approve_history
    successor = successors.SourceHistoryTests.successor
    approve_baselines = BaselineEventTests.approve_baselines
    append_row = BaselineEventTests.append_row
    move = BaselineEventTests.move

    def setUp(self):
        successors.SourceHistoryTests.setUp(self)
        self.baseline_pin = patch.object(history, 'BASELINE_SHA256', None)
        self.baseline_pin.start()
        self.baselines = {'schema': 1, 'events': []}

    def tearDown(self):
        self.baseline_pin.stop()
        successors.SourceHistoryTests.tearDown(self)

    def test_schema2_baseline_between_first_and_successor(self):
        self.move();self.successor()
        result = history.load_history(self.report)
        self.assertEqual(result['extension_measurements'], 2)
        self.assertEqual(result['baseline_events'], 1)
        self.assertEqual(result['current_decisions'][self.fid]['candidate'], 'b'*40)


if __name__ == '__main__': unittest.main()
