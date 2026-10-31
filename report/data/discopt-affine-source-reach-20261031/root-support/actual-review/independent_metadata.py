from pathlib import Path
import json,hashlib,subprocess,re,xml.etree.ElementTree as ET
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'discopt-source-reach-integration-20261031'
O=D/'actual-review'
P=B/'discopt-restoration-refinement-20261031/source-reach'
N=R/'report/data/discopt-affine-source-reach-20261031'
C=R/'report/chapters/engineering/discopt-affine-source-reach'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(v,name):
 checks.append({'name':name,'pass':bool(v)})
 if not v:raise AssertionError(name)
freeze=json.loads((O/'review-input-frozen.json').read_text())
ck(sha(O/'review-input-frozen.json')=='d82f39b91576408f93c805022821c24ec67719fce3f21ea2ff27455bda6fe1e6','supplied input hash')
for name,v in freeze['files'].items():
 p=R/name;ck(sha(p)==v['sha256'] and p.stat().st_size==v['bytes'],'frozen live '+name)
ck(sha(R/'report/engineering.pdf')==freeze['PDF_sha256'],'supplied actual PDF hash')
seal=json.loads((P/'SEAL.json').read_text());manifest=json.loads((P/'MANIFEST.json').read_text());receipt=json.loads((P/'RECEIPT.json').read_text());subject=json.loads((P/'REVIEW-SUBJECT.json').read_text());review=json.loads((P/'reviews/receipt.json').read_text())
ck(sha(P/'SEAL.json')==freeze['packet_seal_sha256'],'packet exact seal')
for key,name in [('manifest_sha256','MANIFEST.json'),('receipt_sha256','RECEIPT.json'),('review_subject_sha256','REVIEW-SUBJECT.json')]:ck(sha(P/name)==seal[key],'packet control '+name)
ck(len(manifest['files'])==107,'107 manifest payloads')
for name,v in manifest['files'].items():ck(sha(P/name)==v['sha256'] and (P/name).stat().st_size==v['bytes'],'packet payload '+name)
expected=set(manifest['files'])|{'MANIFEST.json','RECEIPT.json','SEAL.json'}
ck({str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}==expected,'original packet closed file tree')
ck({str(p.relative_to(N/'packet')) for p in (N/'packet').rglob('*') if p.is_file()}==expected,'copied packet closed file tree')
for name in expected:ck(sha(P/name)==sha(N/'packet'/name),'copied packet '+name)
ck(receipt['manifest_sha256']==seal['manifest_sha256'],'receipt to manifest')
ck(sha(P/'reviews/receipt.json')==receipt['review_receipt_sha256']==freeze['source_review_receipt_sha256'],'accepted source receipt')
ck(sha(P/'reviews/review.md')==receipt['review_report_sha256'],'source report hash')
ck(review['status']=='ACCEPT_PRIVATE_SCOPED_SOURCE_PARSER_COST_COMPONENT','source review acceptance scope')
ck(not review['findings']['required_unresolved'],'source review no unresolved findings')
ck(review['subject']['sha256']==sha(P/'REVIEW-SUBJECT.json')==receipt['review_subject_sha256'],'source review common final subject')
for name,v in subject['files'].items():ck(sha(P/name)==v['sha256'] and (P/name).stat().st_size==v['bytes'],'reviewed subject '+name)
ck(len(subject['files'])==61,'61 reviewed subject files')
ck(not review['SOURCE_vote'] and not review['DATA_or_performance_vote'] and not review['ready_for_code'],'source review no enlarged authority')
ck(review['coverage']['whole_official_bodies_decoded_independently']==12 and review['coverage']['unexamined_semantic_bodies']==1597,'12/1597 source review scope')
source_rows=0;source_columns=0
for binding in review['source_bindings']:
 name=binding['name'];p=P/'decoded'/(name+'.json');ck(sha(p)==binding['decoded_sha256'],'decoded binding '+name)
 d=json.loads(p.read_text());ck(d['complete_decode'] and d['all_rows_affine'] and not d['whole_model_affine'],'decoded reported coverage '+name)
 source_rows+=d['m'];source_columns+=d['n']
