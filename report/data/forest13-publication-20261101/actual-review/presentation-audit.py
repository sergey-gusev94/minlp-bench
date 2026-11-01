from pathlib import Path
import os,sys,json,re,hashlib,subprocess,collections,copy,xml.etree.ElementTree as ET
from pypdf import PdfReader
D=Path(__file__).parent;O=D.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(D/'tmp'));os.environ.clear();os.environ.update(env)
inputs={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def js(p):return json.loads(read(p))
def write(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(x if isinstance(x,bytes) else (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode())
def uncomment(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a],env=env)
owned=js(O/'forest13-owned.json');assert len(owned)==69
for name in owned:
 p=R/name
 for q in [p,*p.parents]:assert not q.is_symlink(),str(q)
 assert p.resolve().is_relative_to(R/'report')
repair=O/'forest13-placement-repair-01';edit=O/'forest13-report-edit-01'
topic='report/topics/binary-count-forest.tex';main='report/main.tex';wrap='report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex'
insertion=b'\\input{chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455}\n'
tb=read(repair/'preimages'/topic);ta=read(repair/'postimages'/topic)
assert len(tb)-len(ta)==len(insertion)==82 and tb.count(insertion)==1 and tb.replace(insertion,b'')==ta==read(R/topic)
assert sha(ta)=='27c42dbd427ecb0cda97c6eea94438dc0f78d7241dae7268fba28bdbbcf4a291' and len(ta)==595
assert tb==git('show','HEAD:'+topic)
mb=read(repair/'preimages'/main);ma=read(repair/'postimages'/main)
assert mb==git('show','HEAD:'+main)
old=b'\\include{topics/binary-count-forest}\n';new=old+b'\\clearpage\n'+insertion+b'\\clearpage\n'
assert mb.count(old)==1 and mb.replace(old,new)==ma==read(edit/'preimages'/main)
assert read(edit/'postimages'/main)==read(R/main)
assert ma.replace(b'data/energy-publication-20261101/current-conclusion-status',b'data/forest13-publication-20261101/current-conclusion-status')==read(R/main)
assert read(edit/'preimages'/wrap)==git('show','HEAD:'+wrap)
assert read(edit/'postimages'/wrap)==read(R/wrap)
assert read(R/wrap)==read(edit/'preimages'/wrap).replace(b'current-integration-advice}',b'current-integration-advice-canonical-13}')
paths=[];labels=collections.defaultdict(list);cycles=[]
def walk(name,stack=()):
 assert name not in stack,(name,stack)
 p=R/name;assert p.resolve().is_relative_to(R/'report')
 for q in [p,*p.parents]:assert not q.is_symlink()
 paths.append(name);text=uncomment(read(p).decode())
 for label in re.findall(r'\\label\s*\{([^}]+)\}',text):labels[label].append(name)
 for dest in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}',text):walk('report/'+(dest if Path(dest).suffix else dest+'.tex'),stack+(name,))
walk(main)
graph=js(edit/'graph-after.json');assert paths==graph['paths'];assert dict(labels)==graph['labels'];assert {k:v for k,v in labels.items() if len(v)>1}==graph['duplicates'];assert len(graph['duplicates'])==7
advice='report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/current-integration-advice-canonical-13.tex'
oldadvice=advice.replace('current-integration-advice-canonical-13','current-integration-advice')
base='report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/'
assert paths.count(topic)==paths.count(wrap)==paths.count(advice)==1
assert not any(p in paths for p in [oldadvice,base+'advice.tex',base+'original-component.tex'])
for n in [oldadvice,base+'advice.tex',base+'original-component.tex',base+'original-report.pdf']:
 assert read(R/n)==git('show','HEAD:'+n)
for k in ['sec:bcf-b4-41283635455-advice','sec:bcf-b4-41283635455-limits']:assert labels[k]==[advice]
texts={p:uncomment(read(R/p).decode()) for p in paths}
pdfanchors=[]
for n,s in texts.items():
 pdfanchors += [(n,k) for k in re.findall(r'addtotoc=\{1,section,1,\{[^}]+\},([^}]+)\}',s)]
assert sum(k=='sec:bcf-b4-41283635455-original' for n,k in pdfanchors)==1
pre=read(R/main).split(b'\\begin{document}',1)[0]
assert pre==read(O/'forest13-report-preview-01/wrapper.tex').split(b'\\begin{document}',1)[0]
write('source-placement.json',{'owned_count':len(owned),'owned_live':{n:sha(read(R/n)) for n in owned},'82byte_exact_repair':True,'main_status_route_only_later_edit':True,'active_paths':len(paths),'duplicates':graph['duplicates'],'affected_paths_once':True,'old_advice_inactive':True,'scientific_TeX_not_imported_twice':True,'preamble_sha256':sha(pre),'paths_symlink_free':True,'pdfanchors':pdfanchors})
# Render only from the actual validated projection's private presentation successor.
c=js(D/'attempt-02/loader-projection.json');render_input=js(O/'forest13-overview-render-input.json')
ids={f['id'] for t in js(R/'report/data/campaign-execution/topic-map.json')['topics'] if t['document']=='main' for f in t['features']}
records=copy.deepcopy([v for k,v in c['current_decisions'].items() if k in ids]);changes={}
for r in records:
 if 'borderline_flips' not in r['full']:
  assert r['feature']=='scip-binary-count-forest' and r['full']['gained']==r['full']['lost']==[]
  r['full']['borderline_flips']=[];changes[r['feature']]=[]
assert render_input['records']==records and render_input['presentation_only_borderline_fields']==changes=={'scip-binary-count-forest':[]}
sys.path.insert(0,str(R/'report/tools'))
from decision_impact_table import render
table=render(records);assert len(records)==47
assert table.encode()==read(O/'forest13-overview-02.tex')==read(R/'report/features/generated/decision-impact.tex')==read(edit/'postimages/report/features/generated/decision-impact.tex')
assert table.replace('tab:decision-impact','tab:final-decision-impact').encode()==read(R/'report/features/generated/decision-impact-final.tex')
for n in ['decision-impact.tex','decision-impact-final.tex']:
 assert read(edit/'preimages/report/features/generated'/n)==git('show','HEAD:report/features/generated/'+n)
row=next(l for l in table.splitlines() if '{Binary-count-forest}' in l or '[ch:scip-binary-count-forest]' in l)
write('overview-verification.json',{'private_render_exact':True,'changes':changes,'rows':47,'forest_row':row,'both_labels_only_established_difference':True,'canonical_unchanged':True,'adapter_read_as_data':sha(read(O/'overview_adapter.py'))})
# Full nine-page scientific coverage is reused; inspect all imported forms and navigation here.
original=R/(base+'original-report.pdf');preview=O/'forest13-report-preview-01/pass-02/wrapper.pdf'
assert sha(read(original))=='dd693359102468fced4b2e3ff67ee507b974315c252996da4554d5afc11004bc'
read(preview);orig=PdfReader(original);doc=PdfReader(preview);assert len(orig.pages)==9 and len(doc.pages)==11
def fonts(res):
 out=[]
 for _,ref in res['/Font'].items():
  f=ref.get_object();out.append({'family':re.sub(r'^/[A-Z]{6}\+','/',str(f['/BaseFont'])),'subtype':str(f['/Subtype']),'first':f.get('/FirstChar'),'last':f.get('/LastChar'),'widths':list(f.get('/Widths',[]))})
 return sorted(out,key=lambda x:json.dumps(x,sort_keys=True))
forms=[]
for i,p in enumerate(doc.pages[2:]):
 op=orig.pages[i];ops=p.get_contents().operations;dos=[args for args,code in ops if code==b'Do'];assert len(dos)==1
 assert all(code in [b'q',b'Q',b'cm',b'Do',b'g',b'G'] for args,code in ops)
 cm=[list(map(float,args)) for args,code in ops if code==b'cm'];assert cm==[[1.,0.,0.,1.,0.001,0.001]]
 form=p['/Resources']['/XObject'][dos[0][0]].get_object()
 assert form['/Subtype']=='/Form' and form.get('/Matrix',[1,0,0,1,0,0])==[1,0,0,1,0,0]
 assert list(map(float,form['/BBox']))==list(map(float,op.mediabox))==list(map(float,p.mediabox))
 assert p.get('/Rotate',0)==op.get('/Rotate',0)==0 and p.get('/UserUnit',1)==op.get('/UserUnit',1)==1
 assert form.get_data()==op.get_contents().get_data()
 assert fonts(form['/Resources'])==fonts(op['/Resources'])
 forms.append({'original_page':i+1,'preview_page':i+3,'decoded_stream_sha256':sha(form.get_data()),'cm':cm,'native_A4':True,'font_families_widths_advances_equal':True,'other_paint_overlay':False})
dest={k:doc.get_destination_page_number(v)+1 for k,v in doc.named_destinations.items()}
assert dest['section*.2']==1 and dest['section*.4']==2 and dest['section.0.1']==3
outline=[{'title':str(x['/Title']),'page':doc.get_destination_page_number(x)+1} for x in doc.outline]
assert [x['page'] for x in outline]==[1,3]
links=[]
for i,p in enumerate(doc.pages):
 for ref in p.get('/Annots',[]):
  a=ref.get_object()
  if a.get('/Subtype')=='/Link':links.append({'page':i+1,'dest':str(a.get('/Dest')),'action':str(a.get('/A'))})
assert len({str(x['action']) for x in links if '/URI' in x['action']})==3
for m in re.findall(r'\\href\{https://github.com/sergey-gusev94/minlp-bench/blob/main/([^}]+)\}',read(R/advice).decode()):assert (R/m).is_file();read(R/m)
for p in [preview,original]:
 stem='preview' if p==preview else 'original'
 r=subprocess.run(['pdftotext','-bbox',str(p),str(D/(stem+'-bbox.html'))],capture_output=True,env=env);write(stem+'-bbox-command.json',{'args':r.args,'exit':r.returncode,'stderr':r.stderr.decode()});assert r.returncode==0
ns={'x':'http://www.w3.org/1999/xhtml'}
oldpages=ET.parse(D/'original-bbox.html').findall('.//x:page',ns);newpages=ET.parse(D/'preview-bbox.html').findall('.//x:page',ns)
geometry=[]
for i,(op,np) in enumerate(zip(oldpages,newpages[2:])):
 ow=op.findall('.//x:word',ns);nw=np.findall('.//x:word',ns);assert [x.text for x in ow]==[x.text for x in nw]
 dx=max(abs(float(a.attrib[k])-float(b.attrib[k])) for a,b in zip(ow,nw) for k in ['xMin','xMax']);assert dx<0.0011
 dy=max(abs(float(a.attrib[k])-float(b.attrib[k])) for a,b in zip(ow,nw) for k in ['yMin','yMax'])
 geometry.append({'page':i+1,'word_order_text_equal':True,'max_x_delta_bp':dx,'max_extractor_y_delta_bp':dy})
for p in newpages[:2]:
 assert all(0<=float(w.attrib['xMin'])<float(w.attrib['xMax'])<=float(p.attrib['width']) and 0<=float(w.attrib['yMin'])<float(w.attrib['yMax'])<=float(p.attrib['height']) for w in p.findall('.//x:word',ns))
write('pdf-verification.json',{'preview_sha256':sha(read(preview)),'pages':11,'forms':forms,'text_and_geometry':geometry,'named_destinations':dest,'outline':outline,'links':links,'font_resource_byte_identity_not_claimed':True,'vertical_extractor_identity_not_claimed':True,'main_historical_sha256':sha(read(R/'report/main.pdf'))})
assert sha(read(R/'report/main.pdf'))=='3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909'
# Scope-only boundary/table/status preview, using actual current preamble and active placements.
wrapper=pre+b'\\begin{document}\n\\tableofcontents\n\\clearpage\n'+new+b'\\clearpage\n\\input{features/generated/decision-impact}\n\\clearpage\n\\input{features/generated/decision-impact-final}\n\\clearpage\n\\input{data/forest13-publication-20261101/current-conclusion-status}\n\\end{document}\n'
write('boundary.tex',wrapper)
write('inputs-presentation.json',inputs)
print(json.dumps({'PASS':'source/placement/graphs/private rendering/forms/native scale/font widths/TOC/links','paths':len(paths),'forms':len(forms),'preview_sha256':sha(read(preview))}))
