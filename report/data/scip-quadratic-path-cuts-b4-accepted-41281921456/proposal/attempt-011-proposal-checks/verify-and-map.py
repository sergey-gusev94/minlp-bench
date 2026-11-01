from pathlib import Path
import json,hashlib,re,xml.etree.ElementTree as ET,datetime
from pypdf import PdfReader
A=Path(__file__).resolve().parent;O=A.parent;F=O.parent.parent;I=O.parent/'DATA-intake-quadratic-path-cuts';D=F/'ROOT-path-potts-DATA-decisions'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def ident(p):return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
def write(p,v):
 with p.open('x') as f:f.write(json.dumps(v,indent=2,sort_keys=True)+'\n')
source=O/'attempt-006-advice-build/advice.tex';text=source.read_text();ntext=(O/'attempt-006-advice-build/advice-preview.txt').read_text()
normalized=re.sub(r'\s+','',ntext)
dec=json.loads((D/'ROOT-quadratic-path-cuts-decision.json').read_text())
for v in [dec['results']['full_originalCSV_SGM_ratio'],dec['results']['cohort_originalCSV_SGM_ratio'],dec['results']['full_raw_SGM_ratio'],dec['results']['cohort_raw_SGM_ratio']]:assert str(v) in normalized
for v in [dec['identity']['feature'],dec['identity']['candidate'],dec['identity']['baseline'],'7ef063967befc37e7a1d22d09a9947f6905ff8f8aa055bf76505d6491a235c2d','883a00e9cf3bceadb238fd77eb9e5a1966ee58171de6acfb0cbadc3b08b6b1ab']:
 assert v in normalized,v
assert '\\label{' not in text and text.count('\\clearpage')==1
new=PdfReader(O/'attempt-006-advice-build/advice-preview.pdf');old=PdfReader(O/'attempt-003-advice-source/original/chapter.pdf');combo=PdfReader(O/'attempt-010-component-preview/component-preview.pdf')
assert len(new.pages)==2 and len(old.pages)==10 and len(combo.pages)==12
pagechecks=[]
for k,p in enumerate([*new.pages,*old.pages]):
 q=combo.pages[k]
 geometry=lambda z:{'media':list(z.mediabox),'crop':list(z.cropbox),'rotation':z.rotation}
 assert geometry(p)==geometry(q),(k,geometry(p),geometry(q))
 pt=re.sub(r'\s+','',p.extract_text());qt=re.sub(r'\s+','',q.extract_text());assert pt==qt,k
 pagechecks.append({'preview_page':k+1,'origin':'new advice' if k<2 else 'exact original intake','origin_page':k+1 if k<2 else k-1,'exact_page_boxes_rotation_equal':True,'page_text_order_equal':True})
assert ident(O/'attempt-003-advice-source/original/chapter.pdf')==ident(I/'attempt-013-report-build/chapter.pdf')
assert (O/'attempt-003-advice-source/original/report-ready.tex').read_bytes()==(I/'attempt-013-report-build/report-ready.tex').read_bytes()
bbox=ET.parse(O/'attempt-006-advice-build/advice-preview-bbox.html');words=[]
for p in bbox.getroot().iter():
 if p.tag.endswith('page'):
  for w in p.iter():
   if w.tag.endswith('word'):
    assert float(w.attrib['xMin'])>=0 and float(w.attrib['xMax'])<=float(p.attrib['width'])
    assert float(w.attrib['yMin'])>=0 and float(w.attrib['yMax'])<=float(p.attrib['height'])
    words.append(w)
