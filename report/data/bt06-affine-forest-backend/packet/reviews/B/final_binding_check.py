from pathlib import Path
import hashlib,json,difflib
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/affine-forest-backend');R=Path(__file__).parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
expected={'content-manifest.json':'483ccf33bc9c8da6d592195ce0816e14acf395b82ae8cb42cf3d86805aa28360','history/content-manifest-r0.json':'28a71196a4cfc4df4f30c0b0b119d481727a7807ff7eab83b1132621292f558f','completion.md':'8ea1a3f93b84280fca63c05606defab36da857e1a4699b4ec0a577a57534b7cc','review-dispositions.md':'23e5d28dd338af5539c6b90389e98284b0b5521541cb64526f221c87e0985ae1'}
for name,want in expected.items():assert sha(P/name)==want,(name,sha(P/name))
old=json.loads((P/'history/content-manifest-r0.json').read_text());new=json.loads((P/'content-manifest.json').read_text())
a={x['path']:x for x in old['files']};b={x['path']:x for x in new['files']};assert len(a)==88 and len(b)==93
assert all(b.get(path)==entry for path,entry in a.items())
for path,x in b.items():assert (P/path).stat().st_size==x['bytes'] and sha(P/path)==x['sha256'],path
added=sorted(set(b)-set(a));assert added==['history/content-manifest-r0.json','history/early-drafts/README.md','history/early-drafts/development-before-layout.md','history/early-drafts/development-initial-unreviewed.md','history/early-drafts/regenerated-first-render.tex'],added
assert (P/'history/early-drafts/regenerated-first-render.tex').read_bytes()==(P/'history/render-r0/report-ready.tex').read_bytes()
initial=(P/'history/early-drafts/development-initial-unreviewed.md').read_text();corrected=(P/'history/early-drafts/development-before-layout.md').read_text();current=(P/'development.md').read_text()
wrong='reverse segment order, divide lengths by its absolute value and divide slopes by that coefficient'
right='reverse segment order, multiply lengths by its absolute value and divide slopes by that coefficient'
assert initial.count(wrong)==1 and corrected.count(right)==1
assert initial.replace(wrong,right)==corrected
assert wrong not in current and right in current
# Preserve the precise historical-vs-current difference for human custody readback.
(R/'historical-current.diff').write_text(''.join(difflib.unified_diff(corrected.splitlines(True),current.splitlines(True),fromfile='reconstructed-before-layout',tofile='unchanged-current-development')))
prior=json.loads((R/'receipt.json').read_text());assert prior['content_manifest_sha256']==expected['history/content-manifest-r0.json']
assert all(sha(P/path)==want for path,want in prior['reviewed_core_hashes'].items())
out=dict(verdict='PASS',final_content_manifest_sha256=sha(P/'content-manifest.json'),original_content_manifest_sha256=sha(P/'history/content-manifest-r0.json'),old_entries_unchanged=88,final_entries_verified=93,additions=[b[path] for path in added],first_render_tex_byte_identical=True,initial_to_corrected_only_known_phrase_edit=True,administrative_hashes={name:sha(P/name) for name in ['completion.md','review-dispositions.md']},original_receipt_sha256=sha(R/'receipt.json'),original_review_sha256=sha(R/'review.md'),ready_for_code=False,report_integration_pending=True,native_speed_established=False)
(R/'final-binding-check-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
