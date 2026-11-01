from reader import *
import re
from pypdf import PdfReader
from pypdf.generic import ContentStream
B=O/'final-main-build-04'
main=PdfReader(R/'report/main.pdf'); preview=PdfReader(O/'energy-report-preview-01/pass-02/wrapper.pdf')
proof=js(B/'original-form-and-navigation-proof.json')
forms={}
for i,p in enumerate(main.pages):
 for name,obj in p.get('/Resources',{}).get('/XObject',{}).items():
  f=obj.get_object()
  if f.get('/Subtype')=='/Form': forms.setdefault(sha(f.get_data()),[]).append((i,name,f))
result={}; dests=main.named_destinations
for topic in ['ninth','path','potts','aggregate','forest','energy']:
 spec=proof[topic]; src=R/spec['original_path']; sb=read(src); orig=PdfReader(src)
 assert sha(sb)==spec['original_sha256']
 rows=[]
 for j,op in enumerate(orig.pages):
  stream=op.get_contents().get_data(); h=sha(stream); candidates=forms[h]; assert len(candidates)==1,(topic,j,len(candidates))
  i,name,f=candidates[0]; p=main.pages[i]
  ops=ContentStream(p.get_contents(),main).operations
  paint=[(str(opr),str(val)) for val,opr in ops if opr in [b'Tj',b'TJ',b'Do',b'S',b'f',b'f*',b'B',b'sh']]
  assert len(paint)==1 and paint[0][0]=="b'Do'"
  cm=[list(map(float,val)) for val,opr in ops if opr==b'cm']; assert cm==[[1.,0.,0.,1.,.001,.001]],(topic,j,cm)
  box=list(map(float,op.mediabox)); assert list(map(float,p.mediabox))==box==list(map(float,f['/BBox']))
  assert list(map(float,p.cropbox))==list(map(float,op.cropbox))
  assert p.get('/Rotate',0)==op.get('/Rotate',0)==0 and p.get('/UserUnit',1)==op.get('/UserUnit',1)==1
  assert list(f.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0]
  assert i+1==spec['pages'][j]['final_page']
  # Compare exact character-code advances, encoding maps and nested font widths.
  def fonts(res):
   out={}
   for key,ref in res.get('/Font',{}).items():
    ff=ref.get_object(); subs=[ff]+[x.get_object() for x in ff.get('/DescendantFonts',[])]
    out[str(key)]={'type':str(ff.get('/Subtype')),'first':ff.get('/FirstChar'),'last':ff.get('/LastChar'),'widths':[str(s.get('/Widths')) for s in subs],'W':[str(s.get('/W')) for s in subs],'DW':[str(s.get('/DW')) for s in subs],'encoding':str(ff.get('/Encoding')),'ToUnicode':sha(ff['/ToUnicode'].get_data()) if ff.get('/ToUnicode') else None}
   return out
  fo=fonts(op['/Resources']); fi=fonts(f['/Resources'])
  def encoding(font):
   enc=font.get('/Encoding'); enc=enc.get_object() if enc else None; dif=enc.get('/Differences',[]) if hasattr(enc,'get') else []; out={}; code=0
   if font.get('/FontDescriptor') and font['/FontDescriptor'].get('/FontFile'):
    header=font['/FontDescriptor']['/FontFile'].get_data().split(b'currentfile eexec')[0]
    out={int(c):'/'+g.decode() for c,g in re.findall(rb'dup\s+(\d+)\s+/([^\s]+)\s+put',header)}
   for v in dif:
    if isinstance(v,int): code=v
    else: out[code]=str(v); code+=1
   return out
  used={}; active=None
  for vals,operator in ContentStream(op.get_contents(),orig).operations:
   if operator==b'Tf': active=str(vals[0])
   if operator in [b'Tj',b'TJ',b"'",b'"']:
    values=vals[0] if operator==b'TJ' else [vals[-1]]
    for v in values:
     if isinstance(v,(str,bytes)):
      bs=v.original_bytes if hasattr(v,'original_bytes') else v
      if isinstance(bs,str): bs=bs.encode('latin1')
      used.setdefault(active,set()).update(bs)
  for key,fr in fo.items():
   for prop in ['type','first','last','widths','W','DW']:
    assert fr[prop]==fi[key][prop],(topic,j,key,prop)
   eo=encoding(op['/Resources']['/Font'][key]); ei=encoding(f['/Resources']['/Font'][key])
   assert {c:eo.get(c) for c in used.get(key,[])}=={c:ei.get(c) for c in used.get(key,[])},(topic,j,key,'used encoding')
  fo={k:{**v,'used_codes':sorted(used.get(k,[]))} for k,v in fo.items()}
  rows.append({'original_page':j+1,'final_page':i+1,'stream_sha256':h,'box':box,'placement':cm,'font_advance_resources':fo,'no_overlay':True,'original_annotations':len(op.get('/Annots',[])),'import_annotations':len(p.get('/Annots',[]))})
 result[topic]={'standalone_path':str(src),'sha256':sha(sb),'pages':rows}
# Independently inspect all named links in affected pages and contents, resolving PDF names.
affected=set(range(1,17))|set(range(93,97))|set(range(186,198))|set(range(299,315))|set(range(328,347))|set(range(537,543))
links=[]; missing=[]
for i in sorted(affected):
 for ref in main.pages[i].get('/Annots',[]):
  a=ref.get_object(); ac=a.get('/A',{}); d=a.get('/Dest') or ac.get('/D')
  typ=ac.get('/S'); row={'page':i+1,'type':str(typ),'target':str(d or ac.get('/URI'))}
  if typ=='/GoTo' or a.get('/Dest'):
   if isinstance(d,str):
    if d not in dests: missing.append(row)
    else: row['resolved_page']=main.get_destination_page_number(dests[d])+1
   else: row['direct_destination']=str(d)
  if typ=='/GoToR': row['file']=str(ac.get('/F'));row['page0']=d[0]
  links.append(row)
assert not missing,missing
# Resolve every energy per-page destination by actual PDF name, not page offsets.
energy_names={k:main.get_destination_page_number(v)+1 for k,v in dests.items() if 'scip-fec-41283603771' in k}
preview_rows=[]
for j,op in enumerate(PdfReader(R/proof['energy']['original_path']).pages):
 pp=preview.pages[j]; fs=[x.get_object() for x in pp['/Resources']['/XObject'].values() if x.get_object().get('/Subtype')=='/Form'];assert len(fs)==1
 assert fs[0].get_data()==op.get_contents().get_data()
 assert list(pp.mediabox)==list(op.mediabox)==list(fs[0]['/BBox'])
 assert [list(v) for v,o in ContentStream(pp.get_contents(),preview).operations if o==b'cm']==[[1,0,0,1,.001,.001]]
 preview_rows.append({'page':j+1,'stream':sha(fs[0].get_data())})
save('pdf-proof-independent.json',{'artifact':{'pages':len(main.pages),'bytes':len(read(R/'report/main.pdf')),'sha256':sha(read(R/'report/main.pdf'))},'imports':result,'preview_energy':preview_rows,'energy_named_pages':energy_names,'affected_links':links,'missing_affected_named_destinations':missing,'named_destination_count':len(dests)})
print('PASS68 original Forms, geometry, order, unit scale and font character advances; preview15. Energy names:',energy_names)
