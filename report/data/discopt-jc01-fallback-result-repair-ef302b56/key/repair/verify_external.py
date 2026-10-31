import hashlib,json
from pathlib import Path
O=Path(__file__).parent;B=O.parent.parent;old=O.parent/'discopt-jc01-source-certificate';intake=B/'benchmarks/discopt-jc01-41125218340/intake/independent-20261030'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
deps=json.loads((old/'test-dependency-inventory.json').read_text())
for e in deps:
 p=old/e['path'];assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes']
receipt=json.loads((intake/'receipt.json').read_text());canonical=[]
for e in receipt['canonical_files']:
 p=Path(e['path']);assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes'];canonical.append(e)
zipdata=receipt['canonical_artifact_zip'];assert sha(Path(zipdata['path']))==zipdata['sha256']
original=json.loads((old/'source.json').read_text())
assert original['head']=='bd5948afd2051bf44833dd07fbbbf405dbbea83c'
results={'status':'PASS','old_subject_and_all_histories':'authentication.json','optional_dependency_entries_verified':len(deps),'canonical_old_measurement_unchanged':canonical,'zip_unchanged':zipdata,'old_data_status':'PRELIMINARY_UNACCEPTED; no DATA vote transfer','programs_executed':'new read-only stdlib custody code only; no archived program import/execution'}
(O/'external-final.json').write_text(json.dumps(results,indent=2)+'\n');print('PASS',len(deps),len(canonical))
