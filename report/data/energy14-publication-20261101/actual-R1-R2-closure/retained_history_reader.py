from readers import *
original_inputs=js(OLD/'INPUT_MANIFEST.json')['files']
selected={p:v for p,v in original_inputs.items() if any(x in p for x in ['/energy14-report-preview-01/','/energy14-spacing-report-preview-01/','/energy14-application-01/','/energy14-report-edit-01/','/energy14-spacing-fix-01/'])}
assert selected
for path,v in selected.items():assert info(path)==v,path
put('retained-energy14-history-exact.json',selected)
for name in ['ROOT-ADOPTIONS.json','ROOT-14-scip-finite-energy-cover-adoption.json','ROOT-review-integrity-and-retention-disposition.json']:
    f=R/'report/data/energy14-publication-20261101'/name
    (O/(name+'.read')).write_bytes(read(f))
put('retention-scope.json',dict(prior_energy14_attempt_files_unchanged=len(selected),original_failed_noindentSeparate_and_spacing_successor_preserved=True,original_index_and_bridge_exact=True,reused_coverage='All other complete original energy14 scope reused, including full scientific/native/source/math/admin evidence and prior failures, limits, clocks, scope-specific votes and stderr-retention exception. No prior author/ROOT program executed or imported; only fresh readers and LaTeX/PDF tools.',cleanup='No deletions, zero bytes freed. Out-of-scope seven-byte reviewer file remains intact; see reviewer-write-boundary-incident.json. No strict parent-permissions, zero-parent-deletion, strict-retention, net-storage or reviewer output-boundary compliance certification.'))
print('Retained parent energy14 history hashes exact:',len(selected))
