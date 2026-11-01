import pathlib,json,re
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for p in [P/'bt11audit_install_01.py',P/'bt11audit_install_02.py',P/'audit_full_main_01.py']:
 assert p.is_file();print('DATA ONLY',p);print(p.read_text())
p=R/'report/tools/measured_extension.py';assert p.is_file()
for i,l in enumerate(p.read_text().splitlines(),1):
 if i<105:print(i,l)