ck(source_rows==110 and source_columns==144,'reported complete row/column totals')
ck(len(review['source_bindings'])==12,'twelve complete-source bindings')
rootchecks=json.loads((D/'ROOT-source-checks.json').read_text())
ck(rootchecks['checks_passed']==len(rootchecks['checks']) and all(c['pass'] for c in rootchecks['checks']),'root independent data arithmetic record')
ck(sum(c['name'].startswith('source-domain identity ') for c in rootchecks['checks'])==32,'root 32 assignment identities, not optimization')
body=(C/'body.tex').read_text()
restored=body.replace('\\section{Authentic source reach of numerical affine restoration}','\\subsection{Authentic source reach of numerical affine restoration}',1)
restored=re.sub(r'\\path\{([0-9a-f]{40,64})\}',lambda m:'\\texttt{'+m[1]+'}',restored).replace(r'\path{_numerical_search}',r'\texttt{\_numerical\_search}')
ck(restored==(P/'report-component.tex').read_text(),'full scientific component retained; only listed formatting adaptations')
oldroot=(D/'before/report/engineering.tex').read_text();newroot=(R/'report/engineering.tex').read_text()
ck(newroot==oldroot.replace('\\appendix','\\input{chapters/engineering/discopt-affine-source-reach/component}\n\n\\appendix',1),'only expected engineering root input added')
ck((R/'README.md').read_bytes().startswith((D/'before/README.md').read_bytes()),'README exact old prefix')
ck((N/'root-integration.json').is_file(),'new README/publication record link resolves')
rootrecord=json.loads((N/'root-integration.json').read_text())
ck(rootrecord['status']=='ACTUAL_SOURCE_AUDIT_INTEGRATED_AFFECTED_REVIEW_PENDING' and not rootrecord['actual_report_integration_reviewed'],'current ROOT pending record truthful')
ck(rootrecord['ready_for_code'] is False and rootrecord['both_feature_holds_remain'],'ROOT no code/hold release')
oldinputs=json.loads((D/'old-TeX-inputs.json').read_text());ck(len(oldinputs)==41,'old 41-input TeX graph')
for name,v in oldinputs.items():
 if name=='report/engineering.tex':continue
 ck(sha(R/name)==v['sha256'],'old nonroot TeX unchanged '+name)
 b=subprocess.check_output(['git','show',freeze['before_head']+':'+name],cwd=R)
 ck(hashlib.sha256(b).hexdigest()==v['sha256'],'old input against immutable before commit '+name)
current={};pending=[R/'report/engineering.tex']
while pending:
 p=pending.pop();name=str(p.relative_to(R))
 if name in current:continue
 current[name]={'sha256':sha(p),'bytes':p.stat().st_size}
 for child in re.findall(r'\\(?:input|include)\{([^}]+)\}',p.read_text()):
  q=R/'report'/child
  if not q.suffix:q=q.with_suffix('.tex')
  pending.append(q)
