from pathlib import Path
import hashlib,json,re,subprocess,traceback,difflib
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-deadline-intake-20261031')
O=D/'actual-review'
checks=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def meta(p):return {'bytes':p.stat().st_size,'sha256':sha(p)}
def check(s,v):
 checks.append({'label':s,'pass':bool(v)})
 if not v:raise AssertionError(s)
def body(s):
 lines=s.splitlines()
 while lines and not lines[-1].strip():lines.pop()
 if lines and re.fullmatch(r'\s*\d+\s*',lines[-1]):lines.pop()
 return '\n'.join(lines).strip()
try:
 subj=D/'review-input-r2.json';check('exact r2 subject',sha(subj)=='9cd8afa9a2971bf0bdbe9f7163bd0084d22160ee5896c8036401c22a821f7256');j=json.loads(subj.read_text());(O/'review-input-r2.json').write_bytes(subj.read_bytes())
 old=json.loads((O/'review-input-r1.json').read_text());check('subject file set unchanged',set(j['files'])==set(old['files']) and len(j['files'])==1511)
 changed={f for f,v in j['files'].items() if v!=old['files'][f]};check('only exact two r2 files changed',changed==set(j['r2_changed_files']))
 for f,v in j['files'].items():check('final frozen file '+f,meta(R/f)==v)
 for f,v in j['unchanged_controls'].items():check('final control '+f,meta(R/f)==v)
 check('r2 TeX binding hash',sha(D/j['actual_TeX_bindings_path'])==j['actual_TeX_bindings_sha256'])
 inputs=json.loads((D/j['actual_TeX_bindings_path']).read_text());check('53 actual TeX inputs',len(inputs)==53)
 for f,v in inputs.items():check('final TeX '+f,meta(R/f)==v)
 correction=json.loads((D/'next-step-wording-correction.json').read_text());pre=D/'component-before-next-step.tex';f='report/chapters/engineering/discopt-miqp-enclosing-deadline/component.tex';post=R/f
 check('preserved exact wrapper preimage',meta(pre)==old['files'][f] and sha(pre)==correction['preimage_sha256'])
 check('exact one procedural replacement',pre.read_text().count(correction['before'])==1 and post.read_text()==pre.read_text().replace(correction['before'],correction['after']))
 check('final wrapper postimage',sha(post)==correction['postimage_sha256'])
 (O/'procedural-delta-r2.diff').write_text(''.join(difflib.unified_diff(pre.read_text().splitlines(True),post.read_text().splitlines(True),fromfile='r1/component.tex',tofile='r2/component.tex')))
 check('body still byte exact',(R/'report/chapters/engineering/discopt-miqp-enclosing-deadline/body.tex').read_bytes()==(R/'report/data/discopt-miqp-enclosing-deadline-20261031/packet/report-ready.tex').read_bytes())
 check('final PDF',sha(R/'report/engineering.pdf')==j['PDF_sha256']=='66d329ab9a14a00940b981d3bb292d46173eb1d94871636858f2ddccad0546ba')
 subprocess.run(['pdftotext','-layout',str(R/'report/engineering.pdf'),str(O/'actual-layout-r2.txt')],check=True)
 pages=(O/'actual-layout-r2.txt').read_text().split('\f')[:-1];check('134 final pages',len(pages)==134)
 r1pages=(O/'actual-layout-r1.txt').read_text().split('\f')[:-1]
 check('four required unchanged page texts',all(pages[i-1]==r1pages[i-1] for i in [2,3,67,70]))
 check('only new page text changes',all(pages[i-1]==r1pages[i-1] for i in range(1,135) if i not in [68,69]))
 (O/'affected-pages-r2.txt').write_text('\n'.join('PHYSICAL PAGE '+str(i)+'\n'+pages[i-1] for i in [68,69]))
 image_map={}
 for i in [2,3,67,68,69,70]:
  path=O/f'page-{i}-r2.png';subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-scale-to','1600','-png','-singlefile',str(R/'report/engineering.pdf'),str(O/f'page-{i}-r2')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  same=sha(path)==sha(O/f'page-{i}-r1.png');image_map[str(i)]={'file':path.name,'sha256':sha(path),'byte_identical_r1':same}
  if i in [2,3,67,70]:check('reuse exact unchanged image '+str(i),same)
 oldpages=(O/'before-layout-r1.txt').read_text().split('\f')[:-1];index={}
 for i,p in enumerate(pages,1):index.setdefault(body(p),[]).append(i)
 matched=[];unmatched=[]
 for i,p in enumerate(oldpages,1):
  candidates=index.get(body(p),[])
  if len(candidates)==1:matched.append([i,candidates[0]])
  else:unmatched.append(i)
 check('131 final unchanged old bodies',len(matched)==131 and unmatched==[3]);mapping=json.loads((D/j['unchanged_pages_path']).read_text());check('final page mapping matches ROOT',matched==mapping['matched'] and unmatched==mapping['unmatched_old'])
 check('page mapping binding',sha(D/j['unchanged_pages_path'])==j['unchanged_pages_sha256'])
 logs=[]
 for log in D.glob('build-pass*/engineering.log'):
  pdf=log.with_suffix('.pdf')
  if pdf.exists() and sha(pdf)==j['PDF_sha256']:logs.append(log)
 check('matching final build log exists',bool(logs));log=max(logs,key=lambda p:int(p.parent.name.removeprefix('build-pass')))
 logtext=log.read_text();check('final no overflow/ref issues',all(x not in logtext for x in ['Overfull','undefined references','multiply defined']))
 protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files'];check('476 protected',len(protected)==476)
 for f,h in protected.items():check('final protected '+f,sha(R/f)==h)
 staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().strip('\0').split('\0'));check('protected remain UNSTAGED',not set(protected)&staged)
 result={'status':'PASS_FINAL_FROZEN_CONTINUITY_PENDING_PERSONAL_R2_VIEW','checks':len(checks),'records':checks,'current_PDF_sha256':j['PDF_sha256'],'current_images':image_map,'matching_final_build_log':str(log),'affected_recheck':'one procedural wording replacement and resulting two new pages; complete unchanged r1 coverage reused','no_solver_test_or_heavy_inventory_replay':True};(O/'checks-r2.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['records','current_images']}))
except Exception:
 (O/'checks-r2-failed.json').write_text(json.dumps({'records':checks,'traceback':traceback.format_exc()},indent=2)+'\n');raise
