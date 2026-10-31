"""Fresh packet-integrity reader. No native archive or archived program execution."""
import pathlib,json,hashlib,subprocess,datetime
P=pathlib.Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def record(f):
 b=f.read_bytes();return dict(path=str(f.relative_to(P)),bytes=len(b),sha256=sha(b))
def put(name,x):(P/name).write_text(json.dumps(x,indent=2)+'\n')
for name,want in [('BINARY-SQUARE-REACH-TASK.md','7c2de83c6022252b69b4ccf76e064eacd4628bb08e24b49f3cedc7db530cf628'),('AUTHORITY.json','a334473495b5dc3d6796adfc2fccd2af230087cc08528a479d8545adf9090b27')]:assert sha((P/'inputs/controls'/name).read_bytes())==want
for v in json.loads((P/'input-bindings.json').read_text()):
 f=P/v['path'];assert f.stat().st_size==v['bytes'] and sha(f.read_bytes())==v['sha256'],str(f)
subject=json.loads((P/'REVIEW-SUBJECT.json').read_text())
for v in subject['files']:
 f=P/v['path'];assert f.stat().st_size==v['bytes'] and sha(f.read_bytes())==v['sha256'],str(f)
r=json.loads((P/'reviews/receipt.json').read_text());assert r['ready_for_code'] is False and r['actual_report_integration_reviewed'] is False
assert r['status'].startswith('ACCEPT_PRIVATE_') and r['findings']['required_unresolved']==[]
for name,v in r['artifacts'].items():
 f=P/'reviews'/name;assert f.stat().st_size==v['bytes'] and sha(f.read_bytes())==v['sha256'],str(f)
# Author independently checks exact subject anchor regardless of receipt schema.
assert sha((P/'REVIEW-SUBJECT.json').read_bytes()) in (P/'reviews/receipt.json').read_text()
protected=json.loads((P/'inputs/authority/5-preserved-worktree.json').read_text());records=[]
for name,want in protected['files'].items():
 f=pathlib.Path(protected['root'])/name;b=f.read_bytes();assert sha(b)==want;records.append(dict(path=name,sha256=want))
staged=subprocess.check_output(['git','-C',protected['root'],'diff','--cached','--name-only','-z']).decode().split('\0');assert not set(staged).intersection(protected['files'])
put('protected-after.json',dict(count=len(records),files=records,staged_protected=[],matches_before=records==json.loads((P/'protected-before.json').read_text())['files'],historical_native_archive_rehashed=False))
assert json.loads((P/'protected-after.json').read_text())['matches_before']
terminal={'MANIFEST.json','RECEIPT.json','SEAL.json'}
files=[record(f) for f in sorted(P.rglob('*')) if f.is_file() and f.relative_to(P).as_posix() not in terminal]
put('MANIFEST.json',dict(schema=1,files=files,graph='MANIFEST -> all payloads except MANIFEST/RECEIPT/SEAL; no reverse or self edges'))
put('RECEIPT.json',dict(schema=1,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='SEALED_PRIVATE_RESEARCH_DEFERRAL',manifest_sha256=sha((P/'MANIFEST.json').read_bytes()),review_subject_sha256=sha((P/'REVIEW-SUBJECT.json').read_bytes()),review_receipt_sha256=sha((P/'reviews/receipt.json').read_bytes()),review_report_sha256=sha((P/'reviews/review.md').read_bytes()),protected_files=476,protected_hash_mismatches=[],staged_protected=[],ready_for_code=False,actual_report_integration_reviewed=False,report_integration_pending=True,actual_native_consumers='UNKNOWN',native_execution=False,experiment=False,performance_vote=False))
put('SEAL.json',dict(schema=1,manifest_sha256=sha((P/'MANIFEST.json').read_bytes()),receipt_sha256=sha((P/'RECEIPT.json').read_bytes()),review_subject_sha256=sha((P/'REVIEW-SUBJECT.json').read_bytes()),acyclic=True,graph='SEAL -> RECEIPT,MANIFEST,REVIEW-SUBJECT; RECEIPT -> MANIFEST and review payloads; MANIFEST -> payloads only; REVIEW-SUBJECT -> reviewed payloads only',ready_for_code=False,actual_report_integration_reviewed=False,report_integration_pending=True))
# Final graph/hash verification, no post-seal writes.
for v in json.loads((P/'MANIFEST.json').read_text())['files']:
 f=P/v['path'];assert f.stat().st_size==v['bytes'] and sha(f.read_bytes())==v['sha256']
seal=json.loads((P/'SEAL.json').read_text());assert sha((P/'MANIFEST.json').read_bytes())==seal['manifest_sha256'] and sha((P/'RECEIPT.json').read_bytes())==seal['receipt_sha256']
print(json.dumps(dict(seal_sha256=sha((P/'SEAL.json').read_bytes()),manifest_payloads=len(files),review_subject_files=len(subject['files']),protected_files=476,ready_for_code=False,actual_report_integration_reviewed=False),indent=2))
