import pathlib,re,json
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');S=R/'report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex';s=S.read_text();print('LINES',len(s.splitlines()))
print('SOURCE LINES 1-125\n'+'\n'.join(f'{i}: {l}' for i,l in enumerate(s.splitlines(),1) if i<=125))
print('ALL SOURCE CONTROL WORDS',sorted(set(re.findall(r'\\([A-Za-z@]+)',s))))
print('SOURCE SECTION ORDER',re.findall(r'\\section\{([^}]+)\}',s))
print('LINK COMMANDS',re.findall(r'.*(?:href|hyperref|url|input|include|label|ref\{|endgroup).*',s)[-20:])
