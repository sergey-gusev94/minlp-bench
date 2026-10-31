"""Read-only authority and backwards-output checks for whole review B."""
from pathlib import Path
import ast
import hashlib
import json
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
PUBLISHED = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
REPO = '/home/sgusev/repo/minlp-bench'
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', REPO, 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(BASE / 'proposed/report/tools'))
import measured_extension as ext
import check_topic_report as checker
import source_history as history
import test_measured_extension as fixtures

sha=lambda b:hashlib.sha256(b).hexdigest()
verified={}
for p in sorted((BASE / 'original').rglob('*')):
    if not p.is_file():continue
    name=p.relative_to(BASE/'original').as_posix()
    if name in ('root-release.json','source-history-task.txt'):continue
    original=subprocess.check_output(['git','--git-dir',os.environ['GIT_DIR'],'show',PUBLISHED+':'+name])
    assert p.read_bytes()==original,name
    verified[name]=sha(original)
release=json.loads((BASE/'original/root-release.json').read_bytes())
for name,expected in [('report/main.pdf',release['actual_report_PDF']['sha256']),
 ('report/data/next-theory-im02-integration/root-integration.json',release['actual_report_gate']['sha256']),
 ('report/data/next-theory-im02-integration/publication-inputs.json',release['actual_report_inputs']['sha256'])]:
    original=subprocess.check_output(['git','--git-dir',os.environ['GIT_DIR'],'show',PUBLISHED+':'+name]);assert sha(original)==expected
    verified[name]=expected
for r in release['actual_report_gate']['two_fresh_whole_actual_reviews']:
    for kind in ('receipt','review'):
        ref=r[kind];original=subprocess.check_output(['git','--git-dir',os.environ['GIT_DIR'],'show',PUBLISHED+':'+ref['path']]);assert sha(original)==ref['sha256']
        verified[ref['path']]=ref['sha256']
methods={}
for name in ('test_measured_extension.py','test_source_history.py','test_decision_impact_table.py'):
    def methods_in(tree):return {f.name:ast.dump(f) for f in ast.walk(tree) if isinstance(f,ast.FunctionDef) and f.name.startswith('test_')}
    a=methods_in(ast.parse((BASE/'original/report/tools'/name).read_text()));b=methods_in(ast.parse((BASE/'proposed/report/tools'/name).read_text()))
    assert a==b,name
    methods[name]=len(a)
class Captured: pass
fixtures.fixture(Captured,PUBLISHED)
try:
    current=checker.check(Captured.report)
    result=subprocess.run([sys.executable,str(BASE/'original/report/tools/check_topic_report.py'),'--report',str(Captured.report)],capture_output=True,text=True,check=True)
    original=json.loads(result.stdout)
    assert current==original,'schema2 old/new full output mismatch'
    output={'published_commit':PUBLISHED,'exact_git_preimages_verified':verified,'unchanged_existing_test_method_counts':methods,
            'original_published_schema2_vs_proposed_schema2_full_output_identical':True,
            'current_counts':current['current'],'schema2_original':original}
    (OUT/'independent-checks.json').write_text(json.dumps(output,indent=2)+'\n')
finally:Captured.temp.cleanup()
print('PASS exact Git preimages, release bindings, unchanged test methods, old/new schema2 full checker output')
