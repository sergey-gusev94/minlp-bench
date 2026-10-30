"""Read-only custody, unchanged-contract and caller audit for the final review."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess

BASE = Path(__file__).resolve().parents[2]
REPO = Path('/home/sgusev/repo/minlp-bench')
COMMIT='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
def sha(data): return hashlib.sha256(data).hexdigest()
def git(name): return subprocess.check_output(['git','-C',str(REPO),'show',COMMIT+':'+name])
manifest=json.loads((BASE/'payload-manifest.json').read_bytes())
freeze=json.loads((BASE/'freeze.json').read_bytes())
assert sha((BASE/'freeze.json').read_bytes())=='58e6e5cb59cec2bd97a4745bc13495ce9285cb2dedd115a910cffdb0368e1d5b'
assert sha((BASE/'payload-manifest.json').read_bytes())==freeze['manifest_sha256']
for name, expected in manifest['files'].items(): assert sha((BASE/name).read_bytes())==expected,name
preimages=json.loads((BASE/'preimages.json').read_bytes())['files']
for name, refs in preimages.items():
    if refs['before_sha256'] is not None:
        assert sha(git(name))==refs['before_sha256']==sha((BASE/'original'/name).read_bytes()),name
    else:
        assert subprocess.run(['git','-C',str(REPO),'cat-file','-e',COMMIT+':'+name],capture_output=True).returncode!=0
    assert sha((BASE/'proposed'/name).read_bytes())==refs['after_sha256']
def definitions(name, where):
    return {n.name:ast.dump(n) for n in ast.walk(ast.parse((BASE/where/'report/tools'/name).read_text())) if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
unchanged_tests={}
for name in ('test_measured_extension.py','test_source_history.py','test_decision_impact_table.py'):
    old,new=definitions(name,'original'),definitions(name,'proposed')
    methods=[n for n in old if n.startswith('test_')]
    assert all(old[n]==new[n] for n in methods)
    unchanged_tests[name]=len(methods)
unchanged_contracts={}
for name, methods in {'measured_extension.py':['validate_admission','source_dependencies','check_graphs','check_topic_graph','path_in','bound','bound_bytes','check_append'], 'source_history.py':['Snapshot','checkpoint']}.items():
    old,new=definitions(name,'original'),definitions(name,'proposed')
    assert all(old[n]==new[n] for n in methods)
    unchanged_contracts[name]=methods
for name in ('check_topic_report.py','decision_impact_table.py','test_source_history.py','test_decision_impact_table.py'):
    assert git('report/tools/'+name)==(BASE/'original/report/tools'/name).read_bytes()==(BASE/'proposed/report/tools'/name).read_bytes()
authority=json.loads((BASE/'authority-binding.json').read_bytes())
for name, ref in authority['read_only_verified_objects'].items(): assert sha(git(name))==ref['sha256'],name
for file in ('root-release.json','source-history-task.txt'):
    path=Path('/home/sgusev/work/minlp-theory-speed-20261030/next-launch-after-followup')/file
    assert path.read_bytes()==(BASE/'original'/file).read_bytes()
raw_tranche=git('report/data/measured-topic-extension/tranche.json')
raw_history=git('report/data/source-history/revisions.json')
assert sha(raw_tranche)=='c47c524cb7c7ebbd15bd0d236bc5fda63843e1e09a489d47340df9d908db589b'
assert sha(raw_history)=='35e44f134171965994627392e6c17d0a1b5f36b927d64aa519d939558c3f0298'
assert "HISTORY_SHA256 = '"+sha(raw_history)+"'" in (BASE/'proposed/report/tools/source_history.py').read_text()
assert "TRANCHE_SHA256 = '"+sha(raw_tranche)+"'" in (BASE/'proposed/report/tools/measured_extension.py').read_text()
status=subprocess.check_output(['git','-C',str(REPO),'status','--porcelain'],text=True);assert not status
callers=subprocess.check_output(['git','-C',str(REPO),'grep','-n','-E','load_first_admissions|load_campaign|current_sources|current_decisions|extension_measurements',COMMIT,'--','*.py',':!report/data/**'],text=True)
(BASE/'reviews/final-a/callers.txt').write_text(callers)
result={'freeze_sha256':sha((BASE/'freeze.json').read_bytes()),'manifest_sha256':freeze['manifest_sha256'],'payload_files_verified':len(manifest['files']),'unchanged_test_bodies':unchanged_tests,'unchanged_contracts':unchanged_contracts,'exact_preimages_verified':list(preimages),'authority_objects_verified':authority['read_only_verified_objects'],'production_pins_unchanged':True,'shared_repository_clean':True,'source_hashes':{p.relative_to(BASE).as_posix():sha(p.read_bytes()) for p in sorted((BASE/'proposed/report/tools').glob('*.py'))},'whole_review_scope':True}
(BASE/'reviews/final-a/audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'PASS':True,'payload_files':len(manifest['files']),'old_test_bodies':unchanged_tests}))
