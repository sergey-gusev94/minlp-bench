from pathlib import Path
import hashlib,json,shutil,subprocess
out=Path(__file__).parent;repo=Path('/home/sgusev/worktrees/minlp-singleton-repair');base='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c';old='f24a7eee6c2c6414456f54e9f7176f3127844cef';head='94057239d8a8aa8ff07fde1adb819b2e9f214f65'
shutil.copytree(out/'runtime/discopt',out/'runtime-r2/discopt')
files=subprocess.check_output(['git','ls-tree','-r','--name-only',head,'--','python/discopt'],cwd=repo,text=True).splitlines()
for f in files:
 dest=out/'runtime-r2'/str(Path(f).relative_to('python'));dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(subprocess.check_output(['git','show',head+':'+f],cwd=repo))
(out/'test_subject_r2.py').write_bytes(subprocess.check_output(['git','show',head+':python/tests/test_enclosing_deadline.py'],cwd=repo))
diff=subprocess.check_output(['git','diff','--binary',base,head],cwd=repo);fixes=subprocess.check_output(['git','diff','--binary',old,head],cwd=repo)
(out/'subject-r2.diff').write_bytes(diff);(out/'fixes-r2.diff').write_bytes(fixes)
(out/'subject-r2.json').write_text(json.dumps({'base':base,'old_head':old,'head':head,'diff_sha256':hashlib.sha256(diff).hexdigest(),'fixes_sha256':hashlib.sha256(fixes).hexdigest(),'runtime_files':len(files),'native_sha256':hashlib.sha256(next((out/'runtime-r2/discopt').glob('_rust*.so')).read_bytes()).hexdigest()},indent=2)+'\n')
