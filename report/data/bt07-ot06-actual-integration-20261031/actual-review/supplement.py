from pathlib import Path
import hashlib,json,re,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=B/'bt07-ot06-actual-review-20261031';D=B/'bt07-ot06-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
base=B/'theory/immutable-exact-forest-responses';core=load(base/'content-manifest.json')['files'];core=[dict(v,path=k) for k,v in core.items()] if isinstance(core,dict) else core
for who,key in [('A','bound_files_verified'),('B','files')]:
 x=load(base/'reviews'/who/'binding.json');rows=x[key];rows=[dict(v,path=k) for k,v in rows.items()] if isinstance(rows,dict) else rows
 ck('BT07 full identical bound rows '+who,sorted(rows,key=lambda v:v['path'])==sorted(core,key=lambda v:v['path']))
base=B/'theory/potential-flow-uncertainty-extrema'
for who in ['A','B']:ck('OT06 exact core binding '+who,load(base/'reviews'/who/'final-review.json')['manifest_sha256']==h(base/'content-manifest.json'))
dests={}
for line in (A/'named-destinations.txt').read_text().splitlines()[1:]:
 m=re.match(r'\s*(\d+)\s+.*?"(.*)"$',line)
 if m:dests[m[2]]=int(m[1])
anchors=[];optional=[];toc=(R/'report/main.toc').read_text()
for stem in ['bt07','ot06']:
 auxpath=R/'report/chapters'/('bt07-ot06-'+stem+'.aux');shutil.copy2(auxpath,A/(stem+'-actual.aux'))
 for line in auxpath.read_text().splitlines():
  m=re.match(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{(\d+)\}\{([^}]*)\}\{([^}]*)\}\{\}\}',line)
  if not m:continue
  name,number,printed,title,dest=m.groups();page=int(printed)+14
  ck('normal destination '+name,dests[dest]==page)
  ck('TOC normal destination '+name,'{'+dest+'}' in toc)
  aliaspage=dests.get(name);row={'label':name,'printed_page':int(printed),'physical_page':page,'normal_destination':dest,'normal_destination_page':dests[dest],'custom_alias_page':aliaspage}
  anchors.append(row)
  if aliaspage is not None and aliaspage!=page:optional.append(row)
ck('all30 chapter and section labels checked',len(anchors)==30)
shutil.copy2(R/'report/main.toc',A/'actual-main.toc')
for target in ['sec:root-bt07-ot06-adoption-20261031','sec:current-work-remaining']:
 allaux=[R/'report/chapters/baselines.aux',R/'report/chapters/development-status.aux']
 lines=[s for p in allaux if p.exists() for s in p.read_text().splitlines() if '\\newlabel{'+target+'}' in s];ck('ROOT label '+target,len(lines)==1)
ck('appendix normal section numbering', 'A.1' in (A/'texts/1252.txt').read_text())
for stem,n in [('bt07',15),('ot06',13)]:
 body=(R/'report/chapters/evidence'/('bt07-ot06-'+stem+'-body.tex')).read_text();wrapper=(R/'report/chapters'/('bt07-ot06-'+stem+'.tex')).read_text()
 ck('body refs absent '+stem,not re.search(r'\\(?:ref|pageref|autoref|hyperref)\b',body));ck('primitive scoped counter '+stem,'\\csname c@secnumdepth\\endcsname=0' in wrapper and '\\setcounter{secnumdepth}' not in wrapper);ck('isolated namespace '+stem,'{'+stem+':#1}' in wrapper)
(A/'anchor-mappings.json').write_text(json.dumps({'labels':anchors,'normal_refs_TOC_all_correct':True,'unused_custom_alias_page_displacements':optional,'body_references_to_aliases':0,'observation_not_a_required_finding':True},indent=2)+'\n')
(A/'supplemental-checks.json').write_text(json.dumps({'status':'PASS','checks':checks,'total':len(checks)},indent=2)+'\n');print(json.dumps({'checks':len(checks),'normal_labels':len(anchors),'optional_unused_alias_displacements':len(optional)}))
