from pathlib import Path
import pypdf,json,hashlib,re
from pypdf.generic import ContentStream
D=Path(__file__).parent;O=D.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report/report')
pp=O/'forest-report-preview-01/pass-02/wrapper.pdf';op=R/'data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/original-report.pdf'
p=pypdf.PdfReader(pp);o=pypdf.PdfReader(op)
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x,ancestors=()):
 if hasattr(x,'get_object'): x=x.get_object()
 if isinstance(x,(dict,list)) and id(x) in ancestors:raise ValueError('cycle in PDF resource')
 if isinstance(x,dict):
  a=ancestors+(id(x),)
  fields={str(k):canonical(v,a) for k,v in sorted(x.items()) if k not in ['/Filter','/Length','/DecodeParms']}
  if hasattr(x,'get_data'):fields['$decoded_stream_sha256']=sha(x.get_data())
  return fields
 if isinstance(x,list):return [canonical(v,ancestors+(id(x),)) for v in x]
 if isinstance(x,bytes):return {'bytes':x.hex()}
 if isinstance(x,(int,float,bool,str)) or x is None:return x
 return str(x)
assert len(p.pages)==11 and len(o.pages)==9
forms=[]
for i,orig in enumerate(o.pages):
 page=p.pages[i+2]; xs=page['/Resources']['/XObject'];assert len(xs)==1
 name,ref=next(iter(xs.items()));f=ref.get_object()
 assert f['/Subtype']=='/Form'
 assert f.get('/PTEX.PageNumber')==i+1
 origstream=orig.get_contents().get_data(); assert f.get_data()==origstream
 resource_equal=canonical(f['/Resources'])==canonical(orig['/Resources'])
 for fname,oref in orig['/Resources'].get('/Font',{}).items():
  oldfont=oref.get_object();newfont=f['/Resources']['/Font'][fname].get_object()
  assert str(oldfont.get('/BaseFont','')).split('+')[-1]==str(newfont.get('/BaseFont','')).split('+')[-1]
  for key in ['/Subtype','/FirstChar','/LastChar','/Widths']:
   assert canonical(oldfont.get(key))==canonical(newfont.get(key)),(i,fname,key)
 bbox=list(map(float,orig.mediabox)); assert list(map(float,f['/BBox']))==bbox
 assert list(map(float,page.mediabox))==bbox==[0,0,595.276,841.89]
 assert list(map(float,page.cropbox))==bbox
 assert not page.get('/Rotate',0) and float(page.get('/UserUnit',1))==1
 assert list(f.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0]
 ops=ContentStream(page.get_contents(),p).operations
 assert [oper for _,oper in ops]==[b'q',b'cm',b'Do',b'Q',b'g',b'G',b'g',b'G',b'g',b'G',b'g',b'G']
 matrix=list(map(float,ops[1][0]));assert matrix==[1,0,0,1,.001,.001]
 assert ops[2][0]==[name]
 assert not page.get('/Annots',[])
 assert page.extract_text()==orig.extract_text()
 forms.append({'original_page':i+1,'preview_page':i+3,'decoded_Form_and_original_stream_sha256':sha(origstream),'resource_graph_equal':resource_equal,'font_family_and_widths_equal':True,'page_content':page.get_contents().get_data().decode(),'mediabox':bbox,'cropbox':list(page.cropbox),'form_BBox':list(f['/BBox']),'scale':1,'UserUnit':1,'translation_bp':matrix[4:],'overlay':False,'text_exact':True,'annotation_count':0})
links=[]
for i,page in enumerate(p.pages):
 for ref in page.get('/Annots',[]):
  a=ref.get_object(); action=a['/A']
  if action['/S']=='/GoTo':
   dest=action['/D'];assert dest in p.named_destinations
   target=p.get_destination_page_number(p.named_destinations[dest])+1
   assert target==3
   links.append({'page':i+1,'kind':'GoTo','destination':dest,'target_page':target})
  else:
   assert action['/S']=='/URI'
   url=action['/URI'];prefix='https://github.com/sergey-gusev94/minlp-bench/blob/main/report/'
   assert url.startswith(prefix)
   local=R/url[len(prefix):];assert local.is_file()
   links.append({'page':i+1,'kind':'URI','url':url,'local_path':str(local),'sha256':sha(local.read_bytes()),'hosted_state':'not checked; publication candidate'})
assert len(links)==5 and len(set(x['url'] for x in links if 'url'in x))==3
outlines=[{'title':d['/Title'],'page':p.get_destination_page_number(d)+1} for d in p.outline]
assert [x['page'] for x in outlines]==[1,3]
aux=(O/'forest-report-preview-01/pass-02/wrapper.aux').read_text()
for lab,page,dest in [('advice',1,'section*.2'),('limits',2,'section*.4'),('original',3,'section.0.1')]:
 line=next(x for x in aux.splitlines() if x.startswith(r'\newlabel{sec:bcf-b4-41283635455-'+lab+'}'))
 assert '{'+str(page)+'}' in line and '{'+dest+'}' in line
 assert p.get_destination_page_number(p.named_destinations[dest])+1==page
log=(O/'forest-report-preview-01/pass-02/wrapper.log').read_text()
bad=[x for x in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|destination with the same identifier',x,re.I)]
assert not bad,bad
index=R/'data/forest-publication-20261101/INDEX.md'
relative=[]
for target in re.findall(r'\]\(([^)]+)\)',index.read_text()):
 q=(index.parent/target).resolve();assert q.exists() and q.is_relative_to(R)
 relative.append(str(q))
report={'preview_path':str(pp),'preview_sha256':sha(pp.read_bytes()),'original_path':str(op),'original_sha256':sha(op.read_bytes()),'preview_pages':11,'new_advice_pages':[1,2],'original_page_coverage_reused':True,'forms':forms,'links':links,'outline':outlines,'toc_aux':aux,'named_destinations':{k:p.get_destination_page_number(v)+1 for k,v in p.named_destinations.items()},'relative_index_targets':relative,'warnings':bad,'annotation_import_preserved':False}
(D/'pdf-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['forms','toc_aux','named_destinations','links']},indent=2))

