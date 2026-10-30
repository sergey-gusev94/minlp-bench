"""ROOT-only future document application. Default read-only. Not run in write mode by author."""
from pathlib import Path,PurePosixPath
import hashlib,json,sys,os
O=Path(__file__).resolve().parents[1];R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def J(p):return json.loads(p.read_bytes())
def M(b):return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def check(p,m):assert M(p.read_bytes())=={k:m[k] for k in ['bytes','sha256']},str(p)
a=J(O/'application-manifest.json');owner=R/a['owner']['path'];pre=(O/a['owner']['preimage_copy']).read_bytes();app=(O/a['owner']['append_copy']).read_bytes()
assert M(pre)==a['owner']['preimage'] and M(app)==a['owner']['append'] and M(pre+app)==a['owner']['postimage']
assert pre.endswith(b'\n') and owner.read_bytes()==pre,'Exact current owner prefix/EOF guard failed'
for rel,m in J(O/'support/report-source-snapshot.json').items():check(R/rel,m)
pdf=J(O/'support/draft-pdf.json');check(Path(pdf['source']),pdf)
for rel,h in J(O/'support/protected476.json')['files'].items():assert hashlib.sha256((R/rel).read_bytes()).hexdigest()==h
for x in a['new_files']:
 p=PurePosixPath(x['destination']);assert not p.is_absolute() and '..' not in p.parts
 target=R/x['destination'];assert target.resolve().is_relative_to(R.resolve())
 assert not target.exists() and not target.is_symlink(),'New path conflict: '+str(target)
 check(O/x['source'],x)
if sys.argv[1:]==[]:
 print(json.dumps({'status':'CHECK_PASS_ONLY','new_paths':len(a['new_files']),'owner_prefix_bytes':len(pre),'append_bytes':len(app),'shared_writes':False}));raise SystemExit
assert sys.argv[1:]==['--apply'],'Only default check or explicit --apply accepted'
# This mutation branch is a future ROOT action, never executed during private authorship.
for x in a['new_files']:
 target=R/x['destination'];target.parent.mkdir(parents=True,exist_ok=True)
 with target.open('xb') as f:f.write((O/x['source']).read_bytes())
with owner.open('r+b') as f:
 # Guard the same exact prefix immediately before the sole append; preserve all original bytes.
 assert f.read()==pre,'Owner changed during payload copying; do not append'
 f.seek(0,os.SEEK_END);assert f.tell()==len(pre);f.write(app);f.flush();os.fsync(f.fileno())
post=owner.read_bytes();assert post[:len(pre)]==pre and M(post)==a['owner']['postimage']
print(json.dumps({'status':'APPLIED_DOCUMENT_ONLY','new_paths':len(a['new_files']),'owner_postimage':M(post),'actual_report_review':False,'official_DATA':False,'ROOT_judgment':False}))
