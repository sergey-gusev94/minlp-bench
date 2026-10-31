from pathlib import Path
import collections,csv,datetime,gzip,hashlib,io,json,math,re,subprocess,zipfile
from fractions import Fraction

B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'discopt-affine-correction-results-41205577690';I=B/'discopt-affine-correction-run-identity-20261031';D=B/'discopt-affine-results-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench');O=B/'official-data-reviews/discopt-affine-correction-41205577690-a'
checks=[];inputs={}
def read(p):
 p=Path(p);data=p.read_bytes();inputs[str(p)]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()};return data
def j(p):return json.loads(read(p))
def ck(n,v):
 checks.append({'check':n,'pass':bool(v)})
 if not v:raise AssertionError(n)
def equal(n,a,b):
 if isinstance(a,dict):ck(n+' keys',set(a)==set(b));[equal(n+'/'+k,a[k],b[k]) for k in a]
 elif isinstance(a,list):ck(n+' size',len(a)==len(b));[equal(n+'/'+str(k),x,y) for k,(x,y) in enumerate(zip(a,b))]
 elif isinstance(a,float):ck(n, isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12))
 else:ck(n,a==b)
def finite(v):
 try:x=float(v)
 except (ValueError,TypeError):return None
 return x if math.isfinite(x) else None
