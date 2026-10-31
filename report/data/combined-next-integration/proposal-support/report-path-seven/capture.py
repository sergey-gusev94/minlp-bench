from common import *
import shutil
assert git('rev-parse','HEAD').decode().strip()==HEAD
status=git('status','--porcelain=v1','--untracked-files=all');(O/'input-status.txt').write_bytes(status)
files={p.relative_to(R).as_posix():{'sha256':sha(p),'bytes':p.stat().st_size} for p in R.rglob('*') if p.is_file() and '.git' not in p.parts}
dump(O/'input-files.json',files)
for n,v in load(C/'preserved-worktree.json')['files'].items():assert sha(R/n)==v,n
shutil.copytree(R/'report',P/'report',ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
for n in ['PROTOCOL.md','README.md']:shutil.copyfile(R/n,P/n)
dump(O/'capture.json',{'required_report_head':HEAD,'status_entries':len(status.splitlines()),'captured_files':len(files),'original_dirty_files_preserved':476,'plain_file_mirror':True,'no_checkout_created':True})
print('Captured',len(files),'files; 476 protected originals unchanged')
