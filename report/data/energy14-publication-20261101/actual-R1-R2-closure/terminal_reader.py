from readers import *
from integrity_remaining_02 import inventory_compatible
entry=js(O/'entry-guards.json')
end=guards('terminal')
assert entry==end
inv,links=inventory_compatible()
assert inv==js(O/'R-entry-inventory.json')
assert links==js(O/'retained-unrelated-preparation-symlinks.json')
put('R-terminal-inventory.json',inv)
subject=js(P/'energy14-closure-subject-01.json')
for rel,v in subject['files'].items():assert info(R/rel)==v,rel
assert info(subject['actual_preview']['path'])['sha256']==subject['actual_preview']['sha256']
oldmanifest=js(OLD/'MANIFEST.json')
for rel,v in oldmanifest['files'].items():assert info(OLD/rel)==v,rel
for name in ['review.md','receipt.json','MANIFEST.json','SEAL.json','ATTEMPTS.json']:
    assert info(OLD/name)==info(O/('original-'+name))
for rel,v in js(O/'correction-journal-hashes.json').items():assert info(P/'energy14-R1-R2-correction-01'/rel)==v
for path,v in js(O/'retained-energy14-history-exact.json').items():assert info(path)==v
end.update(R_report_inventory_unchanged=True,R_status_unchanged=True,inventory_files=len(inv),original_review_all_payloads_unchanged=True,frozen_subject_exact=True,correction_journal_exact=True,reviewer_R_mutations=0,reviewer_deletions=0,freed_bytes=0,reviewer_output_boundary_compliant=False,reviewer_out_of_scope_created_file=js(O/'reviewer-write-boundary-incident.json'))
put('terminal-guards.json',end)
print(json.dumps(end))
