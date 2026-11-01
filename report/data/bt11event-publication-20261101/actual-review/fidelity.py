from reader import *
import re,unicodedata,xml.etree.ElementTree as ET
def norm(s):
 s=unicodedata.normalize('NFKC',s)
 for a,b in [('→','->'),('−','-'),('–','-'),('—','-'),('--','-'),('≥','>='),('≤','<='),('ε','epsilon'),('‘',"'"),('’',"'"),('“','"'),('”','"')]:s=s.replace(a,b)
 s=s.replace('↪','').replace('␣','').replace('⌟','').replace('⤶','')
 return re.sub(r'\s+','',s)
def texnorm(s):
 for a,b in [('\\allowbreak{}',''),('\\textgreater{}','>'),('\\textgreater','>'),('\\textless{}','<'),('\\textless','<'),('\\ensuremath{\\to}','->'),('\\ensuremath{\\geq}','>='),('\\ensuremath{\\leq}','<='),('\\ensuremath{\\epsilon}','epsilon'),('\\ensuremath{-}','-'),('\\_','_'),('\\%','%'),('\\&','&'),('~',' ')]:s=s.replace(a,b)
 s=re.sub(r'\\(?:texttt|emph|textbf)\{','',s)
 s=s.replace('{','').replace('}','')
 return norm(s)
def units(s):
 out=[]
 for para in re.split(r'\n\s*\n',s.strip()):
  if para.lstrip().startswith('|'):
   for row in para.splitlines():
    if re.fullmatch(r'[|:\-\s]+',row):continue
    for cell in row.strip().strip('|').split('|'):out.append(cell.strip().replace('`',''))
  else:
   # Ordered list is three distinct prose units, matching the bound intake.
   for v in re.split(r'\n(?=\d+\. )',para):out.append(re.sub(r'^\d+\.\s*','',v).replace('`',''))
 return out
raw=read(O/'event-raw.txt').decode();pages=read(O/'event-layout.txt').decode().split('\f');normalized=norm(raw)
rows=[]
for mp in j(P/'faithful-body-map-final.json')['markdown_units']:
 original=read(P/mp['original']['path']).decode();target=R/'report/chapters/evidence'/Path(mp['final_converted']['path']).name
 converted=read(target).decode();un=units(original)
 for i,u in enumerate(un,1):
  n=norm(u); rendered=n in normalized
  rows.append({'original':mp['original']['path'],'unit':i,'full_original_unit':u,'converted':str(target),'source_preserved':n in texnorm(converted),'render_preserved':rendered,'physical_pages_with_full_unit':[1419+p for p,t in enumerate(pages) if n in norm(t)]})
dump('all-prose-table-unit-fidelity-01.json',rows)
# Verify every literal JSON line after display-only wrapping. Full bodies are read, never imported.
jsons=[]
for n in ['Findings.json','SYMBOLIC-HISTORIES.json']:
 p=R/'report/data/bt11-objective-event-contract-20261101/originals/subject'/n
 text=read(p).decode();lines=[l.strip() for l in text.splitlines() if l.strip()]
 jsons.append({'name':n,'original_exact':read(P/'sidecars/subject'/n)==text.encode(),'every_line':[{'line':i+1,'text':l,'rendered':norm(l) in normalized} for i,l in enumerate(lines)],'full_parsed_body':json.loads(text)})
dump('complete-JSON-fidelity-01.json',jsons)
# Read actual geometry, checking all word boxes before the footer zone.
root=ET.fromstring(read(O/'event-bbox.html'));ns={'x':'http://www.w3.org/1999/xhtml'};boxes=[]
for pn,page in enumerate(root.findall('.//x:page',ns),1419):
 words=page.findall('.//x:word',ns);body=[w for w in words if float(w.attrib['yMin'])<790]
 boxes.append({'physical':pn,'body_extents':[min(float(w.attrib['xMin']) for w in body),min(float(w.attrib['yMin']) for w in body),max(float(w.attrib['xMax']) for w in body),max(float(w.attrib['yMax']) for w in body)],'words_outside_page':[w.text for w in words if float(w.attrib['xMin'])<0 or float(w.attrib['xMax'])>595.276 or float(w.attrib['yMax'])>841.89]})
dump('all17-wordbox-geometry.json',boxes)
print('units',len(rows),'source_missing',[(x['original'],x['unit'],x['full_original_unit'][:150]) for x in rows if not x['source_preserved']],'render_missing',[(x['original'],x['unit'],x['full_original_unit'][:150]) for x in rows if not x['render_preserved']])
print('JSON missing',[(x['name'],[l for l in x['every_line'] if not l['rendered']]) for x in jsons])
