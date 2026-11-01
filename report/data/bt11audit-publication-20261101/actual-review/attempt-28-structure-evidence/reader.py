import pathlib,json
O=pathlib.Path.cwd(); P=O.parent;B=P/'final-main-build-07';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for f in [B/'artifact.json',B/'source-graph.json',B/'warning-comparison.json',B/'pass-03'/'main.aux',O/'attempt-13-fidelity'/'reader.py',O/'attempt-05-integrity'/'reader.py']:
 print('\nPATH',f,'EXISTS',f.exists())
 if f.exists():
  t=f.read_text();print(t if f.suffix=='.json' and len(t)<6000 else t[:4200])
print('passes',[(x.name,[q.name for q in x.iterdir()]) for x in B.iterdir() if x.is_dir()])
for d in [R/'report/data/source-history',P/'bt11audit-application-01',P/'bt11audit-report-edit-01']:
 print('FILES',d,[x.name for x in d.iterdir()])
for f in O.glob('attempt-13*/reader.py'): print(f.read_text())
