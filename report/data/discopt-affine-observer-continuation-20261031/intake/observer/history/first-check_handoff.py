from pathlib import Path
from fractions import Fraction
import hashlib,json,math,subprocess,tarfile,datetime,os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'diagnostics/discopt-root-transaction-observer';O=B/'affine-observer-next-intake-20261031/observer';R=Path('/home/sgusev/worktrees/minlp-campaign-report');G=Path('/home/sgusev/repo/discopt-dev')
base='8740242d1688072bd9b444cc106a5b2370ccad86';diag='6ace0e94f9a0a1ea5a2e31e7e6936fd82212e449'
checks=[];cache={}
def check(name,ok,detail=None):
 checks.append({'name':name,'pass':bool(ok),**({'detail':detail} if detail is not None else {})})
 assert ok,name

def h(p):
 p=Path(p);s=p.stat();key=(str(p),s.st_size,s.st_mtime_ns)
 if key not in cache:
  hh=hashlib.sha256()
  with p.open('rb') as f:
   while part:=f.read(1024*1024):hh.update(part)
  cache[key]=hh.hexdigest()
 return cache[key]
def bind(p,v,name=None):
 check(name or str(p),p.stat().st_size==v['bytes'] and h(p)==v['sha256'])
def load(n):return json.loads((P/n).read_text())
def git(*args):return subprocess.check_output(['git','-C',str(G),*args])
c=load('completion.json');target=load('review-target.json');receipt=load('receipt.json')
for name,key in [('review-target.json','target'),('receipt.json','receipt'),('report.md','report'),('report-ready.tex','report_ready_tex')]:bind(P/name,c[key],name)
for which in ['a','b']:bind(P/c['two_independent_scoped_reviews'][which]['path'],c['two_independent_scoped_reviews'][which],which+' review')
for name,tree in [('target',target),('receipt',receipt)]:
 for rel,v in tree['files'].items():bind(P/rel,v,name+':'+rel)
for which,name in [('a','review.json'),('b','receipt.json')]:
 rr=load('reviews/'+which+'/'+name)
 check(which+' scoped PASS',rr['verdict'].startswith('PASS'))
 th=rr['target_sha256'] if 'target_sha256' in rr else rr['target']['sha256'];check(which+' identical target',th==c['target']['sha256'])
 for rel,v in rr['files'].items():bind(P/'reviews'/which/rel,v,which+' closure:'+rel)
check('direct immutable parent',git('rev-parse',diag+'^').decode().strip()==base)
changed=git('diff-tree','--no-commit-id','--name-only','-r',diag).decode().splitlines();saved=sorted(str(p.relative_to(P/'source')) for p in (P/'source').rglob('*') if p.is_file());check('six changed source set',sorted(changed)==saved and len(saved)==6)
for rel in saved:check('immutable source:'+rel,git('show',diag+':'+rel)==(P/'source'/rel).read_bytes())
check('exact immutable diff',git('-c','core.abbrev=8','diff','--no-ext-diff','--no-color',base,diag)==(P/'source.diff').read_bytes())
archive_counts={}
for commit,name in [(base,'baseline-source.tar'),(diag,'diagnostic-source.tar')]:
 entries={}
 for raw in git('ls-tree','-rz','--full-tree',commit).split(b'\0'):
  if not raw:continue
  head,rel=raw.split(b'\t',1);mode,typ,oid=head.split();entries[rel.decode()]=(mode.decode(),oid.decode())
 seen=set()
 with tarfile.open(P/name,'r:') as tar:
  for ti in tar:
   if ti.isdir():continue
   check(name+' known member:'+ti.name,ti.name in entries)
   data=ti.linkname.encode() if ti.issym() else tar.extractfile(ti).read()
   oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
   check(name+' git blob:'+ti.name,oid==entries[ti.name][1]);seen.add(ti.name)
 check(name+' complete',seen==set(entries));archive_counts[name]=len(seen)
for stem in ['reference','observer']:
 br=load(stem+'-build-receipt.json')
 for rel,v in br['objects'].items():bind(P/('build-'+stem)/rel,v,stem+' object:'+rel)
 for key,name in [('lock','Cargo.lock'),('host','host.json')]:bind(P/name,br[key],stem+' '+key)
 if stem=='observer':
  for rel,v in br['source'].items():bind(P/'source'/rel,v,stem+' captured source:'+rel)
 else:bind(P/'baseline-source.tar',br['source'],'reference baseline source')
for rel,v in load('compiler-closure.json')['files'].items():bind(Path(rel),v,'current toolchain input:'+rel)
for key,v in load('toolchain-binaries.json').items():bind(Path(v['path']),v,'current executable identity:'+key)
old=load('custody-before.json');external=0;working_skipped=0
for rel,v in old['files'].items():
 if Path(rel).is_relative_to(G):working_skipped+=1;continue
 if 'link' in v:check('external link:'+rel,os.readlink(rel)==v['link'])
 else:bind(Path(rel),v,'current preserved external:'+rel)
 external+=1
