#!/usr/bin/env python3
"""Prepare unaccepted IM02 report bytes. Offline arithmetic and Git reads only."""
import ast, collections, csv, gzip, hashlib, io, json, math, pathlib, subprocess
ROOT=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871')
OUT=ROOT/'report-proposal'
PUB=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT='5ca39689ac25abbb248b7b733194f320cbf56f95'
DATA='report/data/discopt-onehot-transport-floor/41036228871'
PREP_SHA='c9489878ede6d6e2230556ecf49bccf0150de10f56a163fceacd87258e0768e8'
OWNER='report/chapters/onehot-transport-monge.tex'
LEAF='report/results/discopt-im02-41036228871.tex'
ART=ROOT/'download/bench-41036228871'
def sha(b): return hashlib.sha256(b).hexdigest()
def readj(p): return json.loads(p.read_bytes())
def write(rel,b):
 p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b.encode() if isinstance(b,str) else b);return p

def jwrite(rel,v): return write(rel,json.dumps(v,indent=2,sort_keys=True)+'\n')
def gitbytes(repo,commit,path):return subprocess.check_output(['git','show',commit+':'+path],cwd=repo)
def ref(repo,commit,path):
 b=gitbytes(repo,commit,path)
 return {'repository':str(repo),'repository_url':subprocess.check_output(['git','config','--get','remote.origin.url'],cwd=repo,text=True).strip(),'commit':commit,'path':path,'git_blob':subprocess.check_output(['git','rev-parse',commit+':'+path],cwd=repo,text=True).strip(),'sha256':sha(b),'bytes':len(b)}
def csvread(p,**kw):return list(csv.DictReader(io.StringIO(p.read_text()),**kw))
def csvsave(rel,rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows);return write(rel,s.getvalue())
def prop(rel,b):return write('proposed/'+rel,b)
def pdata(rel,b):return prop(DATA+'/'+rel,b)
prepbytes=(ROOT/'preparation/preparation-manifest.json').read_bytes();assert sha(prepbytes)==PREP_SHA
prep=json.loads(prepbytes);assert len(prep['files'])==109
for x in prep['files']:
 b=pathlib.Path(x['path']).read_bytes();assert sha(b)==x['sha256'] and len(b)==x['bytes'],x['relative_path']
receipt=readj(ROOT/'preparation/receipt.json')
for n,v in receipt['original_five'].items():
 b=(ART/n).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes'];pdata(n,b)
assert sha(gitbytes(PUB,COMMIT,'report/data/growth-cutoff-r2-integration/root-integration.json'))=='52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741'
assert sha(gitbytes(PUB,COMMIT,'report/data/growth-cutoff-r2-integration/publication-inputs.json'))=='048699948a8835688d7bf43a03afb4fad3cc37299697a38255b11ff5ec027d5a'
assert sha(gitbytes(PUB,COMMIT,'report/main.pdf'))=='6699a9d44cbc333aa184ebf4031d51420ec325d883062ed56c6c08b4b4e60a68'
# Existing complete preservation manifests are immutable history, not new votes.
pilotpath='report/data/discopt-im02-local-pilot/copy-omission-manifest.json'
theorypath='report/data/path-seven-evidence/copy-omission-manifest.json'
pilot=json.loads(gitbytes(PUB,COMMIT,pilotpath));theory=json.loads(gitbytes(PUB,COMMIT,theorypath))
oldrows=[('pilot',i,x) for i,x in enumerate(pilot['files'])]+[('theory',i,x) for i,x in enumerate(theory['files']) if '/theory/onehot-transport-monge/' in x.get('source','')]
# Each retained source payload gets its current immutable publication locator.
deps=[];known={};refs={}
def addref(repo,commit,path):
 k=(str(repo),commit,path)
 if k not in refs:refs[k]=ref(repo,commit,path)
 return refs[k]
for kind,i,x in oldrows:
 d={'group':kind,'original_manifest_index':i,'original_entry':x}
 if x['action']=='omit':
  d.update(action='omit',reason=x.get('reason','Original compiled-artifact omission; original manifest retained.'))
 elif 'destination' in x:
  rr=addref(PUB,COMMIT,x['destination']);enc='gzip' if x.get('encoding','').endswith('gzip') or x['destination'].endswith('.gz') else 'identity'
  b=gitbytes(PUB,COMMIT,x['destination']);decoded=gzip.decompress(b) if enc=='gzip' else b
  assert sha(decoded)==x['source_sha256'],(kind,i,x['source'])
  d.update(action='immutable-git-reference',reference=rr,encoding=enc)
  known.setdefault(x['source_sha256'],(rr,enc))
 elif x['action']=='reference':
  repo=x['reference_repository'];commit=x['reference_commit'];path=x['reference_path']
  if pathlib.Path(repo)==PUB:
   # Prefer unchanged current published objects to mutable local paths or old snapshots.
   if sha(gitbytes(PUB,COMMIT,path))==x['source_sha256']:commit=COMMIT
  rr=addref(repo,commit,path);assert rr['sha256']==x['source_sha256']
  d.update(action='immutable-git-reference',reference=rr,encoding='identity');known.setdefault(x['source_sha256'],(rr,'identity'))
 else:raise AssertionError(x)
 deps.append(d)
# Bound chapter, proof, local pilot, source-history, published gates and protected history.
for p in [OWNER,'report/chapters/evidence/onehot-transport-monge.tex','report/chapters/evidence/discopt-im02-integer-floor.tex',pilotpath,theorypath,'PROTOCOL.md','report/main.tex','report/main.pdf','report/decisions.csv','report/chapters/features.tex','report/data/measured-topic-extension/tranche.json','report/data/growth-cutoff-r2-integration/root-integration.json','report/data/growth-cutoff-r2-integration/publication-inputs.json','report/data/im06-bt12-theory/inputs/protected-worktree.json.gz']:
 addref(PUB,COMMIT,p)
