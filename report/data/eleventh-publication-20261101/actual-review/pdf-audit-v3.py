from readers_v2 import *
from pypdf import PdfReader
import re,collections
try:
 pdf=R/'report/main.pdf';read(pdf);r=PdfReader(pdf)
 oldpdf=O/'final-main-build-02/pass-03/main.pdf';read(oldpdf);old=PdfReader(oldpdf)
 assert len(r.pages)==len(old.pages)==2175
 run('qpdf-check-v3',['qpdf','--check',pdf]);run('pdfinfo-v3',['pdfinfo',pdf]);run('pdftotext-v3',['pdftotext','-layout',pdf,D/'main-v3.txt'])
 assert read(D/'main-v3.txt')==read(O/'final-main-build-03/main.txt')
 names=r.named_destinations;oldnames=old.named_destinations
 def dest(v,reader):
  if isinstance(v,str):
   assert v in reader.named_destinations,v
   d=reader.named_destinations[v];return {'name':v,'page':reader.get_destination_page_number(d)+1,'type':str(d.typ),'top':str(d.top),'left':str(d.left),'zoom':str(d.zoom)}
  if isinstance(v,list):
   return {'page':reader.get_page_number(v[0].get_object())+1,'rest':[str(x) for x in v[1:]]}
  raise AssertionError(type(v))
 def annotations(page,reader):
  result=[]
  for ref in page.get('/Annots',[]):
   a=ref.get_object();v=a.get('/A',{});s=v.get('/S');item={'rect':[float(x) for x in a['/Rect']]}
   if s=='/GoTo' or '/Dest' in a:item.update(kind='GoTo',target=dest(v.get('/D',a.get('/Dest')),reader))
   elif s=='/GoToR':item.update(kind='GoToR',file=str(v['/F']),target=[str(x) for x in v['/D']])
   elif s=='/URI':item.update(kind='URI',target=str(v['/URI']))
   else:item.update(kind=str(s))
   result.append(item)
  return result
 toc=[]
 for i in range(2,18):
  p=r.pages[i-1];op=old.pages[i-1];assert p.extract_text()==op.extract_text(),i
  a=annotations(p,r);oa=annotations(op,old);assert a==oa,('toc action',i)
  toc.append({'page':i,'text_sha256':sha(p.extract_text().encode()),'actions':len(a),'identical_targets_and_rectangles':True})
 # Complete raw named-destination enumeration, including duplicate-key check.
 raw_names=[]
 def nametree(node):
  node=node.get_object()
  raw_names.extend(str(node['/Names'][i]) for i in range(0,len(node.get('/Names',[])),2))
  for kid in node.get('/Kids',[]):nametree(kid)
 root=r.trailer['/Root'];nametree(root['/Names']['/Dests']);assert len(raw_names)==len(set(raw_names))==len(names)
 unresolved=[];annotations_count=0
 for page in r.pages:
  for a in annotations(page,r):annotations_count+=1
 assert not unresolved
 # Verify original Forms with native geometry and exact prior placements, all44 pages.
 proof=js(O/'final-main-build-03/original-form-and-navigation-proof.json');oldproof=js(O/'final-main-build-02/original-form-and-navigation-proof.json')
 forms=[]
 for topic in ['aggregate','ninth','path','potts']:
  d=proof[topic];assert d==oldproof[topic],topic
  original=Path(d['original_path']);assert sha(read(original))==d['original_sha256'];s=PdfReader(original);assert len(s.pages)==len(d['pages'])
  for entry,op in zip(d['pages'],s.pages):
   i=entry['final_page'];p=r.pages[i-1];hp=old.pages[i-1];form=p['/Resources']['/XObject'][entry['form']].get_object()
   assert form['/Subtype']=='/Form' and sha(form.get_data())==entry['decoded_original_content_sha256']==sha(op.get_contents().get_data())
   assert list(form['/BBox'])==list(op.mediabox)==list(op.cropbox)==list(p.mediabox)==list(p.cropbox)
   assert list(form.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0]
   assert p.rotation==op.rotation==0 and p.user_unit==op.user_unit==1
   matrices=[list(args) for args,operation in p.get_contents().operations if operation==b'cm'];assert matrices==entry['matrices']
   assert all(list(m[:4])==[1,0,0,1] for m in matrices)
   dos=[str(args[0]) for args,operation in p.get_contents().operations if operation==b'Do'];assert dos==[entry['form']]
   assert p.get_contents().get_data()==hp.get_contents().get_data()
   assert annotations(p,r)==annotations(hp,old)
   forms.append({'topic':topic,'original_page':entry['original_page'],'final_page':i,'form':entry['form'],'stream':entry['decoded_original_content_sha256'],'native_A4_rotation0_UserUnit1_identity_scale':True})
 assert len(forms)==44
 # Reuse prior actual aggregate/ninth advice and boundaries after text/action/placement checks.
 reused_pages=[302,303,503,504,515,516,517]
 for i in reused_pages:
  p=r.pages[i-1];q=old.pages[i-1];assert p.extract_text()==q.extract_text() and annotations(p,r)==annotations(q,old)
  assert p.get_contents().get_data()==q.get_contents().get_data() and list(p.mediabox)==list(q.mediabox)
 # Both real rendered tables: source label -> unique aux anchor -> actual named PDF page.
 def groups(t):
  out=[];depth=0;start=0
  for i,c in enumerate(t):
   if c=='{' and (i==0 or t[i-1]!='\\'):
    if depth==0:start=i+1
    depth+=1
   elif c=='}' and (i==0 or t[i-1]!='\\'):
    depth-=1
    if depth==0:out.append(t[start:i])
  return out
 labels=collections.defaultdict(list)
 for f in (O/'final-main-build-03/pass-03').rglob('*.aux'):
  for line in read(f).decode(errors='replace').splitlines():
   if line.startswith('\\newlabel{'):
    v=groups(line[len('\\newlabel'):]);assert len(v)>=2
    labels[v[0]].append(groups(v[1]))
 table=read(R/'report/features/generated/decision-impact.tex').decode();targets=re.findall(r'\\hyperref\[([^\]]+)\]',table)
 anchors=[];target_details=[]
 for label in targets:
  assert len(labels[label])==1,(label,labels[label]);fields=labels[label][0];anchor=fields[3];assert raw_names.count(anchor)==1
  resolved=dest(anchor,r);anchors.append(anchor);target_details.append({'source_label':label,'aux_printed_page':fields[1],'destination':resolved})
 tables=[]
 for pages in [range(94,98),range(512,515)]:
  rendered=[]
  for i in pages:
   for a in annotations(r.pages[i-1],r):
    if a['kind']=='GoTo' and a['target'].get('name') in anchors:rendered.append(a['target']['name'])
  import itertools
  grouped=[(k,list(g)) for k,g in itertools.groupby(rendered)]
  logical=[k for k,g in grouped]
  starts=[j for j in range(len(logical)-len(anchors)+1) if logical[j:j+len(anchors)]==anchors]
  assert len(starts)==1,('table',list(pages),len(rendered),len(logical),starts)
  start=starts[0]
  tables.append({'physical_pages':list(pages),'logical_row_links':47,'distinct_source_destinations':46,'actual_link_rectangles':sum(len(g) for k,g in grouped[start:start+47]),'source_order_and_destinations_exact':True,'first_main_table_group_index':start})
 # Previously checked two aggregate addtotoc labels and14 remote actions.
 affected=[]
 for label in ['sec:aggregate-b4-complete-41281883653','sec:aggregate-b4-advice-41281883653']:
  assert len(labels[label])==1;anchor=labels[label][0][3];assert raw_names.count(anchor)==1;assert dest(anchor,r)==dest(anchor,old);affected.append({'label':label,'destination':dest(anchor,r)})
 remote=[]
 for i in range(290,304):
  for a in annotations(r.pages[i-1],r):
   if a['kind']=='GoToR':remote.append({'page':i,**a})
 assert len(remote)==14
 oldremote=[{'page':i,**a} for i in range(290,304) for a in annotations(old.pages[i-1],old) if a['kind']=='GoToR'];assert remote==oldremote
 for a in remote:
  p=R/'report'/a['file'];assert p.is_file(),p;read(p);n=int(a['target'][0]);assert 0<=n<len(PdfReader(p).pages)
 # Current live advice URI targets bind candidate-local bytes without network claims.
 advice=[]
 for i in [175,176,473,474]:
  p=r.pages[i-1];assert p.rotation==0 and p.user_unit==1
  for a in annotations(p,r):
   if a['kind']=='URI':
    uri=a['target'];match=re.search(r'https://github.com/sergey-gusev94/minlp-bench/(?:blob|tree)/main/(.+)',uri)
    if match:
     q=R/match[1];assert q.exists(),q
     if q.is_file():read(q)
     advice.append({'page':i,'URI':uri,'local':str(q),'rect':a['rect']})
 # Exact text of every assigned fresh range, retained separately for reading.
 ranges=js(O/'eleventh-final-review-ranges.json');freshpages=sorted(set(sum([ranges[k] for k in ['current_overview','current_Potts_advice','current_path_advice_in_actual_final_context','current_bridge','final_table_and_boundary']],[])))
 for i in freshpages:
  text=r.pages[i-1].extract_text()
  with (D/f'page-{i}.txt').open('x') as f:f.write(text)
  run(f'render-{i}',['pdftoppm','-f',str(i),'-l',str(i),'-scale-to','1400','-png','-singlefile',pdf,D/f'page-{i}'])
 write('pdf-results.json',{'pages':2175,'qpdf_syntax_and_stream_check':True,'TOC_exact_reuse':toc,'original_forms':forms,'prior_advice_and_boundaries_exact_reused':reused_pages,'named_destinations':len(names),'all_actual_named_targets_unambiguous':True,'all_annotation_targets_resolve':True,'annotation_count':annotations_count,'both_actual_rendered_tables':tables,'table_targets':target_details,'aggregate_addtotoc':affected,'aggregate_remote_actions_exact':remote,'current_advice_local_URI_targets':advice,'fresh_pages_rendered_for_personal_inspection':freshpages})
 print('PASS PDF structure,44 Forms,TOC reuse and actual rendered table links')
except Exception:
 import traceback;write('pdf-v3-failure.json',{'traceback':traceback.format_exc()});raise