check('saved restoration head',load('custody-after.json')['head']==c['restored_clean_head']==old['head'])
check('saved restoration limitations',not load('custody-after.json')['mismatches'] and load('custody-after.json')['status_clean'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for rel,sha in pro.items():check('protected:'+rel,h(R/rel)==sha and rel not in staged)
maths={};checkpoint_count=0;certs=0
for source in ['nvs13','nvs18']:
 data=load(source+'-probe.json');call=data['calls'][0];spec=call['spec_and_options'];before,after=call['observations'];n=spec['n_cols']
 bind(Path(data['input']['path']),data['input'],source+' authentic input')
 for o in [before,after,load(source+'-observer-control.json')['calls'][0]['observations'][0]]:
  checkpoint_count+=1;m=o['m'];nt=o['n'];cp=o['col_ptr'];ri=o['row_idx'];vv=o['vals']
  check(source+' complete shape '+o['checkpoint'],nt==n+m and len(o['x'])==nt and len(o['dual'])==m and len(cp)==nt+1 and cp[0]==0 and cp[-1]==len(ri)==len(vv) and all(0<=k<m for k in ri) and all(a<=b for a,b in zip(cp,cp[1:])) and len(o['b'])==m and all(len(o[k])==nt for k in ['l','u','c','end_col_status']))
  check(source+' full basis '+o['checkpoint'],len(o['end_basic_vars'])==m and len(set(o['end_basic_vars']))==m and set(o['end_basic_vars'])=={i for i,s in enumerate(o['end_col_status']) if s==0})
  # Every active appended row is present at the actual matrix suffix.
  rowmap={r:{} for r in range(m)}
  for col in range(nt):
   for k in range(cp[col],cp[col+1]):rowmap[ri[k]][col]=vv[k]
  for k,(cols,coeffs,rhs) in enumerate(o['cut_rows']):
   idx=m-len(o['cut_rows'])+k;expected=dict(zip(cols,coeffs));expected[n+idx]=1.0
   check(source+' actual cut '+str(k)+' '+o['checkpoint'],{a:b for a,b in rowmap[idx].items() if b}!={})
   check(source+' cut bytes '+str(k)+' '+o['checkpoint'],{a:b for a,b in rowmap[idx].items() if b}=={a:b for a,b in expected.items() if b} and o['b'][idx]==rhs)
 check(source+' warm basis extension',after['actual_start_basic_vars']==before['end_basic_vars']+list(range(before['n'],after['n'])) and after['actual_start_col_status']==before['end_col_status']+[0]*8)
 check(source+' exact row count',after['m']==before['m']+8 and after['n']==before['n']+8 and len(after['probe_certificates'])==8)
 check(source+' paid work',after['probe_paid_work']==[after['checkpoint_lp_solves']-before['checkpoint_lp_solves'],after['checkpoint_pivots']-before['checkpoint_pivots']])
 squares=dict(zip(spec['term_i'],spec['term_out']))
 for cert in after['probe_certificates']:
  i,j,ci,vi,vj,cols,coefs,rhs=cert;certs+=1
  expected={i:Fraction(-2*ci*vi,2**32),squares[i]:Fraction(-vi*vi,2**32)}
  if j is not None:
   out=None
   for k,w in enumerate(spec['blf_w']):
    ia=spec['blf_a_cols'][spec['blf_a_ptr'][k]:spec['blf_a_ptr'][k+1]];jb=spec['blf_b_cols'][spec['blf_b_ptr'][k]:spec['blf_b_ptr'][k+1]]
    if ia==[i] and jb==[j] or ia==[j] and jb==[i]:out=w;break
   check(source+' product owner '+str(certs),out is not None)
   expected.update({j:Fraction(-2*ci*vj,2**32),squares[j]:Fraction(-vj*vj,2**32),out:Fraction(-2*vi*vj,2**32)})
  check(source+' exact certificate '+str(certs),dict(zip(cols,map(Fraction,coefs)))==expected and Fraction(rhs)==Fraction(ci*ci,2**32))
  gap=sum(Fraction(a)*Fraction(before['x'][k]) for k,a in zip(cols,coefs))-Fraction(rhs)
  check(source+' strict exact current violation '+str(certs),gap>0)
 delta=after['obj']-before['obj'];bd=after['bound']-before['bound'];maths[source]={'objective_delta':delta,'objective_ULPs':delta/math.ulp(before['obj']),'safe_bound_delta':bd,'safe_bound_ULPs':bd/math.ulp(before['bound']),'pre_primal_minus_safe_bound':before['obj']-before['bound'],'row_stages':after['probe_stages'],'paid_work':after['probe_paid_work']}
 check(source+' objective roundoff scale',abs(delta)<=2*math.ulp(before['obj']))
 check(source+' bound delta below preexisting primal-safe discrepancy',0<=bd<before['obj']-before['bound'])
q=c['quota'];check('disclosed actual quota',q['processes']==9 and q['solves']==8 and q['extra']==29 and all(q[k]<=q['limits'][k] for k in ['processes','solves','extra']))
j=[json.loads(l) for l in (P/'journal.jsonl').read_text().splitlines() if l.strip()];reservations=[e for e in j if e.get('event')=='reserve_before_launch'];charged={k:sum(e['charge'][k] for e in reservations) for k in ['processes','solves','extra']};check('original reservations',charged=={'processes':9,'solves':8,'extra':27})
check('post-execution correction disclosed',q['delivery_correction']==2 and q['original_extra_reserved']==27)
check('ready for code held',not c['ready_for_code'] and c['both_solver_feature_comparison_holds']=='RETAINED')
(O/'check-results.json').write_text(json.dumps({'schema':1,'status':'PASS','checks':checks,'aggregate':{'passed':len(checks),'target_files':len(target['files']),'receipt_files':len(receipt['files']),'archive_counts':archive_counts,'current_external_records_verified':external,'mutable_source_working_records_not_rechecked':working_skipped,'protected_exact_UNSTAGED':len(pro),'checkpoints':checkpoint_count,'certificates':certs},'numerical_interpretation':maths,'no_saved_program_execution_or_import':True,'no_native_process_or_solve':True},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'math':maths,'archives':archive_counts}))
