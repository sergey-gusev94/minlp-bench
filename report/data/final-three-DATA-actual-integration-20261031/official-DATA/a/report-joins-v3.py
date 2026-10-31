from pathlib import Path
import json,csv,re,collections,hashlib
O=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/scip-allocation-correction-41167673425';T=R/'report/chapters/evidence/scip-correction-41167673425'
def load(p):return json.loads(p.read_text())
def save(n,v):
 with (O/n).open('x') as f:json.dump(v,f,indent=2);f.write('\n')
checks=[]
def ck(n,b,d=None):checks.append({'name':n,'pass':bool(b),'detail':d if not b else None})
rows=list(csv.DictReader((P/'41167673425/instances.csv').open()));lines=(T/'all-pairs.tex').read_text().splitlines();primary=[];supp={};current=None
for line in lines:
 if line.startswith(r'\texttt{\seqsplit{'):
  cells=line.split(' & ');current=re.match(r'\\texttt\{\\seqsplit\{(.*?)\}\}',cells[0])[1].replace(r'\_','_');primary.append(current);row=next(r for r in rows if r['instance']==current)
  vals=[v.strip() for v in cells[1:]];vals[-1]=re.split(r'\\\\',vals[-1])[0].strip();keys=[a+'_'+k for a in ('base','cand') for k in ('class','time','gap','nodes')]
  ck('all eight primary fields '+current,vals==[row[k] or '--' for k in keys],{'actual':vals,'expected':[row[k] or '--' for k in keys]})
 elif line.startswith(r'\multicolumn{9}{@{}p{15.7cm}@{}}{'):
  supp.setdefault(current,[]).append(line.split('}{',2)[2].rsplit('}',1)[0])
ck('complete primary displayed population',primary==[r['instance'] for r in rows] and len(primary)==1609)
q=load(O/'quality-all800.json');qby={v['name']:v for v in q};ck('all800 displayed supplemental rows',set(supp)==set(qby) and all(len(v)==2 for v in supp.values()))
def fmt(v):return '--' if v is None else format(v,'.9g')
for v in q:
 n=v['name'];row=next(r for r in rows if r['instance']==n);b=v['original']['base'];c=v['original']['cand'];g=v['gaps'];ic=v['incumbent_change'];bc=v['bound_change'];ictext='same' if ic=='missing' else ic;bctext='same' if bc=='missing' else bc
 expected1=f"sense {v['sense']}, reference {row['ref_primal'] or '--'}; B: incumbent {fmt(b['objective'])}, bound {fmt(b['bound'])}; C: incumbent {fmt(c['objective'])}, bound {fmt(c['bound'])}"
 expected2=f"B: reference primal gap {fmt(g['base']['primal'])}, dual gap {fmt(g['base']['dual'])}; C: reference primal gap {fmt(g['cand']['primal'])}, dual gap {fmt(g['cand']['dual'])}; C incumbent {ictext}, bound {bctext}"
 if ic=='missing':expected2+=' (both incumbents missing)'
 if bc=='missing':expected2+=' (both bounds missing)'
 plain=re.sub(r'\\texttt\{\\seqsplit\{(.*?)\}\}',r'\1',supp[n][0])
 scalar_match=re.fullmatch(r'sense (min|max|), reference (.*?); B: incumbent (.*?), bound (.*?); C: incumbent (.*?), bound (.*?)',plain)
 scalar_ok=bool(scalar_match) and scalar_match[1]==v['sense'] and scalar_match[2]==row['ref_primal']
 if scalar_match:
  for token,value in zip(scalar_match.groups()[2:],[b['objective'],b['bound'],c['objective'],c['bound']]):
   scalar_ok=scalar_ok and (token==fmt(value) or value is not None and float(token)==value)
 ck('complete supplemental scalar and gap fields '+n,scalar_ok and supp[n][1]==expected2,{'actual':supp[n],'expected_scalar_values':[b,c],'expected_gap':expected2})
# Validate every literal diagnostic frame, each raw line index and tail-line number.
raw=[json.loads(l) for l in (P/'41167673425/results.jsonl').read_text().splitlines()];frames=re.findall(r'\\paragraph\{Diagnostic frame\} \\texttt\{\\seqsplit\{(.*?)\}\} / (base|cand)\. Raw JSONL line (\d+)\.\n\\begin\{Verbatim\}[^\n]*\n(.*?)\\end\{Verbatim\}',(T/'warnings.tex').read_text(),re.S);displayed=[]
for name,a,ln,body in frames:
 name=name.replace(r'\_','_');r=raw[int(ln)-1];ck('diagnostic raw identity '+name+':'+a,r['name']==name and r['arm']==a)
 for line in body.splitlines():
  m=re.fullmatch(r'tail (\d+): (.*)',line);ck('diagnostic literal '+name+':'+a+':'+m[1],r['output_tail'].splitlines()[int(m[1])-1]==m[2]);displayed.append((name,a,int(ln),int(m[1]),m[2]))
