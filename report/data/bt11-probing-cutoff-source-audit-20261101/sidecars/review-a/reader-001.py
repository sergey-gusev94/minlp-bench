from pathlib import Path
import json
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
a=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
print('PRESERVED MANIFEST',p)
print(p.read_text())
print('AUDIT TOP LEVEL')
for x in sorted(a.iterdir()):print(x.name,'dir' if x.is_dir() else x.stat().st_size)
