"""Synthetic successor contracts. No campaign feature/source/run is accepted here.

Only synthetic Git snapshot transport is replaced with frozen bytes. Authority,
content, graph, matrix/ledger, DATA, qualification and CLI gates run as shipped.
Actual a023455 authority is separately exercised by the packet validation driver.
"""
import copy
import csv
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import check_topic_report as checker
import decision_impact_table as impact
import measured_extension as ext
import source_history as history
import test_measured_extension as v1tests


class SourceHistoryTests(unittest.TestCase):
    # Reuse the existing disposable fixture and its write rollback, not its tests.
    setUpClass = classmethod(v1tests.ExtensionTests.setUpClass.__func__)
    tearDownClass = classmethod(v1tests.ExtensionTests.tearDownClass.__func__)
    read = v1tests.ExtensionTests.read
    write = v1tests.ExtensionTests.write
    ref = v1tests.ExtensionTests.ref
    approve_descriptor = v1tests.ExtensionTests.approve_descriptor
    valid_addition = v1tests.ExtensionTests.valid_addition

    def setUp(self):
        v1tests.ExtensionTests.setUp(self)
        self.valid_addition()
        self.fid = 'discopt-synthetic-extension'
        self.first = copy.deepcopy(self.read(ext.REGISTRIES[2])[-1])
        self.first_ref = copy.deepcopy(self.tranche['admissions'][0]['acceptance'])
        self.first_source = copy.deepcopy(self.read(ext.REGISTRIES[1])['features'][-1])
        self.snapshots = {}
        self.capture('f' * 40)
        real = history.Snapshot
        snapshots = self.snapshots
        root = self.root
        class Frozen:
            def __init__(self, commit): self.files = snapshots[commit]
            def __call__(self, name):
                ext.path_in(root, name)
                return self.files[name] if name in self.files else (root / name).read_bytes()
            def json(self, name): return json.loads(self(name))
        self.snapshot_patch = patch.object(history, 'Snapshot', lambda root, commit: Frozen(commit) if commit in snapshots else real(root, commit))
        self.snapshot_patch.start()
        self.history_pin = patch.object(history, 'HISTORY_SHA256', None)
        self.history_pin.start()
        self.chain = {'feature': self.fid, 'origin_commit': 'f' * 40, 'events': [], 'current': None}
        self.descriptor = {'schema': 2, 'chains': [self.chain]}

    def tearDown(self):
        self.history_pin.stop()
        self.snapshot_patch.stop()
        v1tests.ExtensionTests.tearDown(self)

    def capture(self, commit):
        self.snapshots[commit] = {p.relative_to(self.root).as_posix(): p.read_bytes()
                                  for p in self.originals if p.is_file()}

    def approve_history(self):
        self.write(history.DESCRIPTOR, self.descriptor)
        history.HISTORY_SHA256 = ext.digest((self.root / history.DESCRIPTOR).read_bytes())

    def successor(self, kind='source'):
        n = len(self.chain['events']) + 2
        previous = self.read(ext.REGISTRIES[2])[-1]
        prior_ref = self.chain['current'] or self.first_ref
        prior = self.read(prior_ref['path'])
        record = copy.deepcopy(previous)
        src = copy.deepcopy(self.first_source if n == 2 else self.read(self.chain['events'][-1]['source']['path']))
        record.pop('root_receipt');record.pop('root_receipt_sha256')
        if kind == 'source':
            record.update(candidate=(hex(n + 9)[2:] * 40), run=str(1000000 - n), runs=[str(1000000 - n)],
                          artifacts='report/data/synthetic-history/' + str(1000000 - n))
            src['candidate'] = record['candidate']
            self.write(src['implementation'], 'SYNTHETIC source ' + str(n) + '; no campaign evidence.\n')
            self.write(src['results'], 'SYNTHETIC result ' + str(n) + '; no campaign evidence.\n')
            for key in ext.LAYERS:
                src[key + '_sha256'] = ext.digest((self.root / src[key]).read_bytes())
        record.update(accepted_recommendation='on', numerical_default='on' if kind == 'source' else previous['numerical_default'],
                      judgment_override=kind == 'judgment' and previous['numerical_default'] != 'on',
                      judgment_reason='SYNTHETIC explicit root judgment ' + str(n))
        identity = {k: record[k] for k in ('solver', 'feature', 'candidate', 'baseline', 'run', 'candidate_options')}
        identity['pr'] = src['pr']
        evidence = copy.deepcopy(prior['evidence'])
        if kind == 'source':
            for name, ref in evidence.items():
                value = (self.root / ref['path']).read_bytes()
                if name in ('run.json', 'analysis.json'):
                    value = json.loads(value);value['arms']['cand']['sha'] = record['candidate']
                evidence[name] = self.ref(record['artifacts'] + '/' + name, value)
            q = self.read(prior['qualification']['path']);q['candidate'] = record['candidate']
            qref = self.ref('report/data/synthetic-history/event-' + str(n) + '/qualification.json', q)
        else:
            qref = prior['qualification']
        reviews = [self.ref('report/data/synthetic-history/event-' + str(n) + '/review-' + str(i) + '.json',
                           {'reviewer_id': 'SYNTHETIC independent ' + str(i), 'model': 'gpt-6.1-sol', 'verdict': 'PASS',
                            'identity': identity, 'evidence': evidence}) for i in (1, 2)]
        fields, ledger = ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())
        previous_event = next(r for r in reversed(ledger) if r['solver'] + '-' + r['name'] == self.fid)
        event = dict(previous_event, commit=record['candidate'], runs=record['run'], outcome='on',
                     note='SYNTHETIC successor ' + str(n))
        topic = self.read(ext.REGISTRIES[0])['topics'][-1];feature = topic['features'][0]
        receipt = dict(identity, schema=1, status='ACCEPTED', merged=False, default_enabled=False,
                       correctness_passed=True, losses_explained=True, qualification=qref,
                       evidence=evidence, data_reviews=reviews, source_dependencies={},
                       predecessor=prior_ref, revision_kind=kind)
        for key, value in {'topic_sha256': {k: v for k, v in topic.items() if k != 'features'},
                           'feature_map_sha256': feature, 'source_sha256': src, 'record_sha256': record,
                           'ledger_sha256': event}.items(): receipt[key] = ext.object_hash(value)
        prefix = 'report/data/synthetic-history/event-' + str(n)
        source_ref = self.ref(prefix + '/source.json', src)
        receipt_ref = self.ref(prefix + '/acceptance.json', receipt)
        record.update(root_receipt=receipt_ref['path'], root_receipt_sha256=receipt_ref['sha256'])
        matrix = self.read(ext.REGISTRIES[2]);matrix.append(record);self.write(ext.REGISTRIES[2], matrix)
        out = io.StringIO(newline='');csv.DictWriter(out, fields, lineterminator='\n').writerow(event)
        self.write(ext.REGISTRIES[3], (self.root / ext.REGISTRIES[3]).read_bytes() + out.getvalue().encode())
        if self.chain['events']:
            self.chain['events'][-1]['snapshot_commit'] = 'e' * 40
        self.chain['events'].append({'acceptance': receipt_ref, 'source': source_ref, 'kind': kind, 'snapshot_commit': None})
        self.chain['current'] = receipt_ref
        self.approve_history()
        return receipt_ref

    def reseal_receipt(self, change):
        entry = self.chain['events'][-1];receipt = self.read(entry['acceptance']['path']);change(receipt)
        ref = self.ref(entry['acceptance']['path'], receipt)
        entry['acceptance'] = ref;self.chain['current'] = ref
        matrix = self.read(ext.REGISTRIES[2]);matrix[-1]['root_receipt_sha256'] = ref['sha256'];self.write(ext.REGISTRIES[2], matrix)
        self.approve_history()

    def test_two_sources_keep_first_and_project_explicit_successor_without_count_bump(self):
        before = checker.check(self.report)['current']
        first_ledger = (self.root / ext.REGISTRIES[3]).read_bytes()
        self.successor()
        after = checker.check(self.report)['current']
        campaign = ext.load_campaign(self.report)
        self.assertEqual(self.read(ext.REGISTRIES[2])[-2], self.first)
        self.assertEqual(self.read(ext.REGISTRIES[1])['features'][-1], self.first_source)
        self.assertTrue((self.root / ext.REGISTRIES[3]).read_bytes().startswith(first_ledger))
        self.assertEqual(after['documents']['main']['topics'], before['documents']['main']['topics'])
        self.assertEqual(after['documents']['main']['solver_features'], before['documents']['main']['solver_features'])
        self.assertEqual(after['documents']['main']['on'], before['documents']['main']['on'] + 1)
        self.assertEqual(campaign['current_sources'][self.fid]['candidate'], 'b' * 40)
        self.assertEqual(campaign['current_decisions'][self.fid]['accepted_recommendation'], 'on')
        self.assertEqual(after['extension_measurements'], 2)
        output = self.root / 'history-impact.tex'
        with patch.object(sys, 'argv', ['impact', str(self.root / ext.REGISTRIES[2]), '--topic-map', str(self.root / ext.REGISTRIES[0]), '--document', 'main', '--out', str(output)]): impact.main()
        self.assertEqual(output.read_text().count('SYNTHETIC EXTENSION ONLY'), 1)

    def test_judgment_successor_retains_one_measurement(self):
        self.successor('judgment')
        current = checker.check(self.report)['current']
        self.assertEqual(current['extension_measurements'], 1)
        self.assertEqual(current['successor_events'], 1)
        self.assertEqual(self.read(ext.REGISTRIES[2])[-1]['run'], self.first['run'])

    def test_three_versions_use_frozen_intermediate_text(self):
        self.successor();self.capture('e' * 40);self.successor()
        self.assertEqual(checker.check(self.report)['current']['extension_measurements'], 3)

    def test_unapproved_descriptor_and_explicit_old_current_fail(self):
        self.successor();pin = history.HISTORY_SHA256;history.HISTORY_SHA256 = None
        with self.assertRaisesRegex(ValueError, 'unapproved successor'): checker.check(self.report)
        history.HISTORY_SHA256 = pin;self.chain['current'] = self.first_ref;self.approve_history()
        with self.assertRaisesRegex(ValueError, 'ambiguous current'): checker.check(self.report)

    def test_duplicate_or_forked_events_fail(self):
        self.successor();self.chain['events'].append(copy.deepcopy(self.chain['events'][0]));self.approve_history()
        with self.assertRaisesRegex(ValueError, 'duplicate successor event'): checker.check(self.report)

    def test_wrong_predecessor_fails(self):
        self.successor();self.reseal_receipt(lambda r: r.update(predecessor={'path': 'report/wrong.json', 'sha256': '0' * 64}))
        with self.assertRaisesRegex(ValueError, 'predecessor'): checker.check(self.report)

    def test_old_data_and_receipt_tamper_fail_even_with_frozen_authority(self):
        self.successor()
        for name in (self.first_ref['path'], 'report/data/synthetic-extension/999999/results.jsonl', 'report/data/synthetic-extension/review-1.json'):
            original = (self.root / name).read_bytes();self.write(name, b'changed historical evidence')
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'bound input hash'): checker.check(self.report)
            self.write(name, original)

    def test_old_ledger_and_frozen_body_tamper_fail(self):
        self.successor();name = ext.REGISTRIES[3];data = (self.root / name).read_bytes()
        self.write(name, data.replace(b'SYNTHETIC FIXTURE ONLY', b'ALTERED HISTORICAL ROW'))
        with self.assertRaisesRegex(ValueError, 'accepted content binding'): checker.check(self.report)
        self.write(name, data)
        self.snapshots['f' * 40][self.first_source['theory']] = b'tampered frozen old body'
        with self.assertRaisesRegex(ValueError, 'source layer hash'): checker.check(self.report)

    def test_missing_or_stale_qualification_fails(self):
        self.successor()
        original = self.read(self.chain['current']['path'])
        self.reseal_receipt(lambda r: r.update(qualification={'path': 'report/missing-q.json', 'sha256': '0' * 64}))
        with self.assertRaises(FileNotFoundError): checker.check(self.report)
        self.reseal_receipt(lambda r: r.update(qualification=original['qualification']))
        q = self.read(original['qualification']['path']);q['candidate'] = 'a' * 40
        qref = self.ref(original['qualification']['path'], q)
        self.reseal_receipt(lambda r: r.update(qualification=qref))
        with self.assertRaisesRegex(ValueError, 'stale source qualification'): checker.check(self.report)

    def test_either_missing_stale_or_nonindependent_data_review_fails(self):
        self.successor();original = self.read(self.chain['current']['path'])
        for i in (0, 1):
            self.reseal_receipt(lambda r: r.update(data_reviews=[original['data_reviews'][i]]))
            with self.assertRaisesRegex(ValueError, 'two independent DATA'): checker.check(self.report)
        self.reseal_receipt(lambda r: r.update(data_reviews=[original['data_reviews'][0]] * 2))
        with self.assertRaisesRegex(ValueError, 'two independent DATA'): checker.check(self.report)
        review = self.read(original['data_reviews'][1]['path']);review['identity']['candidate'] = 'a' * 40
        stale = self.ref(original['data_reviews'][1]['path'], review)
        self.reseal_receipt(lambda r: r.update(data_reviews=[original['data_reviews'][0], stale]))
        with self.assertRaisesRegex(ValueError, 'stale DATA'): checker.check(self.report)

    def test_missing_each_canonical_raw_or_analysis_file_fails(self):
        self.successor();receipt = self.read(self.chain['current']['path'])
        for name, ref in receipt['evidence'].items():
            path = self.root / ref['path'];data = path.read_bytes();path.unlink()
            with self.subTest(role=name), self.assertRaises(FileNotFoundError): checker.check(self.report)
            self.write(ref['path'], data)

    def test_missing_or_unbound_transitive_source_dependency_fails(self):
        self.successor();src = self.read(self.chain['events'][0]['source']['path'])
        name = src['results'];text = (self.root / name).read_text()
        self.write(name, text + '\\input{features/generated/synthetic-history-child}\n')
        with self.assertRaisesRegex(ValueError, 'source layer hash'): checker.check(self.report)

    def test_source_cannot_reuse_run_or_hide_as_judgment(self):
        self.successor('judgment');self.chain['events'][0]['kind'] = 'source'
        self.reseal_receipt(lambda r: r.update(revision_kind='source'))
        with self.assertRaisesRegex(ValueError, 'new source requires'): checker.check(self.report)

    def test_no_missing_pin_downgrade_after_events(self):
        self.successor();self.write(history.DESCRIPTOR, b'{}')
        with self.assertRaisesRegex(ValueError, 'unapproved successor'): checker.check(self.report)

    def reseal_current_source(self):
        entry = self.chain['events'][-1];src = self.read(entry['source']['path'])
        for key in ext.LAYERS: src[key + '_sha256'] = ext.digest((self.root / src[key]).read_bytes())
        entry['source'] = self.ref(entry['source']['path'], src)
        self.reseal_receipt(lambda r: r.update(source_sha256=ext.object_hash(src)))

    def test_exact_dependency_graph_survives_resealed_source_and_rejects_missing_child(self):
        self.successor();src = self.read(self.chain['events'][-1]['source']['path'])
        child = 'report/features/generated/synthetic-history-child.tex'
        self.write(child, 'SYNTHETIC generated dependency.\n')
        self.write(src['results'], (self.root / src['results']).read_text() + '\\input{features/generated/synthetic-history-child}\n')
        self.reseal_current_source()
        with self.assertRaisesRegex(ValueError, 'transitive source dependency'): checker.check(self.report)
        self.reseal_receipt(lambda r: r.update(source_dependencies={child: ext.digest((self.root / child).read_bytes())}))
        checker.check(self.report)
        (self.root / child).unlink()
        with self.assertRaises(FileNotFoundError): checker.check(self.report)

    def test_judgment_cannot_claim_new_source_measurement(self):
        self.successor();self.chain['events'][-1]['kind'] = 'judgment'
        self.reseal_receipt(lambda r: r.update(revision_kind='judgment'))
        with self.assertRaisesRegex(ValueError, 'judgment cannot create'): checker.check(self.report)

    def test_v1_descriptor_remains_independently_pinned(self):
        self.successor();pin = ext.TRANCHE_SHA256
        self.tranche['pending'].append({'topic_id': 'synthetic-pending-family', 'solvers': {'scip': 'qualified-unmeasured'}})
        self.approve_descriptor()
        checker.check(self.report)
        ext.TRANCHE_SHA256 = pin
        with self.assertRaisesRegex(ValueError, 'unapproved tranche'): checker.check(self.report)

    def replace_last_ledger(self, mutate):
        fields, rows = ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())
        old_event = rows[-1];event = dict(old_event);mutate(event)
        # Preserve exact immutable prior ledger bytes instead of reserializing.
        out = io.StringIO(newline='');csv.DictWriter(out, fields, lineterminator='\n').writerow(old_event)
        suffix = out.getvalue().encode()
        data = (self.root / ext.REGISTRIES[3]).read_bytes()
        self.assertTrue(data.endswith(suffix))
        out = io.StringIO(newline='');csv.DictWriter(out, fields, lineterminator='\n').writerow(event)
        self.write(ext.REGISTRIES[3], data[:-len(suffix)] + out.getvalue().encode())
        self.reseal_receipt(lambda r: r.update(ledger_sha256=ext.object_hash(event)))

    def test_successor_ledger_solver_and_feature_must_match(self):
        self.successor()
        self.replace_last_ledger(lambda e: e.update(solver='scip'))
        with self.assertRaisesRegex(ValueError, 'ledger/decision correspondence'): checker.check(self.report)
        self.replace_last_ledger(lambda e: e.update(solver='discopt', name='wrong-feature'))
        with self.assertRaisesRegex(ValueError, 'ledger/decision correspondence'): checker.check(self.report)

    def test_duplicate_historical_event_cannot_be_readmitted_as_judgment(self):
        self.successor('judgment')
        _, rows = ext.ledger_bytes((self.root / ext.REGISTRIES[3]).read_bytes())
        prior = dict(rows[-2])
        self.replace_last_ledger(lambda e: (e.clear(), e.update(prior)))
        with self.assertRaisesRegex(ValueError, 'duplicate successor ledger event'): checker.check(self.report)
