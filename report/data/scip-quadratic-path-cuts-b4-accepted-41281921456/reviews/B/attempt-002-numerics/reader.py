import pathlib,json,csv,io,math,hashlib,collections,re,datetime
O=pathlib.Path(__file__).parent;P=O.parent.parent/'DATA-intake-quadratic-path-cuts';D=P/'attempt-006-safe-extraction/benchmark';F=P/'attempt-008-custody'
def load(p):return json.loads(p.read_text(),object_pairs_hook=unique,parse_constant=lambda s:(_ for _ in ()).throw(ValueError(s)))
def unique(pairs):
 d={}
 for k,v in pairs:
  assert k not in d,('duplicate',k)
  d[k]=v
 return d
def write(n,a):
 with (O/n).open('x') as f:json.dump(a,f,indent=2,allow_nan=False);f.write('\n')
def sha(b):return hashlib.sha256(b).hexdigest()
def num(v):
 try:x=float(v)
 except (ValueError,TypeError):return None
 return x if math.isfinite(x) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def classify(r,ref):
 st=r['status'];k=r['killed'];sgn=-1 if ref.get('objsense')=='max' else 1
 if st=='error' or st is None and not k:return 'error'
 p,b=num(ref.get('primalbound')),num(ref.get('dualbound'));v,w=num(r['objective']),num(r['bound'])
 try:inf=sgn*float(ref.get('dualbound'))==math.inf
 except (ValueError,TypeError):inf=False
 if (st=='infeasible' and p is not None) or (inf and v is not None) or (p is not None and w is not None and sgn*w>sgn*p+tol(p)) or (b is not None and v is not None and sgn*v<sgn*b-tol(b)):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if v is None or sgn*v>sgn*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=tol(b):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def change(b,c):
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 return 'better' if c<b-tol(b) else 'worse' if c>b+tol(b) else 'same'
def avail(b,c):return ('missing' if b is None else 'finite')+'->'+('missing' if c is None else 'finite')
rawlines=(D/'results.jsonl').read_bytes().splitlines(keepends=True);raw=[json.loads(s,object_pairs_hook=unique) for s in rawlines]
assert len(raw)==3218
R={(r['name'],r['arm']):r for r in raw};assert len(R)==3218
refs={r['name']:r for r in csv.DictReader(io.StringIO((F/'self-archive-members/inputs/instancedata.csv').read_text()),delimiter=';')}
names=sorted({r['name'] for r in raw});full=[s.strip() for s in (P/'attempt-007-inputs/pinned/sets/full.txt').read_text().splitlines() if s.strip() and not s.startswith('#')];assert set(full)==set(names) and len(full)==1609
cohort=(F/'prospective.txt').read_text().splitlines();assert len(cohort)==len(set(cohort))==295
census=load(F/'census.json');leads=[r['name'] for r in census['instances'] if r['raw_square_count']>=4 or r['bounds_ignored_example_path']];assert cohort==leads and sha((''.join(n+'\n' for n in leads)).encode())=='eec531a6cc5e783f4cbe8c5f06347928ed0e1919a4d628b3aa1b7e3b160a5e14'
C={(n,a):classify(R[n,a],refs.get(n,{})) for n in names for a in ['base','cand']};FIN={'solved','unverified'}
classes=['solved','unverified','limit','wrong','error'];run=load(D/'run.json');selfrun=load(F/'self/run.json')
basebytes=b''.join(s for s,r in zip(rawlines,raw) if r['arm']=='base');selflines=(F/'self/results.jsonl').read_bytes().splitlines(keepends=True);selfbase=b''.join(s for s in selflines if json.loads(s)['arm']=='base')
assert basebytes==selfbase
canon=b''.join((json.dumps(R[n,'base'],sort_keys=True,separators=(',',':'))+'\n').encode() for n in names)
assert sha(canon)=='836656d868ea40e56ae7ce7eca631372bb0a1f292aa6047b78f525537ef696dc' and sha(basebytes)=='5776632c68f369a912047dd8947fb388078e987c8c87dad82dfe6f63374d43d6'
assert run['base_reused_from']=={'run':selfrun['dir'],'measured':selfrun['finished']}
assert run['arms']['base']['sha']=='b4a481d944097755c652877421d4d40ba043f3fa' and run['arms']['cand']['sha']=='15e2f70100d06a7789e16d08263f157efb90b3d9'
for k,v in {'solver':'scip','set':'full','workers':24,'memory_mb':16000,'cpus':None,'time_limit':60,'shift':1,'results_recipe':'ec76801e5129','bench_commit':'255831890a6a446257916e8f9e2df039976a9456'}.items():assert run[k]==v,(k,run[k])
assert run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'separating/pathcuts/enabled':'TRUE'}
cache={'solver':'scip','sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':names,'time_limit':60.0,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host'],'parse':2};cacheid=sha(json.dumps(cache,sort_keys=True).encode())[:16];assert cacheid=='e8e8b327e3606675'
write('BASE-check.json',{'canonical_sha256':sha(canon),'original_LF_sha256':sha(basebytes),'all_original_objects_and_order_equal':True,'cache_key':cache,'cache_id':cacheid,'profile_and_reuse_match':True})
cols=['instance','ref_primal','ref_dual']+[a+'_'+k for a in ['base','cand'] for k in ['class','status','time','objective','bound','gap','nodes']];rows=[]
for n in names:
 row={'instance':n,'ref_primal':refs[n].get('primalbound'),'ref_dual':refs[n].get('dualbound')}
 for a in ['base','cand']:
  r=R[n,a];row.update({a+'_class':C[n,a],a+'_status':r['status'],a+'_time':round(r['wall'],2),a+'_objective':r['objective'],a+'_bound':r['bound'],a+'_nodes':r['nodes'],a+'_gap':round(gap(num(r['objective']),num(r['bound'])),6) if C[n,a]=='limit' else None})
 rows.append(row)
buf=io.StringIO(newline='');writer=csv.DictWriter(buf,fieldnames=cols);writer.writeheader();writer.writerows(rows);csvbytes=buf.getvalue().encode();assert csvbytes==(D/'instances.csv').read_bytes()
with (O/'independent-original.csv').open('xb') as f:f.write(csvbytes)
bcols=[k for k in cols if not k.startswith('cand_')];buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=bcols,extrasaction='ignore');w.writeheader();w.writerows(rows);assert sha(buf.getvalue().encode())=='855f2e22737ab8e486e6909c69ab3c770b09b4c66082ed93b796a9288bf4b4a7'
rowsby={r['instance']:r for r in rows};mean=lambda xs:sum(xs)/len(xs) if xs else None
sgm=lambda xs:math.exp(sum(math.log(x+1) for x in xs)/len(xs))-1 if xs else None
def stats(ns,mode,charged=False):
 vals=[]
 for a in ['base','cand']:
  vals.append([60.0 if charged and C[n,a] not in FIN else (R[n,a]['wall'] if mode=='raw' else rowsby[n][a+'_time']) for n in ns])
 b,c=vals;s,t=sgm(b),sgm(c);mb,mc=mean(b),mean(c)
 return {'n':len(ns),'BASE_mean':mb,'CAND_mean':mc,'mean_ratio':mc/mb if mb else None,'BASE_SGM':s,'CAND_SGM':t,'SGM_ratio':t/s if s else None}
