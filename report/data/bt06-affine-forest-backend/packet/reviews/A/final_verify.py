from pathlib import Path
import json,hashlib,difflib,subprocess
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old=P/'history/content-manifest-r0.json';new=P/'content-manifest.json'
assert H(old)=='28a71196a4cfc4df4f30c0b0b119d481727a7807ff7eab83b1132621292f558f'
assert H(new)=='483ccf33bc9c8da6d592195ce0816e14acf395b82ae8cb42cf3d86805aa28360'
o=json.loads(old.read_text())['files'];n=json.loads(new.read_text())['files'];od={x['path']:x for x in o};nd={x['path']:x for x in n}
assert len(o)==88 and len(n)==93
for path,x in od.items():assert nd[path]==x,path
for x in n:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and H(p)==x['sha256'],x['path']
added=sorted(set(nd)-set(od));assert added==['history/content-manifest-r0.json','history/early-drafts/README.md','history/early-drafts/development-before-layout.md','history/early-drafts/development-initial-unreviewed.md','history/early-drafts/regenerated-first-render.tex']
assert H(A/'review.md')=='a7c8b051459606a5ec70c3e31f8285c5453cdfde6d3217329438c457df29cbbf'
assert H(A/'receipt.json')=='6a695f7f9124b9d12291baebb71a5513416aee0f31aab2a900e247acabd94f77'
assert json.loads((A/'receipt.json').read_text())['reviewed_content']==o
expected={'completion.md':'8ea1a3f93b84280fca63c05606defab36da857e1a4699b4ec0a577a57534b7cc','review-dispositions.md':'23e5d28dd338af5539c6b90389e98284b0b5521541cb64526f221c87e0985ae1'}
for p,h in expected.items():assert H(P/p)==h
initial=P/'history/early-drafts/development-initial-unreviewed.md';before=P/'history/early-drafts/development-before-layout.md';current=P/'development.md'
x=initial.read_text();y=before.read_text();z=current.read_text();wrong='reverse segment order, divide lengths by its absolute value and divide slopes by that coefficient';right='reverse segment order, multiply lengths by its absolute value and divide slopes by that coefficient'
assert x.count(wrong)==1 and x.replace(wrong,right)==y
(A/'final-custody-diff.txt').write_text('INITIAL -> BEFORE LAYOUT\n'+''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True)))+'\nBEFORE LAYOUT -> CURRENT\n'+''.join(difflib.unified_diff(y.splitlines(True),z.splitlines(True))))
r=subprocess.run(['pandoc',str(before),'--standalone','--to=latex','-V','geometry:margin=0.85in','-V','fontsize=10pt','-V','colorlinks=true','-o',str(A/'regenerated-before-layout.tex')],capture_output=True,text=True);(A/'final-pandoc.log').write_text(r.stdout+r.stderr);assert r.returncode==0
assert (A/'regenerated-before-layout.tex').read_bytes()==(P/'history/early-drafts/regenerated-first-render.tex').read_bytes()==(P/'history/render-r0/report-ready.tex').read_bytes()
out=dict(old_content_manifest_sha256=H(old),final_content_manifest_sha256=H(new),original_files_unchanged=88,all_final_content_files_verified=93,added_paths=added,original_review_and_receipt_unchanged=True,admin_sha256=expected,reconstructed_initial_difference='exactly the rejected divide-to-multiply correction',pre_layout_tex_regeneration_matches_first_compiled_tex=True,prior_unrecorded_hash_authenticity_claim=False)
(A/'final-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
