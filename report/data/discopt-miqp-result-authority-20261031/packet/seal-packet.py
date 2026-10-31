from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
skip={'target','venv','wheels','wheels-r2','wheels-r3'}
terminal={'MANIFEST.json','ready.json','SEAL.json'}
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,obj): (root/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
files={}
for p in sorted(root.rglob('*')):
    r=p.relative_to(root)
    if not p.is_file() or r.parts[0] in skip or str(r) in terminal: continue
    files[str(r)]={'bytes':p.stat().st_size,'sha256':digest(p)}
write('MANIFEST.json',{'schema':1,'files':files,'external_private_dirs':sorted(skip),'external_binary_inventory':'binary-inventory.json','excluded_terminal_controls':sorted(terminal)})
receipts=['reviews/reviewer-one/receipt-r2.json','reviews/reviewer-two/receipt-final.json']
for r in receipts:
    x=json.loads((root/r).read_text())
    assert x['verdict']=='SOURCE PASS' and x['unconditional'] and x['head']=='f0fc221337af632b80a356d902f724e136b92527'
qualification=json.loads((root/'qualification.json').read_text())
write('ready.json',{'schema':1,**qualification,'manifest_sha256':digest(root/'MANIFEST.json'),'final_review_receipts':{r:digest(root/r) for r in receipts},'preservation_final_sha256':digest(root/'preservation-final.json'),'source_map_sha256':digest(root/'source-map.json'),'runtime_sha256':digest(root/'runtime-r3.json'),'sealed_graph':'SEAL -> ready, MANIFEST; ready -> MANIFEST and payload receipts; MANIFEST -> payloads. Terminal controls excluded from MANIFEST. No back edge.'})
write('SEAL.json',{'schema':1,'acyclic':True,'manifest_sha256':digest(root/'MANIFEST.json'),'ready_sha256':digest(root/'ready.json'),'SOURCE_ready':True,'activation_ready':False,'payload_count':len(files)})
# Independent readback of every manifest edge and terminal edge.
m=json.loads((root/'MANIFEST.json').read_text());s=json.loads((root/'SEAL.json').read_text());r=json.loads((root/'ready.json').read_text())
for name,rec in m['files'].items():
    p=root/name; assert p.stat().st_size==rec['bytes'] and digest(p)==rec['sha256'],name
assert not terminal & m['files'].keys()
assert s['manifest_sha256']==r['manifest_sha256']==digest(root/'MANIFEST.json')
assert s['ready_sha256']==digest(root/'ready.json')
for name,h in r['final_review_receipts'].items(): assert digest(root/name)==h
print(json.dumps({'verified_payloads':len(files),'seal_sha256':digest(root/'SEAL.json'),'ready_sha256':digest(root/'ready.json'),'manifest_sha256':digest(root/'MANIFEST.json')},indent=2))
