from common_reader import *
from pypdf import PdfReader
from pypdf.generic import ContentStream
import re,io
p=O/'energy14-spacing-report-preview-01/pass-02/wrapper.pdf';original=R/'report/data/scip-finite-energy-cover-b4/41283603771/accepted-report-20261101/original/component.pdf'
pdf=PdfReader(io.BytesIO(read(p)));orig=PdfReader(io.BytesIO(read(original)));assert len(pdf.pages)==17 and len(orig.pages)==15
assert digest(read(original))=='d3f91925f6fdc62da0c1117c77097a8dc5bb335f3aa9effca10feb04a1107f7f'
assert digest(read(R/'report/data/scip-finite-energy-cover-b4/41283603771/accepted-report-20261101/original/report-component-v2.tex'))=='ba7057009a946e4c3cd2a3d14819166319304a847896bff51f99c57d0f81194a'
forms=[]
for i in range(15):
 page=pdf.pages[i];op=orig.pages[i];cs=ContentStream(page.get_contents(),pdf)
 x=page['/Resources']['/XObject'];draws=[args[0]for args,cmd in cs.operations if cmd==b'Do'];assert len(draws)==1
 form=x[draws[0]].get_object();assert form['/Subtype']=='/Form'
 assert form.get_data()==op.get_contents().get_data(),i
 assert list(form['/BBox'])==list(op.mediabox)==list(page.mediabox)
 assert list(form.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0]
 assert page.get('/Rotate',0)==op.get('/Rotate',0)==0 and page.get('/UserUnit',1)==op.get('/UserUnit',1)==1
 assert all(cmd in [b'q',b'Q',b'cm',b'Do',b'rg',b'RG',b'g',b'G',b'k',b'K']for args,cmd in cs.operations),cs.operations
 mats=[list(args)for args,cmd in cs.operations if cmd==b'cm'];assert all(m[:4]==[1,0,0,1] and abs(float(m[4]))<=.0011 and abs(float(m[5]))<=.0011 for m in mats)
 fontinfo=[]
 of=op['/Resources']['/Font'];ff=form['/Resources']['/Font'];assert set(of)==set(ff)
 for name in of:
  a=of[name].get_object();b=ff[name].get_object()
  # Widths/first/last determine character advances; importing may add encoding entries.
  for key in ['/Widths','/FirstChar','/LastChar','/FontMatrix']:
   assert (a.get(key).get_object() if a.get(key) is not None else None)==(b.get(key).get_object() if b.get(key) is not None else None),(i,name,key)
  assert str(a.get('/BaseFont')).split('+')[-1]==str(b.get('/BaseFont')).split('+')[-1]
  fontinfo.append({'name':name,'base':str(a.get('/BaseFont')),'widths_identical':True})
 forms.append({'original_page':i+1,'preview_page':i+1,'decoded_stream_sha256':digest(form.get_data()),'media':list(map(float,page.mediabox)),'matrix':list(map(float,form.get('/Matrix',[1,0,0,1,0,0]))),'placement_cm':[[float(v)for v in m]for m in mats],'no_overlay':True,'fonts':fontinfo,'original_annotations':len(op.get('/Annots',[])),'import_annotations':len(page.get('/Annots',[]))})
save('pdf-original-forms.json',forms)
save('pdf-navigation.json',{'preview_sha256':digest(read(p)),'pages':17,'named_destinations':{str(k):{'page':pdf.get_destination_page_number(v)+1,'type':str(v.typ)}for k,v in pdf.named_destinations.items()},'outlines':str(pdf.outline),'advice_annotations':[[str(a.get_object())for a in pdf.pages[i].get('/Annots',[])]for i in [15,16]]})
for i in [15,16]:(D/('advice-page-%02d.txt'%(i+1))).write_text(pdf.pages[i].extract_text())
assert read(O/'energy14-spacing-report-preview-01/wrapper.tex').split(b'\\begin{document}')[0]==read(R/'report/main.tex').split(b'\\begin{document}')[0]
for n,args in [('actual-pdf-check',['qpdf','--check',p]),('original-pdf-check',['qpdf','--check',original]),('advice-raster',['pdftoppm','-f','16','-l','17','-scale-to','1800','-png',p,D/'advice']),('actual-bbox',['pdftotext','-bbox',p,D/'actual-bbox.html']),('original-bbox',['pdftotext','-bbox',original,D/'original-bbox.html'])]:
 rc,_=run(n,args);assert rc==0,n
log=read(O/'energy14-spacing-report-preview-01/pass-02/wrapper.log').decode();save('actual-preview-warnings.json',[s for s in log.splitlines()if any(w in s for w in ['Warning','Overfull','Underfull','Undefined control'])])
print('17 pages; all15 original streams, geometry, order, unit scale and font widths verified. Both new advice pages rasterized.')
