from readers import *
import difflib

task=P.parent/'TASK.md'
common=P.parents[2]/'ROOT-next-publication-and-intake-20261101/COMMON.md'
assert info(task)['sha256']=='dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'
assert info(common)['sha256']=='6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'
for src,name in [(task,'TASK.md.read'),(common,'COMMON.md.read')]:
    (O/name).write_bytes(read(src))
for name in ['review.md','receipt.json','MANIFEST.json','SEAL.json','ATTEMPTS.json']:
    (O/('original-'+name)).write_bytes(read(OLD/name))
manifest=js(OLD/'MANIFEST.json')
for rel,v in manifest['files'].items():
    no_links(OLD/rel)
    assert info(OLD/rel)==v,rel
actual={str(f.relative_to(OLD)) for f in OLD.rglob('*') if f.is_file()}
assert actual==set(manifest['files'])|{'MANIFEST.json','SEAL.json'}
seal=js(OLD/'SEAL.json')
for k in ['manifest','review','receipt','input_manifest']:
    v=seal[k]; assert info(v['path'])=={a:v[a] for a in ['sha256','bytes']}
assert seal['verdict']=='REQUEST_CHANGES'
assert info(OLD/'review.md')['sha256']=='f7e7ffae73e0d9dc54aa042348f6095b1eead3cfe0036d427707e88aae603a06'
authority=js(P/'ROOT-energy14-extra-closure-authority.json')
subject=js(P/'energy14-closure-subject-01.json')
assert authority['closure_count_for_this_extension']==1
for rel,v in subject['files'].items():
    no_links(R/rel)
    assert info(R/rel)==v,rel
assert info(subject['actual_preview']['path'])['sha256']==subject['actual_preview']['sha256']
put('frozen-subject-verified.json',dict(subject=info(P/'energy14-closure-subject-01.json'),authority=info(P/'ROOT-energy14-extra-closure-authority.json'),files=subject['files'],actual_preview=subject['actual_preview']))

journal=P/'energy14-R1-R2-correction-01'
j=js(journal/'correction.json')
jfiles={str(f.relative_to(journal)):info(f) for f in journal.rglob('*') if f.is_file()}
put('correction-journal-hashes.json',jfiles)
for rel in ['report/main.tex','report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex']:
    before=read(journal/'preimages'/rel).decode()
    after=read(journal/'postimages'/rel).decode()
    assert after.encode()==read(R/rel)
    original=js(OLD/'R-entry-inventory.json')[rel]
    assert info(journal/'preimages'/rel)==original
    (O/(Path(rel).name+'.diff')).write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='original-review/'+rel,tofile='corrected/'+rel)))

entry=guards('entry')
put('entry-guards.json',entry)
inv=inventory()
put('R-entry-inventory.json',inv)
prior=js(OLD/'R-entry-inventory.json')
changed={k:dict(before=prior[k],after=inv[k]) for k in prior if k in inv and prior[k]!=inv[k]}
added={k:v for k,v in inv.items() if k not in prior}
removed=[k for k in prior if k not in inv]
expected_changed={'report/main.tex','report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex'}
expected_added={'report/data/energy14-corrected-publication-20261101/current-conclusion-status.tex','report/data/energy14-publication-20261101/current-INDEX.md','report/chapters/evidence/scip-finite-energy-cover-b4-current-integration-advice-41283603771-canonical-14-spacing-current.tex'}
put('R-delta-versus-original-review.json',dict(changed=changed,added=added,removed=removed))
assert set(changed)==expected_changed and set(added)==expected_added and not removed

oldinputs=js(OLD/'INPUT_MANIFEST.json')['files']
postprefix=str(P/'energy14-application-01/postimages')+'/'
canonical={k[len(postprefix):]:v for k,v in oldinputs.items() if k.startswith(postprefix)}
assert len(canonical)==68
for rel,v in canonical.items():
    assert inv[rel]==v==info(Path(postprefix)/rel),rel
put('canonical68-exact.json',canonical)
critical=[k for k in prior if k.startswith('report/tools/') or k.startswith('report/preamble/') or k.startswith('report/features/generated/') or k.startswith('report/data/source-history/') or k.startswith('report/baselines/')]
assert all(inv[k]==prior[k] for k in critical)
put('unchanged-critical-hashes.json',{k:inv[k] for k in critical})
put('original-review-integrity.json',dict(payload_files=len(manifest['files']),payload_bytes=sum(v['bytes'] for v in manifest['files'].values()),complete_exhaustive=True,detached_seal_edges_exact=True,original_verdict=seal['verdict'],completed_UTC=js(OLD/'receipt.json')['completed_UTC'],sealed_UTC=seal['sealed_UTC'],stderr_retention_exception_unwaived=True,all_other_scope_reused=True,canonical68_unchanged=True,unchanged_report_files=len(prior)-len(changed),critical_files_unchanged=len(critical),new_loader_calls=0))
print(json.dumps(dict(original_payloads_verified=len(manifest['files']),subject_files_verified=len(subject['files']),changed=list(changed),added=list(added),canonical_postimages_exact=len(canonical),critical_files_unchanged=len(critical),guards=entry)))
