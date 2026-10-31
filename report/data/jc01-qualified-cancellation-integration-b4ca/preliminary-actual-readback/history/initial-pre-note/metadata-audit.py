from pathlib import Path
from collections import Counter
from fractions import Fraction
import datetime,hashlib,json,re,subprocess,zipfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
RR=Path('/home/sgusev/worktrees/minlp-campaign-report');R=RR/'report';O=B/'jc01-qualified-cancellation-actual-readback'
P=B/'report-jc01-code-proposal-41125218340';Q=B/'report-affine-cancellation-proposal-b4ca';N=R/'data/jc01-qualified-cancellation-integration-b4ca'
checks=[];cache={};identities={}
def digest(p):
 p=Path(p)
 if p not in cache:
  h=hashlib.sha256()
  with p.open('rb') as f:
   for b in iter(lambda:f.read(1048576),b''):h.update(b)
  cache[p]={'bytes':p.stat().st_size,'sha256':h.hexdigest()}
 return cache[p]
def check(name,ok,detail=None):
 checks.append({'check':name,'pass':bool(ok),'detail':detail})
def match(p,d):return p.is_file() and all(digest(p).get(k)==d[k] for k in ['bytes','sha256'] if k in d)
def read(p):return json.loads(p.read_text())
def keep(p,rel):
 dst=O/'audit-inputs'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(p.read_bytes());identities[str(p)] = digest(p)
for code,p,expected in [('P',P,'1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'),('Q',Q,'f678c26b93111471b32e2dddcaec1128a4ce2e79cc38f601fddac3746661ebe4')]:
 seal=read(p/'seal.json');check(code+' seal digest',digest(p/'seal.json')['sha256']==expected)
 check(code+' SEAL.sha256 binding',(p/'SEAL.sha256').read_text().strip()==expected+'  seal.json')
 failures=[x['path'] for x in seal['files'] if not match(p/x['path'],x)]
 expectedfiles={x['path'] for x in seal['files']}|{'seal.json','SEAL.sha256'}
 actualfiles={str(x.relative_to(p)) for x in p.rglob('*') if x.is_file()}
 check(code+' exhaustive sealed file set',actualfiles==expectedfiles,{'expected':len(expectedfiles),'actual':len(actualfiles),'extra':sorted(actualfiles-expectedfiles),'missing':sorted(expectedfiles-actualfiles)})
 check(code+' sealed payload bytes',not failures,{'checked':len(seal['files']),'failures':failures})
 app=read(p/'application-manifest.json')
 new=[x for x in app['files'] if x['action']=='new_file'];failures=[x['path'] for x in new if not match(RR/x['path'],x)]
 check(code+' exact installed new files',not failures,{'checked':len(new),'failures':failures})
 req=app.get('required_existing_files',app.get('required_existing_files_after_code_application',[]));failures=[x['path'] for x in req if not match(RR/x['path'],x)]
 check(code+' required reused/dependency files',not failures,{'checked':len(req),'failures':failures})
 for rel in ['seal.json','SEAL.sha256','ROOT-APPLY.md','application-manifest.json','owner-append.tex']:
  keep(p/rel,code+'/'+rel)
