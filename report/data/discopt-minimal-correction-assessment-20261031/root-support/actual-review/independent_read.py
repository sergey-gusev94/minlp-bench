from pathlib import Path
import hashlib,json,re,subprocess,collections,xml.etree.ElementTree as ET
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report'); D=B/'discopt-minimal-correction-integration-20261031'; O=D/'actual-review'; P=R/'report/data/discopt-minimal-correction-assessment-20261031/packet'
checks=[]; bindings={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(v,name):
 checks.append({'name':name,'pass':bool(v)})
 if not v:raise AssertionError(name)
def read(p):
 p=Path(p);bindings[str(p)]={'bytes':p.stat().st_size,'sha256':sha(p)};return p.read_bytes()
def data(p):return json.loads(read(p))
def git(*args):return subprocess.check_output(['git',*args],cwd=R)
def norm(p):
 lines=p.splitlines()
 while lines and not lines[-1].strip():lines.pop()
 if lines and re.fullmatch(r'\s*\d+\s*',lines[-1]):lines.pop()
 return '\n'.join(x.rstrip() for x in lines).strip()
ck(sha(D/'review-input.json')=='c3672875ed6e1613db9b4b1a0fc78fe9a5a260d6047ba188dbaee3cfe4e18bf4','frozen review subject')
f=data(D/'review-input.json');before=data(D/'before.json')
ck(git('rev-parse','HEAD').decode().strip()==f['before_head'],'explicit-R current HEAD matches reviewed parent')
for n,v in f['files'].items():
 p=R/n;ck(len(read(p))==v['bytes'] and sha(p)==v['sha256'],'frozen actual file '+n)
seal=data(P/'SEAL.json');receipt=data(P/'RECEIPT.json');manifest=data(P/'MANIFEST.json')
for key,n in [('manifest_sha256','MANIFEST.json'),('receipt_sha256','RECEIPT.json'),('review_subject_sha256','REVIEW-SUBJECT-r2.json')]:ck(sha(P/n)==seal[key],'packet terminal '+n)
ck(sha(P/'SEAL.json')==f['packet_seal_sha256'],'packet seal supplied')
ck(len(manifest['files'])==274,'274 source packet payloads')
for n,v in manifest['files'].items():
 p=(P/n).resolve();ck(p.is_relative_to(P),'packet contained path '+n);ck(len(read(p))==v['bytes'] and sha(p)==v['sha256'],'packet payload '+n)
expected=set(manifest['files'])|{'MANIFEST.json','RECEIPT.json','SEAL.json'}
ck({str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}==expected,'closed packet tree')
original=B/'discopt-practical-recovery-next-20261031/minimal-correction'
for n in expected:ck(sha(P/n)==sha(original/n),'copied immutable packet '+n)
roles=[]
for label,v in receipt['reviews'].items():
 rr=P/v['receipt_path'];report=P/v['report_path'];ck(sha(rr)==v['receipt_sha256'] and sha(report)==v['report_sha256'],'final review bytes '+label)
 x=data(rr);ck((x.get('status') or x.get('vote'))=='PASS','final review PASS '+label);ck(x['subject_sha256']==seal['review_subject_sha256'],'same final math/owner subject '+label)
 ck(not x.get('required_findings',x.get('findings')) and not x.get('conditions'),'unconditional final role '+label);roles.append(x['role'])
ck(len(set(roles))==2,'two distinct scoped role identities')
old=data(D/'old-TeX-inputs.json');actual=data(D/'actual-TeX-inputs.json');ck(len(old)==45 and len(actual)==46,'TeX input counts45->46')
for n,v in old.items():
 if n=='report/engineering.tex':continue
 p=R/n;ck(len(read(p))==v['bytes'] and sha(p)==v['sha256'],'unchanged old TeX '+n)
 ck(hashlib.sha256(git('show',f['before_head']+':'+n)).hexdigest()==v['sha256'],'old immutable Git TeX '+n)
for n,v in actual.items():ck(len(read(R/n))==v['bytes'] and sha(R/n)==v['sha256'],'actual TeX binding '+n)
ck(sha(D/'actual-TeX-inputs.json')==f['actual_TeX_bindings_sha256'],'actual TeX binding record')
oldroot=read(D/'before/report/engineering.tex').decode();current=read(R/'report/engineering.tex').decode();wanted=oldroot.replace('\\usepackage{array}','\\usepackage{array}\n\\usepackage{calc}',1).replace('\\appendix','\\input{chapters/engineering/discopt-minimal-correction/body}\n\n\\appendix',1);ck(current==wanted,'root only calc plus one component input')
oldreadme=read(D/'before/README.md');newreadme=read(R/'README.md');ck(newreadme.startswith(oldreadme),'README exact old prefix')
for n,v in before['files'].items():
 ck(hashlib.sha256(git('show',f['before_head']+':'+n)).hexdigest()==v['sha256'],'before immutable Git '+n)
 if n not in ['README.md','report/engineering.tex','report/engineering.pdf']:ck(len(read(R/n))==v['bytes'] and sha(R/n)==v['sha256'],'unchanged main/control '+n)
protected=data(B/'preserved-worktree.json')['files'];ck(len(protected)==476,'476 protected original paths')
for n,h in protected.items():ck(sha(R/n)==h,'protected exact '+n)
staged={x.decode() for x in git('diff','--cached','--name-only','-z').split(b'\0') if x};ck(not(staged&set(protected)),'protected UNSTAGED in explicit R')
# Verify source AST independently using the installed document parser only, without ROOT's filter.
source=read(P/'report-component.md');ck(hashlib.sha256(source).hexdigest()==f['source_MD_sha256'],'accepted source MD binding')
p=subprocess.run(['pandoc','--from=markdown','--to=json',str(P/'report-component.md')],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,cwd=R)
(O/'independent-source-AST.json').write_bytes(p.stdout);ck(json.loads(p.stdout)==data(D/'source-AST.json'),'complete source AST independently reproduced without filter')
ast=json.loads(p.stdout);codes=[];headers=[];tables=[]
def visit(x):
 if isinstance(x,dict):
  if x.get('t')=='Code':codes.append(x['c'][1])
  elif x.get('t')=='Header':headers.append(x['c'])
  elif x.get('t')=='Table':tables.append(x['c'])
  for y in x.values():visit(y)
 elif isinstance(x,list):
  for y in x:visit(y)
visit(ast)
tex=read(R/'report/chapters/engineering/discopt-minimal-correction/body.tex').decode();ck(len(codes)==91,'91 source code spans')
# Independently decode the emitted literal path runs back to source code, including explicit dash glyphs.
pat=re.compile(r'\\path([|!+~;])([^\n]*?)\1')
runs=[];pos=0;dash='\\texttt{\\textendash{}}\\allowbreak{}'
while True:
 q=pat.search(tex,pos)
 if not q:break
 text=q.group(2);end=q.end()
 while tex.startswith(dash,end):
  nxt=pat.match(tex,end+len(dash));ck(nxt is not None,'dash followed by literal path segment')
  text+='–'+nxt.group(2);end=nxt.end()
 runs.append(text);pos=end
ck(runs==codes,'all91 literal code spans preserve exact characters and order')
ck(tex.count('\\begin{longtable}')==len(tables)==3,'three full source tables retained')
ck(len(headers)==8,'source chapter plus seven sections')
ck(len(re.findall(r'\\section\{',tex))==7 and tex.count('\\chapter{')==1,'rendered heading hierarchy retains source headings')
ck(not any(c in tex for c in ['âĂ','âĢ','Ã¢']),'no source mojibake')
ck(read(D/'code-and-publication.lua').decode().count("function Code(el)")==1,'filter read as data only')
# Current actual PDF and all old PDF pages: text and layout tools only.
for src,n in [(R/'report/engineering.pdf','actual'),(D/'before/report/engineering.pdf','before')]:
 subprocess.run(['pdftotext','-layout',str(src),str(O/(n+'-text.txt'))],cwd=R,check=True)
new=[s for s in (O/'actual-text.txt').read_text().split('\f') if s.strip()];oldpages=[s for s in (O/'before-text.txt').read_text().split('\f') if s.strip()]
ck(len(new)==120 and len(oldpages)==110,'physical PDF120 and prior110')
comp=[]
for i in range(1,111):
 if i in [2,3]:continue
 j=i if i<=45 else i+10;ck(norm(oldpages[i-1])==norm(new[j-1]),'unchanged old physical page '+str(i)+'->'+str(j));comp.append([i,j])
ck(len(comp)==108,'108 old pages compared excluding changed contents')
required=f['required_pages'];ck(required==[2,3,45,46,47,48,49,50,51,52,53,54,55,56],'all14 affected physical pages identified')
(O/'affected-text.txt').write_text('\n\n'.join(f'=== Physical page{i} ===\n{new[i-1]}' for i in required))
subprocess.run(['pdftotext','-bbox-layout',str(R/'report/engineering.pdf'),str(O/'actual-bbox.html')],cwd=R,check=True)
root=ET.parse(O/'actual-bbox.html').getroot();ns={'x':'http://www.w3.org/1999/xhtml'};pp=root.findall('.//x:page',ns);maxy=0
for i in required:
 lines=pp[i-1].findall('.//x:line',ns)
 for line in lines:
  words=line.findall('x:word',ns);t=' '.join(w.text or '' for w in words)
  if re.fullmatch(r'\d+',t.strip()):continue
  ymax=float(line.attrib['yMax']);maxy=max(maxy,ymax);ck(ymax<780,'body clears footer p'+str(i)+' '+t[:35])
  for word in words:
   ck(float(word.attrib['xMin'])>=65 and float(word.attrib['xMax'])<=530,'body within horizontal margins p'+str(i)+' '+(word.text or '')[:25])
log=read(D/'build-pass8/engineering.log').decode();ck('Overfull' not in log and 'undefined references' not in log and 'multiply defined' not in log,'final build no overflow/unresolved/duplicate labels')
ck('Foreign command \\over' in log,'inherited amsmath over warning retained')
ck(not any(c in (O/'actual-text.txt').read_text() for c in ['âĂ','âĢ','Ã¢']),'no actual PDF mojibake')
# Source-code reference spans must survive in PDF text after line wrapping.
compact=re.sub(r'\s+','',(O/'actual-text.txt').read_text())
for c in codes:
 if '–' in c:ck(re.sub(r'\s+','',c) in compact,'visible source reference '+c)
# Final frozen identities, not publication authorization.
ck(sha(R/'report/engineering.pdf')==f['PDF_sha256'],'actual PDF still frozen at close')
for n,v in f['files'].items():ck(sha(R/n)==v['sha256'],'frozen actual file at close '+n)
summary={'checks_passed':len(checks),'checks':checks,'packet_payloads':274,'source_code_spans':len(codes),'source_tables':len(tables),'source_headers':len(headers),'old_nonroot_TeX':44,'old_PDF_pages':108,'affected_pages':required,'maximum_affected_body_yMax':maxy,'source_AST_independently_reproduced':True,'literal_Code_spans_exactly_recovered':True,'solver_native_archived_execution':False,'PDF_personally_viewed':'separate page-inspection record; not supplied by this metadata reader'}
(O/'independent-checks.json').write_text(json.dumps(summary,indent=2)+'\n');(O/'input-bindings.json').write_text(json.dumps(bindings,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='checks'},indent=2))
