from pathlib import Path
import json,hashlib
F=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101"); O=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output")
P=F/'ROOT-final-source-and-two-accepted-reports-20261101/binary-count-forest-accepted-private-report'
for p in [P/n for n in ['HANDOFF.md','ROOT-APPLICATION.md','RECOVERY.md','ready.json','application-guards.json','payload-application-map.json','SEAL.json']]+[O/'forest-owned.json',O/'forest-review-brief-01.txt']:
 print('\nFILE',p,'\n'+p.read_text())
for sub in ['forest-application-01','forest-report-edit-01','forest-report-preview-01']:
 print('FILES',sub, '\n'.join(str(p.relative_to(O)) for p in sorted((O/sub).rglob('*')) if p.is_file()))
p=F/'ROOT-next-native-owner-and-completed-data-20261101/ROOT-forest-energy-report-application-adoption.json'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6aea1838a878ee2bb633ce5d92d901d6f62f6b6bcba992eda472e664528b2c1d'