expected=[(t['name'],t['arm'],t['raw_line'],l['tail_line'],l['text']) for t in load(O/'tails-and-diagnostics.json') for l in t['diagnostics']]
ck('21 complete diagnostic frames and78 literal lines',len(frames)==21 and len(displayed)==78 and set(displayed)==set(expected))
# Raw and rounded independent complete boundaries/rankings; no capped-clock substitution.
pairs=load(O/'pairs.json');finished={p['name'] for p in pairs if p['base_class'] in ['solved','unverified'] and p['cand_class'] in ['solved','unverified']};extended=[]
for p in pairs:
 d={'name':p['name'],'finished_both':p['name'] in finished}
 for clock in ['raw','csv']:
  b=p['base_wall'] if clock=='raw' else p['base_csv_wall'];c=p['cand_wall'] if clock=='raw' else p['cand_csv_wall'];r=(c+1)/(b+1)
  d[clock]={'base':b,'cand':c,'delta':c-b,'shifted_ratio':r,'unshifted_ratio':c/b if b else None,'margins':{'base55':b-55,'cand55':c-55,'shifted0.9':r-.9,'shifted1.1':r-1.1,'over2x_seconds':c-2*b,'over5s':c-b-5},'above2x':c>2*b,'above5s':c-b>5,'both_boundaries':c>2*b and c-b>5}
 extended.append(d)
rankings={};boundary_counts={}
for clock in ['raw','csv']:
 for cohort in ['all','finished']:
  vs=[d for d in extended if cohort=='all' or d['finished_both']];prefix=cohort+'_'+clock
  rankings[prefix]=sorted(vs,key=lambda d:d[clock]['shifted_ratio']);boundary_counts[prefix]={k:[d['name'] for d in vs if (d[clock][k] if k in ['above2x','above5s','both_boundaries'] else max(d[clock]['base'],d[clock]['cand'])>55 if k=='after55' else d[clock]['shifted_ratio']<.9 if k=='below0.9' else d[clock]['shifted_ratio']>1.1)] for k in ['above2x','above5s','both_boundaries','after55','below0.9','above1.1']}
# Read all chapter prose as one retained subject, without claiming a new visual review.
chap=R/'report/chapters/scip-correction-results-41167673425.tex';readpaths=[chap,T/'intake-account.tex',T/'exceptions.tex',T/'warnings.tex',R/'report/chapters/evidence/shared-core-correction-progress-20261031.tex',R/'report/chapters/evidence/root-adoption-context-20261031.tex',R/'report/README.md',R/'report/chapters/development-status.tex'];source_read={str(p):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in readpaths}
metrics=load(O/'metrics.json');body=chap.read_text();account=(T/'intake-account.tex').read_text()
for label,key in [('full raw (1609)','full_raw'),('full csv (1609)','full_csv'),('finished raw (798)','finished_raw'),('finished csv (798)','finished_csv')]:
 line=next(l for l in body.splitlines() if l.startswith(label+' & '));vals=re.findall(r'\\seqsplit\{([\d.]+)\}',line);ck('chapter timing table '+key,vals==[format(metrics['timing'][key][k],'.12g') for k in ('base','cand','ratio')],[vals,metrics['timing'][key]])
# Store all adverse and favorable identities with scalars and margins, including every bound loss.
adverse={k:{cl:[v for v in q if v[k]==cl] for cl in ['better','worse','same','missing']} for k in ['incumbent_change','bound_change']}
# Means are descriptive single-run outcomes, not replicated estimates of speed or mechanism.
summary={'checks':len(checks),'failures':[c for c in checks if not c['pass']],'primary_rows':len(primary),'quality_rows':len(supp),'diagnostic_frames':len(frames),'diagnostic_lines':len(displayed),'boundary_counts':{k:{kk:len(vv) for kk,vv in v.items()} for k,v in boundary_counts.items()},'personally_read_sources':source_read,'new_personal_visual_scope':0,'reused_visual_scope':'sealed affected presentation approval:164pages including entire94page chapter'}
for name,value in [('report-joins-checks.json',checks),('report-joins-result.json',summary),('all-clock-margins.json',extended),('all-clock-rankings.json',rankings),('all-clock-boundary-identities.json',boundary_counts),('quality-identities-all.json',adverse)]:save('v3-'+name,value)
print(json.dumps(summary,indent=2))
