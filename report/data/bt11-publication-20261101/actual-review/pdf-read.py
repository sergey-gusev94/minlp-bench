from reader import *
from pypdf import PdfReader
from pypdf.generic import ContentStream
import re,urllib.parse,collections
pdf=R/'report/main.pdf';read(pdf,'actual PDF independent Form/navigation reading');r=PdfReader(pdf)
nd=r.named_destinations;dn={k:r.get_destination_page_number(v)+1 for k,v in nd.items()};put('pypdf-destinations.json',dn)
links=[];bad=[];locals=[]
for i,page in enumerate(r.pages,1):
 for ref in page.get('/Annots',[]):
  ann=ref.get_object();a=ann.get('/A',{});dest=ann.get('/Dest')
  if a.get('/S')=='/GoTo':dest=a.get('/D')
  if dest is not None:
   if isinstance(dest,str):target=dn.get(dest)
   elif isinstance(dest,list):target=next((j+1 for j,p in enumerate(r.pages) if p.indirect_reference==dest[0]),None)
   else:target=None
   row={'page':i,'destination':str(dest),'target_page':target};links.append(row)
   if not target:bad.append(row)
  if a.get('/S') in ['/URI','/Launch','/GoToR']:
   u=str(a.get('/URI',a.get('/F','')));row={'page':i,'action':str(a.get('/S')),'target':u}
   if u and not urllib.parse.urlparse(u).scheme:
    clean=urllib.parse.unquote(u.split('#')[0]);candidate=(R/'report'/clean)
    row['local_absolute']=str(candidate);row['exists']=candidate.exists();row['symlink']=candidate.is_symlink()
   locals.append(row)
outline=[]
def ow(items):
 for x in items:
  if isinstance(x,list):ow(x)
  else:
   try:page=r.get_destination_page_number(x)+1
   except Exception as e:page=None
   outline.append({'title':x.title,'page':page})
ow(r.outline)
put('actual-navigation.json',{'pages':len(r.pages),'named_destinations':len(nd),'internal_annotations':links,'invalid_internal':bad,'outlines':outline,'invalid_outlines':[x for x in outline if not x['page']],'external_actions':locals,'missing_local':[x for x in locals if x.get('exists') is False]})
proof=js(P/'final-main-build-05/original-form-and-navigation-proof.json');forms=[]
for topic,item in proof.items():
 if topic=='navigation':continue
 op=R/item['original_path'];d=read(op,'88 original scientific-page source PDF identity');assert hashlib.sha256(d).hexdigest()==item['original_sha256'];orig=PdfReader(op)
 for expected in item['pages']:
  n=expected['final_page'];j=expected['original_page'];p=r.pages[n-1];original=orig.pages[j-1]
  cs=ContentStream(p.get_contents(),r);ops=cs.operations;dos=[a[0] for a,op in ops if op==b'Do'];matrices=[list(map(float,a)) for a,op in ops if op==b'cm']
  named=expected['form'];assert named in dos
  form=p['/Resources']['/XObject'][named].get_object();a=form.get_data();b=original.get_contents().get_data()
  painted_form_list=[str(x) for x in dos];row={'topic':topic,'original_page':j,'actual_page':n,'form':named,'decoded_equal':a==b,'decoded_sha256':hashlib.sha256(a).hexdigest(),'form_bbox':list(map(float,form['/BBox'])),'original_media':list(map(float,original.mediabox)),'actual_media':list(map(float,p.mediabox)),'form_matrix':list(map(float,form.get('/Matrix',[1,0,0,1,0,0]))),'placement_matrices':matrices,'painted_forms':painted_form_list,'page_rotation':int(p.get('/Rotate',0)),'user_unit':float(p.get('/UserUnit',1)),'annotation_count_actual':len(p.get('/Annots',[])),'original_annotation_count':len(original.get('/Annots',[]))}
  assert row['decoded_equal'];assert matrices==[[1.,0.,0.,1.,.001,.001]];assert painted_form_list==[named];forms.append(row)
put('fresh-88-original-forms.json',{'pages':forms,'count':len(forms),'rule':'Decoded original page content identity, original order, exactly one painted Form per page, nativeA4, unit scale plus recorded0.001bp translation; original annotations not preserved.'})
app=js(F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/APPLICATION.json')
labels=app['unique_new_labels'];print('LABEL SHAPE',type(labels).__name__,str(labels)[:350]);aux=read(P/'final-main-build-05/pass-03/chapters/bt11-current-endpoint-contract.aux').decode()
found=[]
for lab in labels:
 m=re.search(r'\\newlabel\{'+re.escape(lab)+r'\}\{\{(.*?)\}\{(.*?)\}\{(.*?)\}\{(.*?)\}',aux)
 found.append({'label':lab,'aux':m.groups() if m else None,'actual_page':dn.get(m.group(4)) if m else None})
put('58-labels-actual.json',found)
print('NAV',len(links),'BAD',len(bad),'LOCALMISSING',[x for x in locals if x.get('exists') is False],'FORM',len(forms),'LABELS',len(found),'MISSING',[x for x in found if not x['actual_page']])
for n in [199,200]:
 run(f'render-extra/page-{n:04d}',['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1700','-png','-singlefile',str(pdf),str(O/f'page-{n:04d}')])
