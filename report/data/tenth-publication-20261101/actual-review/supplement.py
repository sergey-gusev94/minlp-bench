from pathlib import Path
import collections,hashlib,json,re,traceback
from pypdf import PdfReader
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101');O=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output';D=O/'review-tenth-01';R=Path('/home/sgusev/worktrees/minlp-campaign-report');inputs={}
def read(p):
 b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def js(p):return json.loads(read(p))
def write(n,j):
 with (D/n).open('x') as f:json.dump(j,f,indent=2);f.write('\n')
try:
 seals=[]
 for name in ['review-ninth-01','review-path-01','review-potts-01','review-aggregate-final-01']:
  root=O/name;seal=js(root/'SEAL.json');refs=[]
  if 'bindings' in seal:refs=[(root/n,v) for n,v in seal['bindings'].items()]
  else:refs=[(Path(v['path']) if Path(v['path']).is_absolute() else root/v['path'],v) for v in seal.values() if isinstance(v,dict) and 'sha256' in v and 'path' in v]
  for p,v in refs:
   b=read(p);assert hashlib.sha256(b).hexdigest()==v['sha256'] and len(b)==v['bytes']
  seals.append({'review':name,'terminal_bindings_verified':len(refs)})
 base=R/'report/data/private-10-quadratic-path-cuts-normalization-20261101';normalized={}
 for n in ['SOURCE-1.json','SOURCE-2.json','DATA-1.json','DATA-2.json','ROOT-normalization.json','acceptance.json']:
  j=js(base/n);normalized[n]={k:j[k] for k in ['completed_UTC','completed_UTC_role','original_model','model','accepted_UTC','actual_normalization_adoption_UTC','approval','adoption','application','publication','actual_pin_installation','actual_admission','actual_report_review'] if k in j}
  if n.startswith('SOURCE'):assert j['completed_UTC'] is None and j['original_model'] is None
  if n in ['ROOT-normalization.json','acceptance.json']:
   assert j['actual_normalization_adoption_UTC'] is None
   for k in ['approval','adoption','application','publication','actual_pin_installation','actual_admission','actual_report_review']:assert j[k] is False
 current=js(O/'commands/tenth-real-loader/stdout');selected={k:v for k,v in current['current_sources'].items() if v['document']=='main'};dec=[current['current_decisions'][k] for k in selected]
 counts=collections.Counter((v['solver'],v['accepted_recommendation']) for v in dec)
 assert len(selected)==47 and len({x['topic'] for x in selected.values()})==26
 assert dict(counts)=={('discopt','on'):7,('discopt','off'):17,('scip','on'):3,('scip','off'):20}
 pdf=PdfReader(O/'tenth-report-preview-01/wrapper.pdf');read(O/'tenth-report-preview-01/wrapper.pdf')
 for i,p in enumerate(pdf.pages):
  for a in p.get('/Annots',[]):
   a=a.get_object();rect=list(map(float,a['/Rect']));assert 0<=rect[0]<=rect[2]<=float(p.mediabox.width) and 0<=rect[1]<=rect[3]<=float(p.mediabox.height)
 log=read(O/'tenth-report-preview-01/wrapper.log').decode(errors='replace');undefined=re.findall(r"LaTeX Warning: Hyper reference `([^']+)'",log)
 targets=re.findall(r'\\hyperref\[([^\]]+)\]',read(R/'report/features/generated/decision-impact.tex').decode())
 assert collections.Counter(undefined)==collections.Counter(targets) and len(undefined)==47
 assert not any(x in log for x in ['Overfull \\hbox','Underfull \\hbox','Overfull \\vbox','Underfull \\vbox'])
 assert not any(p.get('/Annots') for p in pdf.pages[13:15])
 proof=js(O/'review-aggregate-final-01/pdf-proof.json');assert len(proof['affected_pages'])==79
 write('supplement-results.json',{'prior_terminal_seals':seals,'original_metadata_absences_and_timestamps':normalized,'main_registry':{'records':47,'topics':26,'on':10,'off':37,'discopt_on':7,'discopt_off':17,'scip_on':3,'scip_off':20},'preview_undefined_table_references':47,'actual_source_target_occurrences':47,'preview_table_annotations':0,'disposition':'Outer topic graph is intentionally absent; undefined references suppress table annotations. This is not a global link PASS. Later eleventh full-main build/review covers actual pagination and rendered table links.','advice_annotation_rectangles_in_page':True,'preview_overfull_underfull_warnings':0,'prior_personal_final_prefix_nine_coverage_pages':79})
 print('PASS: prior seals, original metadata, current counts and preview link scope verified')
except BaseException:
 write('supplement-failure-01.json',{'traceback':traceback.format_exc()});raise
finally:write('input-bindings-supplement.json',inputs)
