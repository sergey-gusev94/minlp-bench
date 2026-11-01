from reader import *
from pypdf import PdfReader, generic
import re, collections
build=Q/'final-main-build-08'
pdf=PdfReader(R/'report/main.pdf');old=PdfReader(build/'historical-pre-event-main.pdf')
def destinations(doc):
 return {k:{'physical':doc.get_destination_page_number(v)+1,'type':str(v.typ),'top':str(v.get('/Top'))} for k,v in doc.named_destinations.items()}
dest=destinations(pdf);odest=destinations(old);dump('named-destinations.json',dest)
start=dest['chapter.70']['physical'];end=dest['chapter.71']['physical']-1
labels=j(P/'application-map-final.json')['guards']['new_labels']
aux=read(build/'pass-03/chapters/bt11-objective-event-contract-20261101.aux').decode()
labelrows=[]
for l in labels:
 m=re.search(r'\\newlabel\{'+re.escape(l)+r'\}\{\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}\{([^{}]*)\}',aux)
 assert m,l
 labelrows.append({'label':l,'counter':m[1],'printed':int(m[2]),'title':m[3],'destination':m[4],'target':dest[m[4]]})
dump('actual-ranges-labels.json',{'physical':[start,end],'printed':[1401,1417],'actual_pages':end-start+1,'labels':labelrows,'private_pages':18,'new_is_native_not_Form_import':True})
actions=[];newactions=[];bad=[]
for pn,page in enumerate(pdf.pages,1):
 for a in page.get('/Annots',[]):
  an=a.get_object();act=an.get('/A');d=an.get('/Dest')
  if act:
   aobj=act.get_object();typ=str(aobj.get('/S'));row={'page':pn,'kind':typ,'action':str(aobj),'rect':str(an.get('/Rect'))}
   if typ=='/GoTo':
    target=aobj.get('/D');row['valid']=str(target) in dest if isinstance(target,(str,generic.TextStringObject)) else target[0] in [p.indirect_reference for p in pdf.pages]
   elif typ in ['/GoToR','/Launch']:
    f=aobj.get('/F');f=f.get_object() if hasattr(f,'get_object') else f
    f=str(f.get('/F',f)) if isinstance(f,dict) else str(f)
    row['file']=f;row['local_exists']=(R/'report'/f).is_file()
   elif typ=='/URI':
    uri=str(aobj.get('/URI'));row['URI']=uri
    if not re.match(r'^[a-zA-Z][\w+.-]*:',uri):row['apparent_local_exists']=(R/'report'/uri).is_file()
   actions.append(row)
   if start<=pn<=end:newactions.append(row)
   if row.get('valid') is False:bad.append(row)
  elif d:actions.append({'page':pn,'Dest':str(d)})
dump('all-navigation-actions.json',{'actions':actions,'invalid_internal':bad,'new_actions':newactions})
navdelta=[]
for k,v in odest.items():
 if k in dest and k.startswith(('page.','chapter.','section.')):continue
 if k in dest:navdelta.append({'name':k,'old':v['physical'],'current':dest[k]['physical']})
dump('inherited-destination-movement.json',navdelta)
proof=j(build/'original-form-and-navigation-proof.json');forms=[]
for key,topic in proof.items():
 if not isinstance(topic,dict) or 'original_path' not in topic:continue
 original=PdfReader(R/topic['original_path'])
 read(R/topic['original_path'])
 for rec in topic['pages']:
  page=pdf.pages[rec['final_page']-1];src=original.pages[rec['original_page']-1]
  form=page['/Resources']['/XObject'][rec['form']].get_object()
  content=src.get_contents().get_data();formdata=form.get_data()
  sha=hashlib.sha256(content).hexdigest()
  ops=page.get_contents().operations
  matrices=[[float(z) for z in args] for args,op in ops if op==b'cm']
  forms.append({'topic':key,'original_page':rec['original_page'],'physical':rec['final_page'],'form':rec['form'],'original_content_sha256':sha,'Form_exact':content==formdata,'proof_hash_match':sha==rec['decoded_original_content_sha256'],'matrices':matrices,'box':list(map(float,page.mediabox)),'original_box':list(map(float,src.mediabox))})
dump('all88-original-Forms.json',forms)
assert len(forms)==88
# Reuse existing complete body coverage at exact scope; compare only these bodies and immediate DC02 context.
reuse={}
def norm(s):
 s=re.sub(r'(?m)^\s*\d+\s*$','',s)
 s=re.sub(r'\b\d+(?:\.\d+)*\b','#',s)
 return re.sub(r'\s+','',s)
for key,oldrange,newrange in [('endpoint',(1371,1389),(1371,1389)),('audit',(1390,1418),(1390,1418)),('DC07',(1548,1579),(1565,1596)),('DC02-context',(1419,1420),(1436,1437))]:
 rows=[]
 for a,b in zip(range(oldrange[0],oldrange[1]+1),range(newrange[0],newrange[1]+1)):
  ot=old.pages[a-1].extract_text();nt=pdf.pages[b-1].extract_text()
  rows.append({'old':a,'current':b,'exact_text':ot==nt,'text_equal_ignoring_counters':norm(ot)==norm(nt)})
 reuse[key]=rows
dump('bounded-prior-body-text-reuse.json',reuse)
run('event-layout',['pdftotext','-f',str(start),'-l',str(end),'-layout',str(R/'report/main.pdf'),str(O/'event-layout.txt')])
run('event-raw',['pdftotext','-f',str(start),'-l',str(end),'-raw',str(R/'report/main.pdf'),str(O/'event-raw.txt')])
run('event-bbox',['pdftotext','-f',str(start),'-l',str(end),'-bbox-layout',str(R/'report/main.pdf'),str(O/'event-bbox.html')])
run('event-fonts',['pdffonts','-f',str(start),'-l',str(end),str(R/'report/main.pdf')])
toc=[]
for p in range(2,19):
 ot=old.pages[p-1].extract_text();nt=pdf.pages[p-1].extract_text()
 if ot!=nt:toc.append(p)
dump('toc-changed-pages.json',toc)
selected=sorted(set(range(start,end+1))|set(toc)|{start-1,end+1,end+2,1371,1389,1390,1565,1596})
dump('visual-plan.json',selected)
for p in selected:
 run(f'render/page-{p:04d}',['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','1800','-png','-singlefile',str(R/'report/main.pdf'),str(O/f'rasters/page-{p:04d}')])
dump('pdf-summary.json',{'pages':len(pdf.pages),'old_pages':len(old.pages),'new_range':[start,end],'changed_toc':toc,'forms':len(forms),'all_forms_exact':all(x['Form_exact'] and x['proof_hash_match'] for x in forms),'invalid_internal':bad,'new_actions':len(newactions),'body_text_mismatches':{k:[x for x in v if not x['text_equal_ignoring_counters']] for k,v in reuse.items()},'all_new_page_boxes':[list(map(float,pdf.pages[i-1].mediabox)) for i in range(start,end+1)]})
print(read(O/'pdf-summary.json').decode())
