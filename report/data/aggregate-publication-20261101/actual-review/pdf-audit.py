from common import *
from pypdf import PdfReader
from pypdf.generic import ContentStream
import fitz
from PIL import Image,ImageDraw
plan=J(P/'final-review-ranges-v2.json');artifact=plan['exact_artifact'];pdf=Path(artifact['path']);checkbound(pdf,artifact);assert read(R/'report/main.pdf')==read(pdf)
r=PdfReader(pdf);assert len(r.pages)==2175
scoped=sorted(set(n for k,v in plan.items() if isinstance(v,list) for n in v));doc=fitz.open(pdf)
(O/'text').mkdir();(O/'renders').mkdir();(O/'sheets').mkdir()
pageproof=[]
for n in scoped:
 p=r.pages[n-1];assert list(p.mediabox)==[0,0,595.276,841.89],(n,list(p.mediabox))
 assert list(p.cropbox)==list(p.mediabox) and p.get('/Rotate',0)==0 and p.get('/UserUnit',1)==1
 text=doc[n-1].get_text('text');(O/f'text/page-{n:04}.txt').write_text(text)
 pix=doc[n-1].get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False);pix.save(O/f'renders/page-{n:04}.png')
 pageproof.append({'page':n,'box':list(p.mediabox),'word_boxes_outside_page':[list(w[:5]) for w in doc[n-1].get_text('words') if w[0]<0 or w[1]<0 or w[2]>595.276 or w[3]>841.89]})
for start in range(0,len(scoped),4):
 nums=scoped[start:start+4];sheet=Image.new('RGB',(1560,2260),'#d6d6d6');draw=ImageDraw.Draw(sheet)
 for slot,n in enumerate(nums):
  im=Image.open(O/f'renders/page-{n:04}.png');im.thumbnail((770,1090));x=(slot%2)*780+(780-im.width)//2;y=(slot//2)*1130+30
  sheet.paste(im,(x,y));draw.text((x,y-22),f'ACTUAL FINAL PDF — physical page {n}',fill='black')
 sheet.save(O/f'sheets/sheet-{start//4+1:02}.png')
