import pathlib,json,csv,re,hashlib,unicodedata,collections
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
paths=['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/data/source-history/revisions.json','report/data/source-history/baseline-events.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/topic-map.json']
records={}
for n in paths:
 p=R/n;assert p.is_file();b=p.read_bytes();records[n]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
matrix=json.loads((R/paths[0]).read_text());ledger=list(csv.DictReader((R/paths[1]).open()));hist=json.loads((R/paths[2]).read_text());events=json.loads((R/paths[3]).read_text());src=json.loads((R/paths[4]).read_text())
assert len(matrix)==85 and len(ledger)==98 and len(hist['chains'])==51 and len(events['events'])==2
s=(R/'report/tools/source_history.py').read_text()
for name,path in [('HISTORY_SHA256',paths[2]),('BASELINE_SHA256',paths[3])]:assert re.search(name+r" = '([a-f0-9]{64})'",s)[1]==records[path]['sha256']
current=(R/'report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').read_text();actual=(O/'actual-audit-layout.txt').read_text()
def norm(t):return re.sub(r'\s+','',unicodedata.normalize('NFKC',t).translate(str.maketrans({'—':'---','–':'--','“':'"','”':'"','’':"'",'‘':"'"}))).replace('`','')
def detex(t):return re.sub(r'\\([_&%#$])',r'\1',re.sub(r'\\seqsplit\{([^{}]*)\}',r'\1',t))
ns,nt=norm(detex(current)),norm(actual);headers=[];rowcounts={};headings=[]
for p in sorted((Q/'sidecars/author').glob('*.md')):
 if p.name not in ['DEVELOPMENT.md','SYMBOL-CONTRACTS.md','NATIVE-STATE-MATRIX.md','ECONOMIC-LEDGER.md','CAPTURE-CONTRACT-REFINEMENT.md','HELD-DEPENDENCIES.md','COST-LIMITS-RECOVERY.md']:continue
 lines=p.read_text().splitlines();rows=[l for l in lines if l.startswith('|')];heads=[]
 if rows:
  heads=[v.strip() for v in rows[0].strip().strip('|').split('|')];rowcounts[p.name]=len(rows)-2
  for h in heads:
   assert norm(h) in ns and norm(h) in nt,(p,h)
   headers.append({'document':p.name,'header':h,'source_count':ns.count(norm(h)),'actual_count':nt.count(norm(h))})
 headings.extend({'document':p.name,'heading':l.lstrip('# ').strip()} for l in lines if l.startswith('#'))
assert len(headers)==18 and rowcounts=={'CAPTURE-CONTRACT-REFINEMENT.md':8,'ECONOMIC-LEDGER.md':14,'HELD-DEPENDENCIES.md':12,'NATIVE-STATE-MATRIX.md':12,'SYMBOL-CONTRACTS.md':44}
print('all table headers',json.dumps(headers,indent=2));print('all original headings',json.dumps(headings,indent=2))
print('fidelity bindings', (Q/'faithful-body-bindings-v3.json').read_text())
(O/'table-headers-and-data-contracts.json').write_text(json.dumps({'counts':[85,98,51,2],'exact_inputs':records,'table_headers':headers,'ordered_record_counts':rowcounts,'all_original_headings':headings,'full_body_units':420,'headers_plus_body_units':438,'findings_JSON':'complete body; source byte exact and actual full JSON display-normalized verified separately'},indent=2)+'\n')
