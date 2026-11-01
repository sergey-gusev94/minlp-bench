import pathlib,json,re,unicodedata,hashlib
O=pathlib.Path.cwd();P=O.parent;Q=P.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');s=(R/'report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').read_text();text=(O/'actual-audit-layout.txt').read_text();text='\n'.join(re.sub(r'\n\s*\d+\s*\Z','',p) for p in text.split('\f'));text=re.sub(r'(?m)^\s*,→\s*','',text)
def norm(v):return re.sub(r'\s+','',unicodedata.normalize('NFKC',v).translate(str.maketrans({'—':'---','–':'--','“':'"','”':'"','’':"'",'‘':"'"}))).replace('`','')
def detex(v):return re.sub(r'\\([_&%#$])',r'\1',re.sub(r'\\seqsplit\{([^{}]*)\}',r'\1',v))
results=[];unitmap=[]
for doc in json.loads((Q/'faithful-body-bindings-v3.json').read_text())['documents']:
 name=doc['original'];raw=(Q/'sidecars/author'/name).read_text();units=[];headers=None
 if name=='Findings.json':
  js=s.split('\\begin{Verbatim}',1)[1].split('\n',1)[1].split('\\end{Verbatim}',1)[0];results.append({'name':name,'source_byte_exact_body':js.rstrip()==raw.rstrip(),'complete_actual_json_equal_after_display_whitespace':norm(raw) in norm(text)});continue
 paras=[]
 for line in raw.splitlines()+['']:
  if line.startswith('#'):continue
  if line.startswith('|'):
   if paras:units.append(' '.join(paras));paras=[]
   cells=[c.strip() for c in line.strip().strip('|').split('|')]
   if all(re.fullmatch(r':?-+:?',c) for c in cells):continue
   if headers is None:headers=cells;continue
   units.extend(cells)
  elif not line.strip():
   if paras:units.append(' '.join(paras));paras=[]
  else:paras.append(re.sub(r'^\s*[-*]\s+','',line))
 posS=posT=0;missing=[];ns=norm(detex(s));nt=norm(text)
 for i,u in enumerate(units):
  n=norm(u);a=ns.find(n,posS);b=nt.find(n,posT);unitmap.append({'document':name,'unit':i+1,'text':u,'source_offset':a,'pdf_text_offset':b})
  if a<0 or b<0:missing.append({'unit':i+1,'source':a,'pdf':b,'text':u[:140]})
  if a>=0:posS=a+len(n)
  if b>=0:posT=b+len(n)
 results.append({'name':name,'units':len(units),'missing':missing,'sha256':hashlib.sha256(raw.encode()).hexdigest()})
(O/'fidelity-units-13.json').write_text(json.dumps(unitmap,indent=2)+'\n');(O/'fidelity-results-13.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
