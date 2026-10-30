"""Final SHA256 inventory and review-binding utility; no scientific/native execution."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
P=Path.cwd()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,o):p.write_text(json.dumps(o,indent=2)+'\n')
core=P/'final-content-manifest.json';cm=json.loads(core.read_text());report=P/'report.tex'
assert digest(report)=='b04f5a170e446c00bc31d2be1b91cac6a03bc88b00c2ec0792f907c7b333bf6d'
assert digest(core)=='73a3a63c76abcddbeeb282889e1a291f1a0a5b1fa45637daa6dda00d7edfefb2'
for e in cm['files']:
 p=P/e['path'];assert p.stat().st_size==e['bytes'] and digest(p)==e['sha256'],e['path']
reviews=[]
for letter in 'AB':
 p=P/'reviews/round1'/letter
 for name in ['review.md','final-binding.md']:assert digest(report) in (p/'final-binding.md').read_text() and digest(core) in (p/'final-binding.md').read_text()
 reviews.append(dict(reviewer=letter,agent_task='/root/ot05_review_'+letter.lower(),scope='independent whole-final mathematical/report/improvement/source/cost review; full final report reread after two presentation clarifications',review=dict(path=str((p/'review.md').relative_to(P)),sha256=digest(p/'review.md')),final_binding=dict(path=str((p/'final-binding.md').relative_to(P)),sha256=digest(p/'final-binding.md')),verdict='accepted with no required corrections; independent Discopt and SCIP deferrals',no_other_reviewer_reliance=True))
write(P/'review-binding.json',dict(schema=1,report_sha256=digest(report),final_content_manifest_sha256=digest(core),reviewers=reviews,model_protocol='Both native reviewers inherited provider/model/settings; session identifies gpt-6.1-sol. Inherited configuration satisfies the stated protocol; no signed provider/model attestation is claimed.',live_team_limit=3,reviewer_descendants=2,required_corrections_unresolved=0,presentation_suggestions_resolved='Both A suggestions adopted by lead; each reviewer independently reread entire final report and bound final hashes. Original reports retained.',ready_for_code=False,report_integration_pending=True,ROOT_actual_report_gate_and_separate_code_release_required=True))
(P/'review-responses.md').write_text('''# Responses and final review binding

Both independent reviewers read the complete mathematical/report/improvement/source/cost packet, performed their own exact and full-source checks, and accepted separate native deferrals. Neither consulted the other review. Original reports and all own-check failures remain retained.

Reviewer A found no required correction and offered two presentation suggestions. The lead adopted both: report Section 7 now states exact historical schedule initialization, zero boundaries and loop ranges; Section 4 now correctly says overlap of the exact continuous g-range and the target proves nonemptiness, while it does not identify all feasible velocity subintervals. The previous statement was too broad. The safe containing-domain algorithm, theorem, bounds, tests and solver dispositions did not change. The actual diff and previous report/manifest are preserved. Both reviewers then reread the entire final report independently, verified all 75 content entries, and issued final bindings for the new hashes with no unresolved objection. No new implementation or performance claim resulted.

Reviewer B had no required correction or optional improvement for this handoff. Its first independently authored XML check failed because its harness omitted the OSiL default zero lower bound at fixed velocities; its failed source/trace and corrected passing run are retained. Reviewer A's checks passed; a receipt-display command used the wrong directory and was corrected, as its review records. These records are separate from the lead's retained failures and from historical scientific evidence.

Discopt remains deferred for the actual NL/original/transformed source bridge, publication ownership, useful acquisition and authenticated payoff. SCIP remains independently deferred for actual runtime/transformed-column/objective publication support, useful acquisition and authenticated payoff, despite its concrete conditional OSiL/epigraph bridge. These are present evidence gates, not a claim future improvement is impossible.

The final review bindings grant no native bound, incumbent, exact completion, speed approval or implementation release. ready_for_code=false; report_integration_pending=true. ROOT must perform its actual integration/read/review gate and issue any separate code release. No shared integration, code, PR, next topic or dispatch follows this sealed handoff.
''')
files=[]
exclude={'manifest.json','checks/final-seal-receipt.json','seal-run.txt'}
for p in sorted(P.rglob('*')):
 rel=str(p.relative_to(P))
 if p.is_file() and rel not in exclude:files.append(dict(path=rel,bytes=p.stat().st_size,sha256=digest(p)))
manifest=dict(schema=1,family='original45/OT05',sealed_utc=datetime.now(timezone.utc).isoformat(),seal_type='SHA256 byte inventory, not a signed attestation',report=dict(path='report.tex',sha256=digest(report)),content_manifest=dict(path='final-content-manifest.json',sha256=digest(core),files=75),review_binding=dict(path='review-binding.json',sha256=digest(P/'review-binding.json')),status='final reviewed theory/source/cost deferral packet',ready_for_code=False,report_integration_pending=True,ROOT_actual_report_gate_and_separate_code_release_required=True,Discopt='source-and-cost-deferral',SCIP='independent-native-and-cost-deferral',native_bound_published=False,native_incumbent_validated=False,native_speed_evidence=False,scientific_saved_programs_executed=False,original_candidates_inspected=1,production_code_or_shared_report_or_branch_or_remote_mutation=False,files=files,inventory_excludes=sorted(exclude),exclusion_reason='Avoid self-reference; final receipt binds the manifest. seal-run.txt is the command stdout receipt.')
write(P/'manifest.json',manifest)
for e in files:
 p=P/e['path'];assert p.stat().st_size==e['bytes'] and digest(p)==e['sha256'],e['path']
receipt=dict(command='python seal_packet.py > seal-run.txt 2>&1',status='passed',core_files_verified=75,packet_files_verified=len(files),mismatches=[],manifest_sha256=digest(P/'manifest.json'),report_sha256=digest(report),review_binding_sha256=digest(P/'review-binding.json'),independent_whole_final_reviews=2,unresolved_required_corrections=0,ready_for_code=False,report_integration_pending=True)
write(P/'checks/final-seal-receipt.json',receipt)
print(json.dumps(receipt,indent=2))