ck(len(current)==43,'current 43-input TeX graph')
ck(set(current)-set(oldinputs)=={str((C/'component.tex').relative_to(R)),str((C/'body.tex').relative_to(R))},'exactly two new input files')
labels=[]
for name in current:labels.extend(re.findall(r'\\label\{([^}]+)\}',(R/name).read_text()))
ck(len(labels)==len(set(labels)),'no actual TeX label collision')
actual=json.loads((D/'actual-TeX-inputs.json').read_text());ck(current==actual and sha(D/'actual-TeX-inputs.json')==freeze['actual_TeX_inputs_sha256'],'actual input graph binding')
for path in ['report/main.tex','report/main.pdf','PROTOCOL.md','report/decisions.csv','report/data/final-three-DATA-actual-integration-20261031/work-remaining.json']:
 v=json.loads((D/'before.json').read_text())['files'][path];ck(sha(R/path)==v['sha256'],'main/control unchanged '+path)
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];ck(len(protected)==476,'476 protected paths')
for name,h in protected.items():ck(sha(R/name)==h,'protected '+name)
staged={n.decode() for n in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).split(b'\0') if n};ck(not(staged&set(protected)),'all476 protected unstaged')
ck(not staged,'no staged report edits during review')
ck(subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==freeze['before_head'],'report head unchanged during review')
ck(subprocess.check_output(['git','rev-parse','HEAD'],cwd=Path('/home/sgusev/repo/discopt-dev'),text=True).strip()=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200','restored solver checkout head unchanged')
# Fresh PDF extraction/rendering only; no historical program execution.
for pdf,out in [(R/'report/engineering.pdf','engineering-final.txt'),(D/'before/report/engineering.pdf','engineering-before.txt')]:subprocess.run(['pdftotext','-layout',str(pdf),str(O/out)],check=True)
new=[p for p in (O/'engineering-final.txt').read_text().split('\f') if p.strip()];old=[p for p in (O/'engineering-before.txt').read_text().split('\f') if p.strip()]
ck(len(new)==105 and len(old)==100,'actual PDF page counts')
def norm(page):
 lines=page.splitlines()
 while lines and not lines[-1].strip():lines.pop()
 if lines and re.fullmatch(r'\s*\d+\s*',lines[-1]):lines.pop()
 return '\n'.join(x.rstrip() for x in lines).strip()
comparisons=[]
for oi in range(1,101):
 if oi in [2,3]:continue
 ni=oi if oi<=35 else oi+5
 same=norm(old[oi-1])==norm(new[ni-1]);ck(same,'old PDF body unchanged '+str(oi)+' -> '+str(ni));comparisons.append({'old':oi,'new':ni,'exact_except_final_printed_footer':same})
ck(len(comparisons)==98,'98 unchanged old pages')
(O/'page-comparisons.json').write_text(json.dumps(comparisons,indent=2)+'\n')
(O/'affected-text.txt').write_text('\n\n'.join('=== Physical page '+str(i)+' ===\n'+new[i-1] for i in freeze['required_pages']))
subprocess.run(['pdftotext','-bbox-layout',str(R/'report/engineering.pdf'),str(O/'engineering-bbox.html')],check=True)
ns={'x':'http://www.w3.org/1999/xhtml'};pages=ET.parse(O/'engineering-bbox.html').getroot().findall('.//x:page',ns);geometry=[]
for n in freeze['required_pages']:
 words=pages[n-1].findall('.//x:word',ns)
 body=[w for w in words if not(float(w.attrib['yMin'])>785 and re.fullmatch(r'\d+',w.text or '') and 270<float(w.attrib['xMin'])<320)]
 ck(all(60<=float(w.attrib['xMin']) and float(w.attrib['xMax'])<=535 for w in body),'page horizontal clearance '+str(n))
 ck(all(55<=float(w.attrib['yMin']) and float(w.attrib['yMax'])<780 for w in body),'page vertical/footer clearance '+str(n))
 geometry.append({'physical_page':n,'body_min_x':min(float(w.attrib['xMin']) for w in body),'body_max_x':max(float(w.attrib['xMax']) for w in body),'body_max_y':max(float(w.attrib['yMax']) for w in body)})
log=(D/'build-pass5/engineering.log').read_text();ck('Overfull' not in log,'no final overfull boxes');ck('undefined references' not in log and 'multiply defined' not in log,'no final unresolved or duplicate references')
(O/'geometry.json').write_text(json.dumps(geometry,indent=2)+'\n')
(O/'independent-checks.json').write_text(json.dumps({'scope':'Fresh metadata/text comparisons only; accepted complete-source/parser and mathematics reused','checks_passed':len(checks),'checks':checks,'ready_for_code':False,'PDF_sha256':sha(R/'report/engineering.pdf')},indent=2)+'\n')
print(json.dumps({'checks_passed':len(checks),'packet_payloads':107,'complete_source_review_reused':12,'old_nonroot_TeX_unchanged':40,'old_PDF_pages_unchanged':98,'required_page_views':freeze['required_pages'],'geometry':geometry},indent=2))
