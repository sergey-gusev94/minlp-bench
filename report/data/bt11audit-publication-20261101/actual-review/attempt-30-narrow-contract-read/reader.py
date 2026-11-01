import pathlib,json,re
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=P/'final-main-build-07'
for p in [R/'report/main.tex',R/'report/data/source-history/revisions.json',R/'report/data/source-history/baseline-events.json',P/'bt11audit-owned-with-build.json',P/'bt11audit-actual-review-subject-01.json']:
 j=json.loads(p.read_text()) if p.suffix=='.json' else None
 print(p,('DICT '+str(list(j))) if isinstance(j,dict) else ('LIST '+str(len(j))) if j is not None else '')
 if p.name in ['revisions.json','baseline-events.json']:print(p.read_text()[:3500])
 if p.name=='main.tex': print(p.read_text()[:2800])
 if p.name=='bt11audit-owned-with-build.json': print(str(j)[-4500:])
for f in [O/'graph-build-contracts.json',O/'navigation-forms-19.json']:
 j=json.loads(f.read_text());print(f.name,list(j))
 if 'build_passes' in j:
  for x in j['build_passes']:print(x['pass'],'warnings',x['warning_lines'][-30:],'overfull',len(x['overfull']),'underfull',x['underfull_count'],'output',x['output'])
print('report root', [x.name for x in (R/'report').iterdir() if x.is_file()])
print('parent build stream candidates',[x.name for x in P.iterdir() if any(t in x.name for t in ['build-07','build07','latex-07'])])
print('all own attempts',[x.name for x in O.iterdir() if x.is_dir() and x.name.startswith('attempt-')])
