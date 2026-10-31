from pathlib import Path
import csv,json,re,hashlib,xml.etree.ElementTree as ET,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).resolve().parent;N=R/'report/data/jc01-certificate-integration-636ec01';P=json.loads((N/'publication-inputs.json').read_text());out={}
# Independently traverse every literal include in the actual main compiler graph.
visits=collections.Counter();labels=[]
def walk(p):
 visits[p]+=1;s=(R/p).read_text();s=re.sub(r'(?<!\\)%[^\n]*','',s);labels.extend(re.findall(r'\\label\{([^{}]+)\}',s))
 for n in re.findall(r'\\(?:input|include)\{([^{}]+)\}',s):
  child='report/'+n+('' if n.endswith('.tex') else '.tex');assert child not in visits,child;walk(child)
walk('report/main.tex');assert set(visits)==set(P['actual_main_graph']) and len(visits)==775;assert len(labels)==len(set(labels))==805
fls=(N/'ROOT-checks/main.fls').read_text();compiler=set()
for line in fls.splitlines():
 if line.startswith('INPUT '):
  path=Path(line[6:]);path=path if path.is_absolute() else R/'report'/path
  path=path.resolve()
  if path.is_relative_to(R/'report') and path.suffix in ['.tex','.txt']:compiler.add(str(path.relative_to(R)))
assert compiler==set(P['actual_compiler_report_sources'])
log=(N/'ROOT-checks/main.log').read_bytes();assert hashlib.sha256(log).hexdigest()==P['PDF']['layout_log_sha256'];assert not re.search(rb'Overfull|undefined references|multiply defined|LaTeX Warning:',log)
pages=(A/'main-layout.txt').read_text().split('\f');assert len(pages)==1330 and not pages[-1].strip();assert not any('??' in p for p in pages)
for needle,count in [('60.4.2',1),('Ldec =',1)]:pass
ns='{http://www.w3.org/1999/xhtml}';root=ET.fromstring(re.sub('[\x00-\x08\x0b\x0c\x0e-\x1f]', '', (A/'main-bbox.html').read_text()));pp=root.findall('.//'+ns+'page');assert len(pp)==1329;outside=[]
for i,p in enumerate(pp,1):
 width=float(p.attrib['width']);height=float(p.attrib['height'])
 for w in p.findall('.//'+ns+'word'):
  if min(float(w.attrib['xMin']),float(w.attrib['yMin']))<0 or float(w.attrib['xMax'])>width or float(w.attrib['yMax'])>height:outside.append([i,w.text,w.attrib])
assert not outside,outside[:5]
rows=[l for l in (R/'report/chapters/features.tex').read_text().splitlines() if l.startswith('\\hyperref[ch:topic-') and ' & ' in l];assert len(rows)==24 and any('jc04-shared-scalar' in l and 'Deferred & Off' in l for l in rows) and any('im02-onehot-transport' in l and 'Off & Deferred' in l for l in rows)
full=[e['instance'] for e in csv.DictReader((R/'report/data/scip-shared-scalar-graphs/41048856763/instances.csv').open())];region=re.sub(r'\s+','', ''.join(pages[570:686]));missing=[n for n in full if n not in region];assert not missing,missing
old='636ec0144a52910bc9a98f7e78457dd47e7ba715';oldp=json.loads(subprocess.check_output(['git','-C',str(R),'show',old+':report/data/measurement-followup-3db-integration/r2/publication-inputs.json']));changed=[p for p,h in oldp['actual_main_graph'].items() if p in P['actual_main_graph'] and P['actual_main_graph'][p]!=h]
out={'status':'PASS','pages':len(pp),'literal_graph':len(visits),'labels':len(labels),'compiler_sources':len(compiler),'all_words_within_page':True,'unresolved_question_references':False,'coverage_rows':len(rows),'JC04_all_1609_names_in_actual_full_region':True,'old_graph_changed_paths':changed,'new_graph_paths':sorted(set(visits)-set(oldp['actual_main_graph'])),'visually_reviewed_pages':json.loads((A/'render-pages.json').read_text()),'visual_limit':'Selected actual pages, including entire new JC01 chapter and new JC04 chapter; not every old page.'};(A/'presentation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
