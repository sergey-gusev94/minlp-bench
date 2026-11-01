from reader import *
import re,xml.etree.ElementTree as ET
raw=(O/'body-bbox.html').read_text();san=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',raw);put('body-bbox-reader02-sanitized.html',san)
put('bbox-reader02-transform.json',{'removed_control_characters':len(raw)-len(san),'original_preserved':'body-bbox.html','reason':'Poppler emits XML-invalid text controls for unchanged DC02 math glyphs; no PDF or raw extraction was changed.'})
xml=ET.fromstring(san);bounds=[]
for i,p in enumerate(xml.findall('.//{*}page'),1368):
 words=p.findall('.//{*}word');bad=[{'text':w.text,'box':w.attrib} for w in words if float(w.attrib['xMin'])<0 or float(w.attrib['yMin'])<0 or float(w.attrib['xMax'])>float(p.attrib['width']) or float(w.attrib['yMax'])>float(p.attrib['height'])]
 bodywords=[w for w in words if w.text!=str(i-17)]
 bounds.append({'physical_page':i,'page_size':[p.attrib['width'],p.attrib['height']],'outside':bad,'body_max_y':max(float(w.attrib['yMax']) for w in bodywords),'body_min_x':min(float(w.attrib['xMin']) for w in bodywords),'body_max_x':max(float(w.attrib['xMax']) for w in bodywords)})
put('actual-body-word-bounds02.json',bounds)
for name in ['DEVELOPMENT','HAND-TRACES','CAPTURE-CONTRACT']:
 run('pandoc-plain-'+name,['pandoc','--from=latex','--to=plain',str(O/'source-reading'/('bt11-current-endpoint-'+{'DEVELOPMENT':'development','HAND-TRACES':'hand-traces','CAPTURE-CONTRACT':'capture-contract'}[name]+'.tex'))])
c=js(O/'fresh139-table-cells.json');print('CELLS',c['count'],'NONMATCHES',len(c['nonmatches']),[x['original'][:160] for x in c['nonmatches']]);print('JSON',js(O/'fresh-json-render-checks.json'));print('BOUNDS',[(x['physical_page'],len(x['outside'])) for x in bounds])