pre=(P/'support/owner-preimage.tex').read_bytes();psuffix=(P/'owner-append.tex').read_bytes();ppost=(P/'proposed/report/chapters/jc01-cardinality-anchors.tex').read_bytes()
qpre=(Q/'support/required-future-owner-preimage.tex').read_bytes();qsuffix=(Q/'owner-append.tex').read_bytes();qpost=(Q/'proposed/report/chapters/jc01-cardinality-anchors.tex').read_bytes();rootappend=(N/'ROOT-owner-append.tex').read_bytes();owner=(R/'chapters/jc01-cardinality-anchors.tex').read_bytes()
check('P append exact',ppost==pre+psuffix,{'preimage_bytes':len(pre),'append_bytes':len(psuffix),'postimage_bytes':len(ppost)})
check('P to Q future prefix exact',ppost==qpre)
check('Q append exact',qpost==qpre+qsuffix,{'preimage_bytes':len(qpre),'append_bytes':len(qsuffix),'postimage_bytes':len(qpost)})
check('Final owner equals complete Q plus ROOT EOF',owner==qpost+rootappend,{'Q_bytes':len(qpost),'ROOT_append_bytes':len(rootappend),'final_owner_bytes':len(owner),'final_owner_sha256':hashlib.sha256(owner).hexdigest()})
for rel,d in read(P/'application-manifest.json')['unchanged_scientific_leaves'].items():check('Unchanged original scientific leaf '+rel,match(RR/rel,d),digest(RR/rel))
codeleaf=read(P/'application-manifest.json')['scientific_leaf'];check('Full qualified source leaf exact',match(RR/codeleaf['path'],codeleaf),codeleaf)
for t in read(R/'data/jc01-affine-cancellation-b4ca/source-body-transformations.json'):
 original=RR/t['original_path'];component=RR/t['component_path'];raw=original.read_bytes();start=t['body_byte_start_inclusive'];end=t['body_byte_end_exclusive'];body=component.read_bytes()
 check(t['root']+' complete original identity',match(original,t['original']))
 check(t['root']+' exact complete body slice',body==raw[start:end] and match(component,t['component']),{'start_inclusive':start,'end_exclusive':end,'body_bytes':len(body),'body_sha256':digest(component)['sha256']})
 check(t['root']+' omitted preamble/trailer identities',{'bytes':len(raw[:start]),'sha256':hashlib.sha256(raw[:start]).hexdigest()}==t['preamble'] and {'bytes':len(raw[end:]),'sha256':hashlib.sha256(raw[end:]).hexdigest()}==t['trailer'])
 for role,p in [('original',original),('component',component)]:keep(p,'science/'+t['root']+'-'+role+'.tex')
transport=read(N/'private-proposals-transport.json');failures=[x['path'] for x in transport['files'] if not match(RR/x['path'],x)]
check('All private original copies exact',not failures,{'files':len(transport['files']),'failures':failures})
failures=[x['original'] for x in transport['files'] if not match(Path(x['original']),x)]
check('Private custody originals independently match',not failures,{'files':len(transport['files']),'failures':failures})
protected=read(B/'preserved-worktree.json');failures=[rel for rel,h in protected['files'].items() if not (Path(protected['root'])/rel).is_file() or digest(Path(protected['root'])/rel)['sha256']!=h]
staged=subprocess.run(['git','-C',str(RR),'diff','--cached','--name-only','-z'],capture_output=True,check=True).stdout.decode().split('\0');stagedprotected=sorted(set(staged)&set(protected['files']))
check('All 476 protected files unchanged',len(protected['files'])==476 and not failures,{'files':len(protected['files']),'failures':failures})
check('All protected files unstaged',not stagedprotected,{'staged_protected':stagedprotected})
keep(B/'preserved-worktree.json','preserved-worktree.json')
# Traverse only static project TeX includes. Content of the VerbatimInput remains data.
counts=Counter();edges=[];missing=[];cycles=[];inputfiles={}
pattern=re.compile(r'\\(include|input)\s*\{([^}]+)\}')
def walk(p,stack=()):
 rel=str(p.relative_to(R));counts[rel]+=1
 if p in stack:cycles.append([str(x) for x in (*stack,p)]);return
 if not p.is_file():missing.append(rel);return
 txt=p.read_text();inputfiles[rel]=digest(p)
 txt=re.sub(r'(?<!\\)%[^\n]*','',txt)
 for m in pattern.finditer(txt):
  child=R/(m.group(2) if Path(m.group(2)).suffix else m.group(2)+'.tex');edges.append({'from':rel,'to':str(child.relative_to(R)),'kind':m.group(1)});walk(child,(*stack,p))
