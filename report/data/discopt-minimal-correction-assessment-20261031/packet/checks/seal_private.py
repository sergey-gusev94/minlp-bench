"""Seal this private research packet only; no solver/archive code execution."""
from pathlib import Path
import hashlib
import json
out=Path(__file__).resolve().parents[1]
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def write(name,value):
    (out/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
subject=out/'REVIEW-SUBJECT-r2.json'
spec=json.loads(subject.read_bytes())
for name,expected in spec['files'].items():
    path=out/name
    assert path.stat().st_size==expected['bytes'] and digest(path)==expected['sha256'],name
reviews={}
for role in ['math-result','ownership-cost']:
    receipt=out/'reviews'/role/'receipt-r2.json'
    report=out/'reviews'/role/'review-r2.md'
    assert receipt.is_file() and report.is_file()
    vote=json.loads(receipt.read_bytes())
    assert vote.get("status",vote.get("vote"))=="PASS"
    assert vote["subject_sha256"]==digest(subject)
    assert not vote.get("required_findings",vote.get("findings",[])) and not vote.get("conditions",[])
    assert vote["ready_for_code"] is False and vote["actual_report_integration_reviewed"] is False
    expected_review=vote.get("review_sha256") or vote["review"]["sha256"]
    assert expected_review==digest(report)
    reviews[role]={'receipt_path':str(receipt.relative_to(out)),'receipt_sha256':digest(receipt),'report_path':str(report.relative_to(out)),'report_sha256':digest(report)}
protected=json.loads((out/'checks/verified-after.json').read_bytes())
assert protected['count']==476 and protected['pass'] and not protected['failures']
assert all(row['unstaged'] for row in protected['files'])
excluded=['MANIFEST.json','RECEIPT.json','SEAL.json']
files={}
for path in sorted(out.rglob('*')):
    if not path.is_file():continue
    name=str(path.relative_to(out))
    if name in excluded:continue
    assert not path.is_symlink(),name
    files[name]={'bytes':path.stat().st_size,'sha256':digest(path)}
write('MANIFEST.json',{'schema':1,'excluded_terminal_controls':excluded,'files':files})
write('RECEIPT.json',{'schema':1,'kind':'private research handoff only','conclusion':'supported deferral; one bounded st_miqp3 source-as-data closure diagnostic proposed','review_subject':'REVIEW-SUBJECT-r2.json','review_subject_sha256':digest(subject),'manifest_sha256':digest(out/'MANIFEST.json'),'reviews':reviews,'all_children_finished':True,'ready_for_code':False,'actual_report_integration_reviewed':False,'report_integration_pending':True,'native_source_result_cost_gates':'unqualified for restored route; separate future authorization required','protected476_exact_unstaged':True,'solver_import_build_test_solve_experiment_count':0,'historical_native_archive_rehashed':False,'both_feature_holds_remain':True,'SCIP_exact_transition_authorized':False,'production_changes':False,'performance_decision_changes':False})
write('SEAL.json',{'schema':1,'acyclic':True,'graph':'SEAL -> RECEIPT, MANIFEST, REVIEW-SUBJECT-r2; RECEIPT -> MANIFEST, review records and subject; MANIFEST -> all payloads except terminal controls; review subjects -> scientific input payloads. No back edge.','manifest_sha256':digest(out/'MANIFEST.json'),'receipt_sha256':digest(out/'RECEIPT.json'),'review_subject_sha256':digest(subject),'ready_for_code':False,'actual_report_integration_reviewed':False})
# Independently reread the generated inventories and terminal edges before returning.
m=json.loads((out/'MANIFEST.json').read_bytes())
for name,expected in m['files'].items():
    assert (out/name).stat().st_size==expected['bytes'] and digest(out/name)==expected['sha256'],name
seal=json.loads((out/'SEAL.json').read_bytes())
assert seal['manifest_sha256']==digest(out/'MANIFEST.json')
assert seal['receipt_sha256']==digest(out/'RECEIPT.json')
print(json.dumps({'payloads':len(files),'payload_bytes':sum(v['bytes'] for v in files.values()),'seal_sha256':digest(out/'SEAL.json'),'ready_for_code':False,'actual_report_integration_reviewed':False}))
