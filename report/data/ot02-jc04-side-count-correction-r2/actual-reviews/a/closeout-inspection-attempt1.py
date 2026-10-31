import json,pathlib
p=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/final-actual-reviews-ot02-jc04-side-correction-r2/a')
for n in ['normal-report-check.json','ot02-display.json','ot04-exact.json','supplement.json','custody.json','page-coverage.json']:
 d=json.loads((p/n).read_text());print(n, str(d)[:2600] if n!='page-coverage.json' else {'keys':list(d),'required':d.get('required_pages'),'pages_count':len(d['pages']),'complete':d.get('complete')})
print('file_count',sum(q.is_file() for q in p.rglob('*')))
print('symlinks',[str(q.relative_to(p)) for q in p.rglob('*') if q.is_symlink()])
