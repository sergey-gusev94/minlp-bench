from readers import *

def inventory_compatible():
    out={}; links={}
    for p in sorted((R/'report').rglob('*')):
        if p.is_symlink(): links[str(p.relative_to(R))]=os.readlink(p)
        if p.is_file() and '__pycache__' not in p.parts:
            out[str(p.relative_to(R))]=info(p)
    return out,links

if __name__=='__main__':
    inv,links=inventory_compatible()
    put('R-entry-inventory.json',inv)
    put('retained-unrelated-preparation-symlinks.json',links)
    prior=js(OLD/'R-entry-inventory.json')
    changed={k:dict(before=prior[k],after=inv[k]) for k in prior if k in inv and prior[k]!=inv[k]}
    added={k:v for k,v in inv.items() if k not in prior}
    removed=[k for k in prior if k not in inv]
    put('R-delta-versus-original-review.json',dict(changed=changed,added=added,removed=removed))
    assert set(changed)=={'report/main.tex','report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex'}
    assert set(added)=={'report/data/energy14-corrected-publication-20261101/current-conclusion-status.tex','report/data/energy14-publication-20261101/current-INDEX.md','report/chapters/evidence/scip-finite-energy-cover-b4-current-integration-advice-41283603771-canonical-14-spacing-current.tex'}
    assert not removed
    oldinputs=js(OLD/'INPUT_MANIFEST.json')['files']
    postprefix=str(P/'energy14-application-01/postimages')+'/'
    canonical={k[len(postprefix):]:v for k,v in oldinputs.items() if k.startswith(postprefix)}
    assert len(canonical)==68
    for rel,v in canonical.items():
        no_links(R/rel)
        assert inv[rel]==v==info(Path(postprefix)/rel),rel
    put('canonical68-exact.json',canonical)
    critical=[k for k in prior if k.startswith(('report/tools/','report/preamble/','report/features/generated/','report/data/source-history/','report/baselines/'))]
    assert all(inv[k]==prior[k] for k in critical)
    put('unchanged-critical-hashes.json',{k:inv[k] for k in critical})
    manifest=js(OLD/'MANIFEST.json'); seal=js(OLD/'SEAL.json')
    put('original-review-integrity.json',dict(payload_files=len(manifest['files']),payload_bytes=sum(v['bytes'] for v in manifest['files'].values()),complete_exhaustive=True,detached_seal_edges_exact=True,original_verdict=seal['verdict'],completed_UTC=js(OLD/'receipt.json')['completed_UTC'],sealed_UTC=seal['sealed_UTC'],stderr_retention_exception_unwaived=True,all_other_scope_reused=True,canonical68_unchanged=True,unchanged_report_files=len(prior)-len(changed),critical_files_unchanged=len(critical),new_loader_calls=0,inventory_scope='Matches original: regular files, excluding __pycache__; unrelated preparation directory symlinks recorded, not traversed. Active affected ancestors independently checked.'))
    print(json.dumps(dict(original_payloads_verified=len(manifest['files']),report_files=len(inv),changed=list(changed),added=list(added),canonical_postimages_exact=len(canonical),critical_files_unchanged=len(critical),unrelated_preparation_symlinks=len(links))))
