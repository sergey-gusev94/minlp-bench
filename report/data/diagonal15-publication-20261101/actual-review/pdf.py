from reviewlib import *
from pypdf import PdfReader
from pypdf.generic import ContentStream
import io,re
preview=O/'diagonal15-report-preview-01/pass-02/wrapper.pdf';orig=R/'report/data/scip-diagonal-b4-accepted-41282132154/original-scientific.pdf'
a=PdfReader(io.BytesIO(record(preview)));b=PdfReader(io.BytesIO(record(orig)));assert len(a.pages)==13 and len(b.pages)==11
assert hashlib.sha256(record(orig)).hexdigest()=='283245dc46f1f74c71a82bffdb57ec991a4186914df1f85035ef0a112a9ad8ee'
assert hashlib.sha256(record(R/'report/data/scip-diagonal-b4-accepted-41282132154/original-component.tex')).hexdigest()=='d2caf0754578bb01c0568cba5a0aa401d3da20656a86aa16bfc60fbfbdb44a75'
proof=[]
for i in range(11):
 p=a.pages[i];o=b.pages[i];ops=ContentStream(p.get_contents(),a).operations
 draws=[args[0] for args,op in ops if op==b'Do'];assert len(draws)==1
 f=p['/Resources']['/XObject'][draws[0]].get_object();assert f['/Subtype']=='/Form' and f.get_data()==o.get_contents().get_data(),i
 assert list(f['/BBox'])==list(p.mediabox)==list(o.mediabox)
 assert [float(x) for x in f.get('/Matrix',[1,0,0,1,0,0])]==[1,0,0,1,0,0]
 assert p.get('/Rotate',0)==o.get('/Rotate',0)==0 and p.get('/UserUnit',1)==o.get('/UserUnit',1)==1
 assert all(op in [b'q',b'Q',b'cm',b'Do',b'rg',b'RG',b'g',b'G',b'k',b'K'] for args,op in ops),ops
 mats=[list(map(float,args)) for args,op in ops if op==b'cm'];assert all(m[:4]==[1,0,0,1] and abs(m[4])<=.0011 and abs(m[5])<=.0011 for m in mats)
 fonts=[]
 for key,ref in o['/Resources']['/Font'].items():
  x=ref.get_object();y=f['/Resources']['/Font'][key].get_object()
  for k in ['/Widths','/FirstChar','/LastChar','/FontMatrix']:
   u=x.get(k);v=y.get(k);assert (u.get_object() if u is not None else None)==(v.get_object() if v is not None else None),(i,key,k)
  assert str(x.get('/BaseFont')).split('+')[-1]==str(y.get('/BaseFont')).split('+')[-1]
  fonts.append({'name':key,'family':str(x.get('/BaseFont')).split('+')[-1],'advances_exact':True})
 proof.append({'page':i+1,'stream_sha256':hashlib.sha256(f.get_data()).hexdigest(),'media':list(map(float,p.mediabox)),'placement_matrices':mats,'form_matrix':list(map(float,f.get('/Matrix',[1,0,0,1,0,0]))),'fonts':fonts,'no_overlay':True})
dests={k:{'page':a.get_destination_page_number(v)+1,'type':str(v.typ)} for k,v in a.named_destinations.items()}
annotations=[]
for i in [11,12]:
 (D/('advice-page-%d.txt'%(i+1))).write_text(a.pages[i].extract_text())
 for an in a.pages[i].get('/Annots',[]):
  z=an.get_object();annotations.append({'page':i+1,'annotation':str(z)})
read(O/'diagonal15-report-preview-01/pass-02/wrapper.aux');read(O/'diagonal15-report-preview-01/pass-02/wrapper.out')
log=read(O/'diagonal15-report-preview-01/pass-02/wrapper.log');warnings=[s for s in log.splitlines() if any(x in s for x in ['Warning','Overfull','Underfull','Undefined control'])]
dump('pdf-original-forms.json',proof);dump('pdf-navigation.json',{'pages':13,'preview_sha256':hashlib.sha256(record(preview)).hexdigest(),'named_destinations':dests,'outline':str(a.outline),'annotations':annotations,'warnings':warnings})
for n,args in [('actual-qpdf',['qpdf','--check',str(preview)]),('original-qpdf',['qpdf','--check',str(orig)]),('advice-render',['pdftoppm','-f','12','-l','13','-scale-to','1800','-png',str(preview),str(D/'advice')]),('actual-bbox',['pdftotext','-bbox',str(preview),str(D/'actual-bbox.html')]),('original-bbox',['pdftotext','-bbox',str(orig),str(D/'original-bbox.html')]),('historical-main-info',['pdfinfo',str(R/'report/main.pdf')])]:
 r=run(n,args);assert r.returncode==0,(n,r.stderr)
print('PASS PDF11Form streams/order/geometry/unit scale/font advances/no overlay; actual13pages retained and both new advice pages rendered; warnings',warnings)
