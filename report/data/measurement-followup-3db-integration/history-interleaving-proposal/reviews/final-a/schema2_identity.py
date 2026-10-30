"""Compare old and proposed complete checkers on identical exact published files."""
from pathlib import Path
import json
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parents[2]
os.environ['GIT_DIR'] = subprocess.check_output(['git','-C','/home/sgusev/repo/minlp-bench','rev-parse','--absolute-git-dir'],text=True).strip()
sys.path.insert(0, str(BASE/'proposed/report/tools'))
import test_measured_extension as admissions
import source_history as history
class Captured: pass
admissions.fixture(Captured, history.INTERLEAVING_COMMIT)
try:
    outputs = {}
    for version in ('original','proposed'):
        script=BASE/version/'report/tools/check_topic_report.py'
        result=subprocess.run([sys.executable,str(script),'--report',str(Captured.report)],capture_output=True,text=True,check=True)
        outputs[version]=json.loads(result.stdout)
        (BASE/'reviews/final-a'/('schema2-'+version+'.json')).write_text(result.stdout)
    assert outputs['original'] == outputs['proposed']
    print(json.dumps({'old_and_proposed_full_checker_outputs_identical':True,'current':outputs['proposed']['current']},indent=2))
finally:
    Captured.temp.cleanup()
