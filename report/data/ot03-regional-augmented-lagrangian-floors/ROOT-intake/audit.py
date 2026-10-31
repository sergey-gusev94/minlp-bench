from pathlib import Path
from fractions import Fraction as F
import collections,datetime,hashlib,json,re,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'theory/regional-augmented-lagrangian-floors'
O=B/'ot03-root-intake-20261031/independent'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,value):(O/name).write_text(json.dumps(value,indent=2)+'\n')
checks=[]
def ck(name,value,details=None):
    checks.append({'check':name,'pass':bool(value),**({'details':details} if details is not None else {})})
    if not value:raise AssertionError(name)
def checked_members(name):
    v=json.loads((P/name).read_text());rows=v['files'];seen=set()
    for x in rows:
        n=x['path'];ck(name+' unique '+n,n not in seen);seen.add(n)
        f=P/n;ck(name+' bytes '+n,f.is_file() and f.stat().st_size==x['bytes'] and sha(f)==x['sha256'])
    return v,seen
head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()
index=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z'])
ck('expected current report HEAD',head=='2f11576658e1530b344c488e4b1d0f5e78abfb66')
(O/'entry-index-paths.bin').write_bytes(index)
seal=json.loads((P/'seal.json').read_text())
ck('outer manifest binding',sha(P/'manifest.json')==seal['manifest_sha256'])
ck('core binding',sha(P/'core-sha256.json')==seal['core_sha256']=='47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b')
outer,physical_members=checked_members('manifest.json')
core,core_members=checked_members('core-sha256.json')
evidence,evidence_members=checked_members('evidence-manifest.json')
actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}
ck('complete physical file coverage',actual==physical_members|{'manifest.json','seal.json'})
ck('acyclic outer controls',outer['exclusions']==['manifest.json','seal.json'])
ck('fifteen core entries',len(core_members)==15)
for x in seal['reviews']:ck('final review hash '+x['path'],sha(P/x['path'])==x['sha256'])
for who in ['A','B']:
    v=json.loads((P/f'reviews/{who}/final-binding.json').read_text())
    ck('final '+who+' PASS',v['verdict']=='PASS')
    ck('final '+who+' same core',v.get('core_sha256',v.get('core_manifest_sha256'))==seal['core_sha256'])
    ck('final '+who+' exact reviewed core set',v['reviewed_core_files']==core['files'])
results=json.loads((P/'exact-results.json').read_text())
ck('saved final42 named substantive checks',results['status']=='PASS' and results['checks']==42 and len(results['results'])==42 and all(x['status']=='PASS' for x in results['results']))
ck('saved checker binding',results['checker_sha256']==sha(P/'check_exact.py'))
ck('same two complete original lifted model maps',[x['id'] for x in results['model_maps']]==['M1','M2'])
for who,name in [('A','reviews/A/revision2/exact-results.json'),('B','reviews/B/round2-exact-results.json')]:
    f=P/name
    if not f.exists():
        hits=[x for x in (P/f'reviews/{who}').rglob('*.json') if x.read_bytes()==(P/'exact-results.json').read_bytes()]
        ck('saved '+who+' exact final replay exists',bool(hits));f=hits[0]
    ck('saved '+who+' final replay byteidentity',f.read_bytes()==(P/'exact-results.json').read_bytes())
    save('saved-replay-'+who+'.json',{'path':str(f.relative_to(P)),'sha256':sha(f),'not_executed_by_intake':True})
old=P/'history/rejected-50-check-candidate/exact-results.json';oldv=json.loads(old.read_text())
ck('rejected50 candidate preserved',oldv['checks']==50 and len(oldv['results'])==50)
oldnames={x['name'] for x in oldv['results']};newnames={x['name'] for x in results['results']}
ck('only eight prior check names removed',newnames<=oldnames and len(oldnames-newnames)==8)
ck('remaining42 result records unchanged',[x for x in oldv['results'] if x['name'] in newnames]==results['results'])
history=json.loads((P/'history-map.json').read_text());records=history['records']
ck('history identity inventory3848',len(records)==3848 and not history['parse_errors'])
perarm=collections.Counter()
for x in records:
    ck('history exact '+x['retained'],sha(P/x['retained'])==x['sha256'])
    original=json.loads((P/x['retained']).read_text());ck('history option identity '+x['retained'],original.get('discopt_file')==x['discopt_file'] and original.get('solve_opts')==x['solve_opts'] and original.get('env')==x['env'])
    perarm[x['arm']]+=1
ck('five paired identities',len(history['pair_maps'])==5 and all(x['identical_names'] and x['off_count']==x['on_count'] for x in history['pair_maps'].values()))
capture=[]
for x in json.loads((P/'inputs/source-map.json').read_text()):
    f=P/'inputs/source'/x['solver']/x['path'];data=f.read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    ck('root selected source '+x['solver']+'/'+x['path'],len(data)==x['bytes'] and hashlib.sha256(data).hexdigest()==x['sha256'] and blob==x['blob']);capture.append({'origin':'root','solver':x['solver'],'commit':x['commit'],'path':x['path'],'blob':blob,'sha256':sha(f)})
log=json.loads((P/'reviews/B/capture-log.json').read_text())
for x in log:
    out=P/'reviews/B'/x['stdout'];ck('B source/capture bytes '+x['stdout'],x['returncode']==0 and sha(out)==x['sha256'])
    if 'blob' in x:
        data=out.read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();ck('B Git blob '+x['stdout'],blob==x['blob']);capture.append({'origin':'B','stdout':x['stdout'],'blob':blob,'sha256':sha(out)})
