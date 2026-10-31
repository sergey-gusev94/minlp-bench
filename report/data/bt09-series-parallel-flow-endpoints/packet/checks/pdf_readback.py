"""Compare every authored paragraph/code block/table cell with PDF extraction."""
from pathlib import Path
import hashlib,json,re,unicodedata
p=Path(__file__).resolve().parents[1]
def canon(s):
 s=unicodedata.normalize('NFKD',s)
 return ''.join(c.lower() for c in s if c.isalnum())
raw=(p/'render/report-ready.txt').read_text()
raw=re.sub(r'^\s*\d+\s*$','',raw,flags=re.M)
whole=canon(raw);records=[]
for file in ['development.md','discopt-disposition.md','scip-disposition.md','improvement-dispositions.md']:
 text=(p/file).read_text()
 for block in re.split(r'\n\s*\n',text):
  if block.startswith('|'):
   for line in block.splitlines()[2:]:
    for cell in line.strip('|').split('|'):
     if cell.strip():records.append((file,cell.strip()))
  else:records.append((file,block))
checks=[{'file':f,'source_text':s,'canonical_present':canon(s) in whole} for f,s in records]
result={'status':'PASS' if all(x['canonical_present'] for x in checks) else 'FAIL','blocks_or_cells':len(checks),'pdf_sha256':hashlib.sha256((p/'render/report-ready.pdf').read_bytes()).hexdigest(),'text_sha256':hashlib.sha256((p/'render/report-ready.txt').read_bytes()).hexdigest(),'method':'Unicode NFKD, ignore punctuation/whitespace/case and footer page-number lines; require every full prose/code block and every data-table cell as a contiguous canonical substring. Table headers become repeated labels in PDF. This supplements, not replaces, full visual inspection.','checks':checks}
(p/'render/text-readback.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['status'],len(checks),'blocks/cells')
for x in checks:
 if not x['canonical_present']:print('MISSING',x['file'],x['source_text'][:180])
assert result['status']=='PASS'
