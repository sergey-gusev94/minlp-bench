"""Seal the immutable proposal payload; never write to shared inputs."""
from pathlib import Path
import collections
import hashlib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent

def sha(b):
    return hashlib.sha256(b).hexdigest()

def dump(path, value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')

# Explicit subprocess avoids importing the verifier and creating bytecode caches.
result = subprocess.run([sys.executable,str(HERE/'verify_proposal.py')],capture_output=True,check=True)
verification = json.loads(result.stdout)
(HERE/'final-verification.json').write_bytes(result.stdout)
entries = []
for p in sorted(HERE.rglob('*')):
    if not p.is_file():
        continue
    rel = p.relative_to(HERE).as_posix()
    if rel in ('packet-manifest.json','ready.json'):
        continue
    b = p.read_bytes()
    entries.append({'path':rel,'bytes':len(b),'sha256':sha(b)})
dump(HERE/'packet-manifest.json',{'schema':1,'scope':'All publication and support artifacts except this manifest and the binding ready.json (noncircular envelope). No file omissions in the original packet inventory.',
    'files':entries})
app = (HERE/'application-manifest.json').read_bytes()
dump(HERE/'ready.json',{'schema':1,'status':'READY FOR ROOT APPLICATION AND SEPARATE ACTUAL-REPORT REVIEW',
    'required_parent_commit':'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548',
    'packet_manifest':{'path':'packet-manifest.json','sha256':sha((HERE/'packet-manifest.json').read_bytes()),'files':len(entries)},
    'application_manifest':{'path':'application-manifest.json','sha256':sha(app),'new_files':len(json.loads(app)['files'])},
    'originals_and_reviews_unchanged':True,'verification':verification,
    'gates':{'existing_whole_packet_reviews':'IM06 2 / BT12 2; bounded accepted theory and deferral only',
        'new_whole_actual_integration_reviews':0,'actual_report_publication':False,
        'ROOT_metadata_and_renewed_pin':'pending ROOT','official_DATA':False,
        'accepted_measurement':False,'native_qualified':{'discopt':False,'scip':False},
        'source_cost':{'IM06':{'discopt':False,'scip':False},'BT12':{'discopt':False,'scip':False}},
        'ready_for_code':False,'ready_for_implementation':False,'production_started':False,
        'speed_judgment':'unknown; no qualified benefit'},
    'preserved_main_counts':{'topics':22,'implementations':43,'ON':13,'OFF':30},
    'family_inventory':45,'source_history':'HN only; no R2 admission; no successor descriptor or pin modification',
    'children_spawned':0,'scientific_checker_or_capture_reruns':0,'native_runs':0,
    'remote_PR_workflow_dispatch_merge_operations':0,'shared_report_original_packet_or_solver_writes':0,
    'ROOT_next':'Copy the 286 manifest-listed new files, insert the two includes before appendix, handle actual metadata and renewed pin, build/read back the actual report and obtain TWO fresh independent whole-actual integration reviews. Native release remains separate.'})
# Verify the final support/application seal without executing any enclosed artifact.
for e in entries:
    b = (HERE/e['path']).read_bytes()
    assert len(b) == e['bytes'] and sha(b) == e['sha256'], e['path']
print(json.dumps({'status':'PASS','packet_manifest_sha256':sha((HERE/'packet-manifest.json').read_bytes()),
    'ready_sha256':sha((HERE/'ready.json').read_bytes()),'sealed_files':len(entries),
    'application_files':len(json.loads(app)['files'])}))
