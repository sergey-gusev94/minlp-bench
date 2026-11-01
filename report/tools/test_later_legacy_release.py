"""Synthetic administrative release tests; no campaign admission or DATA vote."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import measured_extension as ext
import source_history as history


class LaterLegacyReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='later-release-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.record = {'feature': 'scip-test-later', 'solver': 'scip',
                       'candidate': 'a' * 40, 'baseline': 'b' * 40, 'run': '123'}
        self.frozen = [{'feature': 'test-frozen', 'published_head': 'c' * 40}]
        owner = self
        class Origin:
            def json(self, name):
                owner.assertEqual(name, history.LEGACY_RELEASES)
                return owner.frozen
        self.origin = Origin()
        self.publication = {'head': 'a' * 40, 'base': 'b' * 40,
                            'base_ref': 'baseline/corrected-20261031',
                            'merged': False, 'default_OFF': True,
                            'url': 'https://example.test/pr/1', 'SOURCE_reviews': []}
        self.dispatch = {'feature': 'test-later', 'run_id': '123',
                         'HTTP_status': 204, 'gh_returncode': 0, 'resubmissions': 0,
                         'request': {'ref': 'test-runner',
                                     'inputs': {'solver': 'scip', 'candidate': 'a' * 40}}}

    def write(self, name, value):
        raw = (json.dumps(value, indent=2) + '\n').encode()
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return {'path': name, 'sha256': ext.digest(raw)}

    def authority(self, mutate=None):
        data = {'schema': 1, 'releases': [{
            'feature': 'scip-test-later',
            'publication': self.write('report/test-publication.json', self.publication),
            'dispatch': self.write('report/test-dispatch.json', self.dispatch)}]}
        if mutate:
            mutate(data)
        return self.write('report/test-later-authority.json', data)

    def resolve(self, authority):
        with patch.object(history, 'LATER_LEGACY_RELEASES', authority):
            return history.legacy_release(self.root, self.origin, self.record)

    def test_exact_later_release_preserves_original_source_references(self):
        result = self.resolve(self.authority())
        self.assertEqual(result, {'published_head': 'a' * 40, 'run_id': '123',
                                 'PR': self.publication['url'],
                                 'request': self.dispatch['request'], 'SOURCE_reviews': []})

    def test_checkpoint_release_never_uses_later_authority(self):
        self.record['feature'] = 'scip-test-frozen'
        with patch.object(history, 'LATER_LEGACY_RELEASES', {'unavailable': True}):
            self.assertIs(history.legacy_release(self.root, self.origin, self.record), self.frozen[0])

    def test_changed_authority_bytes_require_separate_approval(self):
        ref = self.authority()
        (self.root / ref['path']).write_text('{}')
        with self.assertRaisesRegex(ValueError, 'bound input hash'):
            self.resolve(ref)

    def test_duplicate_or_checkpoint_replacement_is_refused(self):
        for name in ('scip-test-later', 'scip-test-frozen'):
            with self.subTest(name=name):
                ref = self.authority(lambda d: d['releases'].append(dict(d['releases'][0], feature=name)))
                with self.assertRaisesRegex(ValueError, 'duplicate or checkpoint replacement'):
                    self.resolve(ref)

    def test_no_wildcard_release(self):
        ref = self.authority(lambda d: d['releases'][0].update(feature='scip-another-feature'))
        with self.assertRaisesRegex(ValueError, 'legacy exact release'):
            self.resolve(ref)

    def test_source_and_dispatch_must_match_the_measurement(self):
        for target, field, value in [('publication', 'head', 'd' * 40),
                                     ('publication', 'base', 'd' * 40),
                                     ('publication', 'merged', True),
                                     ('dispatch', 'run_id', '456'),
                                     ('dispatch', 'feature', 'another-feature')]:
            with self.subTest(target=target, field=field):
                original = copy.deepcopy(getattr(self, target))
                getattr(self, target)[field] = value
                with self.assertRaisesRegex(ValueError, 'publication/dispatch identity'):
                    self.resolve(self.authority())
                setattr(self, target, original)

    def test_publication_content_is_hash_bound(self):
        ref = self.authority()
        (self.root / 'report/test-publication.json').write_text('{}')
        with self.assertRaisesRegex(ValueError, 'bound input hash'):
            self.resolve(ref)


if __name__ == '__main__':
    unittest.main()
