"""Additional final-review checks on disposable visibly synthetic fixtures."""
import os
from pathlib import Path
import subprocess
import sys
import unittest

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / 'fixture/report/tools'))
import check_topic_report as checker
import measured_extension as ext
from test_source_history import SourceHistoryTests

class ExtraChecks(SourceHistoryTests):
    def test_missing_gpt_review_rejected(self):
        self.successor()
        receipt = self.read(self.chain['current']['path'])
        refs = []
        for ref in receipt['data_reviews']:
            review = self.read(ref['path']);review['model'] = 'synthetic-other-model'
            refs.append(self.ref(ref['path'], review))
        self.reseal_receipt(lambda r: r.update(data_reviews=refs))
        with self.assertRaisesRegex(ValueError, 'two independent DATA reviews'):
            checker.check(self.report)

    def test_frozen_intermediate_ledger_prefix_tamper_rejected(self):
        self.successor();self.capture('e' * 40);self.successor()
        key = ext.REGISTRIES[3]
        self.snapshots['e' * 40][key] = self.snapshots['e' * 40][key].replace(b'SYNTHETIC successor 2', b'ALTERED intermediate event')
        with self.assertRaisesRegex(ValueError, 'snapshot ledger prefix'):
            checker.check(self.report)

if __name__ == '__main__':
    suite = unittest.TestSuite(ExtraChecks(name) for name in (
        'test_missing_gpt_review_rejected',
        'test_frozen_intermediate_ledger_prefix_tamper_rejected'))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(not result.wasSuccessful())
