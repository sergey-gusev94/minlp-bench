"""Behavioral regressions against a disposable captured report and real sealed Git objects.

Synthetic rows below are deliberately unrelated to any campaign feature/run.
The fixture creates no checkout and never writes the input report or object store.
"""
import contextlib
import csv
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import check_topic_report as checker
import measured_extension as extension
import source_history as history
import decision_impact_table as impact


@contextlib.contextmanager
def hydration(root, commit, gitdir):
    original_open, original_is_file = Path.open, Path.is_file
    def hydrate(path):
        if path.exists() or not path.is_relative_to(root / 'report'):
            return
        name = path.relative_to(root).as_posix()
        result = subprocess.run(['git', '--git-dir', gitdir, 'show', commit + ':' + name], capture_output=True)
        if result.returncode == 0:
            path.parent.mkdir(parents=True, exist_ok=True)
            with original_open(path, 'wb') as f: f.write(result.stdout)
    def opening(path, mode='r', *args, **kwargs):
        if 'r' in mode: hydrate(path)
        return original_open(path, mode, *args, **kwargs)
    def is_file(path):
        hydrate(path)
        return original_is_file(path)
    with patch.object(Path, 'open', opening), patch.object(Path, 'is_file', is_file):
        yield


def fixture(cls, commit):
    cls.source = Path(__file__).resolve().parents[1]
    cls.temp = tempfile.TemporaryDirectory()
    cls.root = Path(cls.temp.name)
    cls.report = cls.root / 'report'
    cls.gitdir = os.environ.get('GIT_DIR') or subprocess.check_output(
        ['git', '-C', str(cls.source.parent), 'rev-parse', '--absolute-git-dir'], text=True).strip()
    cls.empty_tranche = {
        'schema': 1, 'historical_commit': extension.HISTORICAL_COMMIT,
        'authority': {'path': 'report/data/measured-topic-extension/root-authorization.json', 'sha256': extension.AUTHORITY_SHA256},
        'admissions': [], 'pending': [
            {'topic_id': 'jc03-book-star', 'solvers': {'discopt': 'qualified-unmeasured', 'scip': 'deferred'}},
            {'topic_id': 'jc02-path-cuts', 'solvers': {'discopt': 'theory-only', 'scip': 'theory-only'}}]}
    path = cls.root / extension.DESCRIPTOR
    path.parent.mkdir(parents=True)
    if commit == extension.HISTORICAL_COMMIT:
        path.write_text(json.dumps(cls.empty_tranche, indent=2) + '\n')
    authority_name = 'report/data/measured-topic-extension/root-authorization.json'
    (path.parent / 'root-authorization.json').write_bytes(subprocess.check_output(
        ['git', '--git-dir', cls.gitdir, 'show', history.INTERLEAVING_COMMIT + ':' + authority_name]))
    with patch.dict(os.environ, {'GIT_DIR': cls.gitdir}), hydration(cls.root, commit, cls.gitdir), patch.object(history, 'BASELINE_SHA256', None):
        if commit == extension.HISTORICAL_COMMIT:
            with patch.object(extension, 'TRANCHE_SHA256', extension.digest(path.read_bytes())), patch.object(history, 'HISTORY_SHA256', None), patch.object(history, 'CHECKPOINT_COMMIT', extension.HISTORICAL_COMMIT):
                checker.check(cls.report)
        else:
            # Authenticate the exact captured descriptor bytes during setup;
            # current production pins may name a later real admission.
            # Tests restore ordinary readers and pins before exercising tampering.
            with patch.object(extension, 'TRANCHE_SHA256', extension.digest(path.read_bytes())), patch.object(history, 'HISTORY_SHA256', extension.digest((cls.root / history.DESCRIPTOR).read_bytes())):
                checker.check(cls.report)
            accepted_history = json.loads((cls.root / history.DESCRIPTOR).read_bytes())
            tranche = json.loads(path.read_bytes())
            positions = history.physical_positions(accepted_history, tranche, 61, 72)
            history.interleaving_checkpoint(cls.root, accepted_history, positions)
    cls.fixture_bytes = sum(p.stat().st_size for p in cls.root.rglob('*') if p.is_file())
    print('Sparse fixture', commit, cls.fixture_bytes, 'bytes', file=sys.stderr)


class ExtensionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fixture(cls, extension.HISTORICAL_COMMIT)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def setUp(self):
        self.originals = {}
        # These historical/synthetic fixtures contain no ROOT baseline moves.
        self.empty_baseline = patch.object(history, 'BASELINE_SHA256', None)
        self.empty_baseline.start()
        # This synthetic v1 fixture has no successor descriptor, even after a real admission.
        self.empty_history = patch.object(history, "HISTORY_SHA256", None)
        self.empty_history.start()
        self.checkpoint = patch.object(history, "CHECKPOINT_COMMIT", extension.HISTORICAL_COMMIT)
        self.checkpoint.start()
        self.env = patch.dict(os.environ, {'GIT_DIR': self.gitdir})
        self.env.start()
        self.pin = extension.TRANCHE_SHA256
        extension.TRANCHE_SHA256 = extension.digest((self.root / extension.DESCRIPTOR).read_bytes())
        self.empty_pin = extension.TRANCHE_SHA256
        self.tranche = self.read(extension.DESCRIPTOR)

    def tearDown(self):
        extension.TRANCHE_SHA256 = self.pin
        for path, before in self.originals.items():
            if before is None:
                path.unlink(missing_ok=True)
            else:
                path.write_bytes(before)
        self.env.stop()
        self.checkpoint.stop()
        self.empty_history.stop()
        self.empty_baseline.stop()

    def read(self, name):
        return json.loads((self.root / name).read_bytes())

    def write(self, name, value):
        path = self.root / name
        if path not in self.originals:
            self.originals[path] = path.read_bytes() if path.exists() else None
        path.parent.mkdir(parents=True, exist_ok=True)
        if not isinstance(value, (str, bytes)):
            value = json.dumps(value, indent=2) + '\n'
        path.write_bytes(value.encode() if isinstance(value, str) else value)

    def ref(self, name, value):
        self.write(name, value)
        return {'path': name, 'sha256': extension.digest((self.root / name).read_bytes())}

    def approve_descriptor(self):
        # Only synthetic test fixtures replace this trust pin. Production has no override.
        self.write(extension.DESCRIPTOR, self.tranche)
        extension.TRANCHE_SHA256 = extension.digest((self.root / extension.DESCRIPTOR).read_bytes())

    def valid_addition(self, feature_name='synthetic-extension', run='999999', candidate='a' * 40):
        mapping = self.read(extension.REGISTRIES[0])
        topic = {'id': feature_name, 'order': len(mapping['topics']) + 1, 'title': 'Synthetic only', 'document': 'main',
                 'chapter': f'report/topics/{feature_name}.tex', 'chapter_label': f'ch:{feature_name}',
                 'theory': f'report/topics/theory/{feature_name}.tex',
                 'discussion': f'report/topics/discussion/{feature_name}.tex'}
        f = {'id': f'discopt-{feature_name}', 'solver': 'discopt', 'feature': feature_name,
             'implementation': f'report/features/discopt-{feature_name}.tex',
             'implementation_labels': [f'ch:discopt-{feature_name}'],
             'results': f'report/results/discopt-{feature_name}.tex',
             'provenance': f'report/provenance/discopt-{feature_name}.tex'}
        topic['features'] = [f]
        wrapper = f'\\chapter{{Synthetic fixture only}}\n\\label{{ch:{feature_name}}}\n'
        for k in ('theory', 'implementation', 'results', 'discussion'):
            path = topic[k] if k in topic else f[k]
            wrapper += '\\input{' + path.removeprefix('report/').removesuffix('.tex') + '}\n'
        wrapper += f'\\label{{ch:discopt-{feature_name}}}\n'
        self.write(topic['chapter'], wrapper)
        for k in ('theory', 'discussion', 'implementation', 'results', 'provenance'):
            self.write(topic[k] if k in topic else f[k], 'Synthetic regression fixture; no measured claim.\n')
        src = {'solver': 'discopt', 'feature': f['feature'], 'candidate': candidate,
               'pr': f'https://github.com/sergey-gusev94/discopt-dev/pull/{run}',
               'topic': topic['id'], 'document': 'main', 'topic_label': topic['chapter_label'],
               'implementation_labels': f['implementation_labels']}
        for k in extension.LAYERS:
            src[k] = topic[k] if k in ('chapter', 'theory', 'discussion') else f[k]
            src[k + '_sha256'] = extension.digest((self.root / src[k]).read_bytes())
        fid = f['id'];base = extension.BASELINES['discopt'];opts = {'DISCOPT_' + feature_name.upper().replace('-', '_'): '1'}
        arms = {'base': {'sha': base, 'opts': {}}, 'cand': {'sha': candidate, 'opts': opts}}
        # Minimal synthetic analysis. The accepted DATA gate binds bytes; it does
        # not replay the scientific calculation (analyze_run has its own tests).
        view = {'instances': 1609, 'gained': [], 'lost': [], 'borderline_flips': [], 'sgm_ratio': 1.0}
        affected = {'instances': 0, 'sgm_ratio': None}
        record = {'feature': fid, 'solver': 'discopt', 'candidate': candidate, 'baseline': base,
                  'run': run, 'runs': [run], 'candidate_options': opts,
                  'accepted_recommendation': 'off', 'numerical_default': 'off', 'judgment_override': False,
                  'judgment_reason': 'Synthetic fixture only.', 'merged': False, 'branch_switch_default': 'off',
                  'chapter': topic['chapter'], 'chapter_label': topic['chapter_label'],
                  'display_name': 'SYNTHETIC EXTENSION ONLY', 'full': view, 'affected': affected,
                  'artifacts': f'report/data/{feature_name}/{run}'}
        evidence = {}
        values = {'run.json': {'solver': 'discopt', 'arms': arms, 'set': 'full', 'time_limit': 60, 'shift': 1},
                  'summary.json': {'fixture': 'synthetic'}, 'instances.csv': 'synthetic only\n',
                  'report.md': 'Synthetic only\n', 'results.jsonl': '{"fixture":"synthetic"}\n',
                  'analysis.json': {'solver': 'discopt', 'arms': arms, 'time_limit': 60, 'full': view, 'affected': affected}}
        for name, value in values.items():
            evidence[name] = self.ref(f'report/data/{feature_name}/{run}/' + name, value)
        identity = {k: record[k] for k in ('solver', 'feature', 'candidate', 'baseline', 'run', 'candidate_options')}
        identity['pr'] = src['pr']
        qualification = {k: v for k, v in identity.items() if k != 'run'}
        qualification.update(status='QUALIFIED', default_enabled=False, branch='feat/' + f['feature'], base_ref='main')
        qref = self.ref(f'report/data/{feature_name}/qualification.json', qualification)
        reviews = [self.ref(f'report/data/{feature_name}/review-' + str(n) + '.json',
                           {'reviewer_id': 'synthetic-reviewer-' + str(n), 'model': 'gpt-6.1-sol',
                            'verdict': 'PASS', 'evidence': evidence, 'identity': identity}) for n in (1, 2)]
        fields, rows = extension.ledger_bytes((self.report / 'decisions.csv').read_bytes())
        event = dict.fromkeys(fields, '')
        event.update(date='2099-01-01', solver='discopt', kind='feature', name=f['feature'], pr=src['pr'],
                     commit=record['candidate'], baseline=base, runs=run, outcome='off',
                     chapter=topic['chapter'].removeprefix('report/'), note='SYNTHETIC FIXTURE ONLY')
        receipt = dict(identity, correctness_passed=True, losses_explained=True, schema=1, status='ACCEPTED', merged=False, default_enabled=False,
                       qualification=qref, evidence=evidence, data_reviews=reviews, source_dependencies={})
        for k, value in {'topic_sha256': {k: v for k, v in topic.items() if k != 'features'},
                         'feature_map_sha256': f, 'source_sha256': src,
                         'record_sha256': record, 'ledger_sha256': event}.items():
            receipt[k] = extension.object_hash(value)
        self.receipt_path = f'report/data/{feature_name}/acceptance.json'
        receipt_ref = self.ref(self.receipt_path, receipt)
        record.update(root_receipt=receipt_ref['path'], root_receipt_sha256=receipt_ref['sha256'])
        for name, value, key in ((extension.REGISTRIES[0], topic, 'topics'), (extension.REGISTRIES[1], src, 'features')):
            data = self.read(name);data[key].append(value);data['topic_count'] = len(mapping['topics']) + 1
            data['document_counts']['main'] = {k: v + 1 for k, v in mapping['document_counts']['main'].items()}
            if key == 'topics': data['solver_feature_count'] = mapping['solver_feature_count'] + 1
            self.write(name, data)
        matrix = self.read(extension.REGISTRIES[2]);matrix.append(record);self.write(extension.REGISTRIES[2], matrix)
        stream = io.StringIO(newline='');csv.DictWriter(stream, fields, lineterminator='\n').writerow(event)
        self.write(extension.REGISTRIES[3], (self.report / 'decisions.csv').read_bytes() + stream.getvalue().encode())
        for name, text in [('report/main.tex', f'\\include{{topics/{feature_name}}}\n'),
                           ('report/chapters/measurement-provenance.tex', f'\\input{{provenance/discopt-{feature_name}}}\n')]:
            original = (self.root / name).read_text()
            self.write(name, original.replace('\\appendix', text + '\\appendix') if name.endswith('main.tex') else original + text)
        self.tranche['admissions'].append({'feature': fid, 'acceptance': receipt_ref})
        self.approve_descriptor()

    def reseal_source(self):
        name = extension.REGISTRIES[1];source = self.read(name);src = source['features'][-1]
        for key in extension.LAYERS:
            src[key + '_sha256'] = extension.digest((self.root / src[key]).read_bytes())
        self.write(name, source)
        receipt = self.read(self.receipt_path);receipt['source_sha256'] = extension.object_hash(src)
        ref = self.ref(self.receipt_path, receipt)
        matrix = self.read(extension.REGISTRIES[2]);matrix[-1]['root_receipt_sha256'] = ref['sha256'];self.write(extension.REGISTRIES[2], matrix)
        self.tranche['admissions'][0]['acceptance'] = ref;self.approve_descriptor()

    def test_empty_tranche_preserves_legacy_counts_and_pending_exclusion(self):
        result = checker.check(self.report)['current']
        self.assertEqual(result['documents']['main'], {'topics': 20, 'solver_features': 40, 'current_recommendations': 40, 'on': 13, 'off': 27})
        self.assertEqual(result['new_measured_implementations'], 0)
        self.assertEqual(len(result['pending']), 2)

    def test_authorized_extension_and_latest_explicit_table_selection(self):
        self.valid_addition()
        result = checker.check(self.report)['current']
        self.assertEqual((result['master_performance_records'], result['ledger_rows']), (62, 73))
        self.assertEqual(result['documents']['main']['off'], 28)
        output = self.root / 'impact.tex'
        with patch.object(sys, 'argv', ['decision_impact_table', str(self.report / 'data/campaign-decisions/measured-decisions.json'), '--topic-map', str(self.report / 'data/campaign-execution/topic-map.json'), '--document', 'main', '--out', str(output)]):
            impact.main()
        self.assertEqual(output.read_text().count('SYNTHETIC EXTENSION ONLY'), 1)
        self.assertNotIn('functional-repair', output.read_text())
        self.assertNotIn('jc02', output.read_text())

    def test_duplicate_wrapper_label_even_with_accepted_hash_rejected(self):
        self.valid_addition();name = 'report/topics/synthetic-extension.tex'
        self.write(name, (self.root / name).read_text() + '\\label{ch:synthetic-extension}\n')
        self.reseal_source()
        with self.assertRaisesRegex(AssertionError, 'duplicate labels'): checker.check(self.report)

    def test_old_registry_row_source_and_ledger_tamper_rejected(self):
        for name, mutate in [
            (extension.REGISTRIES[0], lambda x: x['topics'][0].update(title='tampered')),
            (extension.REGISTRIES[1], lambda x: x['features'][0].update(candidate='b' * 40)),
            (extension.REGISTRIES[1], lambda x: x.update(no_merges=1)),
            (extension.REGISTRIES[2], lambda x: x[0].update(merged=0)),
            (extension.REGISTRIES[2], lambda x: x[0].update(accepted_recommendation='on')),
        ]:
            with self.subTest(name=name):
                old = (self.root / name).read_bytes();value = self.read(name);mutate(value);self.write(name, value)
                with self.assertRaisesRegex(ValueError, 'historical'): checker.check(self.report)
                self.write(name, old)
        self.write(extension.REGISTRIES[3], (self.report / 'decisions.csv').read_bytes().replace(b'2026-', b'2025-', 1))
        with self.assertRaisesRegex(ValueError, 'ledger byte prefix'): checker.check(self.report)

    def test_boolean_archive_count_cannot_alias_integer(self):
        name = extension.REGISTRIES[0];value = self.read(name)
        value['document_counts']['heuristics']['topics'] = True;self.write(name, value)
        with self.assertRaisesRegex(ValueError, 'derived registry counts'): checker.check(self.report)

    def test_unauthorized_descriptor_and_unlisted_addition_rejected(self):
        self.valid_addition();extension.TRANCHE_SHA256 = self.empty_pin
        with self.assertRaisesRegex(ValueError, 'unapproved tranche'): checker.check(self.report)
        self.tranche['admissions'] = [];self.approve_descriptor()
        with self.assertRaisesRegex(ValueError, 'membership'): checker.check(self.report)

    def test_duplicate_topic_rejected(self):
        self.valid_addition()
        name = extension.REGISTRIES[0];value = self.read(name);value['topics'][-1]['id'] = value['topics'][0]['id'];self.write(name, value)
        with self.assertRaisesRegex(ValueError, 'duplicate topic'): checker.check(self.report)

    def test_missing_source_rejected(self):
        self.valid_addition();name = extension.REGISTRIES[1];value = self.read(name);value['features'].pop();self.write(name, value)
        with self.assertRaisesRegex(ValueError, 'membership'): checker.check(self.report)

    def test_missing_or_duplicate_includes_rejected(self):
        self.valid_addition();name = 'report/main.tex';original = (self.root / name).read_text()
        for change in (original.replace('\\include{topics/synthetic-extension}', ''), original.replace('\\include{topics/synthetic-extension}', '\\include{topics/synthetic-extension}\n\\include{topics/synthetic-extension}')):
            self.write(name, change)
            with self.assertRaises((AssertionError, ValueError)): checker.check(self.report)
        self.write(name, original)
        name = 'report/chapters/measurement-provenance.tex'
        self.write(name, (self.root / name).read_text().replace('\\input{provenance/discopt-synthetic-extension}', ''))
        with self.assertRaisesRegex(ValueError, 'component include'): checker.check(self.report)

    def test_missing_wrapper_label_even_with_accepted_hash_rejected(self):
        self.valid_addition();name = 'report/topics/synthetic-extension.tex'
        self.write(name, (self.root / name).read_text().replace('\\label{ch:synthetic-extension}', ''))
        self.reseal_source()
        with self.assertRaisesRegex(ValueError, 'missing wrapper topic label'): checker.check(self.report)

    def test_missing_stale_receipt_or_data_rejected(self):
        self.valid_addition()
        self.write(self.receipt_path, {'status': 'ACCEPTED'})
        with self.assertRaisesRegex(ValueError, 'bound input hash'): checker.check(self.report)

    def test_resealed_stale_receipt_identity_rejected(self):
        self.valid_addition();value = self.read(self.receipt_path);value['candidate'] = 'b' * 40
        self.tranche['admissions'][0]['acceptance'] = self.ref(self.receipt_path, value);self.approve_descriptor()
        with self.assertRaisesRegex(ValueError, 'stale accepted'): checker.check(self.report)

    def test_data_byte_tamper_rejected(self):
        self.valid_addition();self.write('report/data/synthetic-extension/999999/results.jsonl', 'changed\n')
        with self.assertRaisesRegex(ValueError, 'bound input hash'): checker.check(self.report)

    def test_pending_cannot_acquire_advice(self):
        self.valid_addition();self.tranche['pending'].append({'topic_id': 'synthetic-extension', 'solvers': {'discopt': 'qualified-unmeasured'}});self.approve_descriptor()
        with self.assertRaisesRegex(ValueError, 'pending topic counted'): checker.check(self.report)

    def test_archive_pdf_immutable(self):
        self.valid_addition();self.write('report/engineering.pdf', b'changed')
        with self.assertRaisesRegex(ValueError, 'immutable archive'): checker.check(self.report)

    def test_wrong_wrapper_owner_even_when_reachable_rejected(self):
        self.valid_addition()
        name = 'report/topics/synthetic-extension.tex';line = '\\input{results/discopt-synthetic-extension}\n'
        self.write(name, (self.root / name).read_text().replace(line, ''))
        name = 'report/main.tex';self.write(name, (self.root / name).read_text().replace('\\appendix', line + '\\appendix'))
        self.reseal_source()
        with self.assertRaisesRegex(ValueError, 'owning wrapper'): checker.check(self.report)

    def test_archive_expanded_input_immutable(self):
        # This appendix is reachable by an archive, even if not in its six registry layers.
        name = 'report/chapters/highs-affected.tex';self.write(name, (self.root / name).read_text() + '\nchanged\n')
        with self.assertRaisesRegex(ValueError, 'immutable archive'): checker.check(self.report)

    def test_transitive_generated_source_exact_binding_and_tamper(self):
        self.valid_addition()
        name = 'report/results/discopt-synthetic-extension.tex'
        self.write(name, (self.root / name).read_text() + '\\input{features/generated/synthetic-dependent}\n')
        child = 'report/features/generated/synthetic-dependent.tex'
        self.write(child, 'Synthetic dependent output, no timing claim.\n')
        self.reseal_source()
        with self.assertRaisesRegex(ValueError, 'transitive source dependency binding'): checker.check(self.report)
        receipt = self.read(self.receipt_path)
        receipt['source_dependencies'] = {child: extension.digest((self.root / child).read_bytes())}
        ref = self.ref(self.receipt_path, receipt)
        matrix = self.read(extension.REGISTRIES[2]);matrix[-1]['root_receipt_sha256'] = ref['sha256'];self.write(extension.REGISTRIES[2], matrix)
        self.tranche['admissions'][0]['acceptance'] = ref;self.approve_descriptor()
        self.assertEqual(checker.check(self.report)['current']['new_measured_implementations'], 1)
        self.write(child, 'Unaccepted changed dependent output.\n')
        with self.assertRaisesRegex(ValueError, 'bound input hash'): checker.check(self.report)

    def test_historical_source_body_tamper_rejected(self):
        value = self.read(extension.REGISTRIES[1]);name = value['features'][0]['theory'];self.write(name, 'changed')
        with self.assertRaises(AssertionError): checker.check(self.report)


if __name__ == '__main__':
    unittest.main()
