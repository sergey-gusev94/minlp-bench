import pathlib,json
O=pathlib.Path.cwd();P=O.parent;Q=P.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report'
for p in [Q/'MANIFEST.json',Q/'sidecars/ROOT/preserved-worktree.json',Q/'faithful-body-bindings-v3.json',P/'bt11audit-owned-with-build.json',P/'bt11audit-report-edit-01/graph-before.json',P/'final-main-build-07/source-graph.json']:
 j=json.loads(p.read_text());print(p.name,'keys',list(j)[:20] if isinstance(j,dict) else 'list');
 if p.name=='MANIFEST.json': print('MEMBER',str(j.get('files',[])[:1])[:900])
 if p.name=='preserved-worktree.json': print(str(j)[:1500])
 if p.name=='faithful-body-bindings-v3.json': print(str(j['documents'][1])[:2400])
 if p.name=='bt11audit-owned-with-build.json': print(str(j[:2])[:1200])
print('PREIMAGES', [str(x.relative_to(P/'bt11audit-report-edit-01')) for x in (P/'bt11audit-report-edit-01/preimages').rglob('*') if x.is_file()])
