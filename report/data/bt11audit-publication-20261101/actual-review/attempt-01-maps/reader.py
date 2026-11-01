import pathlib,json,hashlib
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for p in [Q/'ready.json',Q/'recovery-map.json',Q/'seal.json',P/'bt11audit-report-edit-01/scoped-map-amendment.json',P/'bt11audit-application-01/prepared.json',P/'bt11audit-application-01/applied.json',P/'bt11audit-report-edit-01/editorial-before.tex',P/'bt11audit-report-edit-01/editorial-after.tex']:
 j=p.read_text();print('\nFILE',p,'SHA',hashlib.sha256(j.encode()).hexdigest(),'\n',j if len(j)<15000 else j[:4500]);(O/'inputs'/p.name).write_text(j)
for p in [Q/'application-map.json',Q/'custody-primary.json',Q/'dependency-graph.json',Q/'faithful-body-bindings-v3.json',P/'final-main-build-07/source-bindings.json',P/'final-main-build-07/original-form-and-navigation-proof.json']:
 j=json.loads(p.read_text());print('STRUCTURE',p,[(k, len(v) if isinstance(v,(list,dict)) else v) for k,v in j.items()] if isinstance(j,dict) else ['list',len(j),j[:1]])
print('PASS03 FILES',[x.name for x in (P/'final-main-build-07/pass-03').iterdir()])
print('MAIN SOURCE\n', (R/'report/main.tex').read_text())
