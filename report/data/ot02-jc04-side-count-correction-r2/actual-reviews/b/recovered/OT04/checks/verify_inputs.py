"""Independent metadata check; no captured code is imported or executed."""
from pathlib import Path
import hashlib,json,tarfile,time
O=Path(__file__).resolve().parents[1];start=time.monotonic()
entries=json.loads((O/'evidence/input-manifest.json').read_text())
for e in entries:
 b=(O/e['copy']).read_bytes();assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
m=json.loads((O/'evidence/ab5/approved-source-manifest.json').read_text())
verified={}
for p in (O/'evidence/ab5').glob('*.c'):
 digest=hashlib.sha256(p.read_bytes()).hexdigest();assert m['tracked_files_sha256']['src/scip/'+p.name]==digest;verified[p.name]=digest
assert m['candidate_source']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
manifest=json.loads((O/'evidence/companion/archive/manifest.json').read_text());expected={x['path']:x for x in manifest['files']};seen={};total=0
with tarfile.open(O/'evidence/companion/wrapper/evidence-companion.tar.gz','r:gz') as tf:
 for member in tf:
  if not member.isfile():continue
  name=member.name
  assert name.startswith('quadratic-intersection-evidence/')
  name=name[len('quadratic-intersection-evidence/'):]
  assert member.size<=16*1024**2
  b=tf.extractfile(member).read();total+=len(b);assert total<=128*1024**2
  seen[name]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
for name,e in expected.items():assert seen[name]=={k:e[k] for k in ['sha256','bytes']},name
extra=set(seen)-set(expected);assert extra=={'manifest.json'},extra
out={'copied_input_files':len(entries),'copied_input_bytes':sum(x['bytes'] for x in entries),'approved_commit':m['candidate_source'],'approved_tree':m['tree'],'source_hashes':verified,'compact_archive_verified_members':len(expected),'archive_extra_self_manifest':sorted(extra),'archive_expanded_file_bytes':total,'scope':'metadata only; no mathematical certificate or old-program replay','seconds':time.monotonic()-start}
(O/'checks/input-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
