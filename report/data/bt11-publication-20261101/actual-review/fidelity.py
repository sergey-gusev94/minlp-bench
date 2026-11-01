from reader import *
import re,unicodedata
from html import unescape
import xml.etree.ElementTree as ET
body=(O/'body-layout.txt').read_text()
# Comparison discards typesetting-only white space, Unicode typography and discretionary word hyphens.
def norm(t):
 t=unicodedata.normalize('NFKC',t).translate(str.maketrans({'−':'-','–':'-','—':'-','’':"'",'‘':"'",'“':'"','”':'"','↪':'','→':'->'}))
 t=re.sub(r'\b(\w+)-\s*\n\s*(\w+)',r'\1\2',t)
 return re.sub(r'[^a-zA-Z0-9]','',t).lower()
compact=norm(body)
cells=[]
for name in ['DEVELOPMENT','HAND-TRACES','CAPTURE-CONTRACT']:
 md=read(R/f'report/data/bt11-current-endpoint-contract/originals/author/{name}.md').decode()
 rows=[l for l in md.splitlines() if l.startswith('|')];tab=-1;row=-1
 for l in rows:
  if re.match(r'^\|[ :|-]+\|$',l):continue
  vals=[x.strip() for x in l.strip('|').split('|')]
  if vals[0] in ['Source','Owner and transition','ID','Material']:tab+=1;row=0;continue
  row+=1
  for col,v in enumerate(vals,1):cells.append({'document':name,'table':tab,'row':row,'column':col,'original':v,'actual_text_match':norm(v) in compact})
put('fresh139-table-cells.json',{'count':len(cells),'cells':cells,'nonmatches':[c for c in cells if not c['actual_text_match']]})
tr=[]
for i in range(1,22):
 h=f'H{i:02d}';matches=[1368+j for j,p in enumerate(body.split('\f')) if re.search(r'^\s*'+h+r'\s*$',p,re.M)];tr.append({'id':h,'actual_heading_pages':matches})
put('fresh21-trace-heading-pages.json',tr)
jsonchecks=[]
for name,start,end in [('semantic-bindings.json',1384,1384),('failures-refusals-limits.json',1385,1386)]:
 raw=read(R/'report/data/bt11-current-endpoint-contract'/name).decode();pages=(O/'actual-main-layout.txt').read_text().split('\f');parts=[]
 for n in range(start,end+1):
  lines=pages[n-1].splitlines();lines=[l for l in lines if not re.match(r'^\s*'+str(n-17)+r'\s*$',l)];parts.extend(lines)
 joined='\n'.join(parts);a=joined.index('{');b=joined.rindex('}')+1;txt=joined[a:b];txt=re.sub(r'\s+','',txt).replace('↪','').replace('→','')
 expected=re.sub(r'\s+','',raw)
 jsonchecks.append({'file':name,'exact_nonwhitespace_tokens':txt==expected,'original_sha256':hashlib.sha256(raw.encode()).hexdigest(),'pages':[start,end]})
 put('json-extraction/'+name+'.display-no-whitespace.txt',txt)
put('fresh-json-render-checks.json',jsonchecks)
xml=ET.fromstring((O/'body-bbox.html').read_text());bounds=[]
for i,p in enumerate(xml.findall('.//{*}page'),1368):
 words=p.findall('.//{*}word');bad=[{'text':w.text,'box':w.attrib} for w in words if float(w.attrib['xMin'])<0 or float(w.attrib['yMin'])<0 or float(w.attrib['xMax'])>float(p.attrib['width']) or float(w.attrib['yMax'])>float(p.attrib['height'])]
 bodywords=[w for w in words if w.text!=str(i-17)]
 bounds.append({'physical_page':i,'page_size':[p.attrib['width'],p.attrib['height']],'outside':bad,'body_max_y':max(float(w.attrib['yMax']) for w in bodywords),'body_min_x':min(float(w.attrib['xMin']) for w in bodywords),'body_max_x':max(float(w.attrib['xMax']) for w in bodywords)})
put('actual-body-word-bounds.json',bounds)
for name in ['DEVELOPMENT','HAND-TRACES','CAPTURE-CONTRACT']:
 run('pandoc-plain-'+name,['pandoc','--from=latex','--to=plain',str(O/'source-reading'/('bt11-current-endpoint-'+{'DEVELOPMENT':'development','HAND-TRACES':'hand-traces','CAPTURE-CONTRACT':'capture-contract'}[name]+'.tex'))])
print('CELLS',len(cells),'NONMATCHES',len([c for c in cells if not c['actual_text_match']]),[c['original'][:100] for c in cells if not c['actual_text_match']]);print('TRACES',tr);print('JSON',jsonchecks);print('BOUNDS',[(x['physical_page'],len(x['outside'])) for x in bounds]);print('CONVERTED READINGS',[(p.name,p.stat().st_size) for p in O.glob('pandoc-plain-*.stdout')])
