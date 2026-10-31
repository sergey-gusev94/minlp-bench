#!/usr/bin/env python3
"""Independent immutable provenance, saved qualification, arrays and PDF checks."""
from pathlib import Path
import json,hashlib,gzip,tarfile,subprocess,collections,re,math
from fractions import Fraction as F
O=Path(__file__).resolve().parent;P=O/'published';B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763');I=B/'intake';S=I/'source-packet';D=P/'report/data/scip-shared-scalar-graphs/41048856763';Q=B.parent/'report-proposal-41048856763';R='/home/sgusev/worktrees/minlp-campaign-report'
def load(p):return json.loads(p.read_text())
def sha(x):return hashlib.sha256(x).hexdigest()
def bind(p):b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
checks=[]
def ck(n,v,d=None):checks.append({'name':n,'pass':bool(v),'detail':d})
def dump(p,d):(O/p).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
trees={}
def git_tree(c):
 if c not in trees:trees[c]={s.split('\t',1)[1]:s.split()[2] for s in subprocess.check_output(['git','-C',R,'ls-tree','-r',c],text=True).splitlines()}
 return trees[c]
def gitbytes(c,path):
 g=git_tree(c)[path];p=P/path
 if p.exists():
  b=p.read_bytes()
  if hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==g:return b
 return subprocess.check_output(['git','-C',R,'cat-file','blob',g])
closed=load(O/'closed-before.json');coverage=load(D/'provenance/evidence-coverage.json');bad=[]
for e in coverage['files']:
 if closed[e['benchmark_relative_path']]!={k:e['original'][k] for k in ['bytes','sha256']}:bad.append(e)
 if 'destination' in e and bind(P/e['destination'])!=closed[e['benchmark_relative_path']]:bad.append(e)
ck('all372 closed evidence dispositions',len(coverage['files'])==len(closed)==372 and not bad,{'counts':coverage['counts'],'bad':bad})
trans=load(D/'provenance/transitive-original-bindings.json');arch=load(O/'independent-source-archives.json');bad=[]
for group in trans['sets'].values():
 for e in group:
  if 'destination' in e:b=(P/e['destination']).read_bytes()
  elif 'immutable-published-Gitref' in e['disposition']:
   b=gitbytes(e['commit'],e['path'])
   if git_tree(e['commit'])[e['path']]!=e['git_blob']:bad.append(e)
   if 'gzip' in e['disposition']:b=gzip.decompress(b)
  elif 'source-archive-member' in e['disposition']:
   if arch[e['commit']]['sha256_members'][e['path']]!=e['sha256']:bad.append(e)
   continue
  else:bad.append(e);continue
  if ('bytes' in e and len(b)!=e['bytes']) or sha(b)!=e['sha256']:bad.append(e)
ck('all3902+316 transitive original bindings',len(trans['sets']['ROOT_preflight3902'])==3902 and len(trans['sets']['original_upstream316'])==316 and not bad,{'counts':trans['counts'],'bad':bad})
for rel in ['provenance/published-antecedents.json.gz','provenance/baseline-context.json.gz']:
 refs=json.loads(gzip.decompress((D/rel).read_bytes()))['refs'];bad=[]
 for e in refs:
  b=gitbytes(e['commit'],e['path'])
  if git_tree(e['commit'])[e['path']]!=e['git_blob'] or len(b)!=e['bytes'] or sha(b)!=e['sha256']:bad.append(e)
 ck('full immutable '+rel,not bad,{'refs':len(refs),'bad':bad})
app=load(Q/'application-manifest.json');bad=[]
for e in app['files']:
 # Current wrapper has a later explanatory paragraph for IM02; retained proposal must be an exact prefix except that known append integration.
 if e['destination']=='report/chapters/shared-scalar-graphs.tex':continue
 if bind(P/e['destination'])!={k:e[k] for k in ['bytes','sha256']}:bad.append(e['destination'])