views={};pairlist=[]
for n in names:
 b,c=R[n,'base'],R[n,'cand'];ref=refs[n];sgn=-1 if ref.get('objsense')=='max' else 1
 v={'name':n,'BASE':b,'CAND':c,'BASE_class':C[n,'base'],'CAND_class':C[n,'cand'],'cohort':n in cohort,'reference':ref,'sense':ref.get('objsense'),'charged_BASE':b['wall'] if C[n,'base'] in FIN else 60.0,'charged_CAND':c['wall'] if C[n,'cand'] in FIN else 60.0,'wall_delta':c['wall']-b['wall'],'wall_ratio':c['wall']/b['wall']}
 v['charged_delta']=v['charged_CAND']-v['charged_BASE'];v['changed_raw_fields']=[k for k in sorted(set(b)|set(c)) if k!='arm' and b.get(k)!=c.get(k)]
 for label,key,direction in [('incumbent','objective',1),('bound','bound',-1)]:
  bv,cv=num(b[key]),num(c[key]);v[label+'_change']=change(None if bv is None else bv*sgn*direction,None if cv is None else cv*sgn*direction);v[label+'_availability']=avail(bv,cv);v[label+'_BASE_relative_tolerance']=None if bv is None else tol(bv)
 for a in ['base','cand']:
  r=R[n,a];obj,bd=num(r['objective']),num(r['bound']);rp,rd=num(ref.get('primalbound')),num(ref.get('dualbound'))
  v[a+'_final_gap']=gap(obj,bd);v[a+'_primal_reference_gap']=gap(obj,rp) if rp is not None else None;v[a+'_dual_reference_primal_gap']=gap(bd,rp) if rp is not None else None;v[a+'_supplemental_dual_reference_dual_gap']=gap(bd,rd) if rd is not None else None
 pairlist.append(v)
