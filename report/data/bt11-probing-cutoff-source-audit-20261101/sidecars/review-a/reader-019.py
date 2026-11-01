from pathlib import Path
import json
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
for rel in ['reader-001/source.txt','reader-001/source.py','reader-001/input.json','reader-001/status.json','reader-002/source.py','reader-002/input.json','reader-002/version.json','reader-002/status.json','reader-002/stdout.txt','reader-002/stderr.txt','reader-002/subprocess.json','reader-003/source.py','reader-003/input.json','reader-003/status.json','reader-003/stderr.txt','reader-010/stdout.txt','reader-027/source.py','writer-028/stdout.txt','writer-028/status.json']:
 print('FILE',rel);print((A/rel).read_text())
