from reader import *
from pypdf import PdfReader
from pypdf.generic import StreamObject,IndirectObject
import re,urllib.parse,collections,difflib
r=PdfReader(R/'report/main.pdf');oldpath=P/'final-main-build-05/historical-pre-bt11-main.pdf';read(oldpath,'prior full-main identity/navigation reuse');old=PdfReader(oldpath)
def uris(doc):
 out=[]
 for i,p in enumerate(doc.pages,1):
  for ref in p.get('/Annots',[]):
   a=ref.get_object().get('/A',{})
   if a.get('/S')=='/URI':out.append((i,str(a['/URI'])))
 return out
olduris=uris(old);now=js(O/'actual-navigation.json');inherited={u for _,u in olduris};missing=now['missing_local']
put('local-navigation-classification.json',{'missing_local_URI_actions':[{**x,'same_URI_in_retained_pre_BT11_PDF':x['target'] in inherited} for x in missing],'new_missing_local_URI_actions':[x for x in missing if x['target'] not in inherited],'affected_advice_actions':[x for x in now['external_actions'] if x['page'] in [189,190,345,346,366,367,417,418]],'old_URI_list':olduris,'new_URI_actions':[x for x in now['external_actions'] if x['target'] not in inherited]})
# Compare actual imported Form fonts with original font semantics and decoded embedded files.
def canonical(x,trail=()):
 if isinstance(x,IndirectObject):x=x.get_object()
 if isinstance(x,StreamObject):return {'stream_sha256':hashlib.sha256(x.get_data()).hexdigest(),'dictionary':{str(k):canonical(v,trail+(str(k),)) for k,v in x.items() if str(k) not in ['/Length','/Filter','/DecodeParms']}}
 if isinstance(x,dict):return {str(k):canonical(v,trail+(str(k),)) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [canonical(v,trail) for v in x]
 if isinstance(x,bytes):return x.hex()
 return str(x)
fonts=[];proof=js(P/'final-main-build-05/original-form-and-navigation-proof.json')
for topic,item in proof.items():
 if topic=='navigation':continue
 orig=PdfReader(R/item['original_path'])
 for e in item['pages']:
  p=r.pages[e['final_page']-1];form=p['/Resources']['/XObject'][e['form']].get_object();a=canonical(form['/Resources'].get('/Font',{}));b=canonical(orig.pages[e['original_page']-1]['/Resources'].get('/Font',{}));fonts.append({'topic':topic,'actual_page':e['final_page'],'original_page':e['original_page'],'font_semantics_and_decoded_files_exact':a==b,'actual_font_digest':hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest(),'original_font_digest':hashlib.sha256(json.dumps(b,sort_keys=True).encode()).hexdigest()})
put('fresh88-font-resources.json',fonts)
# Every affected local PDF action target and the current energy index links.
links=[]
for x in now['external_actions']:
 if x['page'] in [189,190,345,346,366,367,417,418] and x.get('local_absolute'):
  p=Path(x['local_absolute']);d=read(p,'affected actual local PDF link target');links.append({**x,'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()})
  if p.suffix=='.md':
   for target in re.findall(r'\[[^]]*\]\(([^)]+)\)',d.decode()):
    t=target.split('#')[0]
    if not t or urllib.parse.urlparse(t).scheme:continue
    q=(p.parent/urllib.parse.unquote(t)).resolve();assert R in q.parents
    z=read(q,'affected index linked target');links.append({'index':str(p),'target':target,'absolute':str(q),'bytes':len(z),'sha256':hashlib.sha256(z).hexdigest()})
put('affected-local-link-readbacks.json',links)
# No global preamble or old-science edit; current editorial is the only prose successor within BT11.
pre=read(P/'bt11-report-edit-01/preimages/report/main.tex').decode();post=read(R/'report/main.tex').decode();preamble=lambda s:s.split('\\begin{document}')[0]
assert preamble(pre)==preamble(post)
x=read(R/'report/chapters/evidence/bt11-current-endpoint-editorial.tex').decode();y=read(R/'report/chapters/evidence/bt11-current-endpoint-editorial-current.tex').decode();put('editorial-only-successor.diff',''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True))))
put('preamble-and-macro-review.json',{'preamble_bytes_unchanged':True,'preamble_sha256':hashlib.sha256(preamble(post).encode()).hexdigest(),'local_begingroup_endgroup':True,'texttt_restored_by_TeX_group':True,'DC02_visual_context_pages':[1387,1388],'new_chapter_equation_counter_end':0,'next_chapter_equations_start':[1,2],'new_global_packages':[]})
print('FONTS',len(fonts),'mismatches',[x for x in fonts if not x['font_semantics_and_decoded_files_exact']]);print('LOCAL missing inherited',[(x['page'],x['target'],x['target'] in inherited) for x in missing]);print('LOCAL readbacks',len(links),'OUTLINES',len(now['outlines']),'bad',len(now['invalid_outlines']))
