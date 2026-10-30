"""Independent offline R2 DATA review B. No solver imports or native calls."""
from pathlib import Path
import csv,json,math,hashlib,subprocess,sys,collections,datetime,zipfile,io,contextlib,importlib.util,shutil
O=Path(__file__).resolve().parent
W=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=O.parent; D=B/'download/bench-41010901828'; PRE=B/'review-preparation'; RELEASE=W/'report-batch-next'; DECL=W/'book-star-cuts/discopt/release-87540072'
H='255831890a6a446257916e8f9e2df039976a9456'; C='c16c3f4377dcb0c88a1e0a2d314ade7066c65437'; BASE='8740242d1688072bd9b444cc106a5b2370ccad86'; PUB='9b332a9fed93a04c11213296581c923cbefb78e5'
INPUTS={}; COMMANDS=[]
def digest(b): return hashlib.sha256(b).hexdigest()
def read(p,role='input'):
 p=Path(p); b=p.read_bytes(); v={'path':str(p),'sha256':digest(b),'bytes':len(b),'role':role}
 if str(p) in INPUTS: assert INPUTS[str(p)]['sha256']==v['sha256'],str(p)
 else: INPUTS[str(p)]=v
 return b
def js(p,role='input'): return json.loads(read(p,role))
def put(n,v): (O/n).parent.mkdir(parents=True,exist_ok=True); (O/n).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def cmd(args,cwd=None):
 r=subprocess.run(args,cwd=cwd,capture_output=True,check=True); COMMANDS.append({'argv':args,'cwd':str(cwd) if cwd else None,'stdout_sha256':digest(r.stdout),'stderr_sha256':digest(r.stderr),'returncode':r.returncode}); return r.stdout
