from pathlib import Path
import hashlib,json,os,re,subprocess,traceback
from pypdf import PdfReader
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101');O=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output';D=O/'review-tenth-01';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
inputs={};env={k:v for k,v in os.environ.items() if not k.startswith('GIT')};env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
def read(p):
 b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def js(p):return json.loads(read(p))
def write(n,v):
 with (D/n).open('x') as f:json.dump(v,f,indent=2);f.write('\n')
def run(name,args):
 out=D/name;out.mkdir();write(name+'/command.json',{'args':list(map(str,args)),'cwd':str(R),'fresh_current_validator_or_PDF_tool':True})
 q=subprocess.run(list(map(str,args)),cwd=R,env=env,capture_output=True)
 for n,b in [('stdout',q.stdout),('stderr',q.stderr)]:
  with (out/n).open('xb') as f:f.write(b)
 write(name+'/result.json',{'exit_code':q.returncode});assert q.returncode==0,(name,q.stderr.decode());return q
try:
 # The canonical table CLI calls the unchanged real current loader with its real pins.
 for p in (R/'report/tools').glob('*.py'):read(p)
 read(R/'report/data/campaign-execution/topic-map.json')
 run('fresh-current-table',['python','-B','report/tools/decision_impact_table.py','report/data/campaign-decisions/measured-decisions.json','--topic-map','report/data/campaign-execution/topic-map.json','--document','main','--out',D/'fresh-current-table.tex'])
 fresh=read(D/'fresh-current-table.tex');assert fresh==read(R/'report/features/generated/decision-impact.tex')
 assert fresh.replace(b'tab:decision-impact',b'tab:final-decision-impact')==read(R/'report/features/generated/decision-impact-final.tex')
 preview=O/'tenth-report-preview-01/wrapper.pdf';read(preview);reader=PdfReader(preview);assert len(reader.pages)==15
 original=R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/intake/attempt-013-report-build/chapter.pdf';read(original);science=PdfReader(original);assert len(science.pages)==10
 prior=O/'path-integration-preview-01/wrapper.pdf';read(prior);priorpdf=PdfReader(prior)
 geometry=[];forms=[]
 for i,p in enumerate(reader.pages):
  box=list(map(float,p.mediabox));assert abs(box[2]-595.276)<.01 and abs(box[3]-841.89)<.01 and int(p.get('/Rotate',0))==0 and p.get('/UserUnit',1)==1
  geometry.append({'page':i+1,'mediabox':box,'cropbox':list(map(float,p.cropbox)),'rotation':p.get('/Rotate',0),'UserUnit':p.get('/UserUnit',1)})
 for i in range(10):
  original_page=science.pages[i];p=reader.pages[i+2];old=priorpdf.pages[i+2]
  # The page imports one original Form. Find forms by decoded stream identity.
  expected=original_page.get_contents().get_data()
  def matching_forms(page):
   objects=page['/Resources'].get('/XObject',{}).get_object();return [(str(k),v.get_object()) for k,v in objects.items() if v.get_object().get('/Subtype')=='/Form' and v.get_object().get_data()==expected]
  newforms=matching_forms(p);oldforms=matching_forms(old);assert len(newforms)==len(oldforms)==1
  n,form=newforms[0];assert list(form['/BBox'])==list(original_page.mediabox)
  assert list(form.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0]
  assert p.get_contents().get_data()==old.get_contents().get_data()
  assert p.extract_text()==old.extract_text()
  forms.append({'preview_page':i+3,'original_page':i+1,'form_name':n,'decoded_content_sha256':hashlib.sha256(expected).hexdigest(),'page_import_stream_equal_prior_actual_review':True,'original_bbox':list(map(float,form['/BBox']))})
 # Exact PDF actions for live current advice and intentional outer-graph gaps.
 annotations=[];missing=[];names=reader.named_destinations
 for i,p in enumerate(reader.pages):
  for obj in p.get('/Annots',[]):
   ann=obj.get_object();action=ann.get('/A',{});item={'page':i+1,'subtype':str(ann.get('/Subtype')),'rect':list(map(float,ann['/Rect'])),'action':{str(k):str(v) for k,v in action.items()}}
   if action.get('/S')=='/URI':
    uri=str(action['/URI']);assert i<2
    assert uri.startswith('https://github.com/sergey-gusev94/minlp-bench/');rest=uri.split('/minlp-bench/',1)[1];branch,path=rest.split('/main/',1);assert branch in ['blob','tree'];q=R/path;assert q.exists();item['local_candidate_target']=str(q)
    if q.is_file():read(q)
   if action.get('/S')=='/GoTo':
    target=str(action['/D'])
    if target not in names:missing.append({'page':i+1,'target':target})
   annotations.append(item)
 advice_uri=[x for x in annotations if x['action'].get('/S')=='/URI'];assert len(advice_uri)==4
 assert all(x['page'] in [14,15] for x in missing)
 # Isolated tables may have unresolvable outer destinations; actual source labels were checked separately.
 run('preview-scoped-text',['pdftotext','-layout',preview,D/'preview-all-pages.txt'])
 txt=read(D/'preview-all-pages.txt').decode();pages=txt.split('\f');assert len(pages)==16
 with (D/'new-pages-1-2-13-15.txt').open('x') as f:
  for n in [1,2,13,14,15]:f.write('PAGE '+str(n)+'\n'+pages[n-1]+'\n')
 # Derive fresh renders to bind the personally viewed parent PNGs to this exact PDF.
 for n in [1,2,13,14,15]:
  run('render-'+str(n),['pdftoppm','-f',n,'-l',n,'-r','110','-png','-singlefile',preview,D/('page-'+str(n))])
 log=read(O/'tenth-report-preview-01/wrapper.log').decode(errors='replace')
 warnings=[line for line in log.splitlines() if any(w in line for w in ['Warning','Overfull','Underfull','does not exist','undefined'])]
 write('pdf-and-table-results.json',{'fresh_table_equals_both_actual_tables_except_label':True,'preview_pages':15,'geometry':geometry,'original_forms':forms,'annotations':annotations,'expected_missing_outer_graph_destinations':missing,'preview_named_destination_count':len(names),'no_global_link_PASS':True,'warnings':warnings,'personal_visual_pages':[1,2,13,14,15],'unchanged_scientific_page_coverage_reused':[3,12]})
 print(json.dumps({'status':'PASS','pages':15,'current_table_exact':True,'original_forms':10,'advice_URI_targets':len(advice_uri),'expected_outer_graph_gaps':len(missing),'warnings':len(warnings)}))
except BaseException:
 write('pdf-table-failure-01.json',{'traceback':traceback.format_exc()});raise
finally:write('input-bindings-pdf.json',inputs)
