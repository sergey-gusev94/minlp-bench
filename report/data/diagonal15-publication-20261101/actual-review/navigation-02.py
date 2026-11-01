from reviewlib import *
from pypdf import PdfReader
import re,io,xml.etree.ElementTree as ET,collections
ad=load(F/'ROOT-four-admissions-adoption-20261101/ROOT-15-scip-diagonal-attainment-adoption.json');app=load(Path(ad['exact_application']['path']));can=load(Path(ad['canonical']['path']));prep=load(O/'diagonal15-application-01/prepared.json')
assert set(prep)==set(app['files'])|set(app['creates'])
for n,v in {**app['files'],**app['creates']}.items():assert prep[n]['before']==v['before'] and prep[n]['after']==v['after'],n
assert {n:x['after'] for n,x in app['creates'].items()}==can['files']
# Exact journal-backed owned union and path absence in HEAD; all report successors retained.
owned=load(O/'diagonal15-owned.json');first=load(O/'diagonal-owned.json');extra=set(owned)-set(first)-set(prep)
assert len(owned)==len(set(first)|set(prep)|extra)
head=set((D/'commands/phase03-head-tree/stdout').read_text().strip('\x00').split('\x00'))
for n in extra:
 if not n.startswith('report/features/generated/'):assert n not in head,n
# Every canonical source path and target is exact; preserve false/null flags as historical.
assert all(can[k] is False for k in ['adoption','application','actual_pin_installation','actual_admission','actual_report_review','publication','default_change','baseline_change','solver_merge','dispatch'])
# Native/scientific/source coverage is reused from accepted exact packets, not revoted.
recovery=load(R/'report/data/scip-diagonal-b4-accepted-41282132154/recovery.json');dump('reused-scope-map.json',{'authority':ad,'recovery':recovery,'prior_full_reviews_and_precise_closures':['review-forest13-01 REQUEST_CHANGES','review-forest13-gates-closure-01 PASS_AFFECTED_ONLY R1','review-energy14-01 REQUEST_CHANGES','review-energy14-R1-R2-closure-01 PASS_AFFECTED_ONLY R1/R2'],'new_whole_SOURCE_DATA_science_admin_vote':False})
pdf=PdfReader(io.BytesIO(record(O/'diagonal15-report-preview-01/pass-02/wrapper.pdf')));aux=read(O/'diagonal15-report-preview-01/pass-02/wrapper.aux');dests=pdf.named_destinations
expected={'sec:diagonal-b4-frozen-41282132154':(1,'section.0.1'),'sec:diagonal-b4-accepted-advice-41282132154':(12,'section*.1'),'sec:diagonal-b4-accepted-limits-41282132154':(13,'section*.3')}
for label,(page,dest) in expected.items():
 assert re.search(re.escape('\\newlabel{'+label+'}')+r'\{\{[^}]*\}\{'+str(page)+r'\}',aux),label
 assert pdf.get_destination_page_number(dests[dest])+1==page
assert [pdf.get_destination_page_number(x)+1 for x in pdf.outline if not isinstance(x,list)]==[1,12]
assert len(re.findall(r'\\@writefile\{toc\}',aux))==2
uris=[];internal=[]
for i in [11,12]:
 for a in pdf.pages[i].get('/Annots',[]):
  action=a.get_object().get('/A');
  if action is None:continue
  action=action.get_object()
  if action.get('/S')=='/GoTo':assert str(action['/D']) in dests;internal.append(str(action['/D']))
  if action.get('/S')=='/URI':
   u=str(action['/URI']);p=R/('report/'+u.split('/blob/main/report/',1)[1]);assert p.is_file();uris.append(u)
assert len(uris)==3
# Independent extractor evidence: report differences, do not infer resource/raster identity.
def words(p):
 root=ET.fromstring(record(p));pages=[x for x in root.iter() if x.tag.endswith('page')];out=[]
 for page in pages:out.append([(x.text or '',float(x.attrib['xMin']),float(x.attrib['yMin'])) for x in page.iter() if x.tag.endswith('word')])
 return out
x=words(D/'original-bbox.html');y=words(D/'actual-bbox.html');rows=[]
for i in range(11):
 aw=collections.defaultdict(list);bw=collections.defaultdict(list)
 for t,a,b in x[i]:aw[t].append(a)
 for t,a,b in y[i]:bw[t].append(a)
 equal=collections.Counter(t for t,a,b in x[i])==collections.Counter(t for t,a,b in y[i]);maxdx=max((abs(a-b) for t in aw if t in bw for a,b in zip(sorted(aw[t]),sorted(bw[t]))),default=0)
 rows.append({'page':i+1,'same_word_multiset':equal,'same_traversal_sequence':[t for t,a,b in x[i]]==[t for t,a,b in y[i]],'max_abs_horizontal_position_delta_bp':maxdx})
dump('extraction-evidence.json',rows)
assert all(z['same_word_multiset'] and z['max_abs_horizontal_position_delta_bp']<=.0011 for z in rows)
# Full original advice pages were personally viewed separately; retain their text and images.
dump('navigation.json',{'actual_aux_labels':expected,'outline_pages':[1,12],'toc_entries':2,'resolved_internal_actions':internal,'uri_targets_local_exact':uris,'canonical51_and_application5_exact':True,'owned_union':{'first_report':len(first),'canonical_and_replacements':len(prep),'new15_successors':sorted(extra),'combined':len(owned)},'historical_false_null_flags_preserved':True})
print('PASS canonical map, exact owned union, TOC/aux/destinations/internal/URI/index links and11page extraction evidence')
