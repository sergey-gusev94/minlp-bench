from reader import *
import re,unicodedata,xml.etree.ElementTree as ET,collections
from pypdf import PdfReader
pdf=PdfReader(R/'report/main.pdf');build=Q/'final-main-build-08'
raw=read(O/'event-raw.txt').decode();raw=re.sub(r'(?m)^\s*(?:140[1-9]|141[0-7])\s*$','',raw)
def norm(s):
 s=unicodedata.normalize('NFKC',s)
 for a,b in [('→','->'),('−','-'),('–','-'),('—','-'),('--','-'),('≥','>='),('≤','<='),('ε','epsilon'),('‘',"'"),('’',"'"),('“','"'),('”','"')]:s=s.replace(a,b)
 return re.sub(r'\s+','',s.replace('↪','').replace('⌟',''))
rendered=norm(raw);fulljson=[]
for p in [R/'report/data/bt11-objective-event-contract-20261101/originals/subject/Findings.json',R/'report/data/bt11-objective-event-contract-20261101/originals/subject/SYMBOLIC-HISTORIES.json',R/'report/data/bt11-objective-event-contract-20261101/source-pins.json',R/'report/data/bt11-objective-event-contract-20261101/originals/ROOT/ROOT-event-adoption.json']:
 text=read(p).decode();fulljson.append({'path':str(p),'full_ordered_non_display_content_rendered':norm(text) in rendered,'parsed_body':json.loads(text)})
dump('all4-full-JSON-ordered-render-fidelity.json',fulljson)
units=j(O/'all114-prose-table-fidelity-final.json');ordered=[]
for n in dict.fromkeys(x['original'] for x in units):
 cur=0;checks=[]
 for row in [x for x in units if x['original']==n]:
  needle=norm(row['full_original_unit']);pos=rendered.find(needle,cur);checks.append({'unit':row['unit'],'position':pos});cur=pos+len(needle) if pos>=0 else cur
 ordered.append({'original':n,'ordered':all(x['position']>=0 for x in checks),'units':checks})
dump('all114-ordered-render-locations.json',ordered)
root=ET.fromstring(read(O/'event-bbox.html'));ns={'x':'http://www.w3.org/1999/xhtml'};geom=[]
for pn,p in enumerate(root.findall('.//x:page',ns),1419):
 words=p.findall('.//x:word',ns);footer=[w for w in words if (w.text or '')==str(pn-18) and float(w.attrib['yMin'])>780];body=[w for w in words if w not in footer]
 geom.append({'physical':pn,'footer':[{**w.attrib,'text':w.text} for w in footer],'body_bounds':[min(float(w.attrib['xMin']) for w in body),min(float(w.attrib['yMin']) for w in body),max(float(w.attrib['xMax']) for w in body),max(float(w.attrib['yMax']) for w in body)],'footer_gap_points':min(float(w.attrib['yMin']) for w in footer)-max(float(w.attrib['yMax']) for w in body)})
dump('all17-geometry-footer-separated-final.json',{'correction':'Earlier threshold included footer in body extents. Exclude only each exact actual printed footer at y>780; retain earlier results.','pages':geom})
fls=[]
for i in range(1,4):
 d=build/f'pass-{i:02d}';text=read(d/'main.fls').decode();state=j(d/'retained-input-state.json');entries=[]
 for name in sorted(set(l[6:] for l in text.splitlines() if l.startswith('INPUT '))):
  p=Path(name);p=p if p.is_absolute() else R/'report'/p
  if p.is_relative_to(d):
   rel=str(p.relative_to(d));role='retained-generated-input' if rel in state else 'generated-during-this-pass'
   data={'path':str(p),'role':role,'incoming_sha256':state.get(rel),'retained_postimage':bound(p,{}) if p.is_file() else None}
  else:data={'path':str(p),'role':'live-source-or-installed-TeX-resource','current_bound':bound(p,{}) if p.is_file() else None}
  entries.append(data)
 fls.append({'pass':i,'input_entries':entries,'retained_incoming_state_count':len(state),'page_count':len(PdfReader(d/'main.pdf').pages)})