ck('26 independent selected Git capture records',len(capture)==26)
trees={solver:{} for solver in ['discopt','scip']}
for solver in trees:
    for s in (P/f'reviews/B/{solver}-tree.txt').read_text().splitlines():
        meta,path=s.split('\t',1);mode,kind,blob=meta.split();trees[solver][path]=blob
for x in capture:
    if x['origin']=='root':solver=x['solver'];path=x['path']
    else:
        solver,path=x['stdout'].split('/',2)[1:]
    ck('exact frozen tree membership '+solver+'/'+path,trees[solver].get(path)==x['blob'])
status=json.loads((P/'status.json').read_text())
ck('explicit deferral/readiness',not status['ready_for_code'] and status['report_integration_pending'] and not status['native_speed_established'] and not status['new_nondominated_solver_payoff_established'])
ck('independent per-solver deferrals',all(status[s]['affected_source_authenticity']=='PASS' and status[s]['total_payoff']=='deferred' for s in ['discopt','scip']))
# Tiny fresh exact sanity calculations of the two published domination claims.
m1=F(1,2048)**2/2;price=F(31,32)*F(1,2048)
ck('M1 bound/price exact',m1==F(1,8388608) and price==F(31,65536) and price>m1>0)
def min_quad(g,d,l,u):
    pts=[l,u]
    if d and l<=-g/d<=u:pts.append(-g/d)
    return min(g*v+d*v*v/2 for v in pts)
m2=F(129,8192)+min_quad(F(65,256),F(1),F(-1,16),F(1,8))+min_quad(F(-1,64),F(1,2),F(-1,16),F(1,8))
tangent=F(129,8192)+min_quad(F(65,256),0,F(-1,16),F(1,8))+min_quad(F(-1,64),0,F(-1,16),F(1,8))
ck('M2 tangent/curvature/image exact',tangent==F(-17,8192) and m2==F(13,8192) and F(1,256)>m2>F(1,1024)>tangent)
readback=json.loads((P/'render/readback.json').read_text());ck('final PDF readback binding',readback['pdf_sha256']==sha(P/'report-ready.pdf') and readback['text_sha256']==sha(P/'render/report-ready.txt') and readback['pages']==8)
for x in readback['images']:ck('author rendered page '+x['path'],sha(P/x['path'])==x['sha256'] and (P/x['path']).stat().st_size==x['bytes'])
proc=subprocess.run(['pdftotext','-layout',str(P/'report-ready.pdf'),str(O/'fresh-pdf-text.txt')],capture_output=True)
(O/'pdftotext.stderr').write_bytes(proc.stderr);ck('fresh PDF text identity',proc.returncode==0 and (O/'fresh-pdf-text.txt').read_bytes()==(P/'render/report-ready.txt').read_bytes())
tex=(P/'report-ready.tex').read_bytes();start=tex.index(b'\\maketitle')+len(b'\\maketitle');end=tex.rindex(b'\\end{document}');body=tex[start:end]
(O/'exact-article-body.tex').write_bytes(body)
prefix=tex[:start].decode();bodystr=body.decode()
save('body-extraction.json',{'source_sha256':sha(P/'report-ready.tex'),'prefix_bytes':start,'body_bytes':len(body),'suffix_bytes':len(tex)-end,'body_sha256':hashlib.sha256(body).hexdigest(),'exact_inverse':tex[:start]+body+tex[end:]==tex,'standalone_preamble_macros':re.findall(r'\\(?:newcommand|newtheorem)[^\n]*',prefix),'labels':re.findall(r'\\label\{([^}]+)\}',bodystr),'theorem_envs':sorted(set(re.findall(r'\\begin\{(theorem|proposition|lemma)\}',bodystr)))})
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(index.decode().split('\0'))
for n,v in protected.items():ck('protected exact UNSTAGED '+n,sha(R/n)==v and n not in staged)
ck('index unchanged',subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z'])==index)
inventory={str(f.relative_to(P)):{'bytes':f.stat().st_size,'sha256':sha(f)} for f in P.rglob('*') if f.is_file()}
save('packet-input-inventory.json',inventory)
save('source-authentication.json',{'captures':capture,'scope':'Exact captured bytes/Git blob headers and frozen tree membership; no new mutable/current-native/consumer or transitive-source approval'})
save('checks.json',checks)
save('audit-summary.json',{'status':'PASS','checks':len(checks),'outer_members':len(physical_members),'physical_files':len(actual),'core_entries':len(core_members),'frozen_evidence_members':len(evidence_members),'source_Git_capture_records':len(capture),'history_records_including_dispatch':len(records),'historical_dispatch_records':sum(x['file_stem']=='dispatch' for x in records),'perarm_records':dict(perarm),'saved_exact_checks':42,'normalization_body_bytes':len(body),'body_sha256':hashlib.sha256(body).hexdigest(),'new_saved_program_or_native_execution':False,'protected_exact_UNSTAGED':476})
print(json.dumps({'status':'PASS','checks':len(checks),'outer_members':len(physical_members),'physical_files':len(actual),'core':len(core_members),'evidence':len(evidence_members),'source_captures':len(capture),'body_bytes':len(body),'body_sha256':hashlib.sha256(body).hexdigest()}))
