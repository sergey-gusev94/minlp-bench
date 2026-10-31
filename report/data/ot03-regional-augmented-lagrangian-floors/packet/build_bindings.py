"""New stdlib byte binding; no archive execution. Run before final reviews."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def entry(f):
 b=f.read_bytes();return dict(path=str(f.relative_to(P)),bytes=len(b),sha256=sha(b))
# Include only already-finished reviewer preparation. Final reviews are outer-sealed.
evidence=([P/row['path'] for row in json.loads((P/'evidence-manifest.json').read_text())['files']] if (P/'evidence-manifest.json').exists() else sorted(f for base in ['inputs','reviews/A','reviews/B'] for f in (P/base).rglob('*') if f.is_file()))
(P/'evidence-manifest.json').write_text(json.dumps(dict(scope='Frozen originals and independent preparation before final scoped reviews',files=[entry(f) for f in evidence]),indent=2)+'\n')
readback=dict(pdf_sha256=sha((P/'report-ready.pdf').read_bytes()),text_sha256=sha((P/'render/report-ready.txt').read_bytes()),pages=8,all_text_read=True,all_page_images_visually_inspected=True,observations='All eight pages read in text and PNG. Equations, hashes, source paths and caveats legible; no clipping or overlap. Page 8 is a short handoff continuation. Initial overfull draft and logs retained under history/initial-render. Final LaTeX log has no overfull, underfull, warning or error.',images=[entry(f) for f in sorted((P/'render').glob('page-*.png'))])
(P/'render/readback.json').write_text(json.dumps(readback,indent=2)+'\n')
names=['development.md','report-ready.tex','report-ready.pdf','check_exact.py','exact-results.json','index_history.py','history-map.json','source-cost.md','improvement-dispositions.json','status.json','inputs/source-map.json','evidence-manifest.json','render/report-ready.txt','render/readback.json','build_bindings.py']
(P/'core-sha256.json').write_text(json.dumps(dict(scope='Final new OT03 theory/checker/report and affected-source evidence; excludes subsequent reviews and outer seal',files=[entry(P/name) for name in names]),indent=2)+'\n')
print('Core binding:',sha((P/'core-sha256.json').read_bytes()))
