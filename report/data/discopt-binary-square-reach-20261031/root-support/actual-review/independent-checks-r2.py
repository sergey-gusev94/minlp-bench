from pathlib import Path
from collections import Counter
from fractions import Fraction
import hashlib,json,re,subprocess,xml.etree.ElementTree as ET
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
D=B/'discopt-binary-square-integration-20261031'
P=B/'discopt-practical-recovery-next-20261031/binary-square-reach'
N=R/'report/data/discopt-binary-square-reach-20261031'
O=D/'actual-review'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[];input_bindings={};commands=[]
def ck(value,label):
 checks.append({'name':label,'pass':bool(value)})
 if not value:raise AssertionError(label)
def bind(p):
 p=Path(p);input_bindings[str(p)]={'bytes':p.stat().st_size,'sha256':sha(p)}
 return p

def load(p):
 bind(p);return json.loads(Path(p).read_text())

def tool(args):
 r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 commands.append({'argv':args,'returncode':r.returncode,'stderr':r.stderr.decode()})
 r.check_returncode();return r.stdout

f=load(D/'review-input-r2.json')
ck(sha(D/'review-input-r2.json')=='d06164883d5d9407cf042c3becb121e5aa8a85aa4960a0048d680e5814ed25ae','final review subject')
(O/'review-input-r2-frozen.json').write_bytes((D/'review-input-r2.json').read_bytes())
(O/'review-input-r1-frozen.json').write_bytes((D/'review-input.json').read_bytes())
for name,v in f['files'].items():
 p=bind(R/name);ck(sha(p)==v['sha256'] and p.stat().st_size==v['bytes'],'final input '+name)
ck(sha(R/'report/engineering.pdf')==f['PDF_sha256']=='b6742b28173fea558458a8488cad46c96d06abf8278d91eb94b03045be493b61','final PDF exact')
seal=load(P/'SEAL.json');manifest=load(P/'MANIFEST.json');receipt=load(P/'RECEIPT.json');subject=load(P/'REVIEW-SUBJECT.json')
ck(sha(P/'SEAL.json')==f['packet_seal_sha256'],'packet seal')
ck(sha(P/'MANIFEST.json')==seal['manifest_sha256'],'packet manifest binding')
ck(sha(P/'RECEIPT.json')==seal['receipt_sha256'],'packet receipt binding')
ck(sha(P/'REVIEW-SUBJECT.json')==seal['review_subject_sha256']==f['accepted_source_subject_sha256'],'source subject binding')
ck(isinstance(manifest['files'],list) and len(manifest['files'])==341,'341 list-shaped payload records')
ck(len({v['path'] for v in manifest['files']})==341,'unique packet paths')
for v in manifest['files']:
 p=bind(P/v['path']);q=bind(N/'packet'/v['path'])
 ck(p.stat().st_size==v['bytes'] and sha(p)==v['sha256'],'source packet '+v['path'])
 ck(q.read_bytes()==p.read_bytes(),'copied packet '+v['path'])
expected={v['path'] for v in manifest['files']}|{'SEAL.json','RECEIPT.json','MANIFEST.json'}
ck({str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}==expected,'closed source packet')
ck({str(p.relative_to(N/'packet')) for p in (N/'packet').rglob('*') if p.is_file()}==expected,'closed copied packet')
for name in ['SEAL.json','RECEIPT.json','MANIFEST.json']:
 ck((P/name).read_bytes()==(N/'packet'/name).read_bytes(),'copied terminal '+name)
review=load(P/'reviews/receipt.json')
ck(sha(P/'reviews/receipt.json')==receipt['review_receipt_sha256']==f['source_review_receipt_sha256'],'accepted source review receipt')
ck(sha(bind(P/'reviews/review.md'))==receipt['review_report_sha256'],'accepted source review text')
ck(review['subject']['sha256']==sha(P/'REVIEW-SUBJECT.json') and review['subject']['files_verified']==285,'source review subject coverage')
ck(not review['findings']['required_unresolved'],'no unresolved prior source findings')
ck(review['coverage']['complete_original_streams_independently_decoded']==35 and review['coverage']['partial_streams']==29,'complete source coverage reused')
for v in subject['files']:
 ck(sha(P/v['path'])==v['sha256'] and (P/v['path']).stat().st_size==v['bytes'],'reviewed source subject '+v['path'])
original=(P/'report-component.tex').read_text();body=bind(R/'report/chapters/engineering/discopt-binary-square-reach/body.tex').read_text()
edits=load(D/'editorial-adaptations.json');extra=load(D/'additional-format-adaptations.json')
ck(sha(D/'editorial-adaptations.json')==f['editorial_changes_sha256'],'editorial mapping binding')
for old,new in reversed(edits['replacements']):
 ck(body.count(new)==1,'unique spacing replacement '+old);body=body.replace(new,old)
