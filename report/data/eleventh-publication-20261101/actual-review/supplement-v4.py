from readers_v2 import *
from pypdf import PdfReader
import re,difflib
try:
 ad=js(B/'ROOT-review-adoptions-20261101-v2/ROOT-11-potts-elimination-adoption.json');app=js(ad['exact_application']['path']);can=js(ad['canonical']['path'])
 assert set(app['creates'])==set(can['files'])
 for n,d in app['creates'].items():assert d['before'] is None and d['after']==can['files'][n]
 # Binding the actual guarded writer as DATA ONLY, not executing it.
 writer=read(O/'normalizations.py').decode();eleventh=read(O/'normalizations_eleventh.py').decode();admin=read(O/'admin.py').decode()
 assert "'xb'" in admin or "'xb'" in writer
 assert 'p.read_bytes()==old' in eleventh and 'not any(q.is_symlink()' in eleventh
 # Verify current mapping changes only candidate, with unchanged scientific originals.
 c=js(O/'commands/eleventh-real-loader/stdout');old=js(O/'commands/tenth-real-loader/stdout')
 before=old['current_sources']['scip-potts-elimination'];after=c['current_sources']['scip-potts-elimination'];assert {k:v for k,v in after.items() if k!='candidate'}=={k:before[k] for k in after if k!='candidate'}
 decision=c['current_decisions']['scip-potts-elimination']
 # These are checks of retained values, not arithmetic recomputation.
 analysis=js(R/'report/data/private-11-potts-elimination-normalization-20261101/analysis.json');assert analysis['full']['finished']==[796,796] and analysis['affected']['instances']==31 and analysis['affected']['finished']==[27,27]
 assert analysis['full']['ratio']==0.9989858094056929 and analysis['affected']['ratio']==0.9408251121175729
 assert analysis['full']['raw']['ratio']==0.9990054102111823 and analysis['affected']['raw']['ratio']==0.94025407024703
 assert len(read(R/'report/data/private-11-potts-elimination-normalization-20261101/cohort.txt').decode().splitlines())==31
 # Tenth advice now in final context: exact reviewed source binding and text/URI actions.
 binding=js(O/'review-tenth-01/INPUT-MANIFEST.json')['files'];path=R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/current-tenth-advice.tex';assert desc(read(path))==binding[str(path)]
 preview=O/'tenth-report-preview-01/wrapper.pdf';read(preview);r=PdfReader(R/'report/main.pdf');pr=PdfReader(preview)
 def uris(page):return [str(x.get_object()['/A']['/URI']) for x in page.get('/Annots',[]) if x.get_object().get('/A',{}).get('/S')=='/URI']
 for actual,prior in [(473,1),(474,2)]:
  x=r.pages[actual-1];y=pr.pages[prior-1];assert re.sub(r'\s+','',x.extract_text())==re.sub(r'\s+','',y.extract_text());assert uris(x)==uris(y) and list(x.mediabox)==list(y.mediabox)
 # Original conclusion bytes and earlier bridge are retained; live wrapper identifies updated successor.
 original=R/'report/chapters/evidence/current-campaign-conclusion-status-20261101.tex';text=read(original).decode();assert read(original)==git(['show','HEAD:report/chapters/evidence/current-campaign-conclusion-status-20261101.tex']);assert 'eleventh-publication-20261101/current-conclusion-status' in read(R/'report/main.tex').decode()
 assert read(O/'final-main-build-03/main-source.tex')==read(R/'report/main.tex')
 for name in ['eleventh-real-loader','final-80-real-loader','tenth-real-loader',*[f'final-main-03-pass-{i:02d}' for i in [1,2,3]]]:
  for f in (O/'commands'/name).iterdir():
   if f.is_file():read(f)
 # Bind retained inherited whole-check result and its actual failure without a duplicate whole check.
 checkdir=O/'current-whole-check-01';checkfiles=[]
 for f in checkdir.iterdir():
  if f.is_file():read(f);checkfiles.append(f.name)
 warning=js(O/'final-80-warning-core-readback.json')
 # Visual record reflects direct personal views and reading in this review turn.
 pages=[94,95,96,97,175,176,473,474,511,512,513,514]
 renders={str(i):desc(read(D/f'page-{i}.png')) for i in pages}
 for i in pages:read(D/f'page-{i}.txt')
 write('visual-inspection.json',{'personally_viewed_and_read':pages,'actual_source_pdf':desc(read(R/'report/main.pdf')),'renders':renders,'result':'PASS','observations':'Legible headings, tables, numeric strings, identifiers and page boundaries; no new clipping or overlap. Native A4 retained. Advice pages have deliberate local empty page style. Status bridge at511 explicitly assigns retained9/10 loader counts to their installation epochs and older conclusion prose to history. Table continuation and conclusion boundary512–514 are orderly.','TOC2_to17':'Reuse prior full16page visual review after exact text/action/destination/placement checks.','scientific_originals44':'Reuse original and prior79page actual visual/scientific coverage after exact stream/order/geometry/placement checks.','no_whole2175page_review':True})
 write('supplement-results.json',{'canonical_map_and_application_creates_exact':47,'writer_read_data_only_exclusive_create_and_immediate_preimage_guards':True,'Potts_new_approved_source_map_retains_all_scientific_mapping_keys_except_candidate':True,'tenth_advice_final_context_matches_reviewed_source_and_preview_text_and_URIs':True,'retained_whole_check_files':checkfiles,'retained_warning_core_proof':warning,'no_scientific_recalculation':True})
 print('PASS supplement and visual record')
except Exception:
 import traceback;write('supplement-v4-failure.json',{'traceback':traceback.format_exc()});raise
