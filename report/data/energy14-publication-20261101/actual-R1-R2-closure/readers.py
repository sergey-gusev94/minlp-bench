from pathlib import Path
import json, hashlib, os, subprocess, datetime

O = Path(__file__).parent
P = O.parent
OLD = P / 'review-energy14-01'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
ENV = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
ENV.update(GIT_OPTIONAL_LOCKS='0', PYTHONDONTWRITEBYTECODE='1')

def put(name, value):
    p = O/name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as f:
        f.write(json.dumps(value, indent=2, ensure_ascii=False)+'\n')

def info(p):
    p = Path(p)
    h = hashlib.sha256()
    n = 0
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576), b''):
            h.update(b); n += len(b)
    return dict(sha256=h.hexdigest(), bytes=n)

def read(p):
    p = Path(p)
    b = p.read_bytes()
    with (O/'input-reads.jsonl').open('a') as f:
        f.write(json.dumps(dict(path=str(p), sha256=hashlib.sha256(b).hexdigest(), bytes=len(b)))+'\n')
    return b

def js(p): return json.loads(read(p))

def no_links(p):
    for q in [p, *p.parents]:
        assert not q.is_symlink(), str(q)
    return True

def run(name, argv, cwd=R, env=None, allowed=(0,)):
    d = O/'commands'/name
    d.mkdir(parents=True)
    put(str(d.relative_to(O)/'command.json'), dict(argv=list(map(str,argv)),cwd=str(cwd),UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),GIT_inherited_removed=True,GIT_OPTIONAL_LOCKS=0))
    with (d/'stdout').open('xb') as out, (d/'stderr').open('xb') as err:
        c = subprocess.run(list(map(str,argv)),cwd=cwd,env=env or ENV,stdout=out,stderr=err)
    put(str(d.relative_to(O)/'receipt.json'),dict(exit=c.returncode,completed_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat()))
    assert c.returncode in allowed, (name,c.returncode)
    return (d/'stdout').read_bytes()

def inventory():
    out={}
    for p in sorted((R/'report').rglob('*')):
        assert not p.is_symlink(), str(p)
        if p.is_file(): out[str(p.relative_to(R))]=info(p)
    return out

def guards(tag):
    rh=run(tag+'-R-head',['git','rev-parse','HEAD']).decode().strip()
    ri=run(tag+'-R-index',['git','diff','--cached','--name-only','-z'])
    rs=run(tag+'-R-status',['git','status','--porcelain=v1','-z','--untracked-files=all'])
    hh=run(tag+'-H-head',['git','rev-parse','HEAD'],H).decode().strip()
    hs=run(tag+'-H-status',['git','status','--porcelain=v1','-z','--untracked-files=all'],H)
    assert rh=='f01aa5a6968aafc25bbe1f8a016044e27a0fc392'
    assert not ri and not hs and hh=='255831890a6a446257916e8f9e2df039976a9456'
    preserved=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))
    assert len(preserved['files'])==476
    checked={}
    for rel,h in preserved['files'].items():
        no_links(R/rel)
        v=info(R/rel); assert v['sha256']==h,rel; checked[rel]=v
    put(tag+'-476.json',checked)
    return dict(R_HEAD=rh,R_index_empty=not ri,R_status_sha256=hashlib.sha256(rs).hexdigest(),H_HEAD=hh,H_clean=not hs,protected476_exact_unstaged=True,all_inherited_GIT_removed=True,GIT_OPTIONAL_LOCKS=0)
