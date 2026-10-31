from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,subprocess
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/jc01-qualified-cancellation-actual-readback')
class Reader(HTMLParser):
 def __init__(self,start):super().__init__();self.start=start;self.pages=[];self.cur=None;self.inword=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='page':
   self.cur={'physical_page':self.start+len(self.pages),'words':0,'outside_media_box':[],'replacement_character':False,'page_size_pt':[float(a['width']),float(a['height'])]};self.pages.append(self.cur)
  if tag=='word':
   self.inword=True;self.cur['words']+=1;w,h=self.cur['page_size_pt']
   if float(a['xmin'])<0 or float(a['ymin'])<0 or float(a['xmax'])>w or float(a['ymax'])>h:self.cur['outside_media_box'].append(a)
 def handle_endtag(self,tag):
  if tag=='word':self.inword=False
 def handle_data(self,d):
  if self.inword and '\ufffd' in d:self.cur['replacement_character']=True
pages=[]
for a,b in [(7,10),(439,442),(908,942),(954,955)]:
 p=subprocess.run(['pdftotext','-f',str(a),'-l',str(b),'-bbox-layout',str(O/'actual-main.pdf'),'-'],capture_output=True,text=True,check=True)
 dest=O/('final-bbox-%d-%d.html'%(a,b));dest.write_text(p.stdout);r=Reader(a);r.feed(p.stdout);pages.extend(r.pages)
result={'scope':'Final assigned pages only; supplemental numeric extents, combined with every-page visual inspection','pdf_sha256':hashlib.sha256((O/'actual-main.pdf').read_bytes()).hexdigest(),'pages':pages,'pass':all(not p['outside_media_box'] and not p['replacement_character'] for p in pages),'parser_note':'Raw pdftotext bbox output contains a control-code text mapping for a displayed mathematical glyph, so a tolerant HTML parser reads numeric bounding attributes. Initial XML-parser rejection was an audit-tool issue; no missing-glyph inference follows. Visual images and compiler log were checked independently.'}
(O/'page-extents.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'pass':result['pass'],'pages':len(pages),'failed':[p for p in pages if p['outside_media_box'] or p['replacement_character']]},indent=2))
