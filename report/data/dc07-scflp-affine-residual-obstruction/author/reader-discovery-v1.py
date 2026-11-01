import json
from pathlib import Path
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-next-native-owner-and-completed-data-20261101/scip-next-independent-topic-triage')
e=json.loads((p/'evidence-index.json').read_text())
print(json.dumps([x for x in e['entries'] if x['id'] in ['E08','E09','E10','E11','E12','E14','E15','E16','E17','E18']],indent=2))
s=json.loads((p/'source-bindings.json').read_text())
print('SOURCE KEYS', list(s))
print(json.dumps(s, indent=2)[:2200])
