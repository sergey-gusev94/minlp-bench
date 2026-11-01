from pathlib import Path
import hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
for name in ['CAPTURE-CONTRACT-REFINEMENT.md','HELD-DEPENDENCIES.md','COST-LIMITS-RECOVERY.md','failures-refusals-limits.json','recovery.json','cost.json','custody-final.json']:
 b=(A/name).read_bytes();print('\nFILE',name,'SHA256',hashlib.sha256(b).hexdigest());print(b.decode())
