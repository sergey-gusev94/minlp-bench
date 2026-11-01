from pathlib import Path
import json
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
m=json.loads((A/'MANIFEST.json').read_text());expected={x['path'] for x in m['files']}|{'MANIFEST.json','seal.json'};actual={str(p.relative_to(A)) for p in A.rglob('*') if p.is_file()};print('EXHAUSTIVE AUTHOR INVENTORY',expected==actual, 'missing',sorted(expected-actual),'extra',sorted(actual-expected))
for r in m['files']:
 if any(r['path'].startswith(n+'/') for n in ['reader-001','reader-002','reader-003','reader-010','reader-027','writer-028']):print(r['path'],r['bytes'])
for n in ['bootstrap-failure.json','bootstrap-commands.json']:
 print('FILE',n);print((A/n).read_text())