# All 109 sealed preparation files are explicitly copied, compressed or referenced.
transports=[]
for x in prep['files']:
 rel=x['relative_path'];b=pathlib.Path(x['path']).read_bytes();d=dict(x)
 if rel.startswith('analysis/calculator/'):
  dest=DATA+'/calculator/'+rel.removeprefix('analysis/calculator/');prop(dest,b);d.update(action='copy',destination=dest,encoding='identity')
 elif rel.startswith('analysis/') and rel.endswith('.csv'):
  dest=DATA+'/tables/'+pathlib.Path(rel).name;prop(dest,b);d.update(action='copy',destination=dest,encoding='identity')
 elif x['sha256'] in known:
  rr,enc=known[x['sha256']];d.update(action='immutable-git-reference',reference=rr,encoding=enc)
 elif any(x['sha256']==v['sha256'] for v in receipt['original_five'].values()):
  n=next(n for n,v in receipt['original_five'].items() if x['sha256']==v['sha256']);d.update(action='reference-proposed-canonical',destination=DATA+'/'+n,encoding='identity')
 else:
  enc='gzip' if len(b)>80000 else 'identity';dest=DATA+'/packet/'+rel+('.gz' if enc=='gzip' else '');encoded=gzip.compress(b,mtime=0) if enc=='gzip' else b
  prop(dest,encoded);d.update(action='gzip' if enc=='gzip' else 'copy',destination=dest,encoding=enc,payload_sha256=sha(encoded),payload_bytes=len(encoded))
 transports.append(d)
for rel in ['preparation/preparation-manifest.json','preparation/receipt.json']:
 b=(ROOT/rel).read_bytes();dest=DATA+'/packet/'+rel;prop(dest,b)
 transports.append({'relative_path':rel,'source':str(ROOT/rel),'sha256':sha(b),'bytes':len(b),'action':'copy','destination':dest,'encoding':'identity','role':'seal excluded from original 109 self inventory'})
# Verify captured harness and feature source against their exact immutable Git objects.
measured_source_refs=[]
for f in prep['files']:
 rel=f['relative_path']
 hp='intake/harness/255831890a6a446257916e8f9e2df039976a9456/'
 fp='intake/solver-source/90d0dd45e64262ca1977cc7a8eaf3004b34b5200/'
 if rel.startswith(hp):rr=addref('/home/sgusev/repo/minlp-bench','255831890a6a446257916e8f9e2df039976a9456',rel[len(hp):])
 elif rel.startswith(fp):rr=addref('/home/sgusev/repo/discopt-dev','90d0dd45e64262ca1977cc7a8eaf3004b34b5200',rel[len(fp):])
 else:continue
 assert rr['sha256']==f['sha256'];measured_source_refs.append(rr)
calc_blob='0cfc89fb02c43cf3e1cce9de8c8267222bd5ab43'
calc_bytes=subprocess.check_output(['git','cat-file','blob',calc_blob],cwd='/home/sgusev/repo/minlp-bench')
assert sha(calc_bytes)=='cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c'
pdata('provenance/measured-source-references.json',json.dumps({'source_objects':measured_source_refs,'supported_calculator':{'repository':'/home/sgusev/repo/minlp-bench','git_blob':calc_blob,'sha256':sha(calc_bytes),'bytes':len(calc_bytes),'not_part_of_measured_harness':True}},indent=2,sort_keys=True)+'\n')
pdata('provenance/published-dependencies.json.gz',gzip.compress((json.dumps({'schema':1,'published_commit':COMMIT,'source_groups':{'pilot':415,'theory':417},'entries':deps,'references':list(refs.values()),'limits':['Prior compiled-file omissions remain explicit in immutable original manifests.','Native extension is hash-bound facility reuse; no independent wheel or server runtime closure.','Scientific originals and accepted history are never rewritten.']},indent=2,sort_keys=True)+'\n').encode(),mtime=0))
pdata('provenance/copy-omission-manifest.json',json.dumps({'schema':1,'scope':'Every one of 109 sealed preparation payloads, both seals and all five canonical originals; historical dependencies in published-dependencies.json.gz.','preparation_manifest_sha256':PREP_SHA,'sealed_preparation_count':109,'files':transports,'original_five':receipt['original_five'],'omissions':[],'reconstruction':'Resolve immutable Git reference bytes, decompress gzip entries, and restore original relative paths. Scripts retain captured original absolute paths; no relocated native execution is promised.','status':'UNACCEPTED_REPORT_PROPOSAL_ONLY'},indent=2,sort_keys=True)+'\n')
# Independently reclassify/calculate using only exact frozen pure harness functions.
hroot=ROOT/'intake/harness/255831890a6a446257916e8f9e2df039976a9456'
text=(hroot/'bench.py').read_text();tree=ast.parse(text);ns={'math':math,'ATOL':1e-6,'RTOL':1e-4}
for node in tree.body:
 if isinstance(node,ast.FunctionDef) and node.name in {'fnum','tol','classify','gap','compare','sgm'}:exec(compile(ast.Module(body=[node],type_ignores=[]),'<frozen-harness-pure-functions>','exec'),ns)
reference={r['name']:r for r in csvread(ROOT/'intake/reference/instancedata.csv',delimiter=';')}
rows=csvread(ART/'instances.csv');by={r['instance']:r for r in rows};rawlines=(ART/'results.jsonl').read_bytes().splitlines(keepends=True);rawrecords=[json.loads(x) for x in rawlines];raw={(x['name'],x['arm']):x for x in rawrecords}
names=sorted(by);assert len(names)==len(set(names))==1609 and len(raw)==len(rawrecords)==3218
expected=[x.strip() for x in (hroot/'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')];assert set(expected)==set(names)
affected=(ROOT/'intake/source-packet/affected.txt').read_text().splitlines();assert len(set(affected))==103
mismatches=[];details=[];precision=[]
for n in names:
 row=by[n];rr=reference.get(n,{})
 detail=dict(row,objsense=rr.get('objsense',''),reference_primal_original=rr.get('primalbound',''),reference_dual_original=rr.get('dualbound',''),prospective103=n in affected)
 for a in ['base','cand']:
  r=raw[n,a];cl=ns['classify'](r,rr);assert cl==row[a+'_class'],(n,a)
  for k in ['status','objective','bound','nodes']:
   actual=row[a+'_'+k];wanted='' if r.get(k) is None else str(r[k]);assert actual==wanted,(n,a,k,actual,wanted)
  assert row[a+'_time']==str(round(r['wall'],2)),(n,a)
  gap=round(ns['gap'](ns['fnum'](r.get('objective')),ns['fnum'](r.get('bound'))),6) if cl=='limit' else None
  assert row[a+'_gap']==('' if gap is None else str(gap))
  for k in ['wall','load_time','solver_time','killed','rc','cpu','milp_concurrent_cross','discopt_version','output_tail']:
   detail[a+'_'+k+'_raw']=r.get(k,'')
  detail[a+'_gap_unrounded_calculated']=ns['gap'](ns['fnum'](r.get('objective')),ns['fnum'](r.get('bound'))) if cl=='limit' else ''
  precision.append({'instance':n,'arm':a,'wall_raw':repr(r['wall']),'wall_csv':row[a+'_time'],'csv_minus_raw':float(row[a+'_time'])-r['wall'],'gap_unrounded':detail[a+'_gap_unrounded_calculated'],'gap_csv':row[a+'_gap'],'class':cl})
 details.append(detail)