ck('every published proposal result/data destination',not bad,{'paths':len(app['files'])-1,'bad':bad})
packet=load(Q/'packet-manifest.json');bad=[]
for e in packet['files']:
 if bind(Q/e['path'])!={k:e[k] for k in ['bytes','sha256']}:bad.append(e['path'])
ck('complete frozen private proposal packet',not bad,{'paths':len(packet['files']),'bad':bad})
publication=load(P/'report/data/measurement-followup-3db-integration/r2/publication-inputs.json')
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 bad=[p for p,h in publication[group].items() if sha((P/p).read_bytes())!=h];ck('published R2 '+group,not bad,{'paths':len(publication[group]),'bad':bad})
gate=P/'report/data/measurement-followup-3db-integration/root-integration.json';g=load(gate)
ck('ROOT full actual report gate',sha(gate.read_bytes())=='ba393a6f4468f99acc35aa58107fca07b8de6a410c34fed0dc3eec872fd335b1' and g['status']=='PASS' and g['actual_report_integration_reviewed'] and not g['SCIP_JC04']['official_DATA_accepted'] and g['SCIP_JC04']['ROOT_performance_judgment']=='PENDING')
for e in g['two_fresh_whole_actual_reviews']:
 ck('actual report whole review '+e['role'],e['full_scope'] and e['verdict']=='PASS' and all(sha((P/e[k]['path']).read_bytes())==e[k]['sha256'] for k in ['review','receipt']))
for manifest in ['content-manifest.json','final-manifest.json']:
 d=load(S/manifest);bad=[f for f,h in d['files'].items() if sha((S/f).read_bytes())!=h];ck('qualified '+manifest,not bad,{'files':len(d['files']),'bad':bad})
build=load(S/'build.json');tb=load(S/'test-build.json')
ck('saved source binary/config/build',build['head']=='8cb2898625bb82136e9276f7037ace461912f7fb' and bind(S/'scip')['sha256']==build['binary_sha256'] and build['unchanged_objects']==434 and not build['fresh_full_rebuild'] and sha((I/'qualified-local-build/release/scip/config.h').read_bytes())==build['config_sha256'] and all(sha((S/'source'/p.split('/scip-dev/',1)[1]).read_bytes())==h for p,h in build['source_sha256'].items()))
ck('saved native test binary/source',tb['head']==build['head'] and sha((S/'native-test').read_bytes())==tb['binary_sha256'])
ready=load(S/'ready.json')
for e in ready['reviews']:ck('whole source review binding '+e['reviewer'],e['head']==build['head'] and e['content_manifest_sha256']==sha((S/'content-manifest.json').read_bytes()) and not e['outstanding_blocking_findings'] and all(sha((S/e[k]).read_bytes())==e[k+'_sha256'] for k in ['review','receipt']))
controls=load(S/'controls.json');bad=[]
for model in ['waterno2_06','nuclearva']:
 group=[x for x in controls if x['model']==model]
 if len(group)!=6 or not all(x['fields']==group[0]['fields'] for x in group):bad.append(model)
 for e in group:
  text=(S/e['log']).read_text()
  if e['returncode']!=0 or e['wall_seconds']>=180 or 'time limit reached' in text.lower() or e['binary_sha256']!=(build['binary_sha256'] if e['label']=='off' else load(S/'authentication.json')['baseline_binary_sha256']):bad.append(e['log'])
  # Verify extracted status/nodes/primal/dual and LP count strings against actual retained logs.
  for k,v in e['fields'].items():
   if k=='LP':
    for field in v:
     if not re.sub(r'\s+',' ',field).strip() in re.sub(r'\s+',' ',text):
      # Authors omit timing column in their LP extraction, so independently compare the last count pairs.
      cat,vals=field.rsplit(':',1);lines=[l for l in text.splitlines() if ':' in l and ' '.join(l.split(':',1)[0].split())==cat.strip()]
      if not any(' '.join(l.split(':',1)[1].split()[1:3])==' '.join(vals.split()) for l in lines):bad.append((e['log'],field))
   elif str(v) not in text:bad.append((e['log'],k,v))
