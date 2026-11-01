"""Fresh bounded custody/source reader; never imports or executes retained programs."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

OUT = Path(__file__).resolve().parent
BASE = OUT.parent
AUTHOR = BASE.parent / 'ROOT-two-independent-source-theory-tasks-20261101/bt11-current-bound-filter-authority'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV['GIT_OPTIONAL_LOCKS'] = '0'
REV = 'b4a481d944097755c652877421d4d40ba043f3fa'
REPO = '/home/sgusev/repo/scip-dev'

def digest(b):
    return hashlib.sha256(b).hexdigest()

def binding(p):
    p = Path(p)
    b = p.read_bytes()
    return {'path': str(p), 'bytes': len(b), 'sha256': digest(b)}

def git(repo, *args):
    argv = ['git', '-C', str(repo), *args]
    p = subprocess.run(argv, env=ENV, capture_output=True, check=False)
    return p.stdout, {'argv': argv, 'returncode': p.returncode, 'stderr': p.stderr.decode(), 'stdout_sha256': digest(p.stdout), 'stdout_bytes': len(p.stdout)}

def protection():
    pin = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    d = json.loads(pin.read_text())
    staged, sr = git(d['root'], 'diff', '--cached', '--name-only', '-z')
    staged_set = set(staged.decode().split('\0'))
    files = []
    for rel, expected in d['files'].items():
        p = Path(d['root']) / rel
        b = binding(p)
        b.update(expected_sha256=expected, match=b['sha256'] == expected, unstaged=rel not in staged_set, regular_not_symlink=p.is_file() and not p.is_symlink())
        files.append(b)
    head, hr = git('/home/sgusev/repo/minlp-bench', 'rev-parse', 'HEAD')
    status, st = git('/home/sgusev/repo/minlp-bench', 'status', '--porcelain=v1', '--untracked-files=all')
    hr['stdout'] = head.decode()
    st['stdout'] = status.decode()
    return {'manifest': binding(pin), 'files': files, 'protected_count': len(files), 'staged_query': sr, 'H_head': hr, 'H_status': st, 'passed': len(files) == 476 and all(f['match'] and f['unstaged'] and f['regular_not_symlink'] for f in files) and sr['returncode'] == hr['returncode'] == st['returncode'] == 0 and head.decode().strip() == '255831890a6a446257916e8f9e2df039976a9456' and status == b''}

def authenticate():
    pins = [(AUTHOR/'MANIFEST.json', '0d6e13d35e5745dd2dc58536c439e294f9b3cbac8426353adc31dde4263d20b2'), (AUTHOR/'seal.json', 'ea3758c21bf687172d6cc834fe185d135f674b22a5c4120bd90f48d68ddd8d54'), (OUT/'TASK.md','e5bb082e7f5fd5a2ee5ab9cefcb12029439d950a8ff81e05b1fe668489d31b2e'), (BASE/'REVIEW-COMMON.md','313fcf7139cff422a2e79197dbf9a00fdbf60327e3a69344670d66384dd69e80'), (BASE/'ROOT-intake.json','cc3cd9606f229663c41e48bdfbf4f781bbb3b9a107e820e6eea8fddfc603ba0a'), (BASE/'ROOT-obbt-selected-owner-excerpt.txt','32ec307e3a3fcb18cd8fbdf1a0c52c10eef187c0d68b7d544471612efa075fb9')]
    results = []
    for p, expected in pins:
        b = binding(p); b['expected_sha256'] = expected; b['match'] = b['sha256'] == expected; results.append(b)
    inventories = []
    for name, count in [('MANIFEST.json',34), ('seal.json',35)]:
        d = json.loads((AUTHOR/name).read_text()); items=[]
        for e in d['files']:
            b = binding(AUTHOR/e['path']); b['match'] = b['sha256'] == e['sha256'] and b['bytes'] == e['bytes']; items.append(b)
        inventories.append({'name': name, 'files': items, 'count': len(items), 'passed': len(items) == count and len({e['path'] for e in items}) == count and all(e['match'] for e in items)})
    recovery = json.loads((AUTHOR/'recovery-verification-v1.json').read_text())
    inp = json.loads((AUTHOR/'input-source-bindings-v1.json').read_text())
    external=[]
    for e in recovery['external_complete_bindings_rechecked']:
        b = binding(e['path']); b['match'] = b['sha256'] == e['sha256'] and b['bytes'] == e['bytes']; b['evidence_id'] = e.get('evidence_id'); external.append(b)
    instructions=[]
    for e in json.loads((AUTHOR/'instruction-bindings-v1.json').read_text())['bindings']:
        b=binding(e['path']); b['match']=b['sha256']==e['sha256'] and b['bytes']==e['bytes'];instructions.append(b)
    sources=[]
    for e in inp['sources']:
        raw, r = git(REPO, 'cat-file', 'blob', REV+':'+e['source_path'])
        blob = hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        r.update(source_path=e['source_path'], revision=REV, blob=blob, sha256=digest(raw), bytes=len(raw), match=r['returncode']==0 and digest(raw)==e['sha256'] and len(raw)==e['bytes'] and blob==e['blob'])
        sources.append(r)
    actual={p.name for p in AUTHOR.iterdir() if p.is_file()}
    expected={e['path'] for e in json.loads((AUTHOR/'seal.json').read_text())['files']}|{'seal.json'}
    return {'pins': results, 'inventories': inventories, 'external_references': external, 'direct_indexed_count': len(inp['bindings']), 'instruction_bindings': instructions, 'sources': sources, 'author_inventory_exact': actual==expected, 'passed': all(e['match'] for e in results+external+instructions+sources) and all(e['passed'] for e in inventories) and actual==expected and len(inp['bindings'])==40 and len(external)==48}

def source(path, specs):
    assert path in {'prop_obbt.c','scip_lp.c','lp.c','var.c'}
    raw,r = git(REPO,'cat-file','blob',REV+':src/scip/'+path)
    assert r['returncode']==0
    lines=raw.decode().splitlines()
    text=[]
    for spec in specs.split(','):
        a,b=map(int,spec.split('-'));assert 1<=a<=b<=len(lines)
        text.extend(f'{i}: {lines[i-1]}' for i in range(a,b+1))
    return '\n'.join(text)+'\n',r

def main():
    start=time.time(); mode,label=sys.argv[1:3]
    assert '/' not in label
    receipt={'reader': binding(__file__), 'argv': sys.argv, 'python': sys.version, 'started_unix': start, 'inherited_GIT_overrides_stripped': True, 'GIT_OPTIONAL_LOCKS':'0'}
    try:
        if mode=='protect': receipt['result']=protection()
        elif mode=='auth': receipt['result']=authenticate()
        elif mode=='source':
            data,r=source(*sys.argv[3:5]);p=OUT/(label+'.stdout.txt');p.write_text(data);receipt['source']=r;receipt['stdout_file']=binding(p)
        else: raise ValueError(mode)
        receipt['exit_status']=0
    except Exception as e:
        receipt['exit_status']=1;receipt['error']=repr(e)
    receipt['elapsed_seconds']=time.time()-start
    (OUT/(label+'.receipt.json')).write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'receipt':label+'.receipt.json','exit_status':receipt['exit_status'],'passed':receipt.get('result',{}).get('passed')}))
    sys.exit(receipt['exit_status'])

if __name__=='__main__': main()
