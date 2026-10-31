from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
out=[]
for solver,expected in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 q=P/'inputs'/solver;c=(q/'commit.txt').read_bytes();h=hashlib.sha1(b'commit '+str(len(c)).encode()+b'\0'+c).hexdigest();assert h==expected
 root=c.splitlines()[0].decode().split()[1];trie={};leaves={}
 for line in (q/'tree.txt').read_bytes().splitlines():
  meta,path=line.split(b'\t',1);mode,typ,oid=meta.split();assert typ in [b'blob',b'commit'];node=trie
  parts=path.split(b'/')
  for part in parts[:-1]:node=node.setdefault(part,{})
  node[parts[-1]]=(mode,oid);leaves[path.decode()]=oid.decode()
 def tree(node):
  pairs=[]
  for name,x in node.items():
   if isinstance(x,dict):mode=b'40000';oid=tree(x);key=name+b'/'
   else:mode,he=x;oid=bytes.fromhex(he.decode());key=name
   pairs.append((key,mode+b' '+name+b'\0'+oid))
  data=b''.join(d for key,d in sorted(pairs));return hashlib.sha1(b'tree '+str(len(data)).encode()+b'\0'+data).digest()
 calc=tree(trie).hex();assert calc==root,(calc,root)
 used=[]
 for x in json.loads((P/'inputs/index.json').read_text()):
  prefix='inputs/'+solver+'/'
  if x['path'].startswith(prefix) and 'git_blob' in x:
   rel=x['path'][len(prefix):];assert leaves[rel]==x['git_blob'];used.append(rel)
 out.append(dict(solver=solver,commit=h,root_tree=root,reconstructed_tree=calc,listed_leaves=len(leaves),used_membership_checked=used))
(A/'tree-authentication.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps([dict(solver=x['solver'],commit=x['commit'],root_tree=x['root_tree'],leaves=x['listed_leaves'],selected=len(x['used_membership_checked'])) for x in out],indent=2))
