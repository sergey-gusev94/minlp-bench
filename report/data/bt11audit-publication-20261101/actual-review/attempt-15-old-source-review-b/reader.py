import pathlib
Q=pathlib.Path.cwd().parent.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';p=Q/'sidecars/review-b/review.md';print('FILE',p);print(p.read_text())
for n in ['ROOT-BT11-audit-adoption.json','ROOT-N01-corrigendum.json']:print('FILE',n);print((Q/'sidecars/ROOT'/n).read_text())
