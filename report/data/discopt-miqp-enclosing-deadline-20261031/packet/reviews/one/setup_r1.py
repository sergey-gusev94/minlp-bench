from pathlib import Path
import hashlib, json, shutil, subprocess
out=Path(__file__).parent; packet=out.parents[1]; repo=Path('/home/sgusev/worktrees/minlp-singleton-repair')
base='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'; head='f24a7eee6c2c6414456f54e9f7176f3127844cef'
files=subprocess.check_output(['git','diff','--name-only',base,head],cwd=repo,text=True).splitlines()
bindings={}
for f in files:
 data=subprocess.check_output(['git','show',head+':'+f],cwd=repo)
 bindings[f]={'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)}
shutil.copytree(packet/'runtime/discopt',out/'runtime/discopt',ignore=shutil.ignore_patterns('__pycache__'))
# Source subject is immutable Git bytes, even if author begins the next revision.
for f in files:
 if f.startswith('python/discopt/'):
  (out/'runtime'/str(Path(f).relative_to('python'))).write_bytes(subprocess.check_output(['git','show',head+':'+f],cwd=repo))
(out/'test_subject_r1.py').write_bytes(subprocess.check_output(['git','show',head+':python/tests/test_enclosing_deadline.py'],cwd=repo))
diff=subprocess.check_output(['git','diff','--binary',base,head],cwd=repo)
(out/'subject-r1.diff').write_bytes(diff)
(out/'subject-r1.json').write_text(json.dumps({'base':base,'head':head,'diff_sha256':hashlib.sha256(diff).hexdigest(),'files':bindings},indent=2)+'\n')
print('Bound',len(files),'changed files to immutable subject',head)
