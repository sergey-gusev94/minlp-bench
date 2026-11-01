from reader import *
from pypdf import PdfReader
import re,urllib.parse,collections
r=PdfReader(R/'report/main.pdf');proof=js(P/'final-main-build-05/original-form-and-navigation-proof.json')
def enc(font):
 e=font.get('/Encoding');e=e.get_object() if hasattr(e,'get_object') else e
 if isinstance(e,dict):
  m={};i=0
  for x in e.get('/Differences',[]):
   if isinstance(x,int):i=x
   else:m[i]=str(x);i+=1
  return str(e.get('/BaseEncoding')),m
 return str(e),{}
rows=[]
for topic,item in proof.items():
 if topic=='navigation':continue
 orig=PdfReader(R/item['original_path'])
 for e in item['pages']:
  form=r.pages[e['final_page']-1]['/Resources']['/XObject'][e['form']].get_object();f=form['/Resources'].get('/Font',{});of=orig.pages[e['original_page']-1]['/Resources'].get('/Font',{});ff=[]
  for name,v in of.items():
   a=f[name].get_object();b=v.get_object();ea,ma=enc(a);eb,mb=enc(b);samewidths=list(a.get('/Widths',[]))==list(b.get('/Widths',[]));samefamily=re.sub(r'/[A-Z]{6}\+','/',str(a.get('/BaseFont')))==re.sub(r'/[A-Z]{6}\+','/',str(b.get('/BaseFont')))
   ff.append({'font':str(name),'same_family':samefamily,'same_subtype':a.get('/Subtype')==b.get('/Subtype'),'same_first_last':(a.get('/FirstChar'),a.get('/LastChar'))==(b.get('/FirstChar'),b.get('/LastChar')),'same_widths':samewidths,'same_original_encoding_entries':ea==eb and all(ma.get(k)==x for k,x in mb.items()),'actual_extra_encoding_entries':{k:v for k,v in ma.items() if k not in mb}})
  rows.append({'topic':topic,'actual_page':e['final_page'],'fonts':ff,'all_required_equal':all(all(x[k] for k in ['same_family','same_subtype','same_first_last','same_widths','same_original_encoding_entries']) for x in ff)})
put('fresh88-font-contract03.json',{'pages':rows,'raw_resource_identity_not_claimed':True,'descriptor_metric_and_subset_changes':'The retained raw/descriptor comparisons show import font consolidation and descriptor vertical-metric differences; these are not original glyph-width or family changes. Exact raw font-resource identity and exact vertical extraction metrics are not claimed, consistent with accepted old review scope.'});print('FONTCONTRACT',len(rows),'bad',[(x['topic'],x['actual_page']) for x in rows if not x['all_required_equal']])
nav=js(O/'actual-navigation.json');links=[]
for x in nav['external_actions']:
 if x['page'] not in [189,190,345,346,366,367,417,418]:continue
 uri=x['target'];marker='https://github.com/sergey-gusev94/minlp-bench/blob/main/'
 if not uri.startswith(marker):continue
 rel=urllib.parse.unquote(uri[len(marker):].split('#')[0]);p=R/rel;d=read(p,'affected hosted-format URI local target');links.append({'page':x['page'],'URI':uri,'local_path':str(p),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()})
 if p.suffix=='.md':
  for target in re.findall(r'\[[^]]*\]\(([^)]+)\)',d.decode()):
   t=target.split('#')[0]
   if not t or urllib.parse.urlparse(t).scheme:continue
   q=(p.parent/urllib.parse.unquote(t)).resolve();assert R in q.parents;safe(q)
   if q.is_dir():links.append({'index':str(p),'target':target,'local_path':str(q),'type':'existing directory'})
   else:z=read(q,'affected current index linked local target');links.append({'index':str(p),'target':target,'local_path':str(q),'bytes':len(z),'sha256':hashlib.sha256(z).hexdigest()})
put('hosted-format-local-target-readbacks03.json',links);print('LOCALtargets',len(links))
for n in ['continuation-reader-disclosures-01.json','native-build-sequencing-01.json','audit-later-scope-state-01.json','bt11-later-authority-preparation-01.json']:
 d=read(P/n,'preserved parent incidents/scope');put('incident-reading03/'+n,d)
old=F/'delegated/finish-IQ-and-seventh'
for p in sorted(old.iterdir()):
 if p.name in ['HANDOFF.md','SEAL.json','seal.json','MANIFEST.json']:
  d=read(p,'old2122 publication/coverage boundary');put('old2122-reuse/'+p.name,d)
  if p.name=='HANDOFF.md':print('OLD HANDOFF',d.decode())
print('ROOTDOCS',len(js(O/'bound-ROOT-decisions.json')))