body=body.replace('\\section{Bounded reach of binary-square source reduction}','\\subsection{Bounded reach of binary-square source reduction}',1)
body=re.sub(r'\\path\{([0-9a-f]{40,64})\}',lambda m:'\\texttt{'+m[1]+'}',body)
body=body.replace(r'\path{inputs/theory/refinement.tex}',r'\texttt{inputs/theory/refinement.tex}')
ck(body.count(extra['rendered_vector_source'])==1,'one complete displayed vector block')
body=body.replace(extra['rendered_vector_source'],extra['original_vector_source'])
ck(body==original,'complete scientific component retained under listed formatting/editorial changes')
old_inputs=load(D/'old-TeX-inputs.json');current_inputs=load(D/'actual-TeX-inputs.json')
ck(sha(D/'actual-TeX-inputs.json')==f['actual_TeX_input_bindings_sha256'],'actual input bindings')
ck(len(old_inputs)==43 and len(current_inputs)==45,'43 to 45 input graph')
for name,v in old_inputs.items():
 if name=='report/engineering.tex':continue
 p=bind(R/name);ck(sha(p)==v['sha256'] and p.stat().st_size==v['bytes'],'old nonroot TeX '+name)
 b=tool(['git','show',f['before_head']+':'+name]);ck(hashlib.sha256(b).hexdigest()==v['sha256'],'old immutable Git source '+name)
for name,v in current_inputs.items():ck(sha(R/name)==v['sha256'],'current TeX input '+name)
ck(set(current_inputs)-set(old_inputs)=={'report/chapters/engineering/discopt-binary-square-reach/body.tex','report/chapters/engineering/discopt-binary-square-reach/component.tex'},'only two new TeX inputs')
labels=[]
for name in current_inputs:
 labels.extend(re.findall(r'\\label\{([^}]+)\}',(R/name).read_text()))
ck(len(labels)==len(set(labels)),'no source label collision')
before=load(D/'before.json')
for name,v in before['files'].items():
 if name in ['README.md','report/engineering.tex','report/engineering.pdf']:continue
 p=bind(R/name);ck(sha(p)==v['sha256'],'unchanged semantic control '+name)
readme=bind(R/'README.md').read_bytes();old_readme=bind(D/'before/README.md').read_bytes();ck(readme.startswith(old_readme),'README exact original prefix')
ck((R/'report/data/discopt-binary-square-reach-20261031/root-integration.json').is_file(),'README/root wrapper integration target resolves')
root_record=load(N/'root-integration.json')
ck(root_record['status']=='ACTUAL_BINARY_SQUARE_AUDIT_INTEGRATED_AFFECTED_REVIEW_PENDING' and not root_record['actual_report_integration_reviewed'] and not root_record['ready_for_code'],'truthful pending integration and false code gate')
summary=load(P/'decode-summary.json');counts=Counter(x['disposition'] for x in summary['sources'])
ck(summary['identities']==1609 and summary['header_candidates']==316 and summary['selected_new']==64 and summary['reused_old12']==12,'source denominators')
ck(len(summary['sources'])==64 and len({x['name'] for x in summary['sources']})==64,'64 distinct additional source records')
ck(dict(counts)==summary['counts']=={'COMPLETE_NONQUALIFYING':31,'PARTIAL_REFUSAL':29,'QUALIFIED_SOURCE_ONLY':4},'35 complete / 29 partial dispositions')
qualifiers={x['name'] for x in summary['sources'] if x['disposition']=='QUALIFIED_SOURCE_ONLY'}
ck(qualifiers=={'st_test1','st_test2','st_test5','st_test6'},'four named source-only qualifiers')
ck(12+35==47 and 1609-47==1562 and 1609-12-64==1533 and 29+1533==1562,'combined and unexamined arithmetic')
costs=load(P/'source-costs.json');bycost={x['name']:x for x in costs};ck(len(bycost)==64,'64 cost records')
ck(all(x['native_capture_export_budget']=='UNKNOWN' and x['actual_native_consumers']=='UNKNOWN' for x in costs),'no native qualification implied')
for key,target in [('n',31),('m',19),('structural_row_nonzeros',160),('tokens',228),('exact_final_exports',334)]:ck(sum(bycost[n][key] for n in qualifiers)==target,'reported qualifier total '+key)
base=load(P/'base-context.json');bybase={x['name']:x['base'] for x in base['sources']};ck(len(bybase)==64,'64 old BASE contexts')
expected_vectors={'st_test1':['92','6','3','5/2','45'],'st_test2':['11','-29/4','-2','3','-1','10'],'st_test5':['-15','-75','-15','-45','-55','-85','5','10','10','10'],'st_test6':['98','92','98','95','94','91','97','92','95','96']}
for name,vec in expected_vectors.items():
 d=load(P/'decoded'/f'{name}.json');ck(d['complete'] and d['disposition']=='QUALIFIED_SOURCE_ONLY','qualified fixture '+name)
 got=[Fraction(0)]*d['n']
 for col,q in d['reduced_objective']:
  ck(len(col)==1,'reduced linear term '+name);got[col[0]]+=Fraction(q)
 ck(got==list(map(Fraction,vec)),'reported objective vector '+name)
 ck(bybase[name]['base_class']=='solved' and bybase[name]['base_time'] in [0.66,0.67],'old BASE headroom context '+name)
 ck(d['native_consumers']=='UNKNOWN','fixture native consumer unknown '+name)