pairs={v['name']:v for v in pairlist}
def diff(a,b,path=''):
 if isinstance(a,dict) and isinstance(b,dict):
  if set(a)!=set(b):return [(path+'/keys',sorted(a),sorted(b))]
  return sum([diff(a[k],b[k],path+'/'+str(k)) for k in a],[])
 if isinstance(a,list) and isinstance(b,list):
  if len(a)!=len(b):return [(path+'/length',len(a),len(b))]
  return sum([diff(x,y,path+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))],[])
 if isinstance(a,float) and isinstance(b,(float,int)) and math.isclose(a,b,rel_tol=1e-13,abs_tol=1e-14):return []
 return [] if a==b else [(path,a,b)]
findings=[]
authorpairs=[json.loads(s) for s in (P/'attempt-009-calculation/tables/all-pairs.jsonl').read_text().splitlines()];findings+=diff(pairlist,authorpairs,'allpairs')
with (O/'independent-pairs.jsonl').open('x') as f:
 for v in pairlist:f.write(json.dumps(v,sort_keys=True)+'\n')
quality={};pops={'full':names,'cohort':[n for n in names if n in cohort],'complement':[n for n in names if n not in cohort]}
for pop,ns in pops.items():
 common=[n for n in ns if C[n,'base'] in FIN and C[n,'cand'] in FIN];gains=[n for n in ns if C[n,'base'] not in FIN and C[n,'cand'] in FIN];losses=[n for n in ns if C[n,'base'] in FIN and C[n,'cand'] not in FIN]
 for mode in ['raw','CSV']:
  v={'n':len(ns),'classes':{cl:[sum(C[n,a]==cl for n in ns) for a in ['base','cand']] for cl in classes},'class_transitions':dict(collections.Counter(C[n,'base']+'->'+C[n,'cand'] for n in ns)),'common_finished':common,'gained':gains,'lost':losses}
  for label,xs,a in [('gains',gains,'cand'),('losses',losses,'base')]:
   v['borderline_'+label]=[n for n in xs if R[n,a]['wall']>55];v['clear_'+label]=[n for n in xs if R[n,a]['wall']<=55]
  v['all_charged']=stats(ns,mode,True);v['all_wall']=stats(ns,mode);v['common_finished_time']=stats(common,mode);v['finished_arm_levels']={}
  for a in ['base','cand']:
   ts=[(R[n,a]['wall'] if mode=='raw' else rowsby[n][a+'_time']) for n in ns if C[n,a] in FIN];v['finished_arm_levels'][a]={'n':len(ts),'mean':mean(ts),'SGM':sgm(ts)}
  ratio=v['all_charged']['SGM_ratio'];net=len(gains)-len(losses)
  cohortstats=stats(pops['cohort'],mode,True)
  v['numerical_default_ON_threshold']=(ratio<=1.01 and ((net>0) or (net>=0 and (ratio<=.98 or cohortstats['SGM_ratio']<=.98))))
  views[pop+'/'+mode]=v
 for context,xs in [('all',ns),('paired-limit',[n for n in ns if C[n,'base']==C[n,'cand']=='limit']),('neither-finished',[n for n in ns if C[n,'base'] not in FIN and C[n,'cand'] not in FIN])]:
  q={'n':len(xs),'with_reference_primal':sum(num(refs[n].get('primalbound')) is not None for n in xs),'with_reference_dual':sum(num(refs[n].get('dualbound')) is not None for n in xs)}
  for label in ['incumbent','bound']:
   cnt=collections.Counter(pairs[n][label+'_change'] for n in xs);q[label+'_change']={k:cnt[k] for k in ['better','worse','same','missing']};q[label+'_availability']=dict(collections.Counter(pairs[n][label+'_availability'] for n in xs));q[label+'_adverse_names']=[n for n in xs if pairs[n][label+'_change']=='worse']
  q['adverse_overlap']=sorted(set(q['incumbent_adverse_names'])&set(q['bound_adverse_names']));q['adverse_union']=sorted(set(q['incumbent_adverse_names'])|set(q['bound_adverse_names']))
  for k in ['final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap']:
   q[k]={}
   for a in ['base','cand']:
    vv=[pairs[n][a+'_'+k] for n in xs if pairs[n][a+'_'+k] is not None];q[k][a]={'n':len(vv),'mean':mean(vv)}
  quality[pop+'/'+context]=q
