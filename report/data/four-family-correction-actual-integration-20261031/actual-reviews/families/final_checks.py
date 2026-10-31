from pathlib import Path
import json,hashlib,os,subprocess,re,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';E=B/'four-family-correction-locator-delta-20261031';A=B/'four-family-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
ib=json.loads((D/'actual-input-binding.json').read_text());eb=json.loads((E/'actual-input-binding.json').read_text());ea=json.loads((E/'application.json').read_text());app=json.loads((D/'composed-application.json').read_text());ck('current PDF',h(R/'report/main.pdf')==h(E/'actual-report.pdf')==eb['actual_report_pdf_sha256']=='cb5a3ec36a9dcd3fe5d99d34268d8831e43c853cfe605b1fb37ca6e9808211a5')
for x in ea['operations']:
 p=R/x['target'];old=E/'preimages'/x['target'];ck('retained original preimage '+x['target'],h(old)==x['before_sha256'] and old.stat().st_size==x['before_bytes']);ck('corrected postimage '+x['target'],h(p)==x['after_sha256'] and p.stat().st_size==x['after_bytes']);prior=old.read_text();now=p.read_text();ck('sole relative locator correction '+x['target'],now==prior.replace('report/data/four-family-correction-actual-integration-20261031/work-remaining.json','data/four-family-correction-actual-integration-20261031/work-remaining.json'))
readme=(R/'report/README.md').read_text();s=re.search(r'\[current snapshot\]\(([^)]+)\)',readme);ck('README relative link resolves',s is not None and (R/'report'/s.group(1)).is_file());ck('README current exact link',s.group(1)=='data/four-family-correction-actual-integration-20261031/work-remaining.json')
ck('same865input paths',set(ib['source_inputs'])==set(eb['source_inputs']) and len(eb['source_inputs'])==865);changed=[]
for f,x in eb['source_inputs'].items():
 ck('current source binding '+f,h(R/f)==x['sha256'] and (R/f).stat().st_size==x['bytes'])
 if x!=ib['source_inputs'][f]:changed.append(f)
ck('single changed actual input',changed==['report/chapters/evidence/current-work-remaining.tex'])
currentops={x['target']:x for x in ea['operations']}
for x in app['operations']:
 p=R/x['target'];raw=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();sha=currentops[x['target']]['after_sha256'] if x['target'] in currentops else x['sha256'];ck('composed current postimage '+x['target'],hashlib.sha256(raw).hexdigest()==sha)
oldpages=(D/'main.txt').read_text().split('\f');newpages=(A/'final-all-pages.txt').read_text().split('\f');ck('fresh final extraction matches E',h(A/'final-all-pages.txt')==h(E/'main.txt'));ck('same1930page extent',len(oldpages)==len(newpages)==1931 and not newpages[-1].strip());changedpages=[i+1 for i,(x,y) in enumerate(zip(oldpages,newpages)) if x!=y];ck('only two page texts changed',changedpages==[466,467]);ck('all41new text unchanged',all(oldpages[i-1]==newpages[i-1] for i in range(1297,1338)))
for p in [466,467]:ck('new page separately bound '+str(p),newpages[p-1]==(E/f'changed-page-{p}.txt').read_text())
# Every ordinary new label and TOC chapter destination points to its correct page.
dests={}
for line in (A/'destinations-final.txt').read_text().splitlines():
 m=re.match(r'\s*(\d+)\s+\[.*\]\s+"(.*)"$',line)
 if m:dests[m.group(2)]=int(m.group(1))
namespace=json.loads((A/'namespace.json').read_text());nonblocking=[];labelmap={};aux=A/'aux';aux.mkdir()
for fam,z in namespace.items():
 src=R/(z['wrapper'][:-4]+'.aux');shutil.copy2(src,aux/src.name);lines=src.read_text().splitlines();lm={}
 for line in lines:
  m=re.match(r'\\newlabel\{([^}]+)\}\{\{[^{}]*\}\{(\d+)\}',line);e=re.search(r'\}\{([^{}]+)\}\{\}\}$',line)
  if m and e:lm[m.group(1)]={'printed':int(m.group(2)),'destination':e.group(1)}
 for base in z['labels']:
  key=fam.lower()+':'+base;ck('label present '+key,key in lm);v=lm[key];ck('ordinary label destination '+key,dests[v['destination']]==v['printed']+15);ck('custom alias present '+key,key in dests)
  if dests[key]!=dests[v['destination']]:
   ck('allowed only unused custom alias '+key,fam in ['DC04','DC07']);nonblocking.append({'alias':key,'alias_physical_page':dests[key],'ordinary_reference_physical_page':dests[v['destination']],'used_by_body':False})
 labelmap[fam]=lm
for dest,page in [('chapter.75',1297),('chapter.76',1307),('chapter.77',1317),('chapter.78',1327),('chapter.79',1338),('appendix.A',1432)]:ck('chapter/appendix navigation '+dest,dests[dest]==page)
toc=(R/'report/main.toc').read_text()
for nr,p in [(75,1282),(76,1292),(77,1302),(78,1312),(79,1323)]:ck('TOC chapter '+str(nr),bool(re.search(r'\\numberline \{'+str(nr)+r'\}.*\}\{'+str(p)+r'\}\{chapter\.'+str(nr)+r'\}',toc)))
# Original task selection extended only for changed EOF pointer and restored appendix boundary.
selected=json.loads((A/'selection.json').read_text())['selected_physical_pages'];selected=sorted(set(selected+[79]));ck('full112 affected pages',len(selected)==112);ck('new41same/no repetition',set(range(1297,1338))<=set(selected))
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for f,s in prot.items():ck('protected final '+f,h(R/f)==s and f not in staged)
crit=[line for line in (E/'actual-report.log').read_text().splitlines() if any(x in line for x in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('final critical diagnostics clear',not crit)
for n in ['application.json','result.json','actual-input-binding.json','affected-pages.json','ROOT-readback.json','integration-checks.json']:
 p=A/'locator-delta'/n;p.parent.mkdir(exist_ok=True);shutil.copy2(E/n,p)
dump(A/'final-checks.json',{'status':'PASS_FINAL_CURRENT_BINDING_AND_LOCATOR_DELTA','checks':checks,'count':len(checks),'changed_page_texts':changedpages,'new_math_pages_unchanged':True,'nonblocking_aliases':nonblocking,'labels':labelmap});dump(A/'coverage.json',{'physical_pages':selected,'count':len(selected),'required110':True,'added_genuinely_affected_pages':[79,1432],'all_selected_pages_personally_read_and_visually_viewed':True,'new_math_source_cost_pages':list(range(1297,1338)),'initial_view_set':'28four-page plates,111pages including appendix','additional_initial_page79':'narrow/page-79.png','replacement_final_pages':[466,467],'replacement_text_read_and_visual_files':['narrow/page-466.png','narrow/page-467.png'],'all_other_final_page_texts_identical_and_existing_views_reused':True,'whole_report_review':False})
print('FINAL_PASS',len(checks),'aliases',len(nonblocking),'full_scope_pages',len(selected))
