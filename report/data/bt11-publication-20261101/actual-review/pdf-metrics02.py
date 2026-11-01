from reader import *
from pypdf import PdfReader
from pypdf.generic import IndirectObject,StreamObject
import re,collections,urllib.parse
r=PdfReader(R/'report/main.pdf');proof=js(P/'final-main-build-05/original-form-and-navigation-proof.json')
def vals(font):
 font=font.get_object();name=str(font.get('/BaseFont',''));name=re.sub(r'/[A-Z]{6}\+', '/',name)
 metrics={k:str(font.get(k)) for k in ['/Subtype','/FirstChar','/LastChar','/Widths','/Encoding']}
 if font.get('/Widths'):metrics['/Widths']=[str(x) for x in font['/Widths']]
 # Encoding is an owner-local dictionary or name; compare decoded encoding dictionary.
 enc=font.get('/Encoding');metrics['/Encoding']=str(enc.get_object()) if isinstance(enc,IndirectObject) else str(enc)
 desc=font.get('/FontDescriptor');descriptor={}
 if desc:
  desc=desc.get_object()
  for k in ['/Flags','/FontBBox','/ItalicAngle','/Ascent','/Descent','/CapHeight','/XHeight','/StemV','/StemH','/MissingWidth']:descriptor[k]=str(desc.get(k))
 return {'family':name,'metrics':metrics,'descriptor':descriptor}
rows=[]
for topic,item in proof.items():
 if topic=='navigation':continue
 orig=PdfReader(R/item['original_path'])
 for e in item['pages']:
  form=r.pages[e['final_page']-1]['/Resources']['/XObject'][e['form']].get_object();f=form['/Resources'].get('/Font',{});of=orig.pages[e['original_page']-1]['/Resources'].get('/Font',{})
  aa={k:vals(v) for k,v in f.items()};bb={k:vals(v) for k,v in of.items()};rows.append({'topic':topic,'page':e['final_page'],'same_font_families_metrics_descriptors':aa==bb,'actual':aa,'original':bb})
put('fresh88-font-metrics02.json',rows);print('METRIC MISMATCHES',[(x['topic'],x['page']) for x in rows if not x['same_font_families_metrics_descriptors']])
# Determine why raw font-resource identity is too strong, without changing either original.
item=proof['matching'];orig=PdfReader(R/item['original_path']);e=item['pages'][0];form=r.pages[e['final_page']-1]['/Resources']['/XObject'][e['form']].get_object()
put('font-resource-raw-identity-diagnostic.txt','ACTUAL\n'+str(form['/Resources']['/Font'])+'\nORIGINAL\n'+str(orig.pages[0]['/Resources']['/Font'])+'\n')
# Authenticate the caller by its hash-bound prior exact path, never by a guessed name.
prior=js(P/'review-matching16-01/INPUT_MANIFEST.json');hits=[(k,v) for k,v in prior['files'].items() if k.startswith(str(R)+'/') and v['sha256']=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'];assert len(hits)==1
p,e=hits[0];d=read(Path(p),'exact hash-bound actual caller');assert hashlib.sha256(d).hexdigest()==e['sha256'];put('caller-identity-correction.json',{'correct_path':p,'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest(),'prior_wrong_reader_assumption':'check_topic_report.py was incorrectly assumed to be the named caller; that unchanged checker is a separate file','subject_changed':False})
# Hosted-format advice URLs are verified against local paths only; no network operation.
nav=js(O/'actual-navigation.json');links=[]
for x in nav['external_actions']:
 if x['page'] not in [189,190,345,346,366,367,417,418]:continue
 uri=x['target'];marker='https://github.com/sergey-gusev94/minlp-bench/blob/main/'
 if uri.startswith(marker):
  rel=urllib.parse.unquote(uri[len(marker):].split('#')[0]);p=R/rel;d=read(p,'affected hosted-format link local target');links.append({'page':x['page'],'URI':uri,'local_path':str(p),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()})
  if p.suffix=='.md':
   for target in re.findall(r'\[[^]]*\]\(([^)]+)\)',d.decode()):
    t=target.split('#')[0]
    if not t or urllib.parse.urlparse(t).scheme:continue
    q=(p.parent/urllib.parse.unquote(t)).resolve();assert R in q.parents;z=read(q,'affected current index linked local target');links.append({'index':str(p),'target':target,'local_path':str(q),'bytes':len(z),'sha256':hashlib.sha256(z).hexdigest()})
put('hosted-format-local-target-readbacks.json',links);print('HOSTED FORMAT LOCAL TARGETS',len(links),'CALLER',p)