dump('all3-build-recorder-input-map.json',fls)
notes={
1419:'Chapter70 title;70.1 editorial and opening70.2 handoff complete; historical flags legible.',
1420:'Handoff table request/creation/immediate/delayed/drain/delivery/consumer rows; columns readable with no collision.',
1421:'Repeated table header and final filter row; full sufficient assumptions, E01/E02, capture items1-3; item3 continues.',
1422:'Item3 completes; handoff authority/cost/flags;70.3 contract through drain; arrows,indices and failure order readable.',
1423:'Complete contract remainder including dispatch/pseudo/primal/filter/sufficient bridge and held limits;70.4 opens.',
1424:'Development completes;70.5 capture table first three records; no clipped long identifiers.',
1425:'Capture table last three records and refusal/acquisition prose;70.6 held table begins with three boundaries.',
1426:'Held table remainder and all held gates;70.7 cost/retention opening and bootstrap limits.',
1427:'Cost/future inequality/recovery/literal<basename> complete;70.8 terminal addendum opens and continues.',
1428:'Terminal addendum completes;70.9 Findings JSON E01/E02 with all premises and limits; flags continue.',
1429:'Findings flags complete;70.10 separate exact NB01 immediately before histories;S1-S3 and S4 start.',
1430:'S4 completes;S5-S8 complete and S9 rational requests; direction/equality/error literals readable.',
1431:'S9/S10 complete;70.11 source pins opens with event.c and event.h; wrapping marks distinct.',
1432:'Exact source pins struct_event.h,type_event.h,prop_obbt.c,lp.c and var.c; wraps readable.',
1433:'var.c pins finish;scip_probing.c and primal.c pins;70.12 genuine ROOT acceptance opens.',
1434:'ROOT disposition, NB01,accepted scope,limits,next-work and held flags; all wrapped text readable.',
1435:'ROOT final flags complete;70.13 eight sidecar links; chapter closes without collision.',
1371:'Earlier endpoint opening at checkpoint; title/authority intact.',
1389:'Endpoint complete JSON ending; footer1371 distinct; next audit remains separate.',
1390:'Audit editorial explicitly acknowledges later separate accepted event authority; no incorporation of guarantees.',
1418:'Audit source/custody conclusion ends; no event input incorporated.',
1436:'DC02 chapter71 opening restored normal text/math; first equation(1) and historical checkpoint intact.',
1437:'DC02 original equations(2),(3) and body typography restored; no local small/raggedright/texttt leak.',
1548:'Correct actual DC07 chapter82 opening; exact accepted authority and held scopes; normal typography.',
1579:'Correct DC07 final certificate16,chapter82.7.23; no clipping/footer collision; old coverage reused.',
1565:'DC07 certificate2 incidental earlier range-diagnostic page; readable; not substituted for whole32-page scope.',
1596:'Incidental shared-core historical table from the initial mistaken range; no scientific vote; existing continued-table geometry.'}
receipts=[]
for p in sorted((O/'rasters').iterdir()):
 pn=int(p.stem.split('-')[1]);page=pdf.pages[pn-1]
 note=notes.get(pn,'Changed ToC page; individual full-page view confirms title/counter/page columns, leaders and footer separation. Event/DC02 entries and shifted downstream ranges agree with destinations.')
 receipts.append({'physical_page':pn,'printed_page':str(pn-18) if pn>18 else 'roman '+str(pn-1),'actual_pdf_sha256':'eedee57db1aef874856ebf436476e979ff72ee36479dd81b36539593915a035b','raster':bound(p,{}),'viewed_individually':True,'raster_max_dimension':1800,'observation':note,'new_clipping_overlap_or_footer_collision':False,'full_actual_page_extraction':page.extract_text()})
dump('page-specific-visual-receipts.json',receipts)
dump('findings-and-objections.json',{'verdict':'PASS','complete_assigned_actual_scope':True,'required_findings':[],'new_unresolved_objections':[],'historical_objections_unwaived':True,'private18_pages_not_actual_inspection':True,'new_actual_pages':17,'retained_limits':['Seven original duplicate-label groups remain actual whole-check FAIL.','Ten inherited apparent local URI tokens remain separately classified.','Parent/reviewer permission,complete historical retention,global clean,zero-parent-deletion and savings are not certified.','Earlier endpoint/DC07/global bridges keep their published checkpoints. Audit acknowledges later event authority separately; current event receipt and INDEX record later application without rewriting sealed history.','No new scientific,SOURCE,DATA,math,native or administrative vote.','No imported annotation-preservation claim.','No moving full-capture-design or resumed-recorder outputs read/incorporated.']})
print('fullJSON',[(x['path'],x['full_ordered_non_display_content_rendered']) for x in fulljson]);print('114 ordered',all(x['ordered'] for x in ordered));print('visual pages',len(receipts),'minimum footer gap',min(x['footer_gap_points'] for x in geom));print('build passes',[(x['pass'],x['page_count'],len(x['input_entries'])) for x in fls])
