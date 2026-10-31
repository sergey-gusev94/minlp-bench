"""ROOT-only guarded application source. Not executed by the proposal author."""
from pathlib import Path
import hashlib,json,os,shutil,subprocess,sys
D=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args])
a=json.loads((D/'application-manifest.json').read_text());g=json.loads((D/'guards/before.json').read_text())
assert git('rev-parse','HEAD').decode().strip()==g['HEAD'],'HEAD drift'
assert h(Path(g['index_path']))==g['index_sha256'],'index drift'
assert git('status','--porcelain=v1','-z','--untracked-files=all').hex()==g['status_hex'],'status drift'
for n,d in {**g['authorities'],**g['protected']}.items():assert h(R/n)==d,'authority/protected drift '+n
assert git('diff','--cached','--name-only','-z')==b'','index no longer empty'
for n in a['absent_roots']:assert not os.path.lexists(R/n),'destination exists '+n
for x in a['operations']:
 s=D/x['source'];t=R/x['target'];assert h(s)==x['sha256'] and s.stat().st_size==x['bytes'],'source drift '+x['target']
 assert (not os.path.lexists(t)) if x['before'] is None else (t.is_file() and h(t)==x['before']['sha256']),'preimage drift '+x['target']
if sys.argv[1:]==['--check-only']:print('PASS guarded dry check; no writes');sys.exit(0)
assert sys.argv[1:]==['--apply'],'Use --check-only or, by ROOT after inspection, --apply'
# All guards checked before the first write. No Git/index/ref/remote mutation.
for x in a['operations']:
 t=R/x['target'];t.parent.mkdir(parents=True,exist_ok=True);tmp=t.with_name(t.name+'.bt11-dc02-new')
 with tmp.open('xb') as f:f.write((D/x['source']).read_bytes())
 os.chmod(tmp,x['mode']);os.replace(tmp,t)
for x in a['operations']:assert h(R/x['target'])==x['sha256']
print('Applied exact guarded source/evidence only. Actual build, changed/affected review and publication remain ROOT duties; no integration approval implied.')
