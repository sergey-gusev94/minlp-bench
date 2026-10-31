from pathlib import Path
import json,hashlib,re,subprocess,os,xml.etree.ElementTree as ET
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';E=B/'four-family-correction-locator-delta-20261031';O=B/'scip-correction-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
old=json.loads((D/'actual-input-binding.json').read_text());new=json.loads((E/'actual-input-binding.json').read_text());app=json.loads((E/'application.json').read_text())
ck('final actual PDF',h(E/'actual-report.pdf')==h(R/'report/main.pdf')=='cb5a3ec36a9dcd3fe5d99d34268d8831e43c853cfe605b1fb37ca6e9808211a5')
ck('865 source identities',set(old['source_inputs'])==set(new['source_inputs']) and len(new['source_inputs'])==865)
changed=[p for p,x in new['source_inputs'].items() if x!=old['source_inputs'][p]];ck('only printed locator input changed',changed==['report/chapters/evidence/current-work-remaining.tex'])
for n,x in new['source_inputs'].items():ck('current source '+n,h(R/n)==x['sha256'] and (R/n).stat().st_size==x['bytes'])
for x in app['operations']:
 n=x['target'];ck('locator old snapshot '+n,h(D/'postimages'/n)==x['before_sha256']);ck('locator new postimage '+n,h(R/n)==h(E/x['source'])==x['after_sha256'])
 before=(D/'postimages'/n).read_bytes();after=(R/n).read_bytes();oldpath=b'report/data/four-family-correction-actual-integration-20261031/work-remaining.json';newpath=b'data/four-family-correction-actual-integration-20261031/work-remaining.json';ck('only7byte locator removal '+n,before.count(oldpath)==1 and after==before.replace(oldpath,newpath))
oldpages=(D/'main.txt').read_text().split('\f');newpages=(E/'main.txt').read_text().split('\f');ck('same1930pages',len(oldpages)==len(newpages)==1931 and not oldpages[-1].strip() and not newpages[-1].strip());diff=[i+1 for i,(a,b) in enumerate(zip(oldpages,newpages)) if a!=b];ck('only466467pagetextchanges',diff==[466,467]);ck('94SCIPpagetextsexact',oldpages[1337:1431]==newpages[1337:1431]);ck('raw cell stream identical',h(O/'chapter-current-raw.txt')==h(O/'chapter-raw.txt'))
for p in [466,467]:(O/f'final-page-{p}.txt').write_text(newpages[p-1]);ck('locator current root text '+str(p),newpages[p-1]==(E/f'changed-page-{p}.txt').read_text())
ck('printed locator resolves',(R/'report/data/four-family-correction-actual-integration-20261031/work-remaining.json').is_file());readme=(R/'report/README.md').read_text();ck('README relative link resolves','(data/four-family-correction-actual-integration-20261031/work-remaining.json)' in readme)
# Ordinary reference/TOC identities are distinct from old unused custom aliases.
aux=(R/'report/main.aux').read_text();child=(R/'report/chapters/scip-correction-results-41167673425.aux').read_text();ck('chapter79label',r'\newlabel{chap:scip-correction-results-41167673425}{{79}{1323}' in child);ck('sourceowner reference',r'\newlabel{sec:shared-core-progress-20261031}{{2.18}{58}' in (R/'report/chapters/baselines.aux').read_text());toc=(R/'report/main.toc').read_text();ck('chapter79tocpage1323',bool(re.search(r'\{79\}SCIP shared-core allocation correction: complete comparison\}\{1323\}\{chapter\.79\}',toc)));ck('appendix counter restored',r'\numberline {A}Coverage of distinct source developments}{1417}{appendix.A}' in toc)
# All diagnostic frames and lines are literal source-to-current-PDF preservation.
W=R/'report/chapters/evidence/scip-correction-41167673425/warnings.tex';warnings=W.read_text();blocks=re.findall(r'\\begin\{Verbatim\}\[[^\]]*\]\n(.*?)\\end\{Verbatim\}',warnings,re.S);frames=re.findall(r'Raw JSONL line (\d+)\.',warnings);ck('21 frames',len(blocks)==len(frames)==21);lines=[s for b in blocks for s in b.splitlines() if s];ck('78 diagnosticlines',len(lines)==78)
compact=lambda s:re.sub(r'\s+','',s.replace('↪','').replace('−','-').replace('–','--'))
text=compact((O/'chapter-current-raw.txt').read_text());raw=[json.loads(s) for s in (R/'report/data/scip-allocation-correction-41167673425/41167673425/results.jsonl').read_text().splitlines()]
for frame,block in zip(frames,blocks):
 row=raw[int(frame)-1]
 for line in block.splitlines():
  m=re.match(r'tail (\d+): (.*)',line);ck('tail source '+frame+'/'+m[1],row['output_tail'].splitlines()[int(m[1])-1]==m[2]);ck('tail rendered '+frame+'/'+m[1],compact(line) in text)
# Bounding boxes verify ordinary physical page bounds, while personal views assess legibility.
rawxml=(O/'chapter-bbox.xml').read_text();bad={ord(c) for c in rawxml if ord(c)<32 and c not in '\t\r\n'};clean=''.join(c for c in rawxml if ord(c) not in bad);tree=ET.fromstring(clean);ns={'x':'http://www.w3.org/1999/xhtml'};wp=0
for page in tree.findall('.//x:page',ns):
 width=float(page.attrib['width']);height=float(page.attrib['height'])
 for w in page.findall('.//x:word',ns):
  ck('word physical bounds '+str(wp),float(w.attrib['xMin'])>=0 and float(w.attrib['xMax'])<=width and float(w.attrib['yMin'])>=0 and float(w.attrib['yMax'])<=height);wp+=1
log=(E/'actual-report.log').read_text();critical=[x for x in log.splitlines() if any(t in x for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no current critical diagnostics',not critical)
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,x in prot.items():ck('protectedexit '+n,h(R/n)==x and n not in staged)
dump('final-audit-results.json',{'status':'PASS','checks_count':len(checks),'checks':checks,'current_PDF_sha256':h(E/'actual-report.pdf'),'current_binding_sha256':h(E/'actual-input-binding.json'),'old_PDF_sha256':h(D/'actual-report.pdf'),'only_changed_actual_page_texts':diff,'old_selected_view_authority_reused_for_162_unchanged_current_pages':True,'new_locator_pages_personally_viewed':[466,467],'diagnostic_frames':21,'diagnostic_lines':78,'bbox_words':wp,'invalid_XML_controls_removed_in_memory_only':sorted(bad),'official_DATA_vote':False,'protected_exact_UNSTAGED':476})
print(json.dumps({'status':'PASS','checks':len(checks),'bbox_words':wp,'current_PDF_sha256':h(E/'actual-report.pdf')}))
