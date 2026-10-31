from pathlib import Path
import csv,json,math,hashlib,subprocess,gzip,re,collections
from fractions import Fraction
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/benchmark-41010901828/report-proposal');Q=P/'reviews/b';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=P.parent/'download/bench-41010901828';C='977bc55b0fdd7d724a2b17605525b12b52a94a2b';H='255831890a6a446257916e8f9e2df039976a9456'
S=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.load(open(P/'candidate-manifest.json'));assert S(P/'candidate-manifest.json')=='6991a56c3ff7b28af95db22edaaed00de79f753f0a850f52e783d6612a82e0a5'
assert S(P/'standalone.pdf')=='11ff48d9f4cad6bebbfaa99fbb0cd79a78c815b7d039d65f3857b77ae568306b'
for s,d in manifest['files'].items():assert S(P/s)==d['sha256'] and (P/s).stat().st_size==d['bytes'],s
raw=[json.loads(s) for s in (D/'results.jsonl').read_text().splitlines()];records={(r['name'],r['arm']):r for r in raw};rows=list(csv.DictReader((D/'instances.csv').open()));csvr={r['instance']:r for r in rows};names=sorted(csvr)
assert len(records)==len(raw)==3218 and len(rows)==len(csvr)==1609
refs={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
full=[s for s in (P/'inputs/git'/H/'sets/full.txt').read_text().splitlines() if s and not s.startswith('#')];assert sorted(full)==names
leads=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/raw-source-leads.txt').read_text().splitlines();assert len(leads)==len(set(leads))==41
finite=lambda x: x is not None and math.isfinite(float(x)) if x not in ('','NA','nan') else False
def val(x):
 try:v=float(x)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def tolerance(x):return .000001+.0001*max(1.,abs(x))
def classify(n,a):
 x=records[n,a];f=refs[n];st=x.get('status');k=x.get('killed');sg=-1 if f['objsense']=='max' else 1
 if st=='error' or st is None and not k:return 'error'
 p,d=val(f['primalbound']),val(f['dualbound']);o,b=val(x.get('objective')),val(x.get('bound'))
 try:inf=sg*float(f['dualbound'])==float('inf')
 except (ValueError,TypeError):inf=False
 if st=='infeasible' and p is not None or inf and o is not None:return 'wrong'
 if b is not None and p is not None and sg*(b-p)>tolerance(p):return 'wrong'
 if o is not None and d is not None and sg*(o-d)<-tolerance(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or sg*(o-p)>tolerance(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def gap(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tolerance(y):return 0.
 if x*y<0:return 1.
 return abs(x-y)/max(abs(x),abs(y))
def compare(x,y):
 if x is None:return 0 if y is None else 1
 if y is None:return -1
 if y<x-tolerance(x):return 1
 if y>x+tolerance(x):return -1
 return 0
classes={key:classify(*key) for key in records}
for n in names:
 for a in ('base','cand'):
  r=records[n,a];c=classes[n,a];assert c==csvr[n][a+'_class'];assert r['cpu'] is None
  for k,rk in [('objective','objective'),('bound','bound'),('nodes','nodes'),('status','status')]:assert csvr[n][a+'_'+k]==('' if r[rk] is None else str(r[rk])),(n,a,k)
  assert csvr[n][a+'_time']==str(round(r['wall'],2))
  assert csvr[n][a+'_gap']==(str(round(gap(val(r['objective']),val(r['bound'])),6)) if c=='limit' else '')
 for k,rk in [('ref_primal','primalbound'),('ref_dual','dualbound')]:assert csvr[n][k]==refs[n][rk]
finished=lambda n,a:classes[n,a] in ('solved','unverified')
sgm=lambda xs:math.exp(sum(math.log(1+t) for t in xs)/len(xs))-1
metrics={}
for ns,cohort in [(names,'full'),(leads,'leads')]:
 common=[n for n in ns if finished(n,'base') and finished(n,'cand')]
 v={'n':len(ns),'classes':{k:[sum(classes[n,a]==k for n in ns) for a in ['base','cand']] for k in ['solved','unverified','limit','wrong','error']},'common':len(common)}
 for mode in ['raw','csv']:
  t=lambda n,a:records[n,a]['wall'] if mode=='raw' else float(csvr[n][a+'_time'])
  allmean=[sgm([t(n,a) if finished(n,a) else 60 for n in ns]) for a in ['base','cand']];cm=[sgm([t(n,a) for n in common]) for a in ['base','cand']]
  v[mode]={'sgm':allmean,'ratio':allmean[1]/allmean[0],'common_sgm':cm,'common_ratio':cm[1]/cm[0]}
 metrics[cohort]=v
lost=[n for n in names if finished(n,'base') and not finished(n,'cand')];gained=[n for n in names if finished(n,'cand') and not finished(n,'base')];borderline=[n for n in lost+gained if any(finished(n,a) and records[n,a]['wall']>55 for a in ['base','cand'])]
slows={};delta5={};pred=[]
for mode in ['raw','csv']:
 lows=[];deltas=[]
 for n in names:
  b,c=[records[n,a]['wall'] if mode=='raw' else Fraction(csvr[n][a+'_time']) for a in ['base','cand']]
  if c>2*b and c-b>5:lows.append(n)
  if c-b>5:deltas.append(n)
 slows[mode]=lows;delta5[mode]=deltas
quality=[]
for n in names:
 if not all(classes[n,a]=='limit' for a in ['base','cand']):continue
 sg=-1 if refs[n]['objsense']=='max' else 1
 o=[val(records[n,a]['objective']) for a in ['base','cand']];b=[val(records[n,a]['bound']) for a in ['base','cand']];p=val(refs[n]['primalbound'])
 ori=lambda x:None if x is None else sg*x
 ic=compare(*map(ori,o));bc=compare(*[None if x is None else -sg*x for x in b]);gs={'final':[gap(o[i],b[i]) for i in [0,1]],'primal':[gap(x,p) for x in o] if p is not None else None,'dual':[gap(x,p) for x in b] if p is not None else None}
 quality.append({'name':n,'incumbent_change':ic,'bound_change':bc,'material':ic<0 or bc<0,'gap_increases':[k for k,v in gs.items() if v is not None and v[1]>v[0]],'gaps':gs,'incumbent_both_missing':all(x is None for x in o),'bound_both_missing':all(x is None for x in b),'incumbent_lost':o[0] is not None and o[1] is None,'incumbent_gained':o[0] is None and o[1] is not None,'bound_lost':b[0] is not None and b[1] is None,'bound_gained':b[0] is None and b[1] is not None})
qmetrics={}
for qs,label in [(quality,'full'),([x for x in quality if x['name'] in leads],'leads')]:
 m={x['name'] for x in qs if x['material']};d={x['name'] for x in qs if x['gap_increases']}
 qmetrics[label]={'n':len(qs),'material':sorted(m),'gap_increase':sorted(d),'material_only':sorted(m-d),'gap_only':sorted(d-m),'intersection':len(m&d),'gap_increase_counts':{k:sum(k in x['gap_increases'] for x in qs) for k in ['final','primal','dual']},'incumbent_change':dict(collections.Counter('missing' if x['incumbent_both_missing'] else {1:'better',0:'same',-1:'worse'}[x['incumbent_change']] for x in qs)),'bound_change':dict(collections.Counter('missing' if x['bound_both_missing'] else {1:'better',0:'same',-1:'worse'}[x['bound_change']] for x in qs)),**{k:[x['name'] for x in qs if x[k]] for k in ['incumbent_lost','incumbent_gained','bound_lost','bound_gained']},'mean_gaps':{k:[sum(x['gaps'][k][i] for x in qs if x['gaps'][k] is not None)/sum(x['gaps'][k] is not None for x in qs) for i in [0,1]] for k in ['final','primal','dual']}}
cost={}
for a in ['base','cand']:
 xs=[records[n,a] for n in names];cost[a]={'killed':[x['name'] for x in xs if x['killed']],'rc':dict(collections.Counter(x['rc'] for x in xs)),'null_status':sum(x['status'] is None for x in xs)}
 for k in ['wall','load_time','solver_time']:
  vs=[val(x.get(k)) for x in xs if val(x.get(k)) is not None];cost[a][k]={'n':len(vs),'sum':sum(vs),'max':max(vs),'over60':sum(t>60 for t in vs),'over120':sum(t>120 for t in vs)}
 residual=[x['wall']-x['solver_time']-x['load_time'] for x in xs if all(val(x.get(k)) is not None for k in ['load_time','solver_time'])];cost[a]['residual']={'n':len(residual),'sum':sum(residual),'negative':sum(x<0 for x in residual)}
results={'metrics':metrics,'lost':lost,'gained':gained,'borderline':borderline,'strict_slowdowns':slows,'wall_add5':delta5,'quality':qmetrics,'cost':cost,'record_class_counts':dict(collections.Counter(classes.values()))}
(Q/'independent-calculations.json').write_text(json.dumps(results,indent=2)+'\n')
# Compare author tables only after independent calculations are stored.
a=json.load(open(P/'derived/analysis.json'));pq=json.load(open(P/'derived/paired-limits.json'));pqm={x['name']:x for x in pq}
for label in ['full','leads']:
 for mode in ['raw','csv']:
  ours=metrics[label][mode];theirs=a[label+'_'+mode]
  for k in ['sgm','ratio','common_sgm','common_ratio']:assert ours[k]==theirs[k],(label,mode,k)
for x in quality:
 p=pqm[x['name']]
 for k in ['incumbent_change','bound_change','gaps','incumbent_both_missing','bound_both_missing','incumbent_lost','incumbent_gained','bound_lost','bound_gained']:assert x[k]==p[k],(x['name'],k)
 assert x['material']==p['material_adverse'];assert x['gap_increases']==p['exact_gap_increase']
assert lost==a['full_raw']['lost'] and gained==a['full_raw']['gained']
assert [x['name'] for x in json.load(open(P/'derived/adverse-paired-limits.json'))]==qmetrics['full']['material']
assert sorted(x['name'] for x in json.load(open(P/'derived/wall-increases-over5.json')))==delta5['raw']
assert len(json.load(open(P/'derived/overruns.json')))==sum(any(records[n,a]['wall']>60 or val(records[n,a].get('solver_time')) is not None and records[n,a]['solver_time']>60 for a in ['base','cand']) for n in names)
# Exact actual cached BASE identity, raw bytes and cells.
origin=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
base_lines=lambda f:[s for s in f.read_bytes().splitlines(keepends=True) if json.loads(s)['arm']=='base']
assert base_lines(D/'results.jsonl')==base_lines(origin/'results.jsonl');oc={x['instance']:x for x in csv.DictReader((origin/'instances.csv').open())}
assert all(csvr[n][k]==oc[n][k] for n in names for k in csvr[n] if k.startswith(('base_','ref_')))
# Original artifacts and all copy/reference dispositions.
inv=json.load(open(P/'copy-omission-inventory.json'))
for x in inv['files']:
 if x['action']=='omit':continue
 b=(P/x['path']).read_bytes() if x['action']=='copy' else subprocess.check_output(['git','-C',str(R),'show',x['commit']+':'+x['path']])
 assert hashlib.sha256(b).hexdigest()==x['stored_sha256'];b=gzip.decompress(b) if x['encoding']=='gzip' else b
 assert hashlib.sha256(b).hexdigest()==x['sha256'] and len(b)==x['bytes']
# Literal include graph and precise sole-main replacement, without applying or running frozen checker.
ops=json.load(open(P/'root-apply-manifest.json'))['operations'];bydest={x['destination']:P/x['source'] for x in ops}
mainpre=(P/'main-preimage.tex').read_text();mainpost=(P/'main-proposed.tex').read_text();assert mainpost==mainpre.replace('\\appendix','\\include{chapters/pending-book-r2}\n\n\\appendix')
assert [x['destination'] for x in ops if x['operation']=='replace']==['report/main.tex']
assert all(x['destination']=='report/chapters/pending-book-r2.tex' or x['destination'].startswith('report/data/pending-book-r2/') for x in ops if x['operation']=='add')
visited=[];labels=[]
def walk(s,stack=()):
 assert s not in stack,s
 p=bydest.get(s,R/s);txt=p.read_text();visited.append(s);txt='\n'.join(re.split(r'(?<!\\)%',l)[0] for l in txt.splitlines());labels.extend(re.findall(r'\\label\{([^}]+)\}',txt))
 for n in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',txt):walk('report/'+n+('' if Path(n).suffix else '.tex'),stack+(s,))
walk('report/main.tex');assert len(labels)==len(set(labels)),[x for x,c in collections.Counter(labels).items() if c>1]
book=json.load(open(P/'concurrent-context.json'))['old_book_six_layers_unchanged']
for s,h in book.items():assert S(R/s)==h and s not in bydest
assert not (R/'report/data/source-history/revisions.json').exists();assert b'HISTORY_SHA256 = None' in (R/'report/tools/source_history.py').read_bytes()
text=(P/'standalone.txt').read_text();assert len(text.split('\f'))-1==45
for n in lost:assert n in text
for n in qmetrics['full']['material']:assert n in (P/'tables/adverse.tex').read_text()
for n in qmetrics['full']['gap_only']+qmetrics['full']['material_only']:assert n in (P/'tables/threshold-differences.tex').read_text()
checks={'core_files_verified':len(manifest['files']),'input_dispositions_verified':len(inv['files']),'raw_records':len(raw),'csv_rows':len(rows),'raw_csv_classes_cells_exact':True,'metrics_and_all1000qualities_exact':True,'all296adverse_and_all87criterion_difference_names_present':True,'all61wall_add5_present':True,'complete_overrun_inventory':True,'cached_BASE_serialized_lines_and_cells_exact':True,'virtual_include_graph_nodes':len(visited),'virtual_labels_unique':len(labels),'sole_main_insertion_exact':True,'no_six_layer_registry_ledger_history_write_operation':True,'standalone_pages':45}
(Q/'checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2));print('key ratios',metrics['full']['csv']['ratio'],metrics['leads']['csv']['ratio']);print('losses',lost,'borderline',borderline);print('quality',len(qmetrics['full']['material']),len(qmetrics['full']['gap_increase']),qmetrics['full']['intersection'])