log=(O/'attempt-006-advice-build/advice-preview.log').read_text();assert 'Overfull' not in log
warnings=[l for l in log.splitlines() if 'Warning' in l or 'Underfull' in l]
write(O/'attempt-006-advice-build/personal-current-review.json',{'status':'CURRENT_NEW_PAGES_COMPLETE_SELF_REVIEW','not_an_independent_SOURCE_DATA_math_vote':True,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'new_pages':2,'pages_personally_read_and_viewed':[1,2],'page1':'Read all identity/profile/hash tokens, full-precision CSV/raw ratios, formula, ON rule, unchanged finishes and all adverse/cost qualifiers. Visually checked table columns, spacing, inequalities, units, wrapped source/cohort hashes, radar endpoint and page boundary. All readable; no clipping.','page2':'Read controlling authority, current reviews, inherited W/E/K and native recovery limits, ownBASE/noise/physical evidence/clock/retention boundaries and pending gates. Visually checked corrected breakable authority filename and hashes, full paragraphs, links and page boundary. All readable; no clipping.','numeric_tokens_match_current_ROOT_decision':True,'all_pdf_word_boxes_within_page':len(words),'overfull_boxes':0,'warnings':warnings,'figures_axes':'None newly authored; no chart or axis to check.','label_limit':'No new named label or original-source destination promise.','prior_failed_layout':'attempt-004-advice-build retained complete, both pages read/viewed; successor corrects only breakability.'})
write(A/'component-checks.json',{'page_checks':pagechecks,'original_source_and_PDF_exact':True,'original_10_pages_rebuilt':False,'original_10_pages_visually_rereviewed':False,'prior_full_original_coverage':'Reused complete review A and current review B attempt-008-review, including scientific/raw/source/build/math/PDF coverage.','preview_annotations_retained':False,'standalone_new_advice_annotations':sum(len(p.get('/Annots',[])) for p in new.pages),'geometry':'All 12 preview pages equal their source MediaBox/CropBox and rotation, A4 595.276 x 841.890 pt; noautoscale.','new_pages_read_viewed':'Both pages of corrected advice, plus both pages of prior failed layout.'})
# These are proposed copies, not actual writes to R.
root='report/data/scip-quadratic-path-cuts-b4-accepted-41281921456';mapping=[]
def include_tree(src,dest):
 for p in sorted(src.rglob('*')):
  if p.is_file():mapping.append({'source':str(p),'destination':dest+'/'+str(p.relative_to(src)),**ident(p),'create_only':True})
include_tree(I,root+'/intake')
for name,letter in [('DATA-quadratic-path-cuts-a','A'),('DATA-quadratic-path-cuts-b','B')]:include_tree(O.parent/name,root+'/reviews/'+letter)
include_tree(D,root+'/ROOT/decision-packet')
for n in ['ROOT-grid-receipt-retention-disposition.json','ROOT-final-six-test-and-retention-disposition.json']:
 p=F/n;mapping.append({'source':str(p),'destination':root+'/ROOT/'+n,**ident(p),'create_only':True})
assert len({x['destination'] for x in mapping})==len(mapping)
write(A/'CREATE-ONLY-PAYLOAD.json',{'status':'PROPOSED_NOT_APPLIED','data_root':root,'wrapper':'report/chapters/evidence/scip-quadratic-path-cuts-b4-accepted-41281921456.tex','mapped_original_files':mapping,'own_complete_packet_rule':'Copy this packet after sealing as data-root/proposal/, exactly using final MANIFEST plus terminal MANIFEST.json, SEAL.json and SEAL.sha256. Do not copy a moving tree before sealing. No self-hash cycle.','external_source_build_dependencies':'Exact INPUT-MANIFEST and original dependency maps; no source/runtime/report tree copy.'})
labels=['ch:theory-quadratic-path','ch:topic-quadratic-path-cuts','ch:discopt-quadratic-path-cuts','ch:scip-quadratic-path-cuts','sec:scip-path-r1-results','sec:scip-path-r1-provenance','sec:jc02-theory']
main=(R/'report/main.tex').read_text();active='\n'.join(l.split('%',1)[0] for l in main.splitlines())
anchor='\\include{topics/quadratic-path-cuts}';next_anchor='\\include{topics/onehot-transport-floor}'
assert active.count(anchor)==1 and active.count(next_anchor)==1 and active.index(anchor)<active.index(next_anchor)
pre=(R/'report/main.tex').read_bytes().split(b'\\begin{document}',1)[0];assert pre==(O/'attempt-002-input-audit/actual-current-preamble.tex').read_bytes()
write(A/'SEMANTIC-GUARDS.json',{'fresh_read_at_application_required':True,'no_whole_main_or_overview_preimage':True,'main':'report/main.tex','anchor':anchor,'next_anchor':next_anchor,'anchor_active_count_required':1,'data_root_absent_now':not (R/root).exists(),'wrapper_absent_now':not (R/'report/chapters/evidence/scip-quadratic-path-cuts-b4-accepted-41281921456.tex').exists(),'preamble':ident(O/'attempt-002-input-audit/actual-current-preamble.tex'),'preamble_calibration':ident(R/'report/preamble/ot05-calibration.tex'),'frozen_body_guards':'../attempt-002-input-audit/frozen-bodies.json','preserve_existing_labels':labels,'new_labels':[],'new_numbered_theorems':0,'package_changes':0,'paper':'A4 11pt report, original page boxes preserved, noautoscale','admission_publication_actual_review':'Pending and ROOT-owned','administrative_ordinals_and_extension_baseline_repair':'ROOT-owned; not proposed or applied here'})
print(json.dumps({'preview_pages':len(combo.pages),'current_advice_pages':len(new.pages),'original_intake_files':sum('/intake/' in x['destination'] for x in mapping),'proposed_external_payload_files':len(mapping),'warnings':warnings,'page_order_and_geometry_checks':len(pagechecks)}))
