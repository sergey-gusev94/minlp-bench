import pathlib,json
O=pathlib.Path.cwd();P=O.parent;B=P/'final-main-build-07';j=json.loads((B/'original-form-and-navigation-proof.json').read_text())
print(json.dumps({'aggregate':j['aggregate'],'navigation':j['navigation']},indent=2)[:10500])
for d in ['review-bt11-01','review-dc07-01','review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01']:
 p=P/d;print(d,[x.name for x in p.iterdir() if x.name.lower().startswith(('seal','manifest','review','verdict','handoff'))])
print('BUILD LOG LOCATIONS',[(str(x.relative_to(B)),x.stat().st_size) for x in B.rglob('*') if x.is_file() and (x.suffix in ['.log','.json','.stdout','.stderr'] or 'stdout' in x.name or 'stderr' in x.name)][:25])
print('warning keys',list(json.loads((B/'warning-comparison.json').read_text())))