walk(R/'main.tex')
assigned=['chapters/jc01-cardinality-anchors.tex']+[str(p.relative_to(R)) for p in sorted((R/'chapters/evidence').glob('*jc01*.tex'))]+['chapters/evidence/current-work-remaining.tex','chapters/development-status.tex']
check('Every JC01 leaf expands once in actual static graph',all(counts[x]==1 for x in assigned),{x:counts[x] for x in assigned})
check('Static actual include graph no missing inputs or cycles',not missing and not cycles,{'missing':missing,'cycles':cycles,'unique_TeX_inputs':len(inputfiles)})
fls=(R/'main.fls').read_text();flsinputs=[]
for line in fls.splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=p if p.is_absolute() else R/p
 try:rel=str(p.resolve().relative_to(R.resolve()))
 except ValueError:continue
 if rel not in flsinputs:flsinputs.append(rel)
check('Actual compiler recorder contains all assigned sources',set(assigned)<=set(flsinputs),{'missing':sorted(set(assigned)-set(flsinputs))})
check('Compiler JC01 owner is actual source only',not any('jc01-cardinality-anchors.tex' in line and not line.endswith(('chapters/jc01-cardinality-anchors.tex','chapters/evidence/jc01-cardinality-anchors.tex')) for line in flsinputs))
log=(R/'main.log').read_text(errors='replace');warnings=[x for x in log.splitlines() if 'Warning:' in x]
check('Actual build layout/reference/glyph diagnostics clean',not any(re.search(s,log,re.I) for s in ['Overfull','Undefined control sequence','undefined references','Reference .* undefined','Missing character','multiply defined','^!', 'Emergency stop']),{'warnings':warnings})
check('Actual calc support present',r'\usepackage{calc}' in (R/'main.tex').read_text())
# Bind current-source and compiler metadata without executing any archived code.
for rel in ['main.tex','main.log','main.fls','main.aux','main.toc','README.md','data/jc01-qualified-cancellation-integration-b4ca/ROOT-application.json','data/jc01-qualified-cancellation-integration-b4ca/metadata-delta.json','data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json','data/jc01-qualified-cancellation-integration-b4ca/private-proposals-transport.json','data/jc01-affine-cancellation-b4ca/source-body-transformations.json']:
 keep(R/rel,'actual/'+rel)
(O/'actual-static-include-graph.json').write_text(json.dumps({'inputs':inputfiles,'expansion_counts':dict(counts),'edges':edges},indent=2)+'\n')
# Active metadata delta: compare the whole JSON rather than infer unchanged admissions.
old=read(N/'preimages/tranche.json');new=read(R/'data/measured-topic-extension/tranche.json');delta=read(N/'metadata-delta.json')
expected=json.loads(json.dumps(old))
for row in expected['pending']:
 if row['topic_id']=='jc01-common-scalar-cardinality-anchors':row['solvers']['discopt']='qualified-unmeasured'
