import pathlib,json,shutil,importlib.util,subprocess
O=pathlib.Path.cwd();P=O.parent;Q=P.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report'
for n in ['mutool','pdftotext','pdftoppm','pdfinfo','qpdf']: print(n,shutil.which(n))
for n in ['pypdf','PyPDF2','fitz','PIL']: print(n, bool(importlib.util.find_spec(n)))
for n in ['single_existing_file_operation','immutable_science_guards','narrow_semantic_guards','labels','package_contract']:
 print(n,json.dumps(json.loads((Q/'application-map.json').read_text())[n],indent=2))
for n in ['editorial-before.tex','editorial-after.tex']: print(n,(P/'bt11audit-report-edit-01'/n).read_text())
for n in ['graph-before.json','graph-after.json']: j=json.loads((P/'bt11audit-report-edit-01'/n).read_text());print(n, str(j)[:800])
