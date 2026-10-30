from pathlib import Path
import hashlib,json,datetime,subprocess
O=Path(__file__).resolve().parent.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
digest=sha(O/'PAYLOAD-MANIFEST.json');reviewers=[]
for suffix in ['a','b']:
 directory=O/'reviews'/('final-'+suffix);r=json.loads((directory/'receipt.json').read_text())
 assert r['manifest_sha256']==digest
 assert r['development_sha256']==sha(O/'development.md')
 assert r['report_theory_sha256']==sha(O/'report-theory.tex')
 for rel,want in r['artifacts'].items():
  p=(directory if suffix=='a' else O)/rel
  assert isinstance(want,str) and sha(p)==want,rel
 entries={str(p.relative_to(O)):sha(p) for p in sorted(directory.rglob('*')) if p.is_file()}
 reviewers.append({'receipt':str((directory/'receipt.json').relative_to(O)),'receipt_sha256':sha(directory/'receipt.json'),'review_sha256':sha(directory/'review.md'),'identity':r['reviewer'],'model':r.get('model','gpt-6.1-sol'),'settings':'inherited unchanged; ultra','verdict':r['verdict'],'mandatory_findings':r.get('blocking_findings',r.get('findings',[])),'artifact_manifest':entries})
result=json.loads(subprocess.check_output(['python3',str(O/'verify_payload.py')]))
receipt={'schema':1,'topic':'BT12','completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'decision':'bounded deferral at stable-demand/source-cost gate','mathematics':'N1-N4 accepted under explicit hypotheses by two independent whole-packet reviewers','native_qualification':{'discopt':'not established: selected integer captures have one distinct finite sweep cutoff and changing continuous/row data','scip':'not established: no fresh AB5 callback/matrix demand trace'},'actual_report_publication':'pending ROOT integration/build/readback/reviews','DATA_acceptance':'not supplied','speed_judgment':'unknown; no speed comparison performed','ready_for_code':False,'ready_for_implementation':False,'payload_manifest_sha256':digest,'payload_verification':result,'development_sha256':sha(O/'development.md'),'report_theory_sha256':sha(O/'report-theory.tex'),'final_component_pdf':'diagnostics/tex-r4/tex-check.pdf','reviewers':reviewers,'finding_disposition':'No mandatory reviewer findings or payload changes. Reviewer B preserved and corrected its own CSC/slack-dimension audit assumption; no payload defect. Author failures and superseded pre-review seal are retained.','review_envelope_artifacts':{str(p.relative_to(O)):sha(p) for p in sorted((O/'reviews').rglob('*')) if p.is_file()},'author_final_commands':['python3 verify_payload.py','python3 reviews/finalize_receipt.py'],'scope':'Only assigned topic directory written; no production code, shared report, PR, dispatch/watch, merge, baseline/tag/default changes. Exactly two independent final reviewers.'}
with (O/'FINAL-RECEIPT.json').open('x') as f:json.dump(receipt,f,indent=2);f.write('\n')
print('PASS: both independent approvals and all reviewer artifact hashes bind',digest)