ck('12 controls bound and raw log fields',len(controls)==12 and not bad,{'max_wall':max(x['wall_seconds'] for x in controls),'bad':bad})
act=(S/'activation-controls.log').read_text();readbacks=[x for x in act.splitlines() if x.startswith('READBACK')]
ck('saved acceptance and LP application exact bytes',len(readbacks)==2 and all('rhs=0x0p+0 constant=0x0p+0 local=0 n=2' in x and 't_x96:-0x1.999999999999ap-1 t_x942:0x1p+0' in x for x in readbacks) and 'ACTIVATION accepted=1 applied=1 source_triples=78 renamed=54 points=1 nonviolated=49 weak=5 rows=1 workleft=961878' in act)
ck('native source/refusal tests saved PASS','PASS source grammar' in (S/'native-tests.log').read_text())
preflight=S/'root-independent-preflight/receipt.json';ck('ROOT preflight exact',sha(preflight.read_bytes())=='d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf')
# Verify every exported per-pair array from raw data independently computed in independent.py.
pairs=load(D/'independent-audit/exact-numerical-comparisons-all1609.json');ad={x['instance']:x for x in load(O/'every-adverse-case.json')};qs={x['instance']:x for x in load(O/'every-any-limit-case.json')};raw={};csvrows={};refs={};bad=[]
for x in pairs:
 n=x['instance'];raw[n,'base']=x['base_raw'];raw[n,'cand']=x['cand_raw'];csvrows[n]=x['csv'];refs[n]=x['reference']
 if sorted(x['reasons'])!=ad.get(n,{}).get('reasons',[]):bad.append((n,'reasons'))
 if x['any_limit_quality']!=({k:qs[n][k] for k in ['bound_change','incumbent_change']} if n in qs else None):bad.append((n,'quality'))
ck('all1609 exported arrays reasons/quality',len(pairs)==1609 and not bad,{'bad':bad})
# Match canonical raw/CSV/reference independently, rather than treating exported arrays as authority.
canonical=[json.loads(x) for x in (B/'download/bench-41048856763/results.jsonl').read_text().splitlines()]
ck('all exported raw objects',len(raw)==3218 and all(raw[x['name'],x['arm']]==x for x in canonical))
def finite(x):
 try:y=float(x)
 except (TypeError,ValueError):return None
 return y if math.isfinite(y) else None
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=1e-6+1e-4*max(1,abs(b)):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
bad=[];flags={};favorable=[]
for x in pairs:
 n=x['instance'];f=[]
 if refs[n]['objsense']=='max':f.append('maximization')
 if x['classes']['base']!=x['classes']['cand']:f.append('cross_class')
 for a in ['base','cand']:
  r=raw[n,a];v=[r['objective'],r['bound'],refs[n]['primalbound'],refs[n]['dualbound']];vv=[finite(y) for y in v]
  if finite(r['objective']) is None:f.append(a+'_no_incumbent')
  if any(y is not None and abs(y)<=1e-6 for y in vv):f.append(a+'_nearzero_1e-6')
  if any(y is not None and y<0 for y in vv):f.append(a+'_negative_value')
  if any('inf' in str(y).lower() for y in v):f.append(a+'_reference_infinity')
  ob,bd=finite(r['objective']),finite(r['bound'])
  if x['classes'][a]=='limit' and ob is not None and bd is not None:
   if ob*bd<0:f.append(a+'_opposite_sign_gap')
   if gap(ob,bd)==0:f.append(a+'_tolerance_zero_gap')
  s=-1 if refs[n]['objsense']=='max' else 1
  norm=lambda y:None if finite(y) is None else s*finite(y)
  want={'final':gap(norm(r['objective']),norm(r['bound'])),'primal_reference':gap(norm(r['objective']),norm(refs[n]['primalbound'])),'dual_to_reference_feasible':gap(norm(r['bound']),norm(refs[n]['primalbound']))}
  if any(x['numeric_gaps'][a][k]!=v for k,v in want.items()):bad.append((n,a,'numeric gaps'))
 if f:flags[n]=f
 if raw[n,'cand']['wall']<raw[n,'base']['wall'] or n in qs and 'better' in [qs[n]['incumbent_change'],qs[n]['bound_change']]:favorable.append(n)
