"""Administrative fixtures ONLY. No SOURCE/DATA vote or real admission.

Real 69/82/frozen prefix, actual Boolean release identity, mock administrative
receipts. Only the release's SOURCE hash references are mocked for test bytes.
"""
import copy
import csv
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import check_topic_report as checker
import measured_extension as ext
import source_history as history
import test_measured_extension as admissions


class LegacyAdmissionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='legacy-admin-fixture-')
        cls.root = Path(cls.temp.name)
        cls.report = cls.root / 'report'
        cls.gitdir = os.environ['GIT_DIR']
        with admissions.hydration(cls.root, history.LEGACY_CHECKPOINT_COMMIT, cls.gitdir):
            cls.before_campaign = history.load_history(cls.report)
            old_source = next(s for s in cls.before_campaign['source']['features']
                              if s['solver'] == 'scip' and s['feature'] == 'boolean-lowreach')
            origin = history.Snapshot(cls.root, history.LEGACY_CHECKPOINT_COMMIT)
            old_feature = next(f for t in origin.json(history.v1.REGISTRIES[0])['topics']
                               for f in t['features'] if f['id'] == 'scip-boolean-lowreach')
            history.frozen_legacy_layers(cls.root, old_source, origin,
                                         history.legacy_source_layers(old_source, old_feature))
            prior = cls.before_campaign['current_decisions']['scip-boolean-lowreach']
            ext.bound(cls.root, {'path': prior['root_receipt'], 'sha256': prior['root_receipt_sha256']})
        cls.baseline_pin = history.BASELINE_SHA256
        cls.fixture_prefix = 'report/data/TEST-FIXTURE-legacy/'

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    read = admissions.ExtensionTests.read
    write = admissions.ExtensionTests.write
    ref = admissions.ExtensionTests.ref

    def setUp(self):
        self.originals = {}
        self.pin = history.HISTORY_SHA256
        self.history = self.read(history.DESCRIPTOR)
        self.prior_matrix = self.read(ext.REGISTRIES[2])
        self.prior_ledger = (self.root / ext.REGISTRIES[3]).read_bytes()
        self.prefix = self.fixture_prefix
        self.fid = 'scip-boolean-lowreach'
        self.release = copy.deepcopy(history.Snapshot(self.root, history.LEGACY_CHECKPOINT_COMMIT).json(history.LEGACY_RELEASES)[0])
        self.real_snapshot = history.Snapshot
        owner = self
        class MockRelease:
            def __init__(self, root, commit): self.real = owner.real_snapshot(root, commit)
            def __call__(self, name): return self.real(name)
            def json(self, name):
                if name == history.LEGACY_RELEASES:
                    return [owner.release] + self.real.json(name)[1:]
                return self.real.json(name)
        self.mock_release = patch.object(history, 'Snapshot', MockRelease)
        self.mock_release.start()

    def tearDown(self):
        history.HISTORY_SHA256 = self.pin
        history.BASELINE_SHA256 = self.baseline_pin
        self.mock_release.stop()
        for path, before in self.originals.items():
            if before is None: path.unlink(missing_ok=True)
            else: path.write_bytes(before)

    def approve(self):
        self.write(history.DESCRIPTOR, self.history)
        history.HISTORY_SHA256 = ext.digest((self.root / history.DESCRIPTOR).read_bytes())

    def valid(self, advice='off', accuracy=True):
        topic = next(t for t in self.read(ext.REGISTRIES[0])['topics'] if t['id'] == 'boolean-exact')
        feature = topic['features'][1]
        old = next(s for s in self.read(ext.REGISTRIES[1])['features'] if s['solver'] + '-' + s['feature'] == self.fid)
        source_keys = ('solver', 'feature', 'pr', 'topic', 'document', 'topic_label', 'implementation_labels',
                       *ext.LAYERS, *(k + '_sha256' for k in ext.LAYERS))
        self.src = dict({k: old[k] for k in source_keys}, candidate=self.release['published_head'])
        prior = next(r for r in reversed(self.prior_matrix) if r['feature'] == self.fid)
        self.freeze_ref = self.read(history.BASELINE_DESCRIPTOR)['events'][-1]['receipt']
        self.freeze = self.read(self.freeze_ref['path'])
        self.own = self.read(self.freeze['evidence']['own-base.json']['path'])
        view = {'instances': 1609, 'sgm_ratio': 1.0, 'gained': [], 'lost': [], 'borderline_flips': []}
        self.record = dict(feature=self.fid, solver='scip', candidate=self.release['published_head'],
                           baseline=self.freeze['commit'], run=self.release['run_id'], runs=[self.release['run_id']],
                           candidate_options=prior['candidate_options'], artifacts=self.prefix + self.release['run_id'],
                           full=view, affected={'instances': 55, 'sgm_ratio': 1.0},
                           accepted_recommendation=advice, numerical_default='off', judgment_override=advice != 'off',
                           judgment_reason='TEST FIXTURE ONLY: explicit judgment separate from accuracy',
                           merged=False, branch_switch_default='off', chapter=topic['chapter'], chapter_label=topic['chapter_label'],
                           display_name='TEST FIXTURE ONLY Boolean', affected_aggregate_meaningful=True)
        self.identity = {k: self.record[k] for k in ('solver', 'feature', 'candidate', 'baseline', 'run', 'candidate_options')}
        self.identity['pr'] = self.src['pr']
        source_identity = {k: v for k, v in self.identity.items() if k != 'run'}
        self.run = dict(self.freeze['profile'], arms={'base': {'sha': self.record['baseline'], 'opts': {}},
                            'cand': {'sha': self.record['candidate'], 'opts': self.record['candidate_options']}},
                        base_reused_from={'run': self.own['run_directory'], 'measured': self.own['measured']},
                        fixture_only=True)
        self.evidence = {}
        for name in ('run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl', 'analysis.json'):
            value = self.run if name == 'run.json' else dict(solver='scip', arms=self.run['arms'], time_limit=60,
                        full=view, affected=self.record['affected'], fixture_only=True) if name == 'analysis.json' else 'TEST FIXTURE ONLY\n'
            self.evidence[name] = self.ref(self.record['artifacts'] + '/' + name, value)
        workflow = dict(id=int(self.record['run']), status='completed', conclusion='success', event='workflow_dispatch',
                        head_sha=self.freeze['profile']['bench_commit'], head_branch=self.release['request']['ref'],
                        run_started_at='2026-11-01T00:00:00Z', updated_at='2026-11-01T01:00:00Z', fixture_only=True)
        cohort = self.ref(self.prefix + 'cohort.txt', 'TEST FIXTURE ONLY original cohort binding\n')
        self.context = dict(freeze=self.freeze_ref, workflow=self.ref(self.prefix + 'workflow.json', workflow), cohort=cohort,
                            base_match=self.ref(self.prefix + 'base-match.json', dict(identity=self.identity, evidence=self.evidence,
                                own_base=self.freeze['evidence']['own-base.json'], canonical_BASE={k:self.own['canonical_BASE'][k]
                                for k in ('BASE_canonical_raw_sha256','BASE_reference_CSV_sha256')})),
                            noise=self.ref(self.prefix + 'noise.json', dict(identity=self.identity, evidence=self.evidence,
                                self_noise=self.freeze['evidence']['self-noise.json'], cohort=cohort)))
        sources, data = [], []
        self.release['SOURCE_reviews'] = []
        for i in (1, 2):
            original = self.ref(self.prefix + f'original-SOURCE-{i}.txt', f'TEST FIXTURE ONLY SOURCE {i}\n')
            self.release['SOURCE_reviews'].append(original)
            sources.append(self.ref(self.prefix + f'SOURCE-{i}.json', dict(reviewer_id=f'fixture-source-{i}',
                           complete=True, scope='complete-candidate-SOURCE', verdict='PASS', identity=source_identity,
                           cohort=cohort, original=original)))
            original = self.ref(self.prefix + f'original-DATA-{i}.txt', f'TEST FIXTURE ONLY DATA {i}\n')
            data.append(self.ref(self.prefix + f'DATA-{i}.json', dict(reviewer_id=f'fixture-data-{i}', model='gpt-6.1-sol',
                        verdict='PASS', complete=True, scope='complete-new-run-DATA', identity=self.identity,
                        evidence=self.evidence, measurement_context=self.context, original=original, completed_UTC='2026-11-01T01:30:00Z')))
        qualification = self.ref(self.prefix + 'qualification.json', dict(source_identity, status='QUALIFIED', default_enabled=False,
                        branch='feat/boolean-lowreach', base_ref='baseline/corrected-20261031', cohort=cohort))
        self.row = dict(date='2026-11-01', solver='scip', kind='feature', name='boolean-lowreach', pr=self.src['pr'],
                        commit=self.record['candidate'], baseline=self.record['baseline'], runs=self.record['run'],
                        outcome=advice, chapter=topic['chapter'].removeprefix('report/'), note='TEST FIXTURE ONLY; NOT DATA')
        self.receipt = dict(self.identity, schema=1, status='ACCEPTED', merged=False, default_enabled=False,
                            correctness_passed=True, losses_explained=True, qualification=qualification, evidence=self.evidence,
                            data_reviews=data, source_reviews=sources, measurement_context=self.context,
                            accepted_UTC='2026-11-01T02:00:00Z', predecessor={'path':prior['root_receipt'], 'sha256':prior['root_receipt_sha256']},
                            revision_kind='source', topic_sha256=ext.object_hash(topic), feature_map_sha256=ext.object_hash(feature),
                            source_sha256=ext.object_hash(self.src), ledger_sha256=ext.object_hash(self.row), record_sha256=ext.object_hash(self.record))
        self.authority = dict(status='ROOT_ACCEPTS_NEW_RUN_ACCURACY_AND_JUDGMENT', accuracy_accepted=accuracy,
                              **{k:self.receipt[k] for k in ('measurement_context','evidence','source_reviews','data_reviews','record_sha256','accepted_UTC')},
                              identity=self.identity, fixture_only=True)
        self.chain = dict(feature=self.fid, origin_commit=history.LEGACY_CHECKPOINT_COMMIT, events=[], current=None)
        self.entry = dict(acceptance={}, source=self.ref(self.prefix+'source.json',self.src), kind='source', snapshot_commit=None)
        self.chain['events'] = [self.entry]
        self.history['chains'].append(self.chain)
        self.position = dict(kind='successor', acceptance={}, matrix_index=69, ledger_index=82)
        self.history['positions'].append(self.position)
        self.seal()

    def seal(self):
        self.receipt['root_authority'] = self.ref(self.prefix + 'ROOT.json', self.authority)
        ref = self.ref(self.prefix + 'acceptance.json', self.receipt)
        self.entry['acceptance'] = self.chain['current'] = self.position['acceptance'] = ref
        self.record.update(root_receipt=ref['path'], root_receipt_sha256=ref['sha256'])
        self.write(ext.REGISTRIES[2], self.prior_matrix + [self.record])
        fields, _ = ext.ledger_bytes(self.prior_ledger)
        out = io.StringIO(newline='');csv.DictWriter(out,fields,lineterminator='\n').writerow(self.row)
        self.write(ext.REGISTRIES[3], self.prior_ledger + out.getvalue().encode())
        self.approve()

    def change_bound(self, field, mutate, group='measurement_context'):
        refs = self.receipt[group] if group else self.receipt
        ref = refs[field];value = self.read(ref['path']);mutate(value);refs[field] = self.ref(ref['path'], value)
        self.seal()

    def load(self): return history.load_history(self.report)

    def test_current_real_prefix_and_frozen_projection_unchanged(self):
        self.assertEqual({k:v for k,v in self.load().items() if k not in ('first_graphs','revision_graphs')},
                         {k:v for k,v in self.before_campaign.items() if k not in ('first_graphs','revision_graphs')})
        c=self.load()
        self.assertEqual((len(c['matrix']),len(c['ledger']),len(c['current_sources']),c['baseline_events']),(69,82,51,2))
        self.assertTrue(c['baseline_context']['scip']['frozen'])

    def test_valid_first_old_feature_preserves_all_original_views(self):
        before=self.load();self.valid();after=self.load()
        self.assertEqual(after['matrix'][:69],before['matrix'])
        self.assertEqual(after['ledger'][:82],before['ledger'])
        for key in ('source','mapping','historical','baseline_context','accepted_receipts'):
            self.assertEqual(after[key],before[key],key)
        self.assertEqual(len(after['current_sources']),51)
        self.assertEqual(after['current_sources'][self.fid],self.src)
        self.assertEqual(after['current_decisions'][self.fid]['accepted_recommendation'],'off')
        self.assertEqual((after['extension_measurements'],after['successor_events']),(9,2))
        self.assertEqual(len(after['matrix']),70)

    def test_outcome_off_does_not_substitute_for_accuracy_acceptance(self):
        self.valid(accuracy=False)
        with self.assertRaisesRegex(ValueError,'explicit ROOT authority'):self.load()

    def test_missing_each_bound_context_artifact_rejected(self):
        self.valid()
        refs=list(self.context.values())+list(self.evidence.values())+[self.receipt['qualification'],self.receipt['root_authority'],
            self.freeze['evidence']['own-base.json'],self.freeze['evidence']['self-noise.json'],*self.receipt['source_reviews'],*self.receipt['data_reviews']]
        for ref in refs:
            p=self.root/ref['path'];b=p.read_bytes();p.unlink()
            with self.subTest(path=ref['path']),self.assertRaises(FileNotFoundError): self.load()
            p.write_bytes(b)

    def test_stale_own_base_noise_and_cohort_rejected(self):
        self.valid()
        for role, mutate, message in [('base_match',lambda x:x['canonical_BASE'].update(BASE_canonical_raw_sha256='0'*64),'own BASE match'),
                 ('noise',lambda x:x.update(cohort={'path':'report/wrong.txt','sha256':'0'*64}),'cohort noise'),
                 ('base_match',lambda x:x['identity'].update(candidate='a'*40),'own BASE match')]:
            original=self.read(self.context[role]['path'])
            self.change_bound(role,mutate)
            with self.subTest(role=role),self.assertRaisesRegex(ValueError,message):self.load()
            self.context[role]=self.ref(self.context[role]['path'],original);self.seal()

    def test_wrong_runner_profile_or_before_freeze_UTC_rejected(self):
        self.valid()
        for key,value,message in [('head_sha','a'*40,'runner identity'),('id',123,'runner identity'),
                                  ('run_started_at','2026-10-31T20:00:00Z','UTC order'),('conclusion','failure','runner identity')]:
            old=self.read(self.context['workflow']['path']);self.change_bound('workflow',lambda x:x.update({key:value}))
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,message):self.load()
            self.context['workflow']=self.ref(self.context['workflow']['path'],old);self.seal()
        self.change_bound('run.json',lambda x:x.update(workers=12),group='evidence')
        with self.assertRaisesRegex(ValueError,'stale DATA review|profile/options'):self.load()

    def test_inherited_DATA_and_SOURCE_votes_or_missing_pass_rejected(self):
        self.valid()
        for group in ('data_reviews','source_reviews'):
            original=copy.deepcopy(self.receipt[group])
            for change in ('missing','stale','incomplete','duplicate'):
                refs=copy.deepcopy(original)
                if change=='missing':refs=refs[:1]
                elif change=='duplicate':refs=[refs[0]]*2
                else:
                    v=self.read(refs[1]['path']);v['identity']=dict(v['identity'],candidate='a'*40) if change=='stale' else v['identity']
                    if change=='incomplete':v['complete']=False
                    refs[1]=self.ref(self.prefix+group+change+'.json',v)
                self.receipt[group]=refs;self.seal()
                with self.subTest(group=group,change=change),self.assertRaises(ValueError):self.load()
            self.receipt[group]=original;self.seal()

    def test_legacy_rewrites_duplicate_positions_and_unapproved_pin_rejected(self):
        self.valid();pin=history.HISTORY_SHA256;history.HISTORY_SHA256='0'*64
        with self.assertRaisesRegex(ValueError,'unapproved successor'):self.load()
        history.HISTORY_SHA256=pin
        self.position['ledger_index']=81;self.approve()
        with self.assertRaisesRegex(ValueError,'physical event order'):self.load()
        self.position['ledger_index']=82;self.approve()
        for name in ext.REGISTRIES:
            b=(self.root/name).read_bytes()
            if name==ext.REGISTRIES[2]:
                v=json.loads(b);v[68]['judgment_reason']='FORGED';self.write(name,v)
            elif name==ext.REGISTRIES[3]:
                offset=len(self.prior_ledger)-2;self.write(name,b[:offset]+b'X'+b[offset+1:])
            else:self.write(name,b+b' ')
            with self.subTest(name=name),self.assertRaises((ValueError,AssertionError)):self.load()
            self.write(name,b)

    def rebind_evidence(self):
        for role in ('base_match','noise'):
            ref=self.context[role];v=self.read(ref['path']);v['evidence']=self.evidence
            self.context[role]=self.ref(ref['path'],v)
        for i,ref in enumerate(self.receipt['data_reviews']):
            v=self.read(ref['path']);v.update(evidence=self.evidence,measurement_context=self.context)
            self.receipt['data_reviews'][i]=self.ref(ref['path'],v)
        self.authority.update(evidence=self.evidence,measurement_context=self.context,data_reviews=self.receipt['data_reviews'])
        self.seal()

    def test_rebound_DATA_still_rejects_profile_and_stale_BASE(self):
        self.valid()
        original=copy.deepcopy(self.run)
        for change,message in [(lambda x:x.update(workers=12),'profile/options'),
                               (lambda x:x['base_reused_from'].update(measured='STALE'),'own BASE origin')]:
            value=copy.deepcopy(original);change(value)
            self.evidence['run.json']=self.ref(self.evidence['run.json']['path'],value);self.rebind_evidence()
            with self.subTest(message=message),self.assertRaisesRegex(ValueError,message):self.load()

    def test_old_DATA_chronology_and_unknown_source_original_rejected(self):
        self.valid()
        self.change_bound('qualification',lambda q:q.update(cohort={'path':'report/wrong.txt','sha256':'0'*64}),group=None)
        with self.assertRaisesRegex(ValueError,'source qualification'):self.load()
        q=self.read(self.receipt['qualification']['path']);q['cohort']=self.context['cohort']
        self.receipt['qualification']=self.ref(self.receipt['qualification']['path'],q);self.seal()
        ref=self.receipt['data_reviews'][1];v=self.read(ref['path']);v['completed_UTC']='2026-10-28T00:00:00Z'
        self.receipt['data_reviews'][1]=self.ref(ref['path'],v);self.seal()
        with self.assertRaisesRegex(ValueError,'new DATA chronology'):self.load()
        v['completed_UTC']='2026-11-01T01:30:00Z';self.receipt['data_reviews'][1]=self.ref(ref['path'],v);self.seal()
        ref=self.receipt['source_reviews'][1];v=self.read(ref['path'])
        v['original']=self.ref(self.prefix+'inherited-SOURCE.txt','TEST FIXTURE inherited old SOURCE vote')
        self.receipt['source_reviews'][1]=self.ref(ref['path'],v);self.seal()
        with self.assertRaisesRegex(ValueError,'exact SOURCE reviews'):self.load()

    def test_legacy_source_and_transitive_inputs_stay_frozen(self):
        self.valid()
        name=self.src['theory'];old=(self.root/name).read_bytes();self.write(name,old+b'FORGED')
        with self.assertRaisesRegex(ValueError,'frozen source layer'):self.load()
        self.write(name,old)
        # The same topic's other solver implementation is transitive to this
        # wrapper and may not be silently changed by the legacy event.
        name='report/features/discopt-boolean-exact.tex';old=(self.root/name).read_bytes();self.write(name,old+b'FORGED')
        with self.assertRaisesRegex(ValueError,'frozen transitive source'):self.load()

    def test_wrong_release_source_freeze_or_predecessor_rejected(self):
        self.valid()
        for field,value,message in [('candidate','a'*40,'exact release'),('run','123456','exact release'),
                                    ('predecessor',{'path':'report/wrong.json','sha256':'0'*64},'predecessor')]:
            target=self.receipt if field=='predecessor' else self.record;old=target[field];target[field]=value;self.seal()
            with self.subTest(field=field),self.assertRaisesRegex(ValueError,message):self.load()
            target[field]=old;self.seal()
        self.context['freeze']=self.read(history.BASELINE_DESCRIPTOR)['events'][0]['receipt'];self.seal()
        with self.assertRaisesRegex(ValueError,'prior actual freeze'):self.load()


if __name__=='__main__':unittest.main()
