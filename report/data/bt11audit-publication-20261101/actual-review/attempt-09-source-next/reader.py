import pathlib
s=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').read_text().splitlines()
print('\n'.join(f'{i}: {l}' for i,l in enumerate(s,1) if 361<=i<=620))