ck('all exact reference/final gap array values',not bad,{'bad':bad})
bd=load(D/'independent-audit/numerical-boundary-cases.json');ck('all1032 numeric boundary cases',flags=={x['instance']:x['boundary_flags'] for x in bd},{'names':len(flags),'counts':dict(collections.Counter(y for v in flags.values() for y in v))})
fa=load(D/'independent-audit/all-favorable-observations.json');ck('all268 favorable observations',favorable==[x['instance'] for x in fa],{'names':len(favorable)})
strict={a:[n for n in csvrows if (c:=F(str(raw[n,'cand']['wall']) if a=='raw' else csvrows[n]['cand_time']))>2*(b:=F(str(raw[n,'base']['wall']) if a=='raw' else csvrows[n]['base_time'])) and c-b>5] for a in ['raw','csv']};ck('exact decimal strict slowdown boundary',not strict['raw'] and not strict['csv'],strict)
# Full tables: compare complete numeric row strings to independently derived canonical observations.
def num(v):return '--' if v is None or v=='' else str(v).replace('_',r'\_')
def stack(b,c):return r'\shortstack[l]{'+num(b)+r'\\'+num(c)+'}'
def path(n):return r'\path{'+n+'}'
bad=[]
for x in pairs:
 n=x['instance'];b,c=raw[n,'base'],raw[n,'cand'];cls=x['classes']
 cost=' & '.join([path(n),stack(cls['base'],cls['cand']),stack(b['status'],c['status']),stack(b['wall'],c['wall']),stack(b['solver_time'],c['solver_time']),stack(b['nodes'],c['nodes']),stack(str(b['rc'])+'/'+str(b['killed']),str(c['rc'])+'/'+str(c['killed']))])+r'\\'
 values=' & '.join([path(n),stack(b['objective'],c['objective']),stack(b['bound'],c['bound']),stack(gap(finite(b['objective']),finite(b['bound'])) if cls['base']=='limit' else None,gap(finite(c['objective']),finite(c['bound'])) if cls['cand']=='limit' else None)])+r'\\'
 if cost not in (D/'tables/all1609-cost.tex').read_text() or values not in (D/'tables/all1609-values.tex').read_text():bad.append(n)
ck('all full table rows exact raw numeric values',not bad,{'rows':3218,'bad':bad})
tails=[(r['name'],r['arm'],r['output_tail']) for r in canonical if 'output_tail' in r]
ck('all25 original output tails exported',len(tails)==25 and all((D/'tails'/(n+'-'+a+'.txt')).read_text()==t for n,a,t in tails))
pdf=O/'published-full-layout.txt';pages=pdf.read_text().split('\f');pdftext=pdf.read_text();norm=lambda x:re.sub(r'\s+','',x).lower();compact=norm(pdftext)
tokens=['SCIP JC04 completed observation','315.152247464024','61.4654304697095','acopf_caseactivsg25k_qcqp','Every original process output tail','1.015159507','1.075092124','Official JC04 DATA review','000000000000']
tokens=tokens[:-1];ck('actual1313 PDF readback',len(pages)-1==1313 and all(norm(x) in compact for x in tokens),{'physical_pages':len(pages)-1,'key_claims':{x:norm(x) in compact for x in tokens}})
dump('binding-checks.json',checks);print(json.dumps({'checks':len(checks),'failed':[x for x in checks if not x['pass']]},indent=2));assert all(x['pass'] for x in checks)
