import pathlib,json
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';A=F/'ROOT-bt11-event-review-and-audit-report-intake-20261101'
for n in ['review-bt11-01','review-dc07-01','review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01']:
 m=json.loads((P/n/'MANIFEST.json').read_text());print(n,type(m).__name__,list(m)[:9] if isinstance(m,dict) else len(m));print('ENTRY',str(m.get('files',m.get('payloads',[]))[:1])[:450])
for n in ['sidecars/author/HANDOFF.md','sidecars/review-a/HANDOFF.md','sidecars/review-b/HANDOFF.md','old-scope-adoption-data.json']:
 p=Q/n;print('FILE',p,'\n',p.read_text())
for n in ['reader-01.stderr','reader-01.receipt.json','reader-02.receipt.json']:
 p=A/n;print('ROOT READER',n,p.read_text())
p=F/'delegated/finish-IQ-and-seventh/HANDOFF.md';print('HANDOFF2122',p.read_text())
