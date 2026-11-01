import pathlib
Q=pathlib.Path.cwd().parent.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report'
p=Q/'sidecars/review-a/review.md';s=p.read_text();print('FILE',p,'CHARS',len(s));print(s)
