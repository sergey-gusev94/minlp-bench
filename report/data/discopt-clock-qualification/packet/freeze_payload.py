"""Freeze the complete evidence payload; review and seal metadata are separate."""
from pathlib import Path
import datetime,hashlib,json,subprocess,sys
O=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=subprocess.run([sys.executable,'-B',str(O/'verify_saved.py')],cwd=O,
    stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
(O/'saved-verification.stdout').write_text(p.stdout)
(O/'saved-verification.stderr').write_text(p.stderr)
assert p.returncode==0,p.stderr
verification=json.loads(p.stdout)
(O/'saved-verification.json').write_text(json.dumps(verification,indent=2)+'\n')
files=[]
excluded={'payload-manifest.json','freeze.json','ready.json','seal-verification.json'}
for path in sorted(O.rglob('*')):
    if not path.is_file():continue
    rel=path.relative_to(O)
    if rel.parts[0]=='reviews' or str(rel) in excluded:continue
    files.append({'path':str(rel),'sha256':sha(path),'bytes':path.stat().st_size})
manifest={'schema':1,'scope':'Complete frozen corrective OFF evidence, reports, retained prior evidence, actual source/native/clock records, scripts and failures. Reviews and final seal metadata are separately bound.',
          'files':files}
m=O/'payload-manifest.json';m.write_text(json.dumps(manifest,indent=2)+'\n')
freeze={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'payload_manifest':'payload-manifest.json','payload_manifest_sha256':sha(m),
    'files':len(files),'scientific_payload_frozen_before_whole_reviews':True,
    'new_native_observations':16,'native_reruns_permitted_after_freeze':False,
    'report_fragment':'report-ready.tex','shared_report_integrated':False,
    'checkout_restoration_receipt':'checkout-restoration.json'}
(O/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps(freeze))