# Packet labels its original-CSV view 'CSV' or 'csv'; derive spelling from actual keys only.
av=load(P/'attempt-009-calculation/views.json');normalized={k.replace('/csv','/CSV').replace('/originalCSV','/CSV'):v for k,v in av.items()};findings+=diff(views,normalized,'views');findings+=diff(quality,load(P/'attempt-009-calculation/quality.json'),'quality')
write('views.json',views);write('quality.json',quality)
# Every named subset must be exact, including empty files.
lists={'full-endpoints':names,'cohort-endpoints':pops['cohort'],'complement-endpoints':pops['complement'],'positive-wall-cost':[n for n in names if pairs[n]['wall_delta']>0],'wall-cost-over5s':[n for n in names if pairs[n]['wall_delta']>5],'charged-cost-over5s':[n for n in names if pairs[n]['charged_delta']>5],'severe-slowdowns':[n for n in names if pairs[n]['wall_delta']>5 and pairs[n]['wall_ratio']>2],'finish-gains':views['full/raw']['gained'],'finish-losses':views['full/raw']['lost'],'paired-limits':[n for n in names if C[n,'base']==C[n,'cand']=='limit'],'neither-finished':[n for n in names if C[n,'base'] not in FIN and C[n,'cand'] not in FIN],'quality-adverse-union':quality['full/all']['adverse_union'],'exceptions':[n for n in names if C[n,'base'] in ['wrong','error'] or C[n,'cand'] in ['wrong','error'] or R[n,'base']['killed'] or R[n,'cand']['killed']],'status-kill-rc-changes':[n for n in names if any(R[n,'base'].get(k)!=R[n,'cand'].get(k) for k in ['status','killed','rc'])],'nonclock-changes':[n for n in names if any(k not in ['wall','solver_time'] for k in pairs[n]['changed_raw_fields'])]}
for label,ns in lists.items():
 a=[json.loads(s) for s in (P/('attempt-009-calculation/tables/'+label+'.jsonl')).read_text().splitlines()];findings+=diff([pairs[n] for n in ns],a,'list/'+label)
write('lists.json',lists)
fieldcats={};allkeys=sorted(set().union(*(r.keys() for r in raw)))
for k in allkeys:
 ct=collections.Counter()
 for r in raw:
  v=r.get(k)
  label='absent' if k not in r else 'null' if v is None else 'bool' if isinstance(v,bool) else ('finite_zero' if v==0 else 'finite_nonzero') if isinstance(v,(int,float)) and math.isfinite(v) else type(v).__name__
  ct[label]+=1
 fieldcats[k]=dict(ct)
