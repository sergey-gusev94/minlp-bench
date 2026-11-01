from reader import *
from pypdf import PdfReader
import re,urllib.parse,collections
B=O/'final-main-build-04'; pdf=PdfReader(R/'report/main.pdf'); names=pdf.named_destinations
aux='\n'.join(read(p).decode() for p in (B/'pass-03').rglob('*.aux')); toc=read(B/'pass-03/main.toc').decode(); required={
'sec:scip-fec-41283603771-original-20261101':330,
'sec:scip-fec-41283603771-accepted-20261101':345,
'sec:scip-fec-41283603771-limits-20261101':346,
'sec:aggregate-b4-complete-41281883653':301,
'sec:aggregate-b4-advice-41281883653':313}
labels={}
for key,page in required.items():
 rows=[line for line in aux.splitlines() if line.startswith('\\newlabel{'+key+'}')];assert len(rows)==1,(key,rows)
 dest=re.search(r'\}\{(section[^{}]*)\}\{\}\}',rows[0]).group(1);assert pdf.get_destination_page_number(names[dest])+1==page
 labels[key]={'aux':rows[0],'destination':dest,'physical_page':page,'TOC_lines':[x for x in toc.splitlines() if '{'+dest+'}' in x]}
 if 'limits' not in key:assert len(labels[key]['TOC_lines'])==1
links=[]; internal=0; aggregate_remote=[]; local=[]
for i,p in enumerate(pdf.pages):
 for ref in p.get('/Annots',[]):
  a=ref.get_object();ac=a.get('/A',{});kind=ac.get('/S');target=a.get('/Dest') or ac.get('/D')
  if kind=='/GoTo' or a.get('/Dest'):
   internal+=1
   if isinstance(target,str):assert target in names,(i,target)
  if i in [300,301,302,303,304,305,306,307,308,309,310,311,312,313] and kind=='/GoToR':
   fn=ac['/F'];fn=fn.get('/F') if hasattr(fn,'get') else str(fn);file=R/'report'/urllib.parse.unquote(fn); assert file.is_file();p0=int(target[0]);remote=PdfReader(file);assert 0<=p0<len(remote.pages)
   aggregate_remote.append({'physical_page':i+1,'file':str(file),'page0':p0,'file_sha256':sha(read(file))})
  if i+1 in [187,188,345,346,313,314] and kind=='/URI':
   uri=str(ac['/URI']);prefix='https://github.com/sergey-gusev94/minlp-bench/blob/main/'
   if uri.startswith(prefix):file=R/urllib.parse.unquote(uri[len(prefix):]);assert file.exists();local.append({'page':i+1,'URI':uri,'local':str(file),'sha256':sha(read(file))})
assert len(aggregate_remote)==14 and [x['page0'] for x in aggregate_remote]==list(range(12))+[0,1]
# Each affected TOC entry action targets the intended unique named destination.
for key,info in labels.items():
 if not info['TOC_lines']:continue
 hits=[]
 for i in range(1,17):
  for ref in pdf.pages[i].get('/Annots',[]):
   a=ref.get_object();ac=a.get('/A',{});d=a.get('/Dest') or ac.get('/D')
   if d==info['destination']:hits.append(i+1)
 assert hits,(key,'no TOC link');info['actual_TOC_link_pages']=hits
# All 15 original energy page destinations, forest advice and every standalone index link.
energy={k:pdf.get_destination_page_number(v)+1 for k,v in names.items() if k.startswith('scip-fec-41283603771-original-20261101.')}
assert len(energy)==15
for j in range(1,16):assert energy[f'scip-fec-41283603771-original-20261101.{j}']==329+j
indexes=[]
for idx in [R/'report/data/energy-publication-20261101/INDEX.md',R/'report/data/forest-publication-20261101/INDEX.md']:
 for dest in re.findall(r'\]\(([^)]+)\)',read(idx).decode()):
  target=(idx.parent/dest).resolve();assert target.exists();indexes.append({'index':str(idx),'target':str(target),'sha256':sha(read(target)) if target.is_file() else None})
# Actual installed projection -> independent exact ordered table rows.
c=js(D/'loader-01/stdout');mapping=js(R/'report/data/campaign-execution/topic-map.json')['topics'];features={f['id'] for topic in mapping if topic['document']=='main' for f in topic['features']};records=[r for r in c['current_decisions'].values() if r['feature'] in features]
assert len(records)==47
counts=collections.Counter((r['solver'],r['accepted_recommendation']) for r in records)
assert counts=={('discopt','on'):7,('discopt','off'):17,('scip','on'):3,('scip','off'):20}
def flips(r):
 b=set(r['full']['borderline_flips']);g=set(r['full']['gained']);l=set(r['full']['lost']);return len(g-b),len(l-b),len(g&b),len(l&b)
def order(r):
 g,l,_,_=flips(r);return (-(g-l),-g,r['accepted_recommendation']!='on',-r['affected']['instances'],r['feature'])
def tex(s):return str(s).translate(str.maketrans({'&':r'\&','%':r'\%','_':r'\_','#':r'\#'}))
expected=[]
for r in sorted(records,key=order):
 g,l,bg,bl=flips(r);name=tex(r['display_name'])+(r'$^\dagger$' if r.get('slowdown_tradeoff_accepted') else '');aff='--'
 if r.get('affected_aggregate_meaningful') and r['affected']['sgm_ratio'] is not None:aff=f"{r['affected']['sgm_ratio']:.6f}"+(r'$^*$' if r.get('affected_noise_identical') else '')
 advice=r['accepted_recommendation']; advice=('historical '+advice+r'$^\ddagger$') if r.get('recommendation_status','').startswith('historical') else advice
 expected.append(r'\hyperref['+r['chapter_label']+']{'+name+'} & '+tex(r['solver'])+f" & {g}/{l} & {bg}/{bl} & {r['full']['sgm_ratio']:.6f} & {aff} & {advice} "+r'\\')
a=read(R/'report/features/generated/decision-impact.tex').decode();b=read(R/'report/features/generated/decision-impact-final.tex').decode();actual=[s for s in a.splitlines() if s.startswith('\\hyperref[')];assert actual==expected
assert a.replace('{tab:decision-impact}','{tab:decision-impact-final}')==b
for r in records:
 label=r['chapter_label'];matches=[line for line in aux.splitlines() if line.startswith('\\newlabel{'+label+'}')];assert len(matches)==1,(label,matches)
 d=re.search(r'\}\{([^{}]+)\}\{\}\}',matches[0]).group(1);assert d in names
save('navigation-and-tables.json',{'affected_aux_TOC_destinations':labels,'all_energy_page_destinations':energy,'aggregate14GoToR':aggregate_remote,'new_advice_URI_local_resolution':local,'index_links':indexes,'all_named_internal_annotations_resolve':internal,'named_destinations':len(names),'selected_records':47,'selected_topics':len([x for x in mapping if x['document']=='main']),'table_counts':{str(k):v for k,v in counts.items()},'exact_table_rows':expected,'both_tables_only_labels_differ':True})
print('PASS navigation: affected TOC labels,15 energy pages,14 aggregate GoToR actions, local links and all47 current table rows')
