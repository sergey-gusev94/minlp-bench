import pathlib,re,json
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
s=(R/'report/tools/source_history.py').read_text()
for i,l in enumerate(s.splitlines(),1):
 if any(t in l for t in ['matrix.json','ledger.csv','pin','MATRIX_PATH','LEDGER_PATH','decisions.csv']):print(i,l)
for p in [O/'attempt-05-authenticate/reader.py',O/'attempt-03-tools/stdout.txt',P.parent/'TASK.md']:
 print('DATA',p)
 if p.name=='reader.py':print(p.read_text())
 elif p.name=='stdout.txt':print(p.read_text()[:2500])
 else:
  for l in p.read_text().splitlines():
   if any(t in l for t in ['COMMON','limits','HANDOFF','build','476']):print(l)
print('P parent files',[x.name for x in P.parent.iterdir() if x.is_file()])
