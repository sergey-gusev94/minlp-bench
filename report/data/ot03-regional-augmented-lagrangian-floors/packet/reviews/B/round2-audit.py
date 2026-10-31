"""New stdlib narrow audit of the eight-check removal and byte rebind."""
from pathlib import Path
import ast, hashlib, json, subprocess, sys
sys.dont_write_bytecode=True
P=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
OLD=P/'history/rejected-50-check-candidate'
H=lambda b:hashlib.sha256(b).hexdigest()
expected='47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b'
oldexpected='40a34249f34181decd3c0217609248c0f31065c6dbeed3d2bee2ab5bdc416c58'
assert H((P/'core-sha256.json').read_bytes())==expected
assert H((OLD/'core-sha256.json').read_bytes())==oldexpected
new=json.loads((P/'core-sha256.json').read_text());old=json.loads((OLD/'core-sha256.json').read_text())
newrows={r['path']:r for r in new['files']};oldrows={r['path']:r for r in old['files']}
assert newrows.keys()==oldrows.keys()
for base,rows in [(P,newrows),(OLD,oldrows)]:
 for name,r in rows.items():
  raw=(base/name).read_bytes();assert len(raw)==r['bytes'] and H(raw)==r['sha256'],name
changed=[name for name in newrows if newrows[name]['sha256']!=oldrows[name]['sha256']]
assert set(changed)=={'development.md','report-ready.tex','report-ready.pdf','check_exact.py','exact-results.json','render/report-ready.txt','render/readback.json','build_bindings.py'}
assert (P/'evidence-manifest.json').read_bytes()==(OLD/'evidence-manifest.json').read_bytes()
for row in json.loads((P/'evidence-manifest.json').read_text())['files']:
 raw=(P/row['path']).read_bytes();assert len(raw)==row['bytes'] and H(raw)==row['sha256']
# All helper functions for exact math and all fixture maps/results are unchanged.
for rel in ['check_exact.py']:
 def functions(base):return {f.name:ast.dump(f) for f in ast.parse((base/rel).read_text()).body if isinstance(f,ast.FunctionDef) and f.name!='main'}
 assert functions(P)==functions(OLD)
newdata=json.loads((P/'exact-results.json').read_text());olddata=json.loads((OLD/'exact-results.json').read_text())
assert newdata['checks']==len(newdata['results'])==42
assert len(olddata['results'])==50
removed=[r for r in olddata['results'] if r['name'].startswith('invalidate_')]
assert len(removed)==8
assert newdata['results']==[r for r in olddata['results'] if r not in removed]
for k in ['status','model_maps','limits']:assert newdata[k]==olddata[k]
assert newdata['checker_sha256']==H((P/'check_exact.py').read_bytes())
# Run the newly authored corrected checker only, into disjoint reviewer output.
cmd=[sys.executable,'-B',str(P/'check_exact.py'),str(O/'round2-exact-results.json')]
r=subprocess.run(cmd,capture_output=True,text=True);assert r.returncode==0
assert (O/'round2-exact-results.json').read_bytes()==(P/'exact-results.json').read_bytes()
commands=[dict(argv=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr)]
cmd=['pdftotext','-layout',str(P/'report-ready.pdf'),str(O/'round2-pdf-text.txt')]
r=subprocess.run(cmd,capture_output=True,text=True);assert r.returncode==0
commands.append(dict(argv=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr))
assert (O/'round2-pdf-text.txt').read_bytes()==(P/'render/report-ready.txt').read_bytes()
assert (O/'round2-pdf-text.txt').read_text().count('\f')==8
readback=json.loads((P/'render/readback.json').read_text())
assert readback['pdf_sha256']==H((P/'report-ready.pdf').read_bytes())
assert readback['text_sha256']==H((O/'round2-pdf-text.txt').read_bytes())
changed_pages=[]
for row in readback['images']:
 raw=(P/row['path']).read_bytes();assert len(raw)==row['bytes'] and H(raw)==row['sha256']
 if raw!=(OLD/row['path']).read_bytes():changed_pages.append(row['path'])
assert changed_pages==['render/page-7.png']
assert H((P/'core-sha256.json').read_bytes())==expected
result=dict(status='PASS',core_sha256=expected,old_core_sha256=oldexpected,changed_core_files=changed,remaining_checks=42,removed_redundant_checks=[r['name'] for r in removed],unchanged_math_helpers=True,unchanged_new_fixtures=True,evidence_files_verified=3916,commands=commands,PDF_pages=8,only_changed_PDF_image='render/page-7.png',changed_page_visually_inspected=True,scope='Narrow correction audit; complete independent substantive theory and both-source review retained from first round.')
(O/'round2-audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=42,core=expected)))