def save(): put('input-inventory-before.json',INPUTS); put('command-inventory.json',COMMANDS)
def finite(v):
 try: x=float(v); return x if math.isfinite(x) else None
 except (ValueError,TypeError): return None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def classify(r,ref):
 st=r.get('status'); kill=bool(r.get('killed')); sign=-1 if ref['objsense']=='max' else 1
 if st=='error' or st is None and not kill:return 'error'
 p,d=finite(ref['primalbound']),finite(ref['dualbound']); o,b=finite(r.get('objective')),finite(r.get('bound'))
 try: infeas=sign*float(ref['dualbound'])==math.inf
 except(ValueError,TypeError):infeas=False
 if st=='infeasible' and p is not None or infeas and o is not None:return 'wrong'
 if p is not None and b is not None and sign*b>sign*p+tol(p):return 'wrong'
 if d is not None and o is not None and sign*o<sign*d-tol(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if kill else 'unverified'
  if o is None or sign*o>sign*p+tol(p):return 'wrong'
  return 'limit' if kill else 'solved'
 if st=='infeasible': return 'limit' if kill else 'solved' if infeas else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def compare(b,c):
 if b is None or c is None:return int(b is None)-int(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
FIN={'solved','unverified'}
def sgm(xs): return math.exp(sum(math.log1p(x) for x in xs)/len(xs))-1 if xs else None
def mean(xs):return sum(xs)/len(xs) if xs else None
def csvrows(p):return list(csv.DictReader(io.StringIO(read(p).decode())))
def names(p):return [x.strip() for x in read(p).decode().splitlines() if x.strip() and not x.startswith('#')]
def analysis(rows):
 both=[r for r in rows if all(r[a+'_class'] in FIN for a in ('base','cand'))]
 vals=lambda rr,a:[float(r[a+'_time']) if r[a+'_class'] in FIN else 60. for r in rr]
 sb,sc=[sgm(vals(rows,a)) for a in ('base','cand')]; bb,bc=[sgm(vals(both,a)) for a in ('base','cand')]
 gained=[r['instance'] for r in rows if r['cand_class'] in FIN and r['base_class'] not in FIN]; lost=[r['instance'] for r in rows if r['base_class'] in FIN and r['cand_class'] not in FIN]
 return {'n':len(rows),'classes':{a:dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ('base','cand')},'finished':[sum(r[a+'_class'] in FIN for r in rows) for a in ('base','cand')],'gained':gained,'lost':lost,'net':len(gained)-len(lost),'borderline_flips':[r['instance'] for r in rows if r['instance'] in gained+lost and any(r[a+'_class'] in FIN and float(r[a+'_time'])>55 for a in ('base','cand'))],'sgm':[sb,sc],'ratio':sc/sb,'common_finished':len(both),'common_sgm':[bb,bc],'common_ratio':bc/bb if bb else None}
def quality(rows,refs):
 out=[]
 for r in rows:
  if not all(r[a+'_class']=='limit' for a in ('base','cand')):continue
  n=r['instance']; ref=refs[n]; sign=-1 if ref['objsense']=='max' else 1; p=finite(ref['primalbound']); v={a:{k:finite(r[a+'_'+k]) for k in ('objective','bound')} for a in ('base','cand')}
  orient=lambda x:None if x is None else x*sign
  neg=lambda x:None if x is None else -x
  changes={'incumbent':compare(*[orient(v[a]['objective']) for a in ('base','cand')]),'bound':compare(*[neg(orient(v[a]['bound'])) for a in ('base','cand')])}
  gaps={k:[gap(v[a][x],v[a][y]) if k=='final' else gap(v[a][x],p) if p is not None else None for a in ('base','cand')] for k,x,y in [('final','objective','bound'),('primal','objective','bound'),('dual','bound','objective')]}
  adverse=[k for k,z in changes.items() if z==-1]+[k+'_gap' for k,z in gaps.items() if z[0] is not None and z[1]>z[0]]
  out.append({'instance':n,'sense':ref['objsense'],'reference_primal':p,'values':v,'changes':changes,'gaps':gaps,'adverse_reasons':adverse,'lost_incumbent':v['base']['objective'] is not None and v['cand']['objective'] is None,'gained_incumbent':v['base']['objective'] is None and v['cand']['objective'] is not None,'lost_bound':v['base']['bound'] is not None and v['cand']['bound'] is None,'gained_bound':v['base']['bound'] is None and v['cand']['bound'] is not None})
 counts={k:{label:sum(q['changes'][k]==v and not (q['values']['base'][field] is None and q['values']['cand'][field] is None) for q in out) for label,v in [('better',1),('worse',-1),('same',0)]} for k,field in [('incumbent','objective'),('bound','bound')]}
 for k,field in [('incumbent','objective'),('bound','bound')]:counts[k]['missing']=sum(all(q['values'][a][field] is None for a in ('base','cand')) for q in out)
 return {'n':len(out),'with_reference':sum(q['reference_primal'] is not None for q in out),'changes':counts,'incumbents':[sum(q['values'][a]['objective'] is not None for q in out) for a in ('base','cand')],'bounds':[sum(q['values'][a]['bound'] is not None for q in out) for a in ('base','cand')],'mean_gaps':{k:[mean([q['gaps'][k][i] for q in out if q['gaps'][k][i] is not None]) for i in (0,1)] for k in ('final','primal','dual')},'exact_gap_changes':{k:{label:sum(q['gaps'][k][0] is not None and op(q['gaps'][k][1],q['gaps'][k][0]) for q in out) for label,op in [('better',lambda c,b:c<b),('worse',lambda c,b:c>b),('same',lambda c,b:c==b)]} for k in ('final','primal','dual')},'adverse_union':[q['instance'] for q in out if q['adverse_reasons']],'material_scalar_adverse_union':[q['instance'] for q in out if -1 in q['changes'].values()],'missingness':{k:[q['instance'] for q in out if q[k]] for k in ('lost_incumbent','gained_incumbent','lost_bound','gained_bound')},'rows':out}
def main():
 inv=js(PRE/'inventory.json','preparation bindings only'); binding=js(RELEASE/'published-r2-binding.json'); js(RELEASE/'launch-release.json'); read(RELEASE/'book-r2-data-review-updated.txt'); read('/home/sgusev/repo/minlp-bench/PROTOCOL.md')
 checks=[]
 for p,e in inv['file_inventory'].items():
  b=read(p,e['role']); checks.append({'path':p,'sha_match':digest(b)==e['sha256'],'bytes_match':len(b)==e['bytes']})
 put('preparation-hash-checks.json',checks)
 gitinv=[]
 for g in inv['immutable_git_objects']:
  b=cmd(['git','-C',g['repository'],'show',g['commit']+':'+g['path']]); assert digest(b)==g['sha256'] and len(b)==g['bytes']; p=O/'immutable'/g['commit']/g['path']; p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);gitinv.append({**g,'local_copy':str(p),'git_blob':cmd(['git','-C',g['repository'],'rev-parse',g['commit']+':'+g['path']]).decode().strip()})
 put('immutable-source-tool-inventory.json',gitinv)
 for rel,h in {**binding['current_component_files'],**binding['canonical_R2_artifacts'],'report/main.pdf':binding['PDF']['sha256']}.items():
  b=read(R/rel,'actual published report'); assert digest(b)==h
  assert b==cmd(['git','-C',str(R),'show',PUB+':'+rel]),rel
 for key in ('published_verification','actual_report_gate','custody_closeout','protected_inventory'):
  e=binding[key]; assert digest(read(e['path'],'root publication evidence'))==e['sha256']
 refs={r['name']:r for r in csv.DictReader(io.StringIO(read('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').decode()),delimiter=';')}
 full=names(O/'immutable'/H/'sets/full.txt'); assert len(full)==len(set(full))==1609
 pins={x.split()[1]:x.split()[0] for x in read(O/'immutable'/H/'data/minlplib.sha256').decode().splitlines() if x.strip()}
 for n,h in pins.items():assert digest(read(Path('/home/sgusev/minlp-bench-data/minlplib')/n))==h
 intake=js(B/'artifact-intake.json');
 for n,e in intake['files'].items():assert read(D/n)==read(e['canonical']) and digest(read(D/n))==e['sha256'] and len(read(D/n))==e['bytes']
 run=js(D/'run.json'); assert run['arms']['base']['sha']==BASE and run['arms']['base']['opts']=={} and run['arms']['cand']['sha']==C and run['arms']['cand']['opts']=={'DISCOPT_BOOK_CUTS':'1'} and run['bench_commit']==H
 assert [run[k] for k in ('solver','set','time_limit','workers','cpus','memory_mb','shift','results_recipe')]==['discopt','full',60.,24,None,16000,1.,'ef1da1dff85c']
 rows=csvrows(D/'instances.csv'); assert len(rows)==len({r['instance'] for r in rows})==1609 and set(full)=={r['instance'] for r in rows}
 raw=[json.loads(x) for x in read(D/'results.jsonl').decode().splitlines()]; by={(r['name'],r['arm']):r for r in raw}; assert len(raw)==len(by)==3218 and set(by)=={(n,a) for n in full for a in ('base','cand')}
 mismatch=[]; reconstruct=[]
 for r in rows:
  n=r['instance']; ref=refs[n]; rr={'instance':n,'ref_primal':ref.get('primalbound',''),'ref_dual':ref.get('dualbound','')}
  for a in ('base','cand'):
   x=by[n,a]; cl=classify(x,ref); expected={'class':cl,'status':x['status'],'time':round(x['wall'],2),'objective':x['objective'],'bound':x['bound'],'nodes':x['nodes'],'gap':round(gap(finite(x['objective']),finite(x['bound'])),6) if cl=='limit' else None}
   for k,v in expected.items():rr[a+'_'+k]='' if v is None else str(v)
   x['class']=cl
  for k,v in rr.items():
   if r[k]!=v:mismatch.append([n,k,r[k],v])
  reconstruct.append(rr)
 assert not mismatch,mismatch[:10];put('raw-csv-checks.json',{'raw_records':len(raw),'csv_rows':len(rows),'mismatches':mismatch,'fields_verified':list(rows[0]),'cpu_values':dict(collections.Counter(str(x['cpu']) for x in raw)),'recorded_environment':{a:{k:dict(collections.Counter(str(x.get(k)) for x in raw if x['arm']==a)) for k in ('discopt_version','milp_concurrent_cross')} for a in ('base','cand')},'flagged_records':[x for x in raw if x['class'] in ('wrong','error')]})
 leads=names(DECL/'raw-source-leads.txt'); affected=names(DECL/'affected.txt'); assert set(full)==set(affected) and len(affected)==1609 and len(leads)==len(set(leads))==41
 leadrows=[r for r in rows if r['instance'] in leads]
 rawrows=[{**r,**{a+'_time':str(by[r['instance'],a]['wall']) for a in ('base','cand')}} for r in rows]
 q=quality(rows,refs);ql=quality(leadrows,refs);put('quality-full.json',q);put('quality-leads.json',ql)
 for filename,rr in [('all-rows.json',rows),('lead-rows.json',leadrows)]:put(filename,rr)
 flips=[];slow=[]; cost=[]
 for r in rows:
  n=r['instance']; b,c=[by[n,a] for a in ('base','cand')]; ct,bt=float(r['cand_time']),float(r['base_time']); entry={'instance':n,'csv':r,'raw':{'base':b,'cand':c},'wall_delta':c['wall']-b['wall'],'wall_ratio':c['wall']/b['wall'],'csv_ratio':ct/bt if bt else None,'csv_delta':ct-bt}
  if (b['class'] in FIN)!=(c['class'] in FIN):flips.append({**entry,'kind':'gain' if c['class'] in FIN else 'loss','borderline_raw':any(x['class'] in FIN and x['wall']>55 for x in (b,c)),'borderline_csv':any(r[a+'_class'] in FIN and float(r[a+'_time'])>55 for a in ('base','cand'))})
  if c['wall']>2*b['wall'] and c['wall']-b['wall']>5 or ct>2*bt and ct-bt>5:slow.append({**entry,'strict_raw':c['wall']>2*b['wall'] and c['wall']-b['wall']>5,'strict_csv':ct>2*bt and ct-bt>5})
  cost.append({'instance':n,**{a:{**{k:x.get(k) for k in ('wall','load_time','solver_time','rc','killed','status','nodes')},'residual':x['wall']-x['load_time']-x['solver_time'] if all(finite(x.get(k)) is not None for k in ('load_time','solver_time')) else None} for a,x in [('base',b),('cand',c)]},'wall_delta':c['wall']-b['wall']})
 put('flips.json',flips);put('strict-slowdowns.json',slow);put('cost-all-rows.json',cost)
 costs={}
 for a in ('base','cand'):
  aa=[x for x in raw if x['arm']==a]; z={k:{'available':len(xs:=[x[k] for x in aa if finite(x.get(k)) is not None]),'missing':len(aa)-len(xs),'sum':sum(xs),'mean_available':mean(xs),'max':max(xs) if xs else None} for k in ('wall','load_time','solver_time')}
  res=[x[a]['residual'] for x in cost if x[a]['residual'] is not None];z['residual']={'available':len(res),'missing':len(aa)-len(res),'sum':sum(res),'mean_available':mean(res),'max':max(res)}
  z.update({'status_counts':dict(collections.Counter(str(x['status']) for x in aa)),'return_codes':dict(collections.Counter(str(x['rc']) for x in aa)),'over_60':[x for x in aa if x['wall']>60],'over_120':[x for x in aa if x['wall']>120],'finished_over_60':[x for x in aa if x['class'] in FIN and x['wall']>60],'process_risks':[x for x in aa if x['killed'] or x['rc']!=0 or x['status'] in (None,'error','unknown') or finite(x.get('solver_time')) is None]});costs[a]=z
 put('cost-process.json',costs);put('largest-wall-deltas.json',sorted(cost,key=lambda x:x['wall_delta'],reverse=True))
 origin=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911'); obase=[x for x in read(origin/'results.jsonl').decode().splitlines(keepends=True) if json.loads(x)['arm']=='base']; rbase=[x for x in read(D/'results.jsonl').decode().splitlines(keepends=True) if json.loads(x)['arm']=='base']; obr={(x['name'],x['arm']):x for x in map(json.loads,obase)}
 assert obase==rbase; assert all({k:v for k,v in by[key].items() if k!='class'}==v for key,v in obr.items())
 ocsv={r['instance']:r for r in csvrows(origin/'instances.csv')}; fields=[k for k in rows[0] if k.startswith(('base_','ref_')) or k=='instance']; assert all(all(r[k]==ocsv[r['instance']][k] for k in fields) for r in rows)
 orun=js(origin/'run.json');assert orun['base_reused_from'] is None
 for f in ('run.json','summary.json','report.md','instances.csv'):assert read(origin/f)==read(R/'report/data/discopt-count-frontier/40616068911'/f)
 def cachekey(r):return {'solver':r['solver'],'sha':r['arms']['base']['sha'],'recipe':r['results_recipe'],'opts':r['arms']['base']['opts'],'instances':sorted(full),'time_limit':r['time_limit'],'workers':r['workers'],'memory_mb':r['memory_mb'],'cpus':r['cpus'],'host':r['host']}
 assert cachekey(run)==cachekey(orun);assert run['base_reused_from']=={'run':orun['dir'],'measured':orun['finished']}
 put('base-custody.json',{'objects_equal':len(obr),'serialized_lines_equal':len(obase),'csv_rows_equal':len(rows),'csv_fields':fields,'cache_key':cachekey(run),'cache_key_digest16':digest(json.dumps(cachekey(run),sort_keys=True).encode())[:16],'origin_run':orun,'timestamp_role':'naive host run finished metadata, not UTC or BASE-arm finish','server_cache_read':False})
 hist=R/'report/data/discopt-baseline/40441271447';hr=js(hist/'run.json');hh=csvrows(hist/'instances.csv');assert {r['instance'] for r in hh}==set(full)
 put('historical-lead-rows.json',[r for r in hh if r['instance'] in leads]);put('historical-analysis.json',{'run':hr,'full':analysis(hh),'leads':analysis([r for r in hh if r['instance'] in leads]),'quality':quality(hh,refs),'lead_quality':quality([r for r in hh if r['instance'] in leads],refs),'remaining_invariants':{k:run[k]==hr[k] for k in ('solver','set','time_limit','memory_mb','shift','host','platform')},'reference_cells_equal':all(all(r[k]==ocsv[r['instance']][k] for k in ('ref_primal','ref_dual')) for r in hh)})
 census=js(DECL/'structural-census.json');zz=zipfile.ZipFile('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip'); zn={Path(n).stem:n for n in zz.namelist() if n.endswith('.nl')};src=[]
 for x in census['rows']:
  data=zz.read(zn[x['name']]);assert digest(data)==x['input_sha256'] and len(data)==x['bytes'];src.append({'name':x['name'],'sha256':digest(data),'bytes':len(data)})
 put('cohort-source-checks.json',{'primary':len(affected),'leads':len(leads),'input_hash_checks':src,'census_summary':{k:v for k,v in census.items() if k!='rows'},'refusal_counts':dict(collections.Counter(x.get('scan_refusal','scanned') for x in census['rows']))})
 reportout=O/'regenerated';reportout.mkdir(exist_ok=True)
 for f in ('run.json','results.jsonl'): (reportout/f).write_bytes(read(D/f))
 hp=O/'immutable'/H/'bench.py';spec=importlib.util.spec_from_file_location('measured_bench',hp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);mod.DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
 with contextlib.redirect_stdout(io.StringIO()):mod.report(reportout)
 regen={f:read(D/f)==(reportout/f).read_bytes() for f in ('instances.csv','summary.json','report.md')};assert all(regen.values())
 ind={'phase':'independent raw/CSV derivation complete before author analysis reads','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'full':analysis(rows),'primary':analysis(rows),'leads':analysis(leadrows),'raw_precision':analysis(rawrows),'loss_count':len(flips),'strict_slowdowns_count':len(slow),'quality_summary':{k:v for k,v in q.items() if k!='rows'},'lead_quality_summary':{k:v for k,v in ql.items() if k!='rows'},'regeneration_exact':regen,'sum_wall_delta':costs['cand']['wall']['sum']-costs['base']['wall']['sum'],'all_preparation_checks_pass':all(x['sha_match'] and x['bytes_match'] for x in checks)}
 put('independent-results.json',ind);save();print(json.dumps(ind,indent=2));print('COST',json.dumps({a:{k:v for k,v in c.items() if not isinstance(v,list)} for a,c in costs.items()},indent=2));print('SLOW',[(x['instance'],x['raw']['base']['wall'],x['raw']['cand']['wall'],x['csv']['base_class'],x['csv']['cand_class']) for x in slow])
if __name__=='__main__':main()