csvsave('proposed/'+DATA+'/tables/full1609-exact-observations.csv',details)
csvsave('proposed/'+DATA+'/tables/raw-csv-precision.csv',precision)
# Every quality row is retained, and its directional labels independently checked.
quality=csvread(ROOT/'analysis/paired-limit-quality-all.csv');directional=csvread(ROOT/'analysis/paired-limit-quality-directional.csv')
label={1:'better',0:'same',-1:'worse'}
for q in quality:
 n=q['instance'];assert by[n]['base_class']==by[n]['cand_class']=='limit'
 s=-1 if reference[n].get('objsense')=='max' else 1
 def norm(v):
  x=ns['fnum'](v);return None if x is None else s*x
 ob,oc=norm(q['base_objective']),norm(q['cand_objective']);bb,bc=norm(q['base_bound']),norm(q['cand_bound'])
 ci='missing' if ob is None and oc is None else label[ns['compare'](ob,oc)]
 cd='missing' if bb is None and bc is None else label[ns['compare'](None if bb is None else -bb,None if bc is None else -bc)]
 assert(ci,cd)==(q['incumbent_change'],q['bound_change']),n
assert len(quality)==1000 and len(directional)==239
assert {q['instance'] for q in directional}=={q['instance'] for q in quality if q['incumbent_change'] in ['better','worse'] or q['bound_change'] in ['better','worse']}
def sgm(vals):return math.expm1(sum(math.log1p(x) for x in vals)/len(vals))
metrics={}
for view,nn in [('full1609',names),('prospective103',affected)]:
 mm={}
 for precisionview in ['csv','raw']:
  def tm(n,a):return float(by[n][a+'_time']) if precisionview=='csv' else raw[n,a]['wall']
  finished=lambda n,a:by[n][a+'_class'] in ['solved','unverified']
  both=[n for n in nn if finished(n,'base') and finished(n,'cand')]
  agg={a:sgm([tm(n,a) if finished(n,a) else 60 for n in nn]) for a in ['base','cand']}
  common={a:sgm([tm(n,a) for n in both]) for a in ['base','cand']}
  mm[precisionview]={'instances':len(nn),'finish':{a:sum(finished(n,a) for n in nn) for a in ['base','cand']},'sgm':agg,'ratio':agg['cand']/agg['base'],'common_n':len(both),'common_sgm':common,'common_ratio':common['cand']/common['base']}
  prior=readj(ROOT/'analysis/independent-metrics.json')[view][precisionview]
  assert math.isclose(mm[precisionview]['ratio'],prior['all_sgm_ratio'],rel_tol=1e-14)
  assert math.isclose(mm[precisionview]['common_ratio'],prior['both_finished_sgm_ratio'],rel_tol=1e-14)
 metrics[view]=mm
