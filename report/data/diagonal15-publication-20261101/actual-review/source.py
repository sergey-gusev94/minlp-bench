from reviewlib import *
import re,collections,difflib
mp=load(P/'application-map.json')
for g in mp['immutable_guards']:
 b=record(Path(g['path']));assert len(b)==g['bytes'] and hashlib.sha256(b).hexdigest()==g['sha256']
# The four serial scoped edits form an exact chain from HEAD to live main/wrapper.
head=run('main-head',['git','show','HEAD:report/main.tex']);assert head.returncode==0
main=head.stdout;wrapper=record(O/'diagonal-application-01/postimages/report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex')
changes=[]
for name,rels in [('diagonal-report-edit-01',['report/main.tex','report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex']),('diagonal-report-edit-01/status-route',['report/main.tex']),('diagonal15-report-edit-01',['report/main.tex','report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex'])]:
 for rel in rels:
  a=record(O/name/'preimages'/rel);b=record(O/name/'postimages'/rel)
  assert a==(main if rel=='report/main.tex' else wrapper),(name,rel)
  diff=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile=name+'/before',tofile=name+'/after'))
  (D/(name.replace('/','-')+'-'+Path(rel).name+'.diff')).write_text(diff);changes.append({'journal':name,'path':rel,'diff':diff})
  if rel=='report/main.tex':main=b
  else:wrapper=b
assert main==record(R/'report/main.tex') and wrapper==record(R/'report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex')
anchor=b'\\include{topics/diagonal-attainment}';assert head.stdout.count(anchor)==main.count(anchor)==1
assert re.search(rb'\\include\{topics/diagonal-attainment\}\s*\\clearpage\s*\\input\{chapters/evidence/scip-diagonal-b4-accepted-41282132154\}',main)
# Traverse TeX with actual report-root include resolution and comment removal.
paths=[];labels=collections.defaultdict(list);pdfs=[];texts={}
def walk(rel,stack=()):
 assert rel not in stack,('cycle',rel)
 p=R/rel;assert p.resolve().is_relative_to(R/'report'),str(p)
 for a in [p,*p.parents]:
  if a==R.parent:break
  assert not a.is_symlink(),str(a)
 text=re.sub(r'(?<!\\)%[^\n]*','',read(p));paths.append(rel);texts[rel]=text
 for l in re.findall(r'\\label\{([^}]+)\}',text):labels[l].append(rel)
 for match in re.finditer(r'\\includepdf(?:\[[\s\S]*?\])?\s*\{([^}]+)\}',text):pdfs.append({'owner':rel,'target':'report/'+match[1],'command':match[0]})
 for inc in re.findall(r'\\(?:input|include)\{([^}]+)\}',text):walk('report/'+inc+('' if inc.endswith('.tex') else '.tex'),stack+(rel,))
walk('report/main.tex');graph={'paths':paths,'labels':dict(labels),'duplicates':{k:v for k,v in labels.items() if len(v)>1}}
assert graph==load(O/'diagonal15-report-edit-01/graph-after.json')
assert len(graph['duplicates'])==7
assert graph['duplicates']==load(O/'diagonal-report-edit-01/graph-before.json')['duplicates']
for rel in ['report/topics/diagonal-attainment.tex','report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex','report/chapters/evidence/scip-diagonal-b4-current-advice-41282132154-canonical-15.tex','report/data/diagonal15-publication-20261101/current-conclusion-status.tex']:assert paths.count(rel)==1,rel
assert len(paths)==len(set(paths))
for rel in ['report/chapters/evidence/scip-diagonal-b4-accepted-advice-41282132154.tex','report/chapters/evidence/scip-diagonal-b4-current-advice-41282132154.tex','report/data/scip-diagonal-b4-accepted-41282132154/original-component.tex']:assert rel not in paths
newlabels=['sec:diagonal-b4-frozen-41282132154','sec:diagonal-b4-accepted-advice-41282132154','sec:diagonal-b4-accepted-limits-41282132154']
assert newlabels[0] in wrapper.decode()
for l in newlabels[1:]:assert len(labels[l])==1
combined='\n'.join(texts.values())
for l in newlabels:assert combined.count(l)>=1
hits=[x for x in pdfs if x['target']=='report/data/scip-diagonal-b4-accepted-41282132154/original-scientific.pdf'];assert len(hits)==1
preamble=main.split(b'\\begin{document}')[0];assert preamble==record(O/'diagonal15-report-preview-01/wrapper.tex').split(b'\\begin{document}')[0]
assert hashlib.sha256(preamble).hexdigest()=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
# Actual links in source and current INDEX. No network or hosted availability claim.
ix=R/'report/data/diagonal15-publication-20261101/INDEX.md';links=[]
for target in re.findall(r'\]\(([^)]+)\)',read(ix)):
 p=(ix.parent/target).resolve();assert p.is_file() and p.is_relative_to(R/'report');record(p);links.append({'target':target,'local':str(p)})
assert len(links)==5
advice=read(R/'report/chapters/evidence/scip-diagonal-b4-current-advice-41282132154-canonical-15.tex')
urls=re.findall(r'\\href\{([^}]+)\}',advice)
for url in urls:
 assert '/blob/main/report/' in url
 p=R/('report/'+url.split('/blob/main/report/',1)[1]);assert p.is_file();record(p)
assert len(urls)==3
for n in ['report/data/diagonal-publication-20261101/status.json','report/data/diagonal15-publication-20261101/status.json']:read(R/n)
# All51 immutable source-map records match the fixed HEAD registry.
registry='report/data/campaign-execution/current-source-chapters.json';r=run('source-maps-head',['git','show','HEAD:'+registry]);assert r.returncode==0 and r.stdout==record(R/registry)
dump('source-graph.json',graph);dump('source-review.json',{'active_paths':len(paths),'new_labels':newlabels,'inherited_duplicates':graph['duplicates'],'immutable_body_guards':8,'serial_changes':changes,'main_insertion_anchor':anchor.decode(),'pdf_import':hits,'preamble_sha256':hashlib.sha256(preamble).hexdigest(),'current_INDEX_links':links,'advice_urls':urls,'all51_source_maps_exact':True})
# Fresh bounded source preview. Keep actual preamble, topic, tables, current bridge and TOC.
body='''\\begin{document}
\\tableofcontents
\\include{topics/diagonal-attainment}
\\input{chapters/evidence/scip-diagonal-b4-accepted-41282132154}
\\clearpage
\\input{features/generated/decision-impact}
\\clearpage
\\input{data/diagonal15-publication-20261101/current-conclusion-status}
\\clearpage
\\input{features/generated/decision-impact-final}
\\end{document}
'''
(D/'scoped.tex').write_bytes(preamble+body.encode())
print('PASS source:',len(paths),'active paths; three new labels; 7 inherited duplicate groups; exact main/wrapper edit chain; scoped source prepared')
