import pathlib,json
O=pathlib.Path.cwd(); P=O.parent; B=P/'final-main-build-07'
for p in [O/'visual-plan.json',O/'navigation-final-classification.json',O/'fidelity-results-13.json',O/'input-map-05.json',B/'source-bindings.json',P/'bt11audit-application-01'/'prepared.json',P/'bt11audit-report-edit-01'/'scoped-map-amendment.json']:
 print(str(p),p.exists())
 if p.exists():
  j=json.loads(p.read_text());print(str(j)[:3500])
print('Build top level',[x.name for x in B.iterdir()])
print('R data index candidates')
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for p in sorted((R/'report/data').iterdir()):
 if any(t in p.name for t in ['matrix','ledger','source','baseline','map','revision']): print(p)
