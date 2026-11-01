from reader import *
import base64,re
try:
 docs={k:js(O/'commands'/('qpdf-json-'+k)/'stdout') for k in ['preview','original','advice']}
 def obj(j,r):
  if not isinstance(r,str):return r
  d=j['qpdf'][1]['obj:'+r];return d.get('value',d.get('stream',{}).get('dict'))
 def stream(j,r):return base64.b64decode(j['qpdf'][1]['obj:'+r]['stream']['data'])
 def content(j,p):return b''.join(stream(j,r) for r in p['contents'])
 def geom(j,p):
  d=obj(j,p['object']);return {'MediaBox':d['/MediaBox'],'CropBox':d.get('/CropBox',d['/MediaBox']),'Rotate':d.get('/Rotate',0),'UserUnit':d.get('/UserUnit',1)}
 preview=docs['preview'];assert len(preview['pages'])==14 and len(docs['original']['pages'])==12 and len(docs['advice']['pages'])==2
 proofs=[];links=[]
 D=R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101'
 for i,p in enumerate(preview['pages']):
  k='original' if i<12 else 'advice';ix=i if i<12 else i-12;j=docs[k];s=j['pages'][ix]
  pg=obj(preview,p['object']);res=obj(preview,pg['/Resources']);forms=res['/XObject'];assert len(forms)==1
  ref=next(iter(forms.values()));fd=obj(preview,ref);fb=stream(preview,ref)
  assert fb==content(j,s);assert geom(preview,p)==geom(j,s);assert fd['/BBox']==geom(j,s)['MediaBox'];assert fd.get('/Matrix',[1,0,0,1,0,0])==[1,0,0,1,0,0]
  pc=content(preview,p).decode();assert '1 0 0 1 0.001 0.001 cm' in pc and pc.count(' Do')==1 and ' BT' not in pc and '\nBT' not in pc
  anns=[obj(preview,a) for a in pg.get('/Annots',[])];assert len(anns)==1;act=obj(preview,anns[0]['/A']);assert act['/S']=='/GoToR' and act['/D']==[ix,'/Fit']
  dest=R/'report'/act['/F'].removeprefix('u:');guard(dest);read(dest)
  assert dest==D/('build-attempt-03/component.pdf' if k=='original' else 'current-twelfth-advice.pdf')
  proofs.append({'preview_page':i+1,'source_kind':k,'source_page':ix+1,'stream_sha256':sha(fb),'geometry':geom(preview,p),'unit_scale':True,'placement':[1,0,0,1,.001,.001],'exact_standalone_link':act})
 for k,j in docs.items():
  if k=='preview':continue
  pdf=D/('build-attempt-03/component.pdf' if k=='original' else 'current-twelfth-advice.pdf')
  for i,p in enumerate(j['pages']):
   for ar in obj(j,p['object']).get('/Annots',[]):
    a=obj(j,ar);act=obj(j,a.get('/A',{}));uri=act.get('/URI',act.get('/F'))
    if isinstance(uri,dict):uri=uri.get('/F')
    if not uri:continue
    uri=uri.removeprefix('u:')
    if not re.match(r'^[a-zA-Z]+:',uri):
     dest=(pdf.parent/uri).resolve();guard(dest);read(dest)
    links.append({'kind':k,'page':i+1,'action':act})
 # Actual preview names and addtotoc aux maps are checked independently of historical full main.
 names={}
 for ob in preview['qpdf'][1].values():
  v=ob.get('value',{})
  if isinstance(v,dict) and '/Names' in v and isinstance(v['/Names'],list):
   ns=v['/Names']
   for n,d in zip(ns[::2],ns[1::2]):assert n not in names;names[n]=obj(preview,d)
 aux=read(P/'twelfth-report-preview-01/wrapper.aux').decode()
 labelproof={}
 for lab,page in [('sec:aggregate-b4-complete-41281883653',1),('sec:aggregate-b4-advice-41281883653',13)]:
  lines=[l for l in aux.splitlines() if l.startswith('\\newlabel{'+lab+'}')];assert len(lines)==1
  anchor=re.findall(r'\{(section\.[^{}]+)\}',lines[0])[0];v=names['u:'+anchor];assert v['/D'][0]==preview['pages'][page-1]['object'];labelproof[lab]={'aux':lines[0],'target':v,'preview_page':page}
 for p in preview['pages']:
  for ar in obj(preview,p['object']).get('/Annots',[]):
   act=obj(preview,obj(preview,ar).get('/A',{}))
   if act.get('/S')=='/GoTo' and isinstance(act['/D'],str):assert act['/D'] in names
 text=read(O/'commands/text-preview/stdout').decode().split('\f');at=read(O/'commands/text-advice/stdout').decode().split('\f')
 for ix in range(2):assert text[12+ix].split()==at[ix].split()
 put('pdf-proof-results.json',{'page_count':14,'advice_pages_personally_read_and_viewed':[13,14],'visual_observation':'Both full pages are legible; headings, identifiers, ratios, paragraphs and bottom folios have no new clipping or overlap. Page14 is dense but within the native A4 content area.','page_proofs':proofs,'standalone_actions':links,'label_destinations':labelproof,'named_destination_count':len(names),'old12_scientific_page_coverage_reused':True,'historical2175page_main_coverage_reused':True,'new_full_main_build_or_certification':False})
except Exception as e:put('pdf-proof-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('pdf-proof-01')