q=load(P/'decoded/st_test2.json');ck(q['domains'][5]['type']=='Integer' and Fraction(q['domains'][5]['lower'])==0 and Fraction(q['domains'][5]['upper'])==10**15,'affine-only general integer retained')
ck(5 in q['integer_indices'] and 5 not in q['squared_coordinates'],'st_test2 integrality and nonsquare scope')
protected=load(B/'preserved-worktree.json')['files'];ck(len(protected)==476,'476 protected files')
for name,h in protected.items():ck(sha(bind(R/name))==h,'protected '+name)
staged=tool(['git','diff','--cached','--name-only','-z']).split(b'\0');ck(not(set(n.decode() for n in staged if n)&set(protected)),'protected files unstaged')
ck(tool(['git','rev-parse','HEAD']).decode().strip()==f['before_head'],'report head unchanged before decision')
ck(tool(['git','rev-parse','HEAD']).decode().strip()==f['before_head'],'report source remains frozen')
for pdf,name in [(R/'report/engineering.pdf','engineering-r2'),(D/'before/report/engineering.pdf','engineering-before-r2')]:
 tool(['pdftotext','-layout',str(pdf),str(O/(name+'.txt'))])
tool(['pdftotext','-bbox-layout',str(R/'report/engineering.pdf'),str(O/'engineering-r2-bbox.html')])
new_pages=(O/'engineering-r2.txt').read_text().split('\f');old_pages=(O/'engineering-before-r2.txt').read_text().split('\f')
if not new_pages[-1].strip():new_pages.pop()
if not old_pages[-1].strip():old_pages.pop()
ck(len(new_pages)==110 and len(old_pages)==105,'actual PDF page counts')
def remove_footer(text):
 lines=text.splitlines()
 while lines and not lines[-1].strip():lines.pop()
 if lines and re.fullmatch(r'\s*\d+\s*',lines[-1]):lines.pop()
 return '\n'.join(x.rstrip() for x in lines).strip()
pairs=[]
for oldn in range(1,106):
 if oldn in [2,3]:continue
 newn=oldn if oldn<=40 else oldn+5
 same=remove_footer(old_pages[oldn-1])==remove_footer(new_pages[newn-1]);ck(same,f'unchanged old PDF page {oldn} -> {newn}')
 pairs.append({'old':oldn,'new':newn,'identical_except_final_footer':same})
(O/'unchanged-pages-independent.json').write_text(json.dumps(pairs,indent=2)+'\n')
(O/'affected-text-r2.txt').write_text('\n\n'.join(f'=== Physical page {n} ===\n{new_pages[n-1]}' for n in f['required_pages']))
ns={'x':'http://www.w3.org/1999/xhtml'};xml=ET.parse(O/'engineering-r2-bbox.html').getroot();xmlpages=xml.findall('.//x:page',ns);body_max=0;page_extents=[]
for n in f['required_pages']:
 maxy=0;footer=[]
 for line in xmlpages[n-1].findall('.//x:line',ns):
  txt=' '.join(w.text or '' for w in line.findall('x:word',ns));xmin,xmax,ymin,ymax=map(float,[line.attrib['xMin'],line.attrib['xMax'],line.attrib['yMin'],line.attrib['yMax']])
  if re.fullmatch(r'\d+',txt.strip()) and ymin>785:footer.append(ymin);continue
  ck(xmin>=70.0 and xmax<=525.2,'horizontal page extent '+str(n)+' '+txt[:35]);ck(ymax<780,'body clears footer page '+str(n)+' '+txt[:35]);maxy=max(maxy,ymax)
 page_extents.append({'physical_page':n,'max_body_yMax':maxy,'footer_yMin':min(footer) if footer else None});body_max=max(body_max,maxy)
log=bind(D/'build-pass11/engineering.log').read_text();ck('Overfull' not in log,'no final overfull boxes');ck('undefined references' not in log and 'multiply defined' not in log,'no final unresolved or duplicate refs')
ck(load(D/'BUILD-SCOPE.json')['new_component_builds_start_at']==4,'old ancillary builds not new-component evidence')
ck(load(D/'ROOT-incidents.json')[0]['old_source_builds_are_not_new_component_evidence'],'intake mistake retained')
(O/'input-bindings.json').write_text(json.dumps(input_bindings,indent=2)+'\n')
result={'schema':1,'scope':'Independent custody/report integration checks; accepted source semantics reused, no solver/native/archive execution','checks_passed':len(checks),'checks':checks,'page_extents':page_extents,'max_affected_body_yMax':body_max,'commands':commands,'final_review_subject_sha256':sha(D/'review-input-r2.json'),'PDF_sha256':sha(R/'report/engineering.pdf'),'ready_for_code':False}
(O/'independent-checks-r2.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'checks_passed':len(checks),'packet_payloads':341,'old_nonroot_TeX_sources':42,'unchanged_old_pages':len(pairs),'max_body_yMax':body_max,'PDF_sha256':result['PDF_sha256']},indent=2))
