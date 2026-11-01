import pathlib,json
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';A=F/'ROOT-bt11-event-review-and-audit-report-intake-20261101'
for n in ['sidecars/author/HANDOFF.md','sidecars/review-a/HANDOFF.md','sidecars/review-b/HANDOFF.md','old-scope-adoption-data.json']:
 p=Q/n;print('FILE',p,'\n',p.read_text())
for n in ['reader-01.stderr','reader-01.receipt.json','reader-02.receipt.json']:
 p=A/n;print('ROOT READER',n,p.read_text())
p=F/'delegated/finish-IQ-and-seventh/HANDOFF.md';print('HANDOFF2122',p.read_text())
