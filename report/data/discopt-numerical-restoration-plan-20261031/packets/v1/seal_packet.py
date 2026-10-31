"""Seal the completed private packet, with a strictly acyclic hash graph."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

P=Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(name,obj):
    (P/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')

def entries_match(files):
    for name,e in files.items():
        p=P/name
        assert p.stat().st_size==e['bytes'] and digest(p)==e['sha256'],name

subject=json.loads((P/'REVIEW-SUBJECT.json').read_text())
entries_match(subject['files'])
subject_hash=digest(P/'REVIEW-SUBJECT.json')
assert subject_hash=='24e8051fa0fd5f813b7298f8d5fce9861f77a3c58329b9d0af9a148e423e8d5f'
reviews={}
for role in ['a','b']:
    rp=P/f'reviews/{role}/receipt-r1.json'
    r=json.loads(rp.read_text())
    assert r['verdict']=='PASS' and not r.get('required_findings'),role
    assert r['subject_sha256']==subject_hash,role
    assert r['ready_for_code'] is False
    assert r.get('subject_files',r.get('reviewed_files'))==subject['files'],role
    review_hash=r.get('review_sha256',r.get('outputs',{}).get('review-r1.md',{}).get('sha256'))
    assert digest(P/f'reviews/{role}/review-r1.md')==review_hash,role
    for n,e in r.get('outputs',{}).items():
        assert (P/f'reviews/{role}'/n).stat().st_size==e['bytes'] and digest(P/f'reviews/{role}'/n)==e['sha256']
    reviews[role]=dict(reviewer=r['reviewer'],receipt=str(rp.relative_to(P)),receipt_sha256=digest(rp),review_sha256=review_hash,verdict='PASS',required_findings=[])
assert reviews['a']['reviewer']!=reviews['b']['reviewer']
results=json.loads((P/'checks/results.json').read_text())
assert results['status']=='PASS' and results['checks']==len(results['records'])==234
assert all(r['passed'] for r in results['records'])
assert results['script_sha256']==digest(P/'checks/exact_checks.py')
page=json.loads((P/'page-inspection.json').read_text())
assert sum(v['pages'] for v in page['pdfs'].values())==9
for n,v in page['pdfs'].items():
    assert digest(P/n)==v['sha256']
    for i in v['inspection']:
        assert i['personally_viewed'] and i['legible'] and not i['clipped_or_missing_content']
        assert digest(P/i['image'])==i['image_sha256']
bindings=json.loads((P/'input-bindings.json').read_text())
for e in bindings['files']:
    assert (P/e['path']).stat().st_size==e['bytes'] and digest(P/e['path'])==e['sha256']
# Verify external authorization identities again without executing their contents.
auth=json.loads((P/'inputs/authorization/ROOT-authorizations.json').read_text())
for name,h in auth['input_bindings'].items():
    assert digest(Path(name))==h,name
for n,h in [('SEAL.json','bb81d83b84c3e918e55fbac1c0a93e9637d4e32ee04b22a0d0a45184f2c5fd0b'),('MANIFEST.json','9017831ae14abe6308271b0af17670e83415dafa691d1dee2309e059f33dde02'),('THEORY-TASK.md','ed80a628c42ce4958780acd3107469bcdf9a126d9558db0dbf2858064be61254')]:
    assert digest(P/'inputs/authorization'/n)==h
# Payload manifest excludes only the three terminal controls: no self-hash or cycles.
controls={'MANIFEST.json','RECEIPT.json','SEAL.json'}
files={}
for p in sorted(P.rglob('*')):
    if p.is_file() and str(p.relative_to(P)) not in controls:
        assert not p.is_symlink(),str(p)
        files[str(p.relative_to(P))]=dict(bytes=p.stat().st_size,sha256=digest(p))
manifest=dict(schema=1,scope='Complete private theory packet, inputs, final review subject, independent reviews, preimages, logs, renderings and handoff',files=files,excluded_terminal_controls=sorted(controls))
write('MANIFEST.json',manifest)
receipt=dict(schema=1,utc=datetime.now(timezone.utc).isoformat(),status='SEALED_PRIVATE_THEORY_PACKET_TWO_SCOPED_MATHEMATICAL_PASSES',author='/root',
    manifest_sha256=digest(P/'MANIFEST.json'),review_subject_sha256=subject_hash,reviews=reviews,
    author_specification_checks=234,reviewer_b_independent_checks=89,component_pages_personally_inspected=9,verified_static_seed_payloads=bindings['seed_payloads_verified'],acquired_input_files=len(bindings['files']),
    supplied_authorization_hashes_verified=True,immutable_baseline='8740242d1688072bd9b444cc106a5b2370ccad86',immutable_candidate='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c',
    authenticated_results_publication_head=auth['publication_head'],source25_unchanged_proofs_reused=True,
    scope='Changed numerical-primal/scalar mathematics, adverse exact fixtures, report-ready private LaTeX and bounded affine LP/MILP owner/API/test/cost plan; no solver implementation',
    native_solver_build_test_execution=False,solver_imports=0,archived_program_executions=0,diagnostic_solves=0,production_or_shared_report_changes=False,external_actions=0,
    independent_final_reviewer_roles=2,implementation_children=0,required_findings=[],ready_for_code=False,
    actual_ROOT_report_gate='PENDING',explicit_production_release='PENDING',both_feature_holds_remain=True,SCIP_exact_transition_authorization_received=False,
    baseline_default_tag_epoch_registry_ledger_advice_changed=False,all45_families_and_measured_counts_unchanged=True,
    corpus_speed_coverage_or_new_finish_claim=False,limitations='See scope-and-limitations.md and review-dispositions.md; checks are specification evidence, not production qualification')
write('RECEIPT.json',receipt)
seal=dict(schema=1,acyclic=True,manifest_sha256=digest(P/'MANIFEST.json'),receipt_sha256=digest(P/'RECEIPT.json'),
    graph='SEAL -> RECEIPT, MANIFEST; RECEIPT -> MANIFEST and reviewed payloads; MANIFEST -> payload files. The manifest excludes all three terminal controls. No payload hashes terminal controls.',ready_for_code=False)
write('SEAL.json',seal)
entries_match(files)
assert digest(P/'MANIFEST.json')==seal['manifest_sha256'] and digest(P/'RECEIPT.json')==seal['receipt_sha256']
print(json.dumps(dict(status=receipt['status'],payload_files=len(files),seal_sha256=digest(P/'SEAL.json'),manifest_sha256=seal['manifest_sha256'],receipt_sha256=seal['receipt_sha256'],ready_for_code=False),indent=2))
