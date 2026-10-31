from common import *
import re,xml.etree.ElementTree as E
ns={'x':'http://www.w3.org/1999/xhtml'};original=(P/'component-bbox.html').read_text();bad=re.findall(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',original);clean=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','\ufffd',original);write(P/'component-bbox-parsed.html',clean);pages=E.fromstring(clean).findall('.//x:page',ns)
assert len(pages)==119
text=lambda lo,hi,right=9999:''.join(w.text or '' for pg in pages[lo-1:hi] for w in pg.findall('.//x:word',ns) if float(w.attrib['xMin'])<right)
pairs=read(P/'audit/all-paired-observations.json');adverse=read(P/'audit/all-adverse-observations.json');checks={}
for label,rows,lo,hi in [('all1609_cost',pairs,48,87),('all1609_values',pairs,87,119),('adverse331',adverse,16,23),('all804_quality',[r for r in pairs if r['any_limit_quality']],24,42)]:
 missing=[r['instance'] for r in rows if r['instance'] not in text(lo,hi,185)];assert not missing,(label,missing);checks[label]={'rows':len(rows),'physical_pages':[lo,hi],'all_names_in_left_columns':True}
for label,lo,hi,fields in [('all1609_cost',48,87,['wall','solver_time','nodes','rc']),('all1609_values',87,119,['objective','bound'])]:
 s=text(lo,hi);missing=[];count=0
 for r in pairs:
  for a in ['base','cand']:
   for k in fields:
    value=r[a+'_raw'][k]
    if value is not None:
     count+=1
     if str(value) not in s:missing.append((r['instance'],a,k,value))
 assert not missing,(label,missing[:10]);checks[label]['all_serialized_numeric_values_present']=count
bbox=[]
for i,pg in enumerate(pages,1):
 for w in pg.findall('.//x:word',ns):
  if float(w.attrib['xMin'])<0 or float(w.attrib['yMin'])<0 or float(w.attrib['xMax'])>float(pg.attrib['width'])+.01 or float(w.attrib['yMax'])>float(pg.attrib['height'])+.01:bbox.append({'page':i,'word':w.text,'bbox':w.attrib})
assert not bbox
bi=read(P/'build-inputs.json');assert not bi['warnings'] and not bi['overfull'] and not bi['undefined_or_multiply_defined']
for f,v in bi['inputs'].items():
 if v['kind']=='proposal-source':assert sha(Path(f).read_bytes())==v['sha256']
selected=[3,10,11,12,13,14,16,22,24,41,42,48,66,87,100,119];out=P/'readback/final';out.mkdir(parents=True,exist_ok=True)
for i in selected:
 cmd=['pdftoppm','-f',str(i),'-l',str(i),'-singlefile','-scale-to','1500','-png',str(P/'component.pdf'),str(out/f'page-{i:03d}')];subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
from PIL import Image,ImageDraw
for start in range(0,len(selected),4):
 sheet=Image.new('RGB',(1400,2040),'#dddddd');draw=ImageDraw.Draw(sheet)
 for k,n in enumerate(selected[start:start+4]):
  im=Image.open(out/f'page-{n:03d}.png');im.thumbnail((690,990));x=(k%2)*700;y=(k//2)*1020+24;sheet.paste(im,(x,y));draw.text((x+10,y-20),f'Physical page {n}',fill='black')
 sheet.save(out/f'contact-{start//4+1}.png')
jw(P/'readback-checks.json',{'status':'PASS_TEXT_AND_LAYOUT_AUTHOR_CHECKS','PDF':ident(P/'component.pdf'),'physical_pages':len(pages),'table_text_checks':checks,'all_page_word_bounding_boxes_within_page':True,'overfull_boxes':0,'undefined_references':0,'multiply_defined_references':0,'final_LaTeX_warnings':0,'original_bbox_preserved':True,'XML_parse_derivative':{'invalid_XML_control_glyphs_replaced_in_derivative_only':len(bad),'replacement':'U+FFFD','scope':'Five math-font extraction control glyphs in unchanged historical proof. Original PDF, pdftotext and bbox outputs remain unchanged; numerical/source table checks use unaltered digits and names.'},'rendered_final_physical_pages':selected,'not_an_independent_review':True})
print(json.dumps({'pages':len(pages),'table_text_checks':checks,'all_words_within_page':True,'rendered_final_pages':selected}))
