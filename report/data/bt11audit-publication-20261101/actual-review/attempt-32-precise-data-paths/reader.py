import pathlib,json
O=pathlib.Path.cwd();R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');P=O.parent
print('\n'.join((R/'report/tools/source_history.py').read_text().splitlines()[:95]))
s=(R/'report/tools/test_legacy_admission.py').read_text()
for i,l in enumerate(s.splitlines(),1):
 if any(t in l for t in ['matrix','ledger','json','PIN','decisions.csv']):
  if i<190:print(i,l)
print('report config dirs',[x.name for x in R.iterdir() if x.is_file()])
print('parent reader source files', [x.name for x in P.iterdir() if x.is_file() and x.suffix=='.py'])
print('source13 contract document path',[x for x in json.loads((P/'final-main-build-07/source-graph.json').read_text())['paths'] if 'endpoint-contract' in x])
for f in [P/'final-main-build-07/pass-02/retained-input-state.json',P/'final-main-build-07/pass-03/retained-input-state.json']:
 print(f, f.read_text()[:200])
