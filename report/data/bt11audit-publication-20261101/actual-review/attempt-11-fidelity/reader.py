import pathlib,json,re,unicodedata,hashlib,html
O=pathlib.Path.cwd();P=O.parent;Q=P.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');s=(R/'report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').read_text()
text=(O/'actual-audit-layout.txt').read_text();pages=text.split('\f'); text='\n'.join(re.sub(r'\n\s*\d+\s*\Z','',p) for p in pages)
def norm(v):
 v=unicodedata.normalize('NFKC',v);v=v.translate(str.maketrans({'—':'---','–':'--','“':'"','”':'"','’':"'",'‘':"'",'↪':''}));return re.sub(r'\s+','',v).replace('`','')
def detex(v):
 v=re.sub(r'\\seqsplit\{([^{}]*)\}',r'\1',v);v=re.sub(r'\\([_&%#$])',r'\1',v);return v
results=[]; unitmap=[]
for doc in json.loads((Q/'faithful-body-bindings-v3.json').read_text())['documents']:
 name=doc['original'];raw=(Q/'sidecars/author'/name).read_text(); units=[];headers=None
 if name=='Findings.json':
  js=s.split('\\begin{Verbatim}',1)[1].split('\n',1)[1].split('\\end{Verbatim}',1)[0];assert js.rstrip()==raw.rstrip();nt=norm(text);assert norm(raw) in nt; units=[raw]
 else:
  paras=[]
  for line in raw.splitlines()+['']:
   if line.startswith('#'): continue
   if line.startswith('|'):
    if paras: units.append(' '.join(paras));paras=[]
    cells=[c.strip() for c in line.strip().strip('|').split('|')]
    if all(re.fullmatch(r':?-+:?',c) for c in cells):continue
    if headers is None: headers=cells;continue
    units.extend(cells)
   elif not line.strip():
    if paras:units.append(' '.join(paras));paras=[]
   else:paras.append(re.sub(r'^\s*[-*]\s+','',line))
  # Body original prose has Markdown inline code delimiters, not semantic removals.
  posS=posT=0;missing=[]
  ns=norm(detex(s));nt=norm(text)
  for i,u in enumerate(units):
   n=norm(u);a=ns.find(n,posS);b=nt.find(n,posT)
   unitmap.append({'document':name,'unit':i+1,'chars':len(u),'sha256':hashlib.sha256(u.encode()).hexdigest(),'source_offset':a,'pdf_text_offset':b})
   if a<0 or b<0:missing.append({'unit':i+1,'source':a,'pdf':b,'text':u[:140]})
   if a>=0:posS=a+len(n)
   if b>=0:posT=b+len(n)
  results.append({'name':name,'units':len(units),'missing':missing,'original_sha256':hashlib.sha256(raw.encode()).hexdigest()})
  continue
 results.append({'name':name,'complete_json_source_and_actual_pdf_equal_after_only_display_whitespace':True})
(O/'fidelity-units.json').write_text(json.dumps(unitmap,indent=2)+'\n');(O/'fidelity-results.json').write_text(json.dumps(results,indent=2)+'\n'); print(json.dumps(results,indent=2))
