from pathlib import Path
import json,hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
def read(name):
 p=A/name;b=p.read_bytes();print('\nFILE',str(p),'SHA256',hashlib.sha256(b).hexdigest());print(b.decode())
for name in ['TASK.md','HANDOFF.md','DEVELOPMENT.md','Findings.json','NATIVE-STATE-MATRIX.md']:read(name)