check('Only authorized existing JC01 tranche slot changes',new==expected)
check('Metadata delta pins exact old/new tranche',digest(N/'preimages/tranche.json')['sha256']==delta['old_tranche_sha256'] and digest(R/'data/measured-topic-extension/tranche.json')['sha256']==delta['new_tranche_sha256'])
tool=(R/'tools/measured_extension.py').read_text();check('Active report checker pin matches delta',delta['new_tranche_sha256'] in tool)
plan=read(N/'work-remaining.json');pc=plan['counts'];calculated=Counter(row['full_report_theory_packet'] for row in plan['families']);slots={solver:dict(Counter(row['ports'][solver] for row in plan['families'])) for solver in ['discopt','scip']}
check('27/18 family classification and 90 slots',len(plan['families'])==45 and calculated[True]==27 and calculated[False]==18 and all(sum(x.values())==45 for x in slots.values()),{'family_counts':dict(calculated),'per_solver':slots})
check('5+2+47+36 count decomposition',pc==delta['counts'] and sum(pc[k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families'])==90)
# Five originals are acquisition custody only; no numerical DATA assessment.
D=R/'data/discopt-jc01-pending-results-41125218340';run=read(D/'canonical/run.json');workflow=read(D/'acquisition/workflow-run.json');download=read(D/'acquisition/download-receipt.json')
check('Workflow completed success at captured metadata',workflow['id']==41125218340 and workflow['status']=='completed' and workflow['conclusion']=='success')
check('Acquired run source/profile metadata match current context',run['arms']['cand']['sha']=='bd5948afd2051bf44833dd07fbbbf405dbbea83c' and run['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE':'1'} and run['set']=='full' and run['time_limit']==60 and run['workers']==24 and run['cpus'] is None and run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and '40616068911-discopt-full' in run['base_reused_from']['run'])
archive=D/'acquisition/artifact-13013710485.zip';check('Downloaded immutable archive identity',digest(archive)=={'bytes':download['zip_bytes'],'sha256':download['zip_sha256']})
with zipfile.ZipFile(archive) as z:
 files={p.name:p for p in (D/'canonical').iterdir() if p.is_file()};rows=[]
 for name,p in sorted(files.items()):
  candidates=[n for n in z.namelist() if Path(n).name==name]
  rows.append({'name':name,'archive_entries':candidates,'exact':len(candidates)==1 and z.read(candidates[0])==p.read_bytes()})
 check('Five canonical originals exactly match immutable archive',len(files)==5 and all(x['exact'] for x in rows),rows)
for rel in ['canonical/run.json','acquisition/workflow-run.json','acquisition/download-receipt.json']:
 keep(D/rel,'acquisition/'+rel)
# Independently authored exact arithmetic, without importing any saved scientific source.
M=2**53;rows=[]
for x0 in [3,6]:
 for x1 in [3,6]:
  a=int(x0==3);f=Fraction(6000,x0)+Fraction(12000,x1);exact=((Fraction(M)*a+a)-Fraction(M)*a)-a;floating=((float(M)*a+a)-float(M)*a)-a
  rows.append({'x0':x0,'x1':x1,'budget_feasible':x0+x1<=9,'exact_objective':str(f),'exact_cancellation':str(exact),'nested_binary64_cancellation':floating})
feasible=[r for r in rows if r['budget_feasible']];mins=[min(Fraction(c,d)+455*d for d in [3,6]) for c in [6000,12000]];lower=sum(mins)-455*9
check('Independent finite proof: exact optimum 4000 and false 5000 bound',min(Fraction(r['exact_objective']) for r in feasible)==4000 and lower==4000 and all(r['exact_cancellation']=='0' for r in rows),{'enumeration':rows,'reduced_minima':[str(x) for x in mins],'dual_bound':str(lower),'not_a_native_run':True})
check('Exact versus displayed returned original point kept distinct',Fraction(6000,6)+Fraction(12000)/Fraction.from_float(3.0000000000000004)==Fraction(6755399441055744200,1351079888211149) and Fraction.from_float(3.0000000000000004)-3==Fraction(1,2**51))
# Every source we read remains the same as the PDF-entry capture.
entry=read(O/'entry-identities.json');changes=[]
for rel,d in entry.items():
 if not match(R/rel,d):changes.append(rel)
check('Actual final sources/PDF stable against entry capture',not changes,{'changes':changes,'PDF':digest(R/'main.pdf'),'snapshot_PDF':digest(O/'actual-main.pdf')})
check('Independent extracted full text equals ROOT actual readback',digest(O/'actual-text.txt')==digest(B/'jc01-qualified-cancellation-root-integration/actual-readback.txt'))
result={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'New stdlib metadata/arithmetic plus ordinary PDF readback; targeted preliminary only; no SOURCE, DATA, or whole-actual vote.','checks':checks,'pass':all(x['pass'] for x in checks),'failed':[x for x in checks if not x['pass']],'input_identities':identities,'actual_pdf':digest(R/'main.pdf'),'report_source_static_manifest_sha256':digest(O/'actual-static-include-graph.json')['sha256']}
(O/'metadata-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'pass':result['pass'],'checks':len(checks),'failed':result['failed'],'PDF':result['actual_pdf']},indent=2))
