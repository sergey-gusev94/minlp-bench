"""Fresh final acyclic seal; stdout is not written inside the sealed output tree."""
import hashlib
import json
import pathlib

O=pathlib.Path(__file__).parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,d):
    with (O/n).open('x') as f:json.dump(d,f,indent=2,sort_keys=True);f.write('\n')

write('sealing-incident.json',{'superseded_controls':['output-manifest.json','receipt.json','SEAL.json'],'finding':'The first manifest included finalize.log before its final stdout write. Its recorded empty-log hash is stale. All first controls/program/log bytes remain unchanged as failed sealing evidence. Use FINAL-MANIFEST.json, FINAL-RECEIPT.json and FINAL-SEAL.json.','scientific_or_SOURCE_evidence_changed':False,'disposition':'New final seal excludes its three acyclic controls. No final output is redirected into the sealed tree.'})
exclude={'FINAL-MANIFEST.json','FINAL-RECEIPT.json','FINAL-SEAL.json'}
files={str(p.relative_to(O)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(O.rglob('*')) if p.is_file() and p.name not in exclude}
write('FINAL-MANIFEST.json',{'schema':1,'payload_files':files,'excluded_acyclic_controls':sorted(exclude),'superseded_controls_retained_as_evidence':True})
receipt=json.loads((O/'receipt.json').read_bytes())
receipt['manifest_sha256']=sha(O/'FINAL-MANIFEST.json')
receipt['superseded_first_seal']=True
receipt['own_sealing_incident_sha256']=sha(O/'sealing-incident.json')
receipt['final_controls']=['FINAL-MANIFEST.json','FINAL-RECEIPT.json','FINAL-SEAL.json']
write('FINAL-RECEIPT.json',receipt)
write('FINAL-SEAL.json',{'schema':1,'manifest_sha256':sha(O/'FINAL-MANIFEST.json'),'receipt_sha256':sha(O/'FINAL-RECEIPT.json'),'controls_excluded_from_payload_manifest':sorted(exclude),'acyclic':True})
assert all(sha(O/n)==r['sha256'] for n,r in files.items())
assert json.loads((O/'FINAL-SEAL.json').read_bytes())['manifest_sha256']==sha(O/'FINAL-MANIFEST.json')
print(json.dumps({'verdict':'PASS','payload_files':len(files),'receipt_sha256':sha(O/'FINAL-RECEIPT.json'),'seal_sha256':sha(O/'FINAL-SEAL.json')}))
