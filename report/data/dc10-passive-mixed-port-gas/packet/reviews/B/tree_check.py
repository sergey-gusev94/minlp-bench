"""Independent static reconstruction of captured Git tree roots; no repository reads."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parents[2];B=Path(__file__).resolve().parent
receipts=json.loads((P/'inputs/receipts.json').read_text());out=[]
def digest(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
def treehash(d):
 vals=[]
 for name,item in d.items():
  if isinstance(item,dict):mode,oid='40000',treehash(item);key=name+'/'
  else:mode,oid=item;key=name
  vals.append((key.encode(),mode.encode()+b' '+name.encode()+b'\0'+bytes.fromhex(oid)))
 return digest('tree',b''.join(b for _,b in sorted(vals)))
for r in receipts:
 if 'tree' not in r:continue
 root={};count=0
 for line in (P/r['copy']).read_text().splitlines():
  header,path=line.split('\t',1);mode,kind,oid=header.split(' ')
  # Captured ls-tree -r names are simple unquoted repository paths here.
  assert not path.startswith('"')
  d=root;parts=path.split('/')
  for part in parts[:-1]:d=d.setdefault(part,{})
  d[parts[-1]]=(mode,oid);count+=1
 h=treehash(root);assert h==r['tree'],(r['copy'],h,r['tree'])
 out.append(dict(path=r['copy'],reconstructed_tree=h,entries=count))
(B/'tree-check.json').write_text(json.dumps(dict(status='PASS',trees=out),indent=2)+'\n')
print('PASS',len(out),'reconstructed immutable tree roots')
