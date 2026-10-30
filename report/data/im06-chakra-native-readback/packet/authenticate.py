"""Read-only authentication. All writes are local to this diagnostic packet."""
from pathlib import Path
import hashlib, json, subprocess, time, zipfile
R = Path(__file__).resolve().parent
T = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/nonsteady-growth-chains')
V = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline')
P = V/'venv/lib/python3.12/site-packages/discopt'
G = '/home/sgusev/repo/discopt-dev'
REV = '8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def need(x, msg):
    if not x: raise ValueError(msg)
def write(p, x):
    data=json.dumps(x, indent=2)+'\n'
    if (R/p).exists(): need((R/p).read_text()==data,'changed existing output '+p)
    else: (R/p).write_text(data)
def git(*a): return subprocess.check_output(['git','-C',G,*a])
def main():
    start=time.perf_counter()
    release=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-batch-next/launch-release.json')
    rel=json.loads(release.read_text())
    gates=[]
    for key in ['actual_report_gate','published_verification','custody_closeout']:
        e=rel[key]; p=Path(e['path']);need(sha(p)==e['sha256'],key);gates.append(e)
    closure=json.loads((T/'closure.json').read_text())
    need(sha(T/closure['payload_manifest'])==closure['payload_manifest_sha256'],'theory manifest')
    for e in json.loads((T/closure['payload_manifest']).read_text())['files']:
        need(sha(T/e['path'])==e['sha256'],e['path'])
    for e in json.loads((T/'inputs-manifest.json').read_text()):
        data=(T/e['path']).read_bytes();need(hashlib.sha256(data).hexdigest()==e['sha256'],e['path'])
        if e.get('git_blob'):need(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==e['git_blob'],e['path'])
    inv=[dict(path=str(p),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(T.rglob('*')) if p.is_file()]
    write('theory-inventory.json',inv)
    old=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/jc04-native-checkpoint/authentication.json')
    prior=json.loads(old.read_text());files=[]
    for e in prior['discopt_python_files']+prior['discopt_extensions']:
        need(sha(Path(e['path']))==e['sha256'],'prior capsule changed '+e['path'])
    for line in git('ls-tree','-r',REV).decode().splitlines():
        meta,relpath=line.split('\t');mode,typ,blob=meta.split()
        if typ!='blob':continue
        if relpath.startswith('python/discopt/') and relpath.endswith('.py'):
            p=P/relpath.removeprefix('python/discopt/');data=p.read_bytes()
            need(not p.is_symlink(),'symlink '+str(p))
            need(hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==blob,relpath)
            files.append(dict(path=str(p),git_blob=blob,sha256=sha(p)))
    need(set(p.resolve() for p in P.rglob('*.py'))==set(Path(e['path']).resolve() for e in files),'extra/missing installed Python')
    wheel=next((V/'wheels').glob('*.whl'));w=[]
    with zipfile.ZipFile(wheel) as z:
        for n in z.namelist():
            if n.startswith('discopt/') and not n.endswith('/'):
                p=P.parent/n;need(p.read_bytes()==z.read(n),'wheel mismatch '+n)
                w.append(dict(path=n,sha256=sha(p)))
    native=P/'_rust.abi3.so';need(sha(native)=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224','native hash')
    # Frozen Git blobs only: never import the exclusively owned live checkout.
    sources=['crates/discopt-core/src/presolve/fbbt.rs','crates/discopt-core/src/presolve/orchestrator.rs','python/discopt/solver.py','python/discopt/solver_tuning.py','python/discopt/_relax/presolve_pipeline.py','python/discopt/_relax/mccormick_lp.py','python/discopt/_relax/convexity/interval_ad_reverse.py','python/discopt/_relax/nonlinear_bound_tightening.py','python/discopt/_relax/canonical_expr.py','python/discopt/modeling/core.py']
    captured=[]
    for n in sources:
        data=git('show',REV+':'+n);p=R/'source'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        captured.append(dict(path=str(p.relative_to(R)),git_blob=git('rev-parse',REV+':'+n).decode().strip(),sha256=sha(p)))
    nl=T/'inputs/nl/chakra.nl';need(sha(nl)=='f2a19acc156ce90fc33d5a9d73d80b85d3c71912fe271751a0f410ccf8af2e1f','NL')
    (R/'chakra.nl').write_bytes(nl.read_bytes())
    write('authentication.json',dict(release=dict(path=str(release),sha256=sha(release)),gates=gates,theory_closure=dict(path=str(T/'closure.json'),sha256=sha(T/'closure.json')),prior_capsule=dict(path=str(old),sha256=sha(old)),prior_loaded_source=dict(path=str(old.parent/'discopt-loaded-source.json'),sha256=sha(old.parent/'discopt-loaded-source.json')),baseline=REV,tree=git('rev-parse',REV+'^{tree}').decode().strip(),python_files=files,wheel=dict(path=str(wheel),sha256=sha(wheel),members=w),native=dict(path=str(native),sha256=sha(native)),sources=captured,nl=dict(path=str(nl),sha256=sha(nl)),seconds=time.perf_counter()-start,binary_provenance_limit='Exact prior frozen capsule extension and original local wheel bytes; no fresh Rust rebuild or server-build equivalence attestation.'))
    print('Authenticated',len(files),'frozen Python files and native capsule/wheel; sealed NL and theory payload PASS',flush=True)
if __name__=='__main__':main()
