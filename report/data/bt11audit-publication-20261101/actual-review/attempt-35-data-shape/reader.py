import pathlib,json,csv
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for n in ['report/data/campaign-decisions/measured-decisions.json','report/data/source-history/revisions.json','report/data/campaign-execution/current-source-chapters.json']:
 p=R/n;j=json.loads(p.read_text()); print(n, type(j).__name__,{k:len(v) if isinstance(v,(list,dict)) else v for k,v in j.items()} if isinstance(j,dict) else len(j))
print('ledger',len(list(csv.DictReader((R/'report/decisions.csv').open()))))
