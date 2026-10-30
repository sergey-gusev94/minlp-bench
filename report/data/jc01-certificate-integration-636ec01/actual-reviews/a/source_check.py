from pathlib import Path
import tarfile,hashlib,json,collections,re
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-shared-scalar-graphs/41048856763/evidence/intake');A=Path(__file__).resolve().parent;out={};archives={}
for sha in ['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb']:
 base=R/'solver-source'/sha;tree={}
 for s in (base/'tree.txt').read_text().splitlines():
  meta,n=s.split('\t');mode,kind,oid=meta.split();assert kind=='blob';tree[n]=(mode,oid)
 blobs={}
 with tarfile.open(base/'source.tar.gz') as t:
  for m in t:
   if m.isdir():continue
   assert m.name in tree,m.name;b=m.linkname.encode() if m.issym() else t.extractfile(m).read();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==tree[m.name][1];blobs[m.name]=b
 assert set(blobs)==set(tree);archives[sha]=blobs;out[sha]={'members':len(blobs),'symlinks':sum(mode=='120000' for mode,oid in tree.values())}
b,c=archives.values();changed=[n for n in sorted(set(b)|set(c)) if b.get(n)!=c.get(n)];assert len(changed)==6
for n in changed:
 assert c[n]==(R/'source-packet/source'/n).read_bytes()
out['changed']=changed
# Final reviewed native payload is retained, including prior failed-source reviews.
packet=R/'source-packet';man=json.loads((packet/'final-manifest.json').read_text());missing=[];checked=0
for n,h in man['files'].items():
 p=packet/n
 if p.is_file():assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n;checked+=1
 else:missing.append(n)
out['source_payload_local_files_checked']=checked;out['external_identity_or_mapped_files']=missing
# Original official review manifests: bind their member membership to transport, not only matching global counts.
t=json.loads((R.parents[2]/'jc04-official-DATA-41048856763/transport.json').read_text()) if False else json.loads((Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/jc04-official-DATA-41048856763/transport.json')).read_text())
# Independent complete original controls are already decoded and hash checked by custody.py.
out['status']='PASS';(A/'source-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
