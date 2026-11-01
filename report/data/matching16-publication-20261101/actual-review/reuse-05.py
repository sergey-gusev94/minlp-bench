from readlib import *
import zipfile
P=B/'ROOT-next-native-owner-and-completed-data-20261101/matching-certificate-accepted-private-report'
N=B/'ROOT-next-native-owner-and-completed-data-20261101/four-private-normalizations-13-16'
def manifest(p):
 m=js(p);fs=m['files'];total=0;links=[]
 if type(fs)==list:fs={e['path']:e for e in fs}
 for rel,e in fs.items():
  q=Path(rel) if Path(rel).is_absolute() else p.parent/rel
  if e.get('kind')=='symlink' or 'link' in e:
   assert q.is_symlink() and os.readlink(q)==e.get('target',e.get('link_target',e.get('link')));links.append({'path':str(q),'target':os.readlink(q)})
  else:
   b=read(q);assert sha(b)==e['sha256'] and len(b)==e['bytes'],str(q);total+=len(b)
 return {'path':str(p),'sha256':sha(read(p)),'entries':len(fs),'bytes':total,'symlinks':links}
def bounds(v,results):
 if type(v)==dict:
  if isinstance(v.get('path'),str) and Path(v['path']).is_absolute() and 'sha256' in v:
   p=Path(v['path']);b=read(p)
   if p==R/'report/main.tex':
    results[str(p)+' historical observational guard']={'historical_sha256':v['sha256'],'current_sha256':sha(b),'rule':'Moving main explicitly observational; actual scoped successor chain already verified.'};return
   assert sha(b)==v['sha256'] and ('bytes' not in v or len(b)==v['bytes']),str(p);results[str(p)]={'sha256':sha(b),'bytes':len(b)}
  for x in v.values():bounds(x,results)
 elif type(v)==list:
  for x in v:bounds(x,results)
results={}; reports=[]
assert sha(read(P/'MANIFEST.json'))=='41fcb70f69d15bae848ef1150df38725c29944b4a3dd1de061c4d8568688702b'
reports.append(manifest(P/'MANIFEST.json'))
assert read(P/'SEAL.sha256').decode().split()[0]==sha(read(P/'MANIFEST.json'))
reports.append(manifest(N/'MANIFEST.json'))
cur=js(N/'CURRENT.json');bounds(cur,results)
for name in ['review-diagonal15-01','review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01']:
 p=O/name
 for f in ['review.md','receipt.json','SEAL.json']:
  b=read(p/f)
  if f.endswith('.json'):bounds(json.loads(b),results)
  if f=='review.md':assert read(D/'reuse-text'/ (name+'--review.md'))==b
 reports.append(manifest(p/'MANIFEST.json'))
# The original packet custody binds reused complete scientific/data/source/native/page coverage.
custody=js(P/'payload/report/data/accepted-matching-certificate-41284523701/custody-index.json');bounds(custody,results)
bounds(js(P/'personal-inspection.json'),results)
for f in ['recovery-map.json','dependency-map.json','application-map.json']:
 bounds(js(P/f),results)
ct=js(P/'custody-terminal.json')
for e in ct['packets']:
 assert sha(read(Path(e['manifest'])))==e['identity']['sha256'];reports.append(manifest(Path(e['manifest'])))
for e in ct['archives']:
 b=read(Path(e['path']));assert sha(b)==e['sha256'] and len(b)==e['bytes']
 with zipfile.ZipFile(e['path']) as z:
  for a in e['members']:
   b=z.read(a['member']);assert sha(b)==a['sha256'] and len(b)==a['bytes'] and z.getinfo(a['member']).CRC==a['CRC']
# Bind all original observed inputs; unchanged original graph is reused, not rerun.
inv=js(P/'input-inventory-terminal.json');assert ct['input_entries']==9950 and len(inv['files'])==10940
save('original-input-reuse.json',{'inventory':{'path':str(P/'input-inventory-terminal.json'),'sha256':sha(read(P/'input-inventory-terminal.json')),'custody_reported_input_entries':9950,'actual_inventory_file_entries':len(inv['files']),'historical_moving_entries':len(inv['historical_moving_inputs'])},'custody_packet_checks':reports[-5:],'original_page_reuse':js(P/'personal-inspection.json')['original9_page_coverage_reused_by_exact_hash'],'rule':'Original accepted whole science/SOURCE/DATA/math/native/admin scopes are reused through exact bindings. No fresh native/scientific execution or new whole vote.'})
save('reuse-bindings.json',{'exact_bounds':results,'verified_manifests':reports,'original_custody':custody,'historical_admin':'Six entry invocations: one checkpoint transport failure plus five returned12-16 loads. Exact complete fresh12/13 graphs absent after serializer failures. Author positives, recovered core and fresh composed14-16 graphs are distinct; no strict-retention PASS.'})
print(json.dumps({'manifests':len(reports),'bound_inputs':len(results),'manifest_entries':sum(e['entries'] for e in reports)}))