af=load(P/'attempt-009-calculation/fields.json');findings+=diff(fieldcats,af['field_categories'],'fields');assert all(all(k in r for k in af['required']) for r in raw)
# Independently check raw tail parser endpoints from each complete progress line.
tailchecks=[]
for r in raw:
 if 'output_tail' not in r:continue
 header=None;last=None
 for line in r['output_tail'].split('\n')[:-1]:
  cells=[c.strip() for c in line.split('|')]
  if 'primalbound' in cells and 'dualbound' in cells:header=cells
  elif header and len(cells)==len(header):last=[cells[header.index(k)] for k in ['primalbound','dualbound']]
 expected=[None,None] if last is None else [v if v is not None and abs(v)<1e20 else None for v in map(num,last)]
 tailchecks.append({'name':r['name'],'arm':r['arm'],'parser_expected':expected,'original':[r['objective'],r['bound']],'exact':expected==[r['objective'],r['bound']],'tail_sha256':sha(r['output_tail'].encode()),'tail':r['output_tail']})
 assert tailchecks[-1]['exact']
write('field-categories.json',fieldcats);write('tails.json',tailchecks)
# Full summary original; all-pair original report rows; workflow progress and report export.
q=quality['full/paired-limit'];bns=lists['paired-limits'];lim={'instances':len(bns),'with_reference':q['with_reference_primal'],'incumbents':[sum(num(R[n,a]['objective']) is not None for n in bns) for a in ['base','cand']],'final_gap':[q['final_gap'][a]['mean'] for a in ['base','cand']],'primal_gap':[q['primal_reference_gap'][a]['mean'] for a in ['base','cand']],'dual_gap':[q['dual_reference_primal_gap'][a]['mean'] for a in ['base','cand']],'incumbent_change':q['incumbent_change'],'bound_change':q['bound_change']}
summary={'names':1609,'wrong':[n for n in names if 'wrong' in [C[n,'base'],C[n,'cand']]],'gained':lists['finish-gains'],'lost':lists['finish-losses'],'classes':views['full/raw']['classes'],'killed':[sum(R[n,a]['killed'] for n in names) for a in ['base','cand']],'sgm':[views['full/raw']['all_charged'][k] for k in ['BASE_SGM','CAND_SGM']],'limits':lim};findings+=diff(summary,load(D/'summary.json'),'summary')
assert json.dumps(summary,indent=1).encode()==(D/'summary.json').read_bytes()
report=(D/'report.md').read_text();table=['| '+ ' | '.join(str(r[k]) for k in ['instance','base_class','cand_class','base_time','cand_time','base_objective','cand_objective'])+' |' for r in rows];assert all(s in report for s in table)
log=(P/'attempt-006-safe-extraction/logs/0_bench.txt').read_text(encoding='utf-8-sig');clean='\n'.join(re.sub(r'^\S+Z ', '',line) for line in log.splitlines())+'\n';start=clean.index('## scip benchmark:');end=clean.index('\n</details>',start)+len('\n</details>\n');assert clean[start:end]==report
progress=re.findall(r'^\[(\d+)/1609\] (\S+) cand: (\S+) ([\d.]+)s$',clean,re.M);assert len(progress)==1609 and [int(i) for i,n,st,t in progress]==list(range(1,1610))
for i,n,st,t in progress:assert st==str(R[n,'cand']['status']) and t==f"{R[n,'cand']['wall']:.1f}"
assert len(set(n for i,n,st,t in progress))==1609
catalog=load(P/'attempt-002-artifact-catalog/body')['artifacts'][0];assert catalog['digest']=='sha256:'+sha((P/'attempt-005-benchmark-zip/body').read_bytes());assert catalog['digest'].split(':')[1] in log
write('summary.json',summary);write('mismatches.json',findings);write('receipt.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'records':3218,'pairs':1609,'all_pair_and_all_named_subset_checks':len(lists),'mismatches':len(findings),'CSV_byte_exact':True,'summary_byte_exact':True,'report_all_1609_rows_exact':True,'workflow_report_byte_exact':True,'candidate_progress_exact':1609,'catalog_ZIP_upload_digest_exact':True,'cohort_original_rule_and_final_LF_exact':True,'tails_checked':len(tailchecks)})
print(json.dumps({'mismatches':findings[:12],'list_counts':{k:len(v) for k,v in lists.items()},'raw_charged_ratios':{k:v['all_charged']['SGM_ratio'] for k,v in views.items()},'field_categories':fieldcats},indent=2))