origbase=[x for x in (ROOT/'intake/origin40616068911/results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(x)['arm']=='base']
currentbase=[x for x in rawlines if json.loads(x)['arm']=='base'];assert origbase==currentbase
costs=csvread(ROOT/'analysis/uncapped-wall-increases-over5s.csv');assert len(costs)==20
assert not [n for n in names if raw[n,'cand']['wall']>2*raw[n,'base']['wall'] and raw[n,'cand']['wall']-raw[n,'base']['wall']>5]
for n in names:
 assert not(float(by[n]['cand_time'])>2*float(by[n]['base_time']) and float(by[n]['cand_time'])-float(by[n]['base_time'])>5)
sparse=[{'instance':r['name'],'arm':r['arm'],'status':r.get('status'),'rc':r.get('rc'),'killed':r.get('killed'),'wall':r['wall'],'missing_worker_fields':[k for k in ['discopt_version','load_time','solver_time','milp_concurrent_cross'] if k not in r]} for r in rawrecords if any(k not in r for k in ['discopt_version','load_time','solver_time','milp_concurrent_cross'])]
assert len(sparse)==6
finite=ns['fnum']
denoms={'all_names':1609,'raw_pairs':1609,'raw_records':3218,'paired_limits':1000,'reference_primal_finite_paired_limits':sum(finite(reference[q['instance']].get('primalbound')) is not None for q in quality),'reference_dual_finite_paired_limits':sum(finite(reference[q['instance']].get('dualbound')) is not None for q in quality),'directional_union':239,'any_adverse_directional_rows':sum(q['incumbent_change']=='worse' or q['bound_change']=='worse' for q in quality),'sparse_worker_records':6,'crossover_zero_observed':sum(r.get('milp_concurrent_cross')=='0' for r in rawrecords),'raw_cpu_null':sum(r.get('cpu') is None for r in rawrecords),'raw_uncapped_increases_over5':20}
for a in ['base','cand']:
 ar=[raw[n,a] for n in names];denoms[a]={'reference_primal_finite_full':sum(finite(reference[n].get('primalbound')) is not None for n in names),'wall_over60_all_classes':sum(r['wall']>60 for r in ar),'finished_wall_over60':[n for n in names if by[n][a+'_class'] in ['solved','unverified'] and raw[n,a]['wall']>60],'rc_counts':dict(collections.Counter(str(r.get('rc')) for r in ar)),'status_counts':dict(collections.Counter(str(r.get('status')) for r in ar)),'missing_load_time':sum('load_time' not in r for r in ar),'missing_solver_time':sum('solver_time' not in r for r in ar),'killed':sum(bool(r.get('killed')) for r in ar)}
pdata('tables/sparse-worker-records.json',json.dumps(sparse,indent=2)+'\n')
pdata('tables/denominators.json',json.dumps(denoms,indent=2,sort_keys=True)+'\n')
# Exact retained value tables use string cells from originals; no new numeric rounding.
def esc(v):return str(v).replace('\\','\\textbackslash{}').replace('&','\\&').replace('%','\\%').replace('_','\\_').replace('#','\\#').replace('$','\\$').replace('{','\\{').replace('}','\\}')
def val(v):
 if v is None or v=='':return '--'
 return '\\seqsplit{'+esc(v)+'}'
def name(v):return '\\path{'+v+'}'
def table(rel,caption,label,columns,header,body,font='\\scriptsize'):
 s='\\begingroup'+font+'\n\\setlength{\\tabcolsep}{2pt}\n\\setlength{\\LTleft}{0pt}\\setlength{\\LTright}{0pt}\n\\begin{longtable}{@{}'+columns.replace('p{',r'>{\raggedright\arraybackslash}p{')+'@{}}\n\\caption{'+caption+'}\\label{'+label+'}\\\\\n\\toprule\n'+header+' \\\\\n\\midrule\n\\endfirsthead\n\\toprule\n'+header+' \\\\\n\\midrule\\endhead\n\\bottomrule\\endfoot\n'+'\n'.join(' & '.join(r)+(' \\\\*' if len(r)>1 and r[1]=='base' else ' \\\\') for r in body)+'\n\\end{longtable}\n\\endgroup\n'
 pdata('tables/'+rel,s)
# Full exact references, objective sense, incumbents and bounds supplement calculator classes/times/gaps/nodes.
body=[]
for n in names:
 r=by[n];rr=reference[n]
 for a in ['base','cand']:
  body.append([name(n) if a=='base' else '',a,esc(rr.get('objsense','')),val(r['ref_primal']),val(r['ref_dual']),val(r[a+'_objective']),val(r[a+'_bound'])])
table('full1609-exact-values.tex','All 1609 names: exact original CSV reference, incumbent and bound cells. B/C values are not rounded again; missing is --. Classes, times, final gaps and nodes are in the preceding full table.','tab:im02-full-exact-values','p{.22\\textwidth}p{.05\\textwidth}p{.04\\textwidth}p{.14\\textwidth}p{.14\\textwidth}p{.17\\textwidth}p{.17\\textwidth}','Instance & Arm & Sense & Ref. primal & Ref. dual & Incumbent & Bound',body,'\\fontsize{6.5}{8}\\selectfont')
body=[]
for q in directional:
 n=q['instance'];r=by[n]
 for a in ['base','cand']:
  body.append([name(n) if a=='base' else '',a,q['objsense'],q['incumbent_change'] if a=='base' else '',q['bound_change'] if a=='base' else '',val(q[a+'_objective']),val(q[a+'_bound']),val(q[a+'_gap'])])
table('paired-limit-directional-exact.tex','Every one of the 239 paired-limit names with any tolerance-directional incumbent or bound change. Change labels apply to CAND relative to BASE, in the original objective sense; both favorable and adverse rows are included. Exact original value cells; CSV gaps retain six-decimal rounding.','tab:im02-directional-239','p{.24\\textwidth}p{.05\\textwidth}p{.045\\textwidth}p{.07\\textwidth}p{.07\\textwidth}p{.18\\textwidth}p{.18\\textwidth}p{.09\\textwidth}','Instance & Arm & Sense & Inc. & Bound & Incumbent & Bound value & Gap',body,'\\fontsize{7}{8.5}\\selectfont')
leads=csvread(ROOT/'analysis/all-source-leadcases.csv');assert len(leads)==36
body=[]
for r in leads:
 n=r['instance']
 for a in ['base','cand']:
  body.append([name(n) if a=='base' else '',a,esc(r[a+'_class'])+'/'+esc(r[a+'_status']),val(r[a+'_time']),val(r[a+'_gap']),val(r[a+'_nodes']),val(r[a+'_objective']),val(r[a+'_bound'])])
table('source-leads-36.tex','All 35 old static source leads plus the separately retained crossdock 15x8 work-cap refusal: context only, not an additional activation cohort. Exact original CSV cells. Original objective senses and references are in the full exact-value table.','tab:im02-static-context36','p{.19\\textwidth}p{.045\\textwidth}p{.13\\textwidth}p{.055\\textwidth}p{.075\\textwidth}p{.055\\textwidth}p{.18\\textwidth}p{.18\\textwidth}','Instance & Arm & Class/status & Wall & Gap & Nodes & Incumbent & Bound',body,'\\fontsize{7}{8.5}\\selectfont')
body=[]
for c in costs:
 n=c['instance'];b=raw[n,'base'];c=raw[n,'cand']
 body.append([name(n),val(repr(b['wall'])),val(repr(c['wall'])),val(repr(c['wall']-b['wall'])),val(b.get('load_time')),val(c.get('load_time')),val(b.get('solver_time')),val(c.get('solver_time'))])
table('uncapped-wall-over5.tex','All 20 raw uncapped wall increases above five seconds, with available load and solver timers. These are descriptive costs, not a replacement protocol threshold.','tab:im02-wall-cost20','p{.23\\textwidth}p{.10\\textwidth}p{.10\\textwidth}p{.10\\textwidth}p{.10\\textwidth}p{.10\\textwidth}p{.10\\textwidth}p{.10\\textwidth}','Instance & Wall B & Wall C & Added s & Load B & Load C & Solver B & Solver C',body,'\\fontsize{7}{8.5}\\selectfont')
risks=readj(ROOT/'analysis/process-risks.json');body=[]
for z in risks:
 for a in ['base','cand']:
  r=z[a+'_raw'];body.append([name(z['instance']) if a=='base' else '',a,esc(r.get('status') or '--'),val(repr(r['wall'])),str(r['rc']),str(r['killed']),val(r.get('load_time')),val(r.get('solver_time'))])
table('process-risks.tex','Every name with a watchdog kill or nonzero process return: exact raw tuples. All remain limit class. Missing worker timers are --.','tab:im02-process-risk5','p{.23\\textwidth}p{.05\\textwidth}p{.10\\textwidth}p{.16\\textwidth}p{.04\\textwidth}p{.065\\textwidth}p{.14\\textwidth}p{.14\\textwidth}','Instance & Arm & Status & Wall seconds & RC & Killed & Load & Solver',body,'\\fontsize{7}{8.5}\\selectfont')
# The leaf is the complete proposed results section, not a new theory/implementation chapter.
leaf=r'''\subsection{Status, run identity and scope}
\label{sec:im02-results-41036228871}
\textbf{Unaccepted observation; official DATA reviews and ROOT performance judgment are NOT STARTED.}
Run \href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/41036228871}{41036228871}
completed successfully. The frozen preparation reports no new finish, two
borderline finish losses, slower aggregate times and mixed quality changes.
This section records the complete observation for review. It makes no measured
admission, accepted recommendation, significant-speed claim, merge, default,
tag, baseline, ledger or measured-count change. The computed protocol default
and the later official decision are separate below.

The measured candidate is \path{90d0dd45e64262ca1977cc7a8eaf3004b34b5200},
Discopt PR 27, versus frozen \path{8740242d1688072bd9b444cc106a5b2370ccad86}.
The only candidate option is \texttt{DISCOPT\_ONEHOT\_TRANSPORT\_FLOOR=1};
BASE options are empty. The branch default remains OFF. The run is exactly
full1609, 60 seconds, 24 workers, automatic CPU placement, shift 1 second,
on \path{dantzig.ecn.purdue.edu}, measured harness
\path{255831890a6a446257916e8f9e2df039976a9456} and recorded recipe
\path{ef1da1dff85c}. All raw CPU fields are null. The recorded 16000 MB
memory setting participates in the cache key, but this Discopt launcher
applies no process memory cap. No RSS or memory-use finding follows.
The candidate build path ends in
\path{90d0dd45e64262ca1977cc7a8eaf3004b34b5200-179b1dd7ed97}.
The ordinary worker calls \texttt{Model.solve(time\_limit=...,threads=1)},
clears ambient solver options and sets crossover to zero; deterministic mode
is not enabled.

Only CAND is newly solved. BASE was reused from 40616068911, with no fresh
BASE and a null current BASE build field. All 1609 BASE raw original lines,
in their original sequence, and every complete BASE object equal that origin.
Their joined SHA256 is
\path{e7573d9c05b4234063be427533faaf571373a110834f2e935c956a7979ac3f31}.
All 11263 BASE CSV fields, 3218 reference fields and 1609 names also match;
the origin's four canonical report files match its downloaded files.
Source, options, harness, recipe, host, memory, workers, placement, time and
shift agree, and the naive origin finish equals the reuse descriptor.
The origin's unrelated count-frontier candidate supplies no IM02 arm or
noise observation. Remote cache files were not read.

The workflow completed at \texttt{2026-10-30T10:36:47Z} (UTC).
Run metadata records start \texttt{2026-10-30T05:49:50.812828}, finish
\texttt{2026-10-30T06:36:43.600264}, and reused BASE measured
\texttt{2026-10-28T00:26:20.770985}. These three values come from naive
host-local \texttt{datetime.now()}; they are neither relabeled UTC nor
invented individual arm boundaries.

\paragraph{Inputs and classification.}
Five unchanged originals, including the raw \path{results.jsonl}, are retained
at \path{data/discopt-onehot-transport-floor/41036228871/}.
There are 3218 unique raw name/arm records, exactly 1609 per arm, and exactly
the pinned 1609 unique CSV names: no duplicate, missing or excluded pair.
All 25744 CSV reference/class/status/time/objective/bound/gap/node fields
reconcile. The frozen harness report function reproduced
\path{summary.json}, \path{instances.csv} and \path{report.md} byte for byte
in preparation. The report calculator is separately frozen as Git blob
\path{0cfc89fb02c43cf3e1cce9de8c8267222bd5ab43}, SHA256
\path{cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c};
it is not represented as part of the measured harness. This proposal
independently rechecked the frozen inputs, pure classification rules,
BASE line identity, metrics, directional labels and denominators, without
running a native solver, test, build or experiment.

Classification uses the original objective sense and authenticated reference
CSV SHA256 \path{0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283}.
The check tolerance is $10^{-6}+10^{-4}\max(1,|v|)$ against the reference
value being tested. In minimization, an infeasibility claim against a known
feasible point, a bound above the known primal, an incumbent below the known
dual, or a claimed optimum worse than the known primal is wrong, subject
to that tolerance; maximization reverses signs. A killed record never
finishes. An absent status is error only when it was not killed. A finished
uncheckable result is unverified. There are zero wrong and zero error classes
in either arm. \path{ball_mk4_15} is infeasible/unverified in both arms
because no finite reference primal is available. These finite observations
do not establish global solver correctness or eliminate unobserved defects.

\subsection{Full set and unchanged prospective declaration}
The 103-name prospective declaration is the earlier all-discrete affine-header
census, SHA256 \path{653dce6edc86c4910d53e2aa105224f426bf9e96d5edbf0ae3722645101bff91}.
It remains unchanged. Native admission is narrower and sees transformed
models. The 103 are prospective candidates, not observed activations and not
a proved complete activation census. The full1609 view keeps all side effects
and any unexpected activations. The separate 36 old static-source/refusal
rows below are context only; they do not create another affected cohort.

Finished means solved or unverified. The protocol's primary time view is
CSV rounded to 0.01 seconds. With shift one second,
$\operatorname{SGM}(t)=\exp(n^{-1}\sum_i\log(1+t_i))-1$.
Unfinished classes receive 60 seconds, while finished results retain their
actual time, including finishes after 60 seconds. Common-finished means use
only the same names finished by both arms. Missing common-finished target
statistics have no denominator; no one-case aggregate speed claim is made.

\begin{center}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{lrr}
\toprule
Metric (BASE $\to$ CAND) & Full1609 & Prospective103\\
\midrule
Solved & $608\to606$ & $45\to45$\\
Unverified & $1\to1$ & $0\to0$\\
Limit & $1000\to1002$ & $58\to58$\\
Wrong / error (each arm) & $0/0$ & $0/0$\\
Finished & $609\to607$ & $45\to45$\\
Candidate-only / BASE-only finishes & $0/2$ & $0/0$\\
CSV SGM seconds & $21.998782874\to22.443671309$ & $17.742327239\to18.166028522$\\
CSV all-instance ratio & 1.020223320 & 1.023880818\\
Common-finished names & 607 & 45\\
CSV common-finished ratio & 1.066827321 & 1.069462004\\
\bottomrule
\end{tabular}\end{center}

The raw unrounded full SGM is $21.998417416\to22.437312629$ seconds,
ratio 1.019951218; its common-finished ratio is 1.065918042.
Prospective raw ratios are 1.023547307 (all 103) and 1.068476255 (45 common
finishes). CSV and raw precision views have the same classes and finish
names. BASE \path{camcns} (63.70 seconds) and \path{squfl020-150}
(67.31), and CAND \path{camcns} (65.61) and \path{squfl040-080} (62.21)
are the only finished records beyond 60 seconds. Their full times are
retained, while every unfinished record receives exactly 60 seconds for
SGM. All-class raw wall exceeds 60 seconds on 970 BASE and 974 CAND
records. The full reference has 1560 finite primals; paired-limit reference
primals number 958 and finite reference duals number 949. The dual-gap
mean still uses the 958 reference primals, not the 949 duals.
Their SGM differences arise from the retained original wall precision;
they are not competing classifications. Every raw/CSV precision pair and the
complete exact observation join are retained in the tables directory.

Historical self-comparison 40441271447 uses the same solver baseline but
48 workers pinned to CPUs 0--47, recipe \path{c83b22f43a69} and harness
\path{172fd5139b7ad508a3a459cbb5027ff51644623a}. It is approved historical
context only, supplied through explicit \texttt{--historical-noise-reference}.
Full CSV ratios are 1.000258475 (all) and 1.000813817 (common); prospective103
ratios are 1.000080755 and 1.000219632. It does not measure variability under
24 automatic workers or between the reused BASE and this CAND. The
recipe-defining source difference is a worker comment; build, toolchain and
constraints blobs are unchanged. Missing remote conda lock package lines
prevent complete remote recipe or wheel reproduction. Actual BASE identity
comes from 40616068911, not this historical self-comparison.

\subsection{Every loss and uncapped process cost}
There are no candidate-only finishes and two BASE-only finishes, both outside
103. Each BASE finish exceeds 55 seconds, so both are borderline flips under
the protocol, not clear losses. Both are retained as unresolved losses.
Neither is explained away as noise or attributed to the feature.
\begin{itemize}
\item \path{cvxnonsep_psig20}: solved/optimal $\to$ limit/feasible,
CSV wall $59.69\to60.51$ seconds, incumbent
$93.81138766483132$ unchanged, bound $93.80286726923613\to$ missing,
nodes $4795\to3840$.
\item \path{squfl020-150}: solved/optimal $\to$ limit/feasible,
CSV wall $67.31\to70.41$ seconds, incumbent $557.848649973387$ unchanged,
bound $557.8486499791696\to556.6237360411287$, nodes $13\to13$.
\end{itemize}
Both ordinary return codes are zero. Time-limited nondeterministic search,
BASE reuse and absent per-instance activation/work logs leave their causes
unknown. No source bug, nonactivation or harmless-noise conclusion follows.

There are zero slowdowns satisfying both strict protocol tests
$T_C>2T_B$ and $T_C-T_B>5$ seconds, over every class, in exact-decimal CSV
and raw unrounded wall. Nevertheless, all 20 raw uncapped wall increases
above five seconds are printed below. The largest are
\path{ghg_3veh} $63.798731\to83.487703$ (+19.688972 seconds),
\path{powerflow0118r} $98.649617\to108.717311$ (+10.067694),
\path{emfl050_3_3} $71.710644\to80.630043$ (+8.919398), and
\path{autocorr_bern55-14} $83.476039\to91.952122$ (+8.476084).
Raw process cost is not hidden by the SGM's unfinished penalty. Complete
uncapped wall/load/solver pairs for all 1609 names remain in CSV.
\input{data/discopt-onehot-transport-floor/41036228871/tables/uncapped-wall-over5}

\subsection{All paired-limit quality and adverse cases}
There are 1000 names limited in both arms, with 958 finite reference primals.
Full final-gap means use all 1000; primal and dual distances to reference
use the same 958 finite reference primals, including the specified missing
penalty. These are distances to known reference primals, not proofs of
optimality and not only the cases with finite solver values.

For two finite values the comparison tolerance is
$10^{-6}+10^{-4}\max(1,|\mathrm{BASE}|)$. Lower incumbents and higher bounds
are better in minimization; maximization reverses those directions. A missing
value is worse than any finite value; both missing is its own category. No
additional materiality cutoff is introduced. ``Same'' can include unequal
numbers inside tolerance. Of the 1000, 212 have at least one adverse directional change.
All 1000 rows remain in the exact CSV inventory;
all 239 names with either directional change are printed, including every
favorable and adverse row. The 239 is a union, not an adverse-only count.

\begin{center}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{lrr}
\toprule
Paired-limit metric & Full1609 & Prospective103\\
\midrule
Names & 1000 & 58\\
Incumbent better / worse / same / both missing & 6 / 37 / 523 / 434 & 0 / 2 / 36 / 20\\
Bound better / worse / same / both missing & 23 / 182 / 536 / 259 & 2 / 14 / 9 / 33\\
\bottomrule
\end{tabular}\end{center}

Full incumbent availability falls $564\to560$. The raw mean final gap is
$0.818636319\to0.819947084$, mean primal gap to reference
$0.463626682\to0.467710315$ and mean dual gap
$0.701075651\to0.702420403$. The harness gap is zero inside tolerance;
otherwise it is $|a-b|/\max(|a|,|b|)$, except missing values or opposite
signs give one. CSV gaps are rounded to six decimals. This gap rule is
objective-sense independent; directional quality uses the original sense.

The prospective103 has 17 directional rows. Its only better bounds are the
two crossdocks; it has no better incumbent, two worse incumbents and fourteen
worse bounds. \path{graphpart_clique-60} worsens incumbent $3990\to12350$,
bound $49.499999999847965\to24.999999999906517$, nodes $57\to44$.
\path{qap} loses its finite incumbent 399796, has no bound in either arm,
and nodes $3\to0$. Weaker directional bounds also remain on
\path{cardqp_iqp}, both color instances, Chimera, several graph partitions
and \path{toroidal3g7_6666}. The full table retains every one of these
and every other quality change; unknown causes and lack of causal
activation evidence apply to positive changes as well.
\input{data/discopt-onehot-transport-floor/41036228871/tables/paired-limit-directional-exact}

\subsection{Single target and old source-lead context}
\path{crossdock_15x7} is the one authenticated local native activation target,
not a server activation census. Both server arms remain limited with incumbent
14861. The numerical bound changes
$13019.91907183856\to13091.999999986907$, CSV final gap
$0.123887\to0.119036$, nodes $13\to9$, raw wall
$60.640678766\to60.701383452$ seconds. The measured numerical difference is
about 72.080928, distinct from the earlier local fractional-to-integer floor
difference of 100. The exact integer floor 13092 is a lower bound only:
there is no attainment certificate and it is not asserted to be the original
optimum. Both artifact reference primal and dual are 14409. The current
incumbent 14861 is not that reference. There is no completed-solve speedup
on this target. The bound is numerically consistent with the locally
delivered floor; a matching bound does not authenticate server row delivery
or its causal contribution. The measured source has no persistent production
activation marker, and metadata does not survive into the public result.
\input{data/discopt-onehot-transport-floor/41036228871/calculator/target-crossdock-15x7/affected}

\path{crossdock_15x8} remains limited without an incumbent, with bound
$13503.999999986114\to13643.999999986356$, nodes $4\to7$, raw wall
$90.386231126\to93.497736078$. Its old raw-checker work-cap refusal
remains a refusal. This numerical bound does not establish native source
admission or activation. \path{color_lab3_3x0} keeps incumbent 79.944,
weakens bound $7.965499999990846\to7.844499998409941$, changes nodes
$377\to344$ and CSV gap $0.900362\to0.901875$. Its line-metric nonmatch
and expensive alternate formulation remain adverse history.

All 35 original static source leads plus the refused second crossdock
appear below. Their exact class/status/time/gap/nodes/incumbent/bound values
remain visible for both arms; senses and references are in the full exact
value table. This inventory preserves prior leads and refusals. It supplies
no post-outcome activation cohort or additional aggregate speed estimate.
\input{data/discopt-onehot-transport-floor/41036228871/tables/source-leads-36}

\subsection{Watchdog, returns and missing timers}
Four records per arm are watchdog-killed, across five distinct names. Equal
counts hide a swap: BASE-only \path{autocorr_bern30-30} kill becomes a
feasible limited CAND, while \path{parabol_p} is newly killed in CAND.
Both water-contamination cases and \path{acopf_caseactivsg70k_qcqp} are
killed in both arms. All nonzero returns are $-9$ on those killed records;
all other process returns are zero. Acopf keeps \texttt{time\_limit},
zero nodes and no objective/bound despite its killed return. These records
are limit class under the measured contract, not finished or reclassified
wrong/error. The hard watchdog is $1.5\cdot60+30=120$ seconds; scheduling
and cleanup can extend reported wall beyond it.
\input{data/discopt-onehot-transport-floor/41036228871/tables/process-risks}

Six sparse fallback records lack worker-emitted version/load/solver/crossover
fields: BASE \path{autocorr_bern30-30}, CAND \path{parabol_p}, and both
arms of \path{watercontamination0202} and \path{watercontamination0303}.
When no worker \path{result.json} exists, the launcher creates a sparse
fallback. Missing worker times are not zero and are not imputed.
All 3212 observed crossover fields are zero. Exact raw records, available
warning tails, sparse-field inventory and complete denominator cases are
retained. Tails mention large/infinite declared bounds; the BASE
autocorrelation tail also records dense-LP refusal and ordinary fallback.
None establishes the cause of a kill. Standard artifacts contain neither
per-instance server solver output nor a persistent IM02 marker.

\subsection{Source limits, possible cost and protocol default}
The sealed local packet has 207 hash-verified payloads, two whole-final-source
PASS reviews and 36 recorded passing tests. Preparation additionally checks
93 ready descriptors, all five changed source files and 140 unchanged
Rust/build Git blobs. These source votes are not official DATA votes.
Local qualification uses exact Python feature source with the unchanged
frozen-baseline native extension SHA256
\path{8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224}.
It is authenticated facility reuse, not an independently reproduced wheel,
remote build or runtime closure. The complete source, native delivery,
controls, failures, corrections, reviews, target source and reference history
remain at unchanged immutable Git references in the preservation manifest.

The delivered extra row has 2793 nonzeros and adds no columns. Single local
observations charge source capture 0.014549 seconds, post-capture floor
0.015363, ordinary producer 0.934945 and full recognition/publication
0.083467 seconds. The long local target adds LP pivots
$10067\to10896$ and LP time $8.117\to8.870$ seconds. Both 120-second
probes overrun and remain excluded from native OFF authority. These facts
support row, acquisition and LP costs as hypotheses for limited benefit;
they do not identify a server timing cause or provide server speed estimates.
Nondeterministic search and unknown causes remain possible.

The inherited deterministic duration/absolute-deadline defect and retracted
600-second nonbinding claim stay separate. Eight final native OFF observations
use their documented $10^9$ local budget and actual-clock horizon proof.
This feature does not repair the frozen baseline. The standard measured
route is nondeterministic, so the local erratum does not by itself explain
the normal-mode server losses, bounds, overhead or kills.

The numerical protocol default is \textbf{OFF}: there is no new finish,
aggregate CSV ratio 1.020223320 exceeds 1.01, and neither the full nor the
prospective ratio meets 0.98. Ignoring the two borderline flips as clear
losses cannot make either time test pass. The unresolved losses also prevent
an ON determination under the loss rule. Zero recorded wrong/error classes
is only the observed finite correctness check, not final global correctness
certification. This arithmetic default is not an official outcome, an OFF
merge instruction, a not-merged judgment or a tuning recommendation.
Two fresh independent official DATA reviews (including gpt-6.1-sol) and
ROOT's later performance judgment remain NOT STARTED.

The already reviewed scalar max/min consumer argument in this owning chapter
remains prospective theory. No new production variant is proposed here.
Any later lower-cost consumer needs separate source, objective mapping,
queue/pruning/stopping, fallback, certificate-lifetime and cost qualification,
whole-source reviews and a separately authorized source-specific experiment.
No further run, extraction or tuning is authorized by this proposal.

Each arm is observed once; BASE is older reused data. Development saw dev
and full, so neither is held out. Current-profile between-run variability is
unknown, feature interactions are unmeasured, original references have their
stated tolerances, and source/native authority does not supply server
activation attribution. Every adverse case is retained even when its cause
is unknown. Accepted measurements, the 22/43/13/30 counts, all R1 evidence,
pending book R2, the 476 protected files, matrix, ledger and tranche remain
unchanged. The published report at commit
\path{5ca39689ac25abbb248b7b733194f320cbf56f95} and its prior accepted
integration gate are history, not approval of this new observation.

\subsection{Complete calculator tables and exact original values}
The following unchanged supported calculator outputs retain every primary
full1609 result and every prospective103 result. The full declaration here
is the complete side-effect universe, not a claim that all 1609 activate.
The calculator's generic ``declared affected'' caption refers to its supplied
name list; only the prospective103 list is the predeclared affected set.
Both summary files are retained as generated, including their historical
context; no target summary is used as a speed result.

\paragraph{Full1609.}
\input{data/discopt-onehot-transport-floor/41036228871/calculator/full1609/summary}
\input{data/discopt-onehot-transport-floor/41036228871/calculator/full1609/affected}
\paragraph{Prospective103.}
\input{data/discopt-onehot-transport-floor/41036228871/calculator/prospective103/summary}
\input{data/discopt-onehot-transport-floor/41036228871/calculator/prospective103/affected}
\paragraph{Exact references, senses, incumbents and bounds for every name.}
The following table preserves every original CSV numeric cell. Raw objective
and bound values reconcile exactly; wall and gap rounding are described
above. Infinite/nonfinite original reference strings remain separately in
\path{tables/full1609-exact-observations.csv}, alongside the reference CSV.
\input{data/discopt-onehot-transport-floor/41036228871/tables/full1609-exact-values}
'''
prop(LEAF,leaf)
append=r'''

\section{Later full1609 observation: unaccepted results for run 41036228871}
The preceding UNMEASURED, dispatched/in-progress, no-server-measurement and
pending-result statements preserve their dated theory, local qualification
and dispatch checkpoints. The new observation below supersedes only the
absence of an observed result. The original theorem bodies, local evidence,
prospective scalar-consumer proof and accepted history remain unchanged.
This appendix to the owning topic is unaccepted evidence; it supplies no
measurement admission, official DATA vote, performance judgment or release.
\begingroup
\sloppy
\input{results/discopt-im02-41036228871}
\endgroup
'''
owner=gitbytes(PUB,COMMIT,OWNER);prop(OWNER,owner+append.encode())
write('owner-append.tex',append)
# Standalone component inspects only this new owning section; no duplicated theorem body.
component=r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\title{Discopt IM02: unaccepted full1609 observation}
\author{Report proposal for ROOT inspection}
\date{2026-10-30}
\begin{document}
\maketitle
\chapter{One-hot transport: proposed later results section}
This standalone readback contains only the proposed new results section of
the existing IM02 owning chapter. Its original theory, local implementation
and reviewed prospective scalar-consumer argument remain unchanged at
published Git commit \path{5ca39689ac25abbb248b7b733194f320cbf56f95}.
This component is not a new report chapter or an independent review.
\section{Later full1609 observation: unaccepted results}
\input{results/discopt-im02-41036228871}
\end{document}
'''
write('report-component.tex',component)
# ROOT's current 476-file custody list is local protection, not publication evidence.
current_custody=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
cb=current_custody.read_bytes();assert sha(cb)=='3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
cv=json.loads(cb);assert len(cv['files'])==476
for p,h in cv['files'].items():assert sha((pathlib.Path(cv['root'])/p).read_bytes())==h,p
write('custody/preserved-worktree.json',cb)
jwrite('protected-preimages.json',{'published_commit':COMMIT,'all_published_paths_protected_except_explicit_owner_append':True,'current_local_protection':{'source':str(current_custody),'sha256':sha(cb),'files':476,'copy':'custody/preserved-worktree.json','all476_actual_local_hashes_verified':True,'role':'Local custody inventory. Entries are not asserted to be published or mapped to Git objects.'},'historical_476_snapshot_role':'Older copied proposal preimages remain historical; no current-equality assertion.','preserve_all_accepted_R1_and_pending_R2':True,'allowed_existing_path_change':OWNER})
tracked=subprocess.check_output(['git','ls-tree','-r','-z',COMMIT],cwd=PUB)
write('published-tree-preimage.txt.gz',gzip.compress(tracked,mtime=0))
checks={'status':'PASS_OFFLINE_PROPOSAL_INPUT_CHECKS','preparation_payloads_verified':109,'preparation_manifest_sha256':PREP_SHA,'original_five_verified_unchanged':receipt['original_five'],'classified_raw_records':3218,'raw_csv_mismatches':0,'directional_rows_independently_checked':239,'source_history_entries_retained':len(deps),'published_references_verified':len(refs),'base1609_line_sequence_equal':True,'base_line_stream_sha256':sha(b''.join(currentbase)),'metrics':metrics,'denominators':denoms,'protected476_hashes_verified':True,'all_published_tracked_paths_protected_by_tree_snapshot':True,'published_commit':COMMIT,'owner_prefix_exact':True,'new_owner_append_bytes':len(append.encode()),'native_solver_build_test_runs':0,'remote_actions':0,'official_DATA_votes':0,'actual_report_integration_reviews':0,'independent_review_claimed':False}
jwrite('inputs-check.json',checks)
print(json.dumps({'preparation':109,'dependencies':len(deps),'git_references':len(refs),'directional':239,'adverse_union':denoms['any_adverse_directional_rows'],'proposed_files':sum(p.is_file() for p in (OUT/'proposed').rglob('*')),'current_local_protected':476}))
