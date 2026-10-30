"""Resolve original preflight and preservation identities to finite report evidence."""
from common import *
import collections,gzip,tarfile
out=P/'proposed'/D;coverage=read(out/'provenance/evidence-coverage.json')['files'];available={}
for e in coverage:
 if 'destination' in e:available[e['original']['sha256']]={'disposition':e['disposition'],'destination':e['destination']}
refs=json.loads(gzip.decompress((out/'provenance/published-antecedents.json.gz').read_bytes()))['refs']
for e in refs:
 available.setdefault(e['sha256'],{'disposition':'immutable-published-Gitref','commit':e['commit'],'path':e['path'],'git_blob':e['git_blob']})
 if e['path'].endswith('.gz'):
  try:data=gzip.decompress(git(PUB,e['path']))
  except (OSError,EOFError):continue
  available.setdefault(sha(data),{'disposition':'immutable-published-Gitref-reversible-gzip','commit':e['commit'],'path':e['path'],'git_blob':e['git_blob'],'decompressed_bytes':len(data)})
for commit in [BASE,CAND]:
 root=B/'intake/solver-source'/commit;tree={line.split('\t')[1]:line.split('\t')[0].split()[2] for line in (root/'tree.txt').read_text().splitlines()}
 with tarfile.open(root/'source.tar.gz') as archive:
  for m in archive:
   if m.isdir():continue
   data=m.linkname.encode() if m.issym() else archive.extractfile(m).read();available.setdefault(sha(data),{'disposition':'copied-source-archive-member-and-immutable-solver-Gitref','archive':D+'/evidence/intake/solver-source/'+commit+'/source.tar.gz','commit':commit,'path':m.name,'git_blob':tree[m.name]})
sets={'ROOT_preflight3902':read(B/'intake/source-packet/root-independent-preflight/input-bindings.json'),'original_upstream316':read(B/'intake/source-packet/upstream-before.json')};result={};counts=collections.Counter()
for label,items in sets.items():
 entries=[]
 for name,value in items.items():
  h=value if isinstance(value,str) else value['sha256'];v={'original_path':name,'sha256':h,**({'bytes':value['bytes']} if isinstance(value,dict) and 'bytes' in value else {})}
  if h in available:v.update(available[h])
  else:
   f=Path(name)
   if f.is_file() and sha(f.read_bytes())==h:
    if '/release/' in name or f.suffix in ['.o','.a','.so'] or name.endswith('/scip') or name.endswith('/native-test'):
     v.update(disposition='external-runtime-identity',reason='Unchanged original local build/runtime identity; no full environment copy or execution. Not server runtime attestation.')
    else:
     dest=out/'provenance/transitive-extra'/(h+f.suffix);write(dest,f.read_bytes());v.update(disposition='exact-copy-original-antecedent',destination=str(dest.relative_to(P/'proposed')))
   else:v.update(disposition='explicit-omission-unavailable-original',reason='Original bytes unavailable or current path differs; preserved original identity only, no substituted source. This is not proof of reproduction.')
  counts[v['disposition']]+=1;entries.append(v)
 result[label]=entries
jw(out/'provenance/transitive-original-bindings.json',{'sets':result,'counts':dict(counts),'scope':'Every original 3902-entry ROOT preflight input and 316-entry upstream preservation identity has an individual disposition. Runtime/build environment and corpus remain identities only unless already part of the finite source/fixture capture.'})
print(json.dumps({'counts':dict(counts),'omissions':[v for group in result.values() for v in group if 'omission' in v['disposition']]}))
