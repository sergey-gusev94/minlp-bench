"""Independent exact-source, schema 2 output and application-scope audit."""
from pathlib import Path
import ast
import hashlib
import json
import os
import subprocess
import sys

B = Path(__file__).resolve().parents[2]
REPO = Path('/home/sgusev/repo/minlp-bench')
COMMIT = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
OUT = Path(__file__).parent
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(B / 'proposed/report/tools'))
import source_history as history
import test_measured_extension as admission_tests

def digest(data): return hashlib.sha256(data).hexdigest()
def functions(path):
    return {n.name: ast.dump(n) for n in ast.walk(ast.parse(path.read_text())) if isinstance(n, ast.FunctionDef)}

original_sources = {}
for path in sorted((B / 'original/report/tools').iterdir()):
    if not path.is_file(): continue
    name = path.relative_to(B / 'original').as_posix()
    raw = subprocess.check_output(['git', '-C', str(REPO), 'show', COMMIT + ':' + name])
    assert raw == path.read_bytes(), name
    original_sources[name] = digest(raw)
unchanged_tests = {}
for name in ('test_measured_extension.py', 'test_source_history.py', 'test_decision_impact_table.py'):
    old = functions(B / 'original/report/tools' / name)
    new = functions(B / 'proposed/report/tools' / name)
    old_tests = {k:v for k,v in old.items() if k.startswith('test_')}
    assert old_tests == {k:v for k,v in new.items() if k.startswith('test_')}
    unchanged_tests[name] = len(old_tests)
old, new = functions(B / 'original/report/tools/measured_extension.py'), functions(B / 'proposed/report/tools/measured_extension.py')
for name in ('validate_admission', 'source_dependencies', 'check_graphs', 'check_topic_graph'):
    assert old[name] == new[name], name
old, new = functions(B / 'original/report/tools/source_history.py'), functions(B / 'proposed/report/tools/source_history.py')
for name in ('checkpoint', '__init__', '__call__', 'json'):
    assert old[name] == new[name], name
for name in ('check_topic_report.py', 'decision_impact_table.py'):
    assert (B / 'original/report/tools' / name).read_bytes() == (B / 'proposed/report/tools' / name).read_bytes()

class Captured: pass
admission_tests.fixture(Captured, COMMIT)
try:
    results = {}
    for variant in ('original', 'proposed'):
        result = subprocess.run([sys.executable, str(B / variant / 'report/tools/check_topic_report.py'), '--report', str(Captured.report)], capture_output=True, text=True, check=True)
        results[variant] = json.loads(result.stdout)
    assert results['original'] == results['proposed']
    current = results['proposed']['current']
    assert current['documents']['main'] == {'topics':22,'solver_features':43,'current_recommendations':43,'on':13,'off':30}
    assert (current['master_performance_records'], current['ledger_rows'], current['extension_measurements'], current['successor_events']) == (65,76,4,1)
finally: Captured.temp.cleanup()

release = json.loads((B / 'original/root-release.json').read_bytes())
for name, expected in (
    ('report/data/next-theory-im02-integration/root-integration.json', release['actual_report_gate']['sha256']),
    ('report/data/next-theory-im02-integration/publication-inputs.json', release['actual_report_inputs']['sha256']),
):
    assert digest(subprocess.check_output(['git', '-C', str(REPO), 'show', COMMIT + ':' + name])) == expected
assert history.HISTORY_SHA256 == release['pins']['source_history']
assert admission_tests.extension.TRANCHE_SHA256 == release['pins']['tranche']
assert subprocess.check_output(['git', '-C', str(REPO), 'status', '--porcelain'], text=True) == ''

output = {'original_tools_match_exact_published_git': original_sources,
          'unchanged_original_test_bodies': unchanged_tests,
          'admission_and_graph_validator_ASTs_unchanged': True,
          'immutable_Snapshot_and_R1_checkpoint_ASTs_unchanged': True,
          'canonical_callers_byte_identical': True,
          'schema2_original_vs_proposed_full_output_identical': True,
          'accepted_current': current,
          'production_descriptor_pins_unchanged': True,
          'shared_repository_clean': True}
(OUT / 'independent-checks.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output, indent=2))
