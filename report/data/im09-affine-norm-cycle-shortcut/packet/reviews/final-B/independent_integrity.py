"""New reviewer static authentication of frozen immutable Git captures."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parents[2]
OUT=Path(__file__).parent

def oid(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
def tree_oid(node):
    entries=[]
    for name,child in node.items():
        raw=name.encode()
        if isinstance(child,dict):mode='40000';sha=tree_oid(child);sort=raw+b'/'
        else:mode,sha=child;sort=raw
        entries.append((sort,mode.encode()+b' '+raw+b'\0'+bytes.fromhex(sha)))
    return oid('tree',b''.join(data for _,data in sorted(entries)))
result=[]
for solver,expected in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
    d=P/'inputs/source'/solver;body=(d/'commit.txt').read_bytes()
    if oid('commit',body)!=expected:raise RuntimeError('commit authentication '+solver)
    root={};paths={}
    for line in (d/'tree.txt').read_text().splitlines():
        meta,path=line.split('\t',1);mode,kind,sha=meta.split();paths[path]=sha
        # Captured repositories use ordinary unquoted ASCII paths in this tree.
        if path.startswith('"'):raise RuntimeError('quoted path unsupported')
        names=path.split('/');cur=root
        for name in names[:-1]:cur=cur.setdefault(name,{})
        cur[names[-1]]=(mode,sha)
    expected_tree=body.splitlines()[0].decode().split()[1]
    if tree_oid(root)!=expected_tree:raise RuntimeError('recursive tree authentication '+solver)
    n=0
    for item in json.loads((P/'inputs/source-index.json').read_text()):
        if not item.get('path','').startswith('inputs/source/'+solver+'/'):continue
        source_path=item['path'].split('inputs/source/'+solver+'/',1)[1]
        b=(P/item['path']).read_bytes()
        if oid('blob',b)!=paths[source_path] or paths[source_path]!=item['git_blob']:raise RuntimeError('blob tree membership')
        if hashlib.sha256(b).hexdigest()!=item['sha256']:raise RuntimeError('blob SHA256')
        n+=1
    result.append(dict(solver=solver,commit=expected,root_tree=expected_tree,recursive_entries=len(paths),selected_authenticated_blobs=n))
print(json.dumps({'status':'PASS','method':'recompute commit Git SHA1, rebuild all tree objects from frozen complete recursive listing, bind selected paths/blob Git SHA1 and SHA256','solvers':result},indent=2))
