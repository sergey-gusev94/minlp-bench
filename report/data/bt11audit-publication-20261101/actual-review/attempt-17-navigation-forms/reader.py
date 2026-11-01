import pathlib,json,hashlib,re,urllib.parse,xml.etree.ElementTree as ET
from pypdf import PdfReader
from pypdf.generic import ContentStream
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=P/'final-main-build-07';pdf=PdfReader(R/'report/main.pdf');d=pdf.named_destinations;bad=[];links=[];uris=[];named=[]
for n,t in d.items():
 p=pdf.get_destination_page_number(t);named.append({'name':n,'physical_page':p+1});
 if p<0 or p>=len(pdf.pages):bad.append(n)
for i,p in enumerate(pdf.pages,1):
 for ref in p.get('/Annots',[]):
  a=ref.get_object();ac=a.get('/A',{});dest=a.get('/Dest',ac.get('/D'))
  if dest is not None:
   if isinstance(dest,str):
    target=dest;valid=target in d
   else:target=str(dest);valid=bool(dest) and any(dest[0]==pg.indirect_reference for pg in pdf.pages)
   links.append({'page':i,'target':target,'valid':valid});
   if not valid:bad.append([i,target])
  if ac.get('/S')=='/URI':
   u=str(ac['/URI']);entry={'page':i,'URI':u}
   if not urllib.parse.urlsplit(u).scheme:entry['local_exists']=(R/'report'/urllib.parse.unquote(u.split('#')[0])).exists()
   uris.append(entry)
outline=[]
def walk(xs):
 for x in xs:
  if isinstance(x,list):walk(x)
  else:
   p=pdf.get_destination_page_number(x);outline.append({'title':x.title,'page':p+1});assert p>=0
walk(pdf.outline)
# Every TOC entry has an actual destination matching its printed page plus 18.
toc=(B/'pass-03/main.toc').read_text();toctargets=[]
for page,dest in re.findall(r'\}\{(\d+)\}\{([^{}]+)\}%?',toc):
 if dest not in d:bad.append(['toc',dest]);continue
 p=pdf.get_destination_page_number(d[dest])+1;assert p==int(page)+18,(page,dest,p);toctargets.append({'printed':int(page),'destination':dest,'physical':p})
forms=[];proof=json.loads((B/'original-form-and-navigation-proof.json').read_text())
for topic,entry in proof.items():
 if topic=='navigation':continue
 original=R/entry['original_path'];assert hashlib.sha256(original.read_bytes()).hexdigest()==entry['original_sha256'];orig=PdfReader(original)
 assert len(orig.pages)==len(entry['pages'])
 for z in entry['pages']:
  pg=pdf.pages[z['final_page']-1];op=orig.pages[z['original_page']-1];form=pg['/Resources']['/XObject'][z['form']].get_object();h=hashlib.sha256(form.get_data()).hexdigest();oh=hashlib.sha256(op.get_contents().get_data()).hexdigest();assert h==oh==z['decoded_original_content_sha256'];assert list(form['/BBox'])==list(op.mediabox)==list(pg.mediabox);assert form.get('/Matrix',[1,0,0,1,0,0])==[1,0,0,1,0,0]
  ops=ContentStream(pg.get_contents(),pdf).operations;matrices=[list(map(float,args)) for args,operator in ops if operator==b'cm'];assert all(m[:4]==[1.,0.,0.,1.] for m in matrices),matrices
  assert any(operator==b'Do' and args[0]==z['form'] for args,operator in ops)
  forms.append({'topic':topic,'original_page':z['original_page'],'actual_page':z['final_page'],'stream_sha256':h,'matrices':matrices,'box':list(map(float,pg.mediabox))})
assert len(forms)==88
log=(B/'pass-03/main.log').read_text(); warnings=[l for l in log.splitlines() if 'Warning:' in l or 'multiply defined' in l or 'destination with' in l]
# Bbox crop/page and footer separation independently, no numeric science work.
root=ET.parse(O/'actual-audit-bbox.html').getroot();boxes=[]
for i,pg in enumerate(root.findall('.//{*}page'),1390):
 words=pg.findall('.//{*}word');body=[w for w in words if float(w.attrib['yMin'])<780];boxes.append({'physical':i,'width':pg.attrib['width'],'height':pg.attrib['height'],'xmin':min(float(w.attrib['xMin']) for w in body),'xmax':max(float(w.attrib['xMax']) for w in body),'ymax_body':max(float(w.attrib['yMax']) for w in body)})
result={'named_count':len(named),'internal_links':len(links),'outline_count':len(outline),'toc_entries_verified':len(toctargets),'invalid':bad,'uris':uris,'links':links,'outline':outline,'destinations':named,'toc':toctargets,'forms88':forms,'audit_bbox':boxes,'exact_warnings':warnings}
(O/'navigation-forms-17.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['named_count','internal_links','outline_count','toc_entries_verified','invalid','exact_warnings']},indent=2));print('FORMS',len(forms),'LOCAL MISSING',[u for u in uris if u.get('local_exists') is False]);print('BBOX EXTREMA',min(x['xmin'] for x in boxes),max(x['xmax'] for x in boxes),max(x['ymax_body'] for x in boxes))
