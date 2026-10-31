"""Focused evidence-runner regressions; no native solver or feature qualification."""
import hashlib, importlib.util, json, subprocess, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('qualification', P/'qualify.py')
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
class RunnerTest(unittest.TestCase):
    def exercise(self, result):
        with tempfile.TemporaryDirectory(dir=P) as tmp:
            out=Path(tmp)
            with patch.object(q,'P',out), patch.object(q,'receipts',[]), patch.object(q.subprocess,'run') as run:
                if isinstance(result,Exception):run.side_effect=result
                else:run.return_value=result
                caught=None
                try:q.run(['local-probe'],'case',timeout=7,cwd=out)
                except (subprocess.TimeoutExpired,RuntimeError) as e:caught=e
                receipt=json.loads((out/'commands.json').read_text())[0]
                payload=(out/receipt['log']).read_bytes()
                self.assertEqual(receipt['log_sha256'],hashlib.sha256(payload).hexdigest())
                return receipt,payload,caught
    def test_timeout_retains_partial_output_and_receipt(self):
        r,p,e=self.exercise(subprocess.TimeoutExpired(['local-probe'],7,output=b'partial native stdout\n'))
        self.assertIsInstance(e,subprocess.TimeoutExpired)
        self.assertEqual(p,b'partial native stdout\n')
        self.assertEqual(r['outcome'],'EXTERNAL_TIMEOUT')
        self.assertIsNone(r['exit_code'])
        self.assertEqual(r['timeout_s'],7)
    def test_nonzero_exit_retains_output_before_raising(self):
        r,p,e=self.exercise(subprocess.CompletedProcess(['local-probe'],3,b'failure detail\n'))
        self.assertIsInstance(e,RuntimeError)
        self.assertEqual(r['exit_code'],3)
        self.assertEqual(p,b'failure detail\n')
    def test_success_retains_command_and_output(self):
        r,p,e=self.exercise(subprocess.CompletedProcess(['local-probe'],0,b'success\n'))
        self.assertIsNone(e)
        self.assertEqual(r['argv'],['local-probe'])
        self.assertEqual(r['exit_code'],0)
        self.assertEqual(p,b'success\n')
if __name__=='__main__':unittest.main(verbosity=2)