origins={
 'Potts':(R/'report/data/private-potts-elimination-accepted-41282093488-20261101/component-original.pdf',163),
 'aggregate':(R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/build-attempt-03/component.pdf',290),
 'path':(R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/intake/attempt-013-report-build/chapter.pdf',475),
 'ninth':(R/'report/data/private-root-off-proposal-41274285398/original/proposal/component.pdf',493)}
forms={}
for name,(src,start) in origins.items():
 read(src);o=PdfReader(src);records=[]
 for idx,op in enumerate(o.pages):
  p=r.pages[start+idx-1];h=digest(op.get_contents().get_data());matches=[]
  for key,ref in p['/Resources'].get('/XObject',{}).items():
   form=ref.get_object()
   if form.get('/Subtype')=='/Form' and digest(form.get_data())==h:
    assert list(form['/BBox'])==list(op.mediabox)
    fm=list(form.get('/Matrix',[1,0,0,1,0,0]));assert fm[:4]==[1,0,0,1]
    ops=p.get_contents().operations
    matrices=[list(args) for args,operation in ops if operation==b'cm']
    assert all(list(m[:4])==[1,0,0,1] for m in matrices)
    assert list(p.mediabox)==list(op.mediabox)==list(p.cropbox)==list(op.cropbox)
    assert doc[start+idx-1].get_text()==fitz.open(src)[idx].get_text()
    matches.append({'form':str(key),'stream_sha256':h,'form_matrix':fm,'page_matrices':matrices,'page_box':list(p.mediabox)})
  assert len(matches)==1,(name,idx,matches)
  records.append({'original_page':idx+1,'final_page':start+idx,**matches[0]})
 forms[name]={'source':str(src),'sha256':digest(read(src)),'pages':records}
assert sum(len(v['pages']) for v in forms.values())==44
# Aggregate advice is also imported; verify exact streams and native geometry.
advice=R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/current-integration-advice.pdf';ar=PdfReader(advice)
assert len(ar.pages)==2
for i,op in enumerate(ar.pages):
 p=r.pages[301+i];assert any(digest(f.get_object().get_data())==digest(op.get_contents().get_data()) for f in p['/Resources']['/XObject'].values())
# Every actual named annotation resolves; inspect explicit destinations for scope.
names=r.named_destinations;invalid=[];links=[];toc_links=[];remote=[]
for i,p in enumerate(r.pages):
 for ref in p.get('/Annots',[]):
  ann=ref.get_object();a=ann.get('/A',{});kind=a.get('/S');target=a.get('/D') if kind=='/GoTo' else ann.get('/Dest')
  if target is not None and isinstance(target,str) and target not in names:invalid.append({'page':i+1,'target':target})
  if i+1 not in scoped:continue
  item={'page':i+1,'rect':list(ann.get('/Rect',[])),'action':str(a),'destination':str(target)}
  if target is not None:
   d=names[target] if isinstance(target,str) else target
   if isinstance(target,str):item['target_physical_page']=r.get_destination_page_number(d)+1
   elif isinstance(target,list):item['target_physical_page']=r.get_page_number(target[0].get_object())+1
  if kind=='/GoToR':
   f=str(a['/F']);dest=list(a['/D']);q=(R/'report'/f).resolve();assert q.is_relative_to(R/'report') and q.is_file()
   checkpage=int(dest[0]);assert 0<=checkpage<len(PdfReader(q).pages)
   item.update(file=f,destination=dest,target_sha256=digest(read(q)));remote.append(item)
  if kind=='/URI':item['URI']=str(a['/URI'])
  links.append(item)
  if 2<=i+1<=17:toc_links.append(item)
assert not invalid
agg_remote=[x for x in remote if 290<=x['page']<=303];assert len(agg_remote)==14
for x in agg_remote:
 if x['page']<=301:assert x['file']=='data/private-integer-aggregate-row-accepted-41281883653-20261101/build-attempt-03/component.pdf' and x['destination'][0]==x['page']-290
 else:assert x['file']=='data/private-integer-aggregate-row-accepted-41281883653-20261101/current-integration-advice.pdf' and x['destination'][0]==x['page']-302
# Adopted addtotoc labels bind aux -> named destinations -> actual PDF pages -> TOC.
aux=read(P/'final-main-build-02/pass-03/main.aux').decode();toc=read(P/'final-main-build-02/pass-03/main.toc').decode();labelproof=[]
for label,page in [('sec:aggregate-b4-complete-41281883653',290),('sec:aggregate-b4-advice-41281883653',302)]:
 lines=[line for line in aux.splitlines() if line.startswith('\\newlabel{'+label+'}')];assert len(lines)==1
 m=re.search(r'\}\{([0-9]+)\}\{([^{}]*)\}\{([^{}]+)\}',lines[0]);assert m,lines
 printed,title,target=m.groups();assert int(printed)==page-1
 assert target in names and r.get_destination_page_number(names[target])+1==page
 tlines=[line for line in toc.splitlines() if '{'+target+'}' in line];assert len(tlines)==1
 items=[x for x in toc_links if x.get('target_physical_page')==page];assert items
 labelproof.append({'label':label,'aux':lines[0],'toc':tlines[0],'physical_page':page,'named_destination':target,'toc_annotations':items})
# Standalone original/advice URI links resolve relative to the exact standalone file.
standalone=[]
for src in [origins['aggregate'][0],advice]:
 for i,p in enumerate(PdfReader(src).pages):
  for ref in p.get('/Annots',[]):
   a=ref.get_object().get('/A',{});uri=str(a.get('/URI',''))
   if uri and not re.match(r'^[a-zA-Z]+:',uri):
    q=(src.parent/uri.split('#')[0]).resolve();assert q.is_file(),(src,uri)
    standalone.append({'source':str(src),'page':i+1,'URI':uri,'target':str(q),'sha256':digest(read(q))})
index=R/'report/data/aggregate-publication-20261101/INDEX.md';indexlinks=[]
for uri in re.findall(r'\]\(([^)]+)\)',read(index).decode()):
 q=(index.parent/uri).resolve();assert q.exists();indexlinks.append({'URI':uri,'target':str(q),'sha256':digest(read(q)) if q.is_file() else None})
log=read(P/'final-main-build-02/pass-03/main.log').decode(errors='replace')
warn={'overfull':len(re.findall(r'Overfull \\hbox',log)),'underfull':len(re.findall(r'Underfull \\hbox',log)),'package':len(re.findall(r'Package [^\n]*Warning:',log)),'latex':re.findall(r'LaTeX Warning:[^\n]*',log)}
W('pdf-proof.json',{'artifact':artifact,'affected_pages':scoped,'page_geometry':pageproof,'original_forms':forms,'invalid_named_annotation_targets':invalid,'aggregate_labels':labelproof,'scoped_links':links,'standalone_relative_links':standalone,'aggregate_index_links':indexlinks,'warnings':warn,'no_global_visual_scientific_review':True})
print('PDF proof complete',len(scoped),'pages,44 original forms,',len(agg_remote),'aggregate GoToR;',warn)
