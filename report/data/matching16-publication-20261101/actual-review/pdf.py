from readlib import *
from pypdf import PdfReader
from pypdf.generic import ContentStream
P=O/'matching16-report-preview-01/pass-02/wrapper.pdf'
orig=R/'report/data/accepted-matching-certificate-41284523701/original-component-v4.pdf'
assert sha(read(P))=='a8e1b5b906d773f063df56b38468264bcc3441161ab9f002b5dd9912d01b06e1'
assert sha(read(orig))=='df992f8969b16584acd28fbab070cb7d363ed0c30138a578d9279094b26433c9'
for name,args in [('actual-qpdf',['qpdf','--check',P]),('actual-info',['pdfinfo',P]),('actual-text',['pdftotext','-layout',P,D/'actual.txt']),('actual-bbox',['pdftotext','-bbox-layout',P,D/'actual-bbox.html']),('original-bbox',['pdftotext','-bbox-layout',orig,D/'original-bbox.html']),('actual-render',['pdftoppm','-f','10','-l','11','-r','125','-png',P,D/'advice'])]:
 q=run(name,args,cwd=R/'report');assert q.returncode==0,(name,q.stderr)
r=PdfReader(P);old=PdfReader(orig);assert len(r.pages)==11 and len(old.pages)==9
forms=[]
def nums(v):return [float(x) for x in v]
for i in range(9):
 p=r.pages[i];a=old.pages[i]
 stream=p.get_contents();ops=ContentStream(stream,r).operations
 draw=[o for o in ops if o[1]==b'Do'];assert len(draw)==1
 f=p['/Resources']['/XObject'][draw[0][0][0]].get_object()
 raw=f.get_data(); original=a.get_contents().get_data();assert raw==original,i
 assert f['/Subtype']=='/Form' and nums(f['/Matrix'])==[1,0,0,1,0,0]
 assert nums(p.mediabox)==nums(a.mediabox)==nums(f['/BBox'])
 assert nums(p.cropbox)==nums(a.cropbox) and p.get('/Rotate',0)==a.get('/Rotate',0)==0
 assert p.get('/UserUnit',1)==a.get('/UserUnit',1)==1
 assert all(op in (b'q',b'Q',b'cm',b'Do') for _,op in ops),i
 cms=[nums(v) for v,op in ops if op==b'cm'];assert all(v[:4]==[1,0,0,1] for v in cms) and all(abs(v[4])<=0.0011 and abs(v[5])<=0.0011 for v in cms)
 fontchecks=[]
 for n,fo in a['/Resources'].get('/Font',{}).items():
  of=fo.get_object(); nf=f['/Resources']['/Font'][n].get_object()
  checks={k:str(of.get(k))==str(nf.get(k)) for k in ['/BaseFont','/FirstChar','/LastChar','/Widths','/Encoding']}
  # Encoding refs are not stable across importing PDFs; compare resolved dictionaries.
  if '/Encoding' in of:checks['/Encoding']=str(of['/Encoding'])==str(nf['/Encoding'])
  assert all(checks.values()),(i,n,checks)
  fontchecks.append({'name':str(n),'checks':checks})
 forms.append({'original_page':i+1,'sha256_decoded_stream':sha(raw),'bytes':len(raw),'outer_operations':[(list(map(str,v)),op.decode()) for v,op in ops],'media':nums(p.mediabox),'crop':nums(p.cropbox),'form_matrix':nums(f['/Matrix']),'font_advance_checks':fontchecks,'original_annotations':len(a.get('/Annots',[])),'imported_annotations':len(p.get('/Annots',[]))})
save('pdf-original-forms.json',{'pages':forms,'all9_exact_streams_order_native_geometry_unit_scale_no_overlay':True,'original_page_coverage':'Reuse accepted two complete original-nine-page reviews, no fresh all11-science review.'})
nav={'named_destinations':{k:{'page':r.get_destination_page_number(v)+1,'typ':str(v.typ)} for k,v in r.named_destinations.items()},'outline':str(r.outline),'advice_actions':[]}
for i in [9,10]:
 write('advice-page-'+str(i+1)+'.txt',r.pages[i].extract_text())
 for an in r.pages[i].get('/Annots',[]):
  a=an.get_object();nav['advice_actions'].append({'page':i+1,'rect':nums(a['/Rect']),'A':str(a.get('/A')),'Dest':str(a.get('/Dest'))})
save('pdf-navigation.json',nav)
print('PDF pages',len(r.pages),'original Forms exact',len(forms),'actions',len(nav['advice_actions']))