def tolerance(v):return 1e-6+1e-4*max(1,abs(v))
def dist(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=tolerance(b):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def comparison(b,c):
 if b is None or c is None:return int(b is None)-int(c is None)
 return 1 if c<b-tolerance(b) else -1 if c>b+tolerance(b) else 0
def classify(r,f):
 st=r.get('status');k=r['killed'];sgn=-1 if f['objsense']=='max' else 1
 if st=='error' or (st is None and not k):return 'error'
 pb,db=finite(f['primalbound']),finite(f['dualbound']);ob,bo=finite(r['objective']),finite(r['bound'])
 try:infeasible=sgn*float(f['dualbound'])==math.inf
 except (ValueError,TypeError):infeasible=False
 if (st=='infeasible' and pb is not None) or (infeasible and ob is not None):return 'wrong'
 if pb is not None and bo is not None and sgn*bo>sgn*pb+tolerance(pb):return 'wrong'
 if db is not None and ob is not None and sgn*ob<sgn*db-tolerance(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if k else 'unverified'
  if ob is None or sgn*ob>sgn*pb+tolerance(pb):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if infeasible else 'unverified'
 return 'limit'
def sgm(xs):return math.exp(sum(math.log(v+1) for v in xs)/len(xs))-1 if xs else None
def normalized(n,v):
 x=finite(v);return None if x is None else -x if refs[n]['objsense']=='max' else x
def changes(pairs):
 c=collections.Counter(comparison(b,c) for b,c in pairs if b is not None or c is not None)
 return {'better':c[1],'worse':c[-1],'same':c[0],'missing':sum(b is None and c is None for b,c in pairs)}
def quality(names):
 ob={a:{n:normalized(n,raw[n,a]['objective']) for n in names} for a in arms};bo={a:{n:normalized(n,raw[n,a]['bound']) for n in names} for a in arms};pr={n:normalized(n,refs[n]['primalbound']) for n in names};known=[n for n in names if pr[n] is not None]
 mean=lambda vs:sum(vs)/len(vs) if vs else None
 return {'instances':len(names),'with_reference':len(known),'incumbents':[sum(ob[a][n] is not None for n in names) for a in arms], 'finite_bounds':[sum(bo[a][n] is not None for n in names) for a in arms], 'final_gap':[mean([dist(ob[a][n],bo[a][n]) for n in names]) for a in arms], 'primal_gap':[mean([dist(ob[a][n],pr[n]) for n in known]) for a in arms], 'dual_gap':[mean([dist(bo[a][n],pr[n]) for n in known]) for a in arms], 'incumbent_change':changes([(ob['base'][n],ob['cand'][n]) for n in names]),'bound_change':changes([(None if bo['base'][n] is None else -bo['base'][n],None if bo['cand'][n] is None else -bo['cand'][n]) for n in names])}

seal=j(P/'SEAL.json');ck('exact seal',hashlib.sha256(read(P/'SEAL.json')).hexdigest()=='5632a2e3cba3c405b037fe3f43684699859a875b314e3da49f2ccd27efc7e584')
for n,k in [('MANIFEST.json','manifest_sha256'),('readiness.json','readiness_sha256'),('INPUT-MANIFEST.json','input_manifest_sha256'),('PAYLOAD-MANIFEST.json','payload_manifest_sha256'),('proposal/application.json','application_sha256')]:ck('control '+n,hashlib.sha256(read(P/n)).hexdigest()==seal[k])
for n,e in j(P/'MANIFEST.json')['files'].items():d=read(P/n);ck('payload '+n,len(d)==e['bytes'] and hashlib.sha256(d).hexdigest()==e['sha256'])
for n,e in j(P/'INPUT-MANIFEST.json')['files'].items():d=read(P/'inputs'/n);ck('input '+n,len(d)==e['bytes'] and hashlib.sha256(d).hexdigest()==e['sha256'])
for archive in ['benchmark-artifact.zip','workflow-logs.zip']:
 data=read(I/archive)
 with zipfile.ZipFile(io.BytesIO(data)) as z:
  ck('ZIP CRC '+archive,z.testzip() is None)
  for info in z.infolist():
   if info.is_dir():continue
   d=z.read(info)
   target=I/'artifact'/info.filename if archive.startswith('benchmark') else P/'inputs/workflow-members'/info.filename
   ck('ZIP member '+info.filename,d==read(target))
ck('GitHub artifact digest',hashlib.sha256(read(I/'benchmark-artifact.zip')).hexdigest()=='9bbdc465115b58ba6067c676b85c16ea20393ee8266269301f99cbc412cfd0e1')
run=j(I/'artifact/run.json');md=j(I/'run-metadata.json');request=j(B/'discopt-affine-correction-dispatch-20261031/dispatch-inputs.json')['inputs']
ck('exact run/source/host profile',run['solver']=='discopt' and run['set']=='full' and run['time_limit']==60 and run['workers']==24 and run['cpus'] is None and run['memory_mb']==16000 and run['shift']==1 and run['host']=='dantzig.ecn.purdue.edu')
ck('candidate/base exact',run['arms']['cand']['sha']=='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c' and run['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86')
ck('exact dispatch and completion',request['candidate']==run['arms']['cand']['sha'] and request['base']==run['arms']['base']['sha'] and not request['fresh_base'] and md['id']==41205577690 and md['status']=='completed' and md['conclusion']=='success')
ck('empty options and harness',all(run['arms'][a]['opts']=={} for a in ['base','cand']) and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and md['head_sha']==run['bench_commit'])
frozen=subprocess.check_output(['git','-C',str(H),'show',run['bench_commit']+':bench.py']);ck('frozen harness matches copied data',frozen==read(P/'inputs/harness/bench.py'))
refbytes=gzip.decompress(read(P/'inputs/cache-reference/reference/instancedata.csv.gz'));ck('exact reference derivative',refbytes==read(P/'inputs/cache-reference/reference/instancedata.derived.csv'))
refs={r['name']:r for r in csv.DictReader(io.StringIO(refbytes.decode()),delimiter=';')}
names0=[x.strip() for x in read(P/'inputs/harness/sets/full.txt').decode().splitlines() if x.strip() and not x.startswith('#')]
rawdata=read(I/'artifact/results.jsonl');lines=rawdata.splitlines(keepends=True);records=[json.loads(line) for line in lines];raw={(r['name'],r['arm']):r for r in records};arms=['base','cand'];names=sorted(names0)
ck('3218 unique full pairs',len(raw)==len(records)==3218 and len(names)==len(set(names))==1609 and set(raw)=={(n,a) for n in names for a in arms})
for r in records:ck('mandatory '+r['name']+'/'+r['arm'],set(['name','arm','cpu','wall','rc','killed','status','objective','bound','nodes'])<=r.keys())
classes={(n,a):classify(raw[n,a],refs[n]) for n in names for a in arms};finished={'solved','unverified'}
lost=[n for n in names if classes[n,'base'] in finished and classes[n,'cand'] not in finished];gained=[n for n in names if classes[n,'cand'] in finished and classes[n,'base'] not in finished];both=[n for n in names if all(classes[n,a] in finished for a in arms)]
lim=[n for n in names if all(classes[n,a]=='limit' for a in arms)];neither=[n for n in names if all(classes[n,a] not in finished for a in arms)]
sgms=[sgm([raw[n,a]['wall'] if classes[n,a] in finished else 60 for n in names]) for a in arms]
summary={'names':len(names),'wrong':[n for n in names if any(classes[n,a]=='wrong' for a in arms)],'gained':gained,'lost':lost,'classes':{c:[sum(classes[n,a]==c for n in names) for a in arms] for c in ['solved','unverified','limit','wrong','error']},'killed':[sum(bool(raw[n,a]['killed']) for n in names) for a in arms],'sgm':sgms,'limits':{k:v for k,v in quality(lim).items() if k!='finite_bounds'}}
equal('all supplied summary',summary,j(I/'artifact/summary.json'));equal('owner summary',summary,j(P/'summary-recomputed.json'))
metrics=j(P/'metrics.json');ck('no bothfinished',len(both)==metrics['both_finished']==0 and metrics['both_finished_sgm']==[None,None]);equal('all quality',quality(names),metrics['quality_all_pairs']);equal('neither quality',quality(neither),metrics['quality_neither_finished']);equal('limit quality',quality(lim),metrics['quality_both_limit'])
slow=[n for n in names if Fraction(str(raw[n,'cand']['wall']))>2*Fraction(str(raw[n,'base']['wall'])) and Fraction(str(raw[n,'cand']['wall']))-Fraction(str(raw[n,'base']['wall']))>5]
equal('slow names',slow,metrics['raw_slowdown_gt2_cost_gt5']);equal('borderline losses',[n for n in lost if raw[n,'base']['wall']>55],metrics['borderline_losses']);equal('all transitions',dict(collections.Counter(classes[n,'base']+' -> '+classes[n,'cand'] for n in names)),metrics['transitions'])
equal('raw SGM',[sgm([raw[n,a]['wall'] for n in names]) for a in arms],metrics['all_raw_sgm']);equal('raw sums',[sum(raw[n,a]['wall'] for n in names) for a in arms],metrics['raw_wall_sum']);equal('capped ratio',sgms[1]/sgms[0],metrics['sgm_ratio'])
csvrows=list(csv.DictReader(io.StringIO(read(I/'artifact/instances.csv').decode())));ck('CSV exact order',[r['instance'] for r in csvrows]==names);csvmap={r['instance']:r for r in csvrows}
normalized_rows={r['instance']:r for r in map(json.loads,read(P/'paired-normalized.jsonl').decode().splitlines())};ck('normalized fullnames',set(normalized_rows)==set(names))
binding=j(P/'raw-arm-bindings.json');ck('raw hashbinding',binding['file_sha256']==hashlib.sha256(rawdata).hexdigest());offset=0
for number,(line,r,item) in enumerate(zip(lines,records,binding['bindings']),1):
 ck('raw line binding '+str(number),item=={'line':number,'offset':offset,'bytes':len(line),'sha256':hashlib.sha256(line).hexdigest(),'name':r['name'],'arm':r['arm']});offset+=len(line)
 row=normalized_rows[r['name']];a=r['arm'];ck('normalizedline '+str(number),row[a+'_line']==number and row[a+'_line_sha256']==hashlib.sha256(line).hexdigest())
 for key,value in r.items():
  if key not in ['name','arm']:equal('normalized raw '+str(number)+'/'+key,value,row[a+'_'+key])
for n in names:
 row=csvmap[n];norm=normalized_rows[n];reference=refs[n]
 expected={'instance':n,'ref_primal':reference['primalbound'],'ref_dual':reference['dualbound']}
 for a in arms:
  r=raw[n,a];cl=classes[n,a];vals={'class':cl,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(dist(finite(r['objective']),finite(r['bound'])),6) if cl=='limit' else None}
  expected.update({a+'_'+key:'' if value is None else str(value) for key,value in vals.items()})
  ck('normalizedclass '+n+'/'+a,norm[a+'_class']==cl and norm[a+'_time_csv']==round(r['wall'],2) and norm[a+'_imputed_cap']==(cl not in finished) and norm[a+'_penalized_time']==(r['wall'] if cl in finished else 60))
  ck('normalized gaps '+n+'/'+a, norm[a+'_final_gap_all']==dist(normalized(n,r['objective']),normalized(n,r['bound'])) and norm[a+'_primal_gap']==dist(normalized(n,r['objective']),normalized(n,reference['primalbound'])) and norm[a+'_dual_gap_to_primal_reference']==dist(normalized(n,r['bound']),normalized(n,reference['primalbound'])))
 equal('CSV '+n,expected,row)
 ck('normalizedflags '+n,norm['loss']==(n in lost) and norm['gain']==(n in gained) and norm['both_finished']==(n in both) and norm['both_limit']==(n in lim) and norm['neither_finished']==(n in neither) and norm['borderline_flip']==(n in lost and raw[n,'base']['wall']>55) and norm['raw_slowdown_gt2_cost_gt5']==(n in slow))
 for field,key,sign in [('objective','incumbent_change',1),('bound','bound_change',-1)]:
  vals=[normalized(n,raw[n,a][field]) for a in arms];v=comparison(*(None if x is None else sign*x for x in vals));expected_change='missing_both' if all(x is None for x in vals) else {1:'better',-1:'worse',0:'same'}[v];ck('pairquality '+n+'/'+key,norm[key]==expected_change)
ck('CSV threshold same36',[n for n in names if Fraction(csvmap[n]['cand_time'])>2*Fraction(csvmap[n]['base_time']) and Fraction(csvmap[n]['cand_time'])-Fraction(csvmap[n]['base_time'])>5]==slow)
equal('CSV rounded SGM',[sgm([float(csvmap[n][a+'_time']) if classes[n,a] in finished else 60 for n in names]) for a in arms],metrics['csv_rounded_sgm'])
origin=gzip.decompress(read(P/'inputs/cache-reference/origin40616068911/results.jsonl.gz'));basebytes=b''.join(line for line,r in zip(lines,records) if r['arm']=='base');originbase=b''.join(line for line in origin.splitlines(keepends=True) if json.loads(line)['arm']=='base');ck('exact all ownBASE raw/order lineage',basebytes==originbase)
orun=j(P/'inputs/cache-reference/origin40616068911/run.json');ck('ownBASE notcachecopy',orun['base_reused_from'] is None and orun['arms']['base']['sha']==run['arms']['base']['sha']);ck('matching BASE profile/recipe',all(orun[k]==run[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','host','shift','results_recipe']) and orun['finished']==run['base_reused_from']['measured'])
progress=read(P/'inputs/workflow-members/bench/3_Run benchmark.txt').decode();events=re.findall(r'\[(\d+)/(\d+)\] (\S+) cand: (\S+) ([\d.]+)s',progress);ck('full workflow progress',len(events)==1609 and {x[2] for x in events}==set(names))
for index,total,n,status,wall in events:ck('progress '+index,total=='1609' and raw[n,'cand']['status']==status and f"{raw[n,'cand']['wall']:.1f}"==wall)
ck('candidate error causes genuinely omitted',all(r['rc']==0 and not r.get('error') and not r.get('traceback') for r in records if r['arm']=='cand' and r['status']=='error'))
for a in arms:
 rs=[raw[n,a] for n in names];stat=metrics['arms'][a];ck('warning count '+a,sum('warning' in r.get('output_tail','').lower() for r in rs)==stat['warning_tails']);ck('overruns '+a,sum(r['wall']>60 for r in rs)==stat['raw_wall_over_60']);equal('raw range '+a,[min(r['wall'] for r in rs),max(r['wall'] for r in rs)],stat['raw_wall_range'])
ck('candidate HiGHS/numericalwarning observations',sum('unrecognized' in raw[n,'cand'].get('output_tail','').lower() and 'threads' in raw[n,'cand'].get('output_tail','').lower() for n in names)==177 and sum('invalid value encountered in subtract' in raw[n,'cand'].get('output_tail','') for n in names)==14)
artmd=read(I/'artifact/report.md').decode();mdrows=[x for x in artmd.splitlines() if x.startswith('| ') and len(x.split('|'))==9 and x.split('|')[1].strip() in csvmap];ck('Markdown all1609 cases',len(mdrows)==1609)
for line,n in zip(mdrows,names):
 cols=[x.strip() for x in line.split('|')[1:-1]];expected=[n,classes[n,'base'],classes[n,'cand'],str(round(raw[n,'base']['wall'],2)),str(round(raw[n,'cand']['wall'],2)),str(raw[n,'base']['objective']),str(raw[n,'cand']['objective'])];ck('Markdown '+n,cols==expected)
table=read(R/'report/data/discopt-affine-correction-results-41205577690/tables/all-pairs.tex').decode();tablelines=[x for x in table.splitlines() if ' & B:' in x or ' & C:' in x];ck('3218 table arm lines',len(tablelines)==3218)
codes={'solved':'S','unverified':'U','limit':'L','error':'E','wrong':'W'};statuses={'optimal':'O','infeasible':'I','time_limit':'T','feasible':'F','error':'E',None:'N'}
fmt=lambda x:'--' if x is None or x=='' else f'{float(x):.7g}'
for idx,n in enumerate(names):
 for ai,a in enumerate(arms):
  line=tablelines[2*idx+ai];r=raw[n,a];norm=normalized_rows[n];left,*values=line.split(' & ');values[-1]=re.sub(r'\\\\.*$','',values[-1]);marker=('B:' if a=='base' else 'C:')+codes[classes[n,a]]+'/'+statuses[r['status']]+('K' if r['killed'] else '')+('!' if 'warning' in r.get('output_tail','').lower() else '')
  exp=[marker,f"{r['wall']:.2f}",fmt(r['objective']),fmt(r['bound']),fmt(round(dist(finite(r['objective']),finite(r['bound'])),6) if classes[n,a]=='limit' else None),fmt(r['nodes'])];ck('table data '+n+'/'+a,values==exp)
  if a=='base':
   text=r'\texttt{\seqsplit{'+n.replace('_',r'\_')+'}}';flags=('L' if n in lost else '')+('B' if n in metrics['borderline_losses'] else '')+('D' if n in slow else '');text+=r'\textsuperscript{'+flags+'}' if flags else '';ck('table nameflags '+n,left==text)
  else:ck('table reference '+n,left==(reference if False else refs[n]['objsense'] or 'blank')+r': $p='+fmt(refs[n]['primalbound'])+r',\ d='+fmt(refs[n]['dualbound'])+'$')
checkbinding=j(D/'actual-input-binding.json');ck('correct actualPDF',hashlib.sha256(read(R/'report/main.pdf')).hexdigest()==checkbinding['actual_report_pdf_sha256']=='422fe315dd23c3a77faf157b4de0b13e35f2cd0308193ae0d14e15f45f4e4f15')
for n,e in checkbinding['source_inputs'].items():d=read(R/n);ck('actualsource '+n,len(d)==e['bytes'] and hashlib.sha256(d).hexdigest()==e['sha256'])
for op in j(D/'composed-application.json')['operations']:ck('applied '+op['target'],hashlib.sha256(read(R/op['target'])).hexdigest()==op['actual_sha256'])
protected=j(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,h in protected.items():ck('protected '+n,hashlib.sha256(read(R/n)).hexdigest()==h and n not in staged)
pages=read(D/'actual-report.txt').decode().split('\f');coverage=j(D/'affected-pages.json');selected=coverage['physical_pages_one_based'];ck('105selected pages',len(selected)==105 and len(coverage['all_new_results_pages'])==74)
pageout=O/'page-text-r3';pageout.mkdir()
for number in selected:(pageout/f'page-{number:04d}.txt').write_text(pages[number-1])
full='\n'.join(pages[number-1] for number in coverage['all_new_results_pages']);physical=full.splitlines();linespdf=[];wraps=[]
for ix,line in enumerate(physical):
 if not re.search(r'\b[BC]:[SULEW]/[OITFEN]',line):continue
 # A p-cell may wrap the exponent at its explicit hyphen, without changing its value.
 m=re.search(r'([+-]?\d+(?:\.\d+)?e[+-])(?=\s)',line)
 if m and ix+1<len(physical):
  continuation=physical[ix+1]
  pieces=list(re.finditer(r'\b\d+\b',continuation));near=[z for z in pieces if abs(z.start()-m.start())<8]
  ck('scientific continuation unique '+str(ix),len(near)==1)
  line=line[:m.end()]+near[0].group()+line[m.end():];wraps.append({'line':ix,'coefficient':m.group(),'exponent':near[0].group()})
 linespdf.append(line)
ck('PDF all3218 arm rows',len(linespdf)==3218)

pdfpattern=re.compile(r'\b([BC]:[SULEW]/[OITFEN][K!]*)(\s+[-+\w.−–]+){5}')
for idx,(n,a) in enumerate((n,a) for n in names for a in arms):
 r=raw[n,a];found=pdfpattern.search(linespdf[idx]);ck('PDF rowparse '+str(idx),found is not None);tokens=found.group().replace('–','--').split();exp=[('B:' if a=='base' else 'C:')+codes[classes[n,a]]+'/'+statuses[r['status']]+('K' if r['killed'] else '')+('!' if 'warning' in r.get('output_tail','').lower() else ''),f"{r['wall']:.2f}",fmt(r['objective']),fmt(r['bound']),fmt(round(dist(finite(r['objective']),finite(r['bound'])),6) if classes[n,a]=='limit' else None),fmt(r['nodes'])];ck('PDF rowvalues '+n+'/'+a,tokens==exp)
for field in ['losses.jsonl','adverse-all.jsonl','quality-exceptions.jsonl']:
 rows=[json.loads(s) for s in read(P/field).decode().splitlines()];expected=lost if field.startswith('losses') else names;ck('complete adverse scope '+field,[x['instance'] for x in rows]==expected)
result={'status':'DATA_AND_ACTUAL_METADATA_CHECKS_PASS_VISUAL_PENDING','checks':checks,'check_count':len(checks),'input_count':len(inputs),'summary':summary,'metrics':{'sgm_ratio':sgms[1]/sgms[0],'raw_slowdowns':len(slow),'both_finished':len(both)},'actualPDFsha':checkbinding['actual_report_pdf_sha256'],'selected_pages':selected,'independent_recommendation':'Do not promote this candidate as baseline; retain both feature holds. Accept recorded DATA only if this complete audit and visual review pass.','new_SOURCE_or_DATA_vote_issued_yet':False,'PDF_scientific_exponent_wraps':wraps}
(O/'audit-result-r3.json').write_text(json.dumps(result,indent=2)+'\n');(O/'input-bindings-r3.json').write_text(json.dumps(inputs,indent=2)+'\n');print(json.dumps({'checks':len(checks),'inputs':len(inputs),'DATAmetadata':'PASS','visual':'PENDING'}))
