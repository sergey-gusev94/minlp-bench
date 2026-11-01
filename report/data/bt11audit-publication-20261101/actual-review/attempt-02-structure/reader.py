import pathlib,json
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report'
for p in [Q/'application-map.json',Q/'custody-primary.json',Q/'dependency-graph.json',Q/'faithful-body-bindings-v3.json',P/'bt11audit-report-edit-01/stable-current-files.json',P/'final-main-build-07/source-bindings.json',P/'final-main-build-07/original-form-and-navigation-proof.json']:
 j=json.loads(p.read_text()); print('\nSTRUCTURE',p.name)
 if isinstance(j,dict):
  for k,v in list(j.items())[:25]: print(k, str(v)[:160] if not isinstance(v,(dict,list)) else (type(v).__name__,len(v),str(list(v.items())[:1] if isinstance(v,dict) else v[:1])[:1100]))
 else: print('list',len(j),str(j[:1])[:1100])
B=P/'final-main-build-07/pass-03';print('AUDIT AUX\n',(B/'chapters/bt11-probing-cutoff-source-audit-current-20261101.aux').read_text());print('CHAPTER TOC');print('\n'.join(l for l in (B/'main.toc').read_text().splitlines() if '\\contentsline {chapter}' in l))
