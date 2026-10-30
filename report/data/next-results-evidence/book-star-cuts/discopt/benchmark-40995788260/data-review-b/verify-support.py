from pathlib import Path
import ast,csv,hashlib,io,json,math,subprocess
OUT=Path(__file__).resolve().parent
PACKET=OUT.parent; RELEASE=PACKET.parent/'release-87540072'; REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report'); SOLVER=Path('/home/sgusev/repo/discopt-dev')
receipt=json.loads((OUT/'source-receipt.json').read_text()); entries=receipt['inputs'];checks=[]
def read(p):
 p=Path(p);b=p.read_bytes();entries[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def js(p):return json.loads(read(p))
def check(n,b):
 checks.append({'check':n,'pass':bool(b)})
 if not b:raise AssertionError(n)
def bind(p,h):check(str(p),hashlib.sha256(read(p)).hexdigest()==h)
def git(repo,sha,f):
 b=subprocess.check_output(['git','-C',str(repo),'show',sha+':'+f]);entries[f'git:{repo}:{sha}:{f}']={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
rel=js('/home/sgusev/work/minlp-theory-speed-20261030/jc03-implementation-release.json');bind(rel['root_gate_path'],rel['root_gate_sha256']);gate=js(rel['root_gate_path']);check('integration released',gate['root_report_gate']=='PASS' and gate['ready_for_code'])
qual=js(RELEASE/'final-e6e0e0e8/qualification.json');check('qualification theory/release/gate',qual['release_sha256']==entries['/home/sgusev/work/minlp-theory-speed-20261030/jc03-implementation-release.json']['sha256'] and qual['gate_sha256']==rel['root_gate_sha256'])
check('immutable published theory',hashlib.sha256(git(REPORT,rel['published_report_commit'],'report/topics/theory/book-star-cuts.tex')).hexdigest()==rel['published_theory_sha256'])
read(REPORT/'report/topics/theory/book-star-cuts.tex')
for k in ['build','tests','off']:bind(qual[k].get('path',qual[k].get('log')),qual[k]['sha256'])
build=js(qual['build']['path'])
for k in ['baseline_source_receipt','baseline_extension','candidate_extension']:bind(build[k]['path'],build[k]['sha256'])
bind(build['build_log'],build['build_log_sha256'])
check('candidate Cargo.lock sealed',hashlib.sha256(git(SOLVER,qual['head'],'Cargo.lock')).hexdigest()==build['dependency_lock_sha256'])
tests=read(qual['tests']['log']).decode();check('focused tests recorded 55 pass', '55 passed, 2 deselected' in tests)
off=js(qual['off']['path']);check('OFF repeated status/obj/bound/nodes and no import',len(off)==4 and all(r['identical'] and r['no_feature_import'] and not r['errors'] for r in off.values()))
for r in qual['reviews']:
 bind(r['path'],r['sha256']);d=js(r['path']);check('exact head whole source seal '+r['path'],d['head']==qual['head'] and d['verdict']=='PASS' and d.get('files_sha256',d.get('files'))==qual['files_sha256'])
for p in sorted((RELEASE/'final-e6e0e0e8/checks').glob('*.json')):
 r=js(p);check('qualified local record '+p.name,'error' not in r and r['solve_kwargs']==dict(time_limit=600,threads=1,deterministic=True,max_nodes=1) and r['wall_budget_check_s']<600)
 expected=build['baseline_extension']['sha256'] if p.name.startswith('baseline') else build['candidate_extension']['sha256'];check('local loaded extension '+p.name,r['extension_sha256']==expected)
 if p.name.startswith('activation'):
  check('local exact option '+p.name,r['env']['DISCOPT_BOOK_CUTS']=='1')
  check('local returned point check '+p.name,r['outcome']['objective'] is None or (r['source_point_check']['ok'] and abs(r['source_point_check']['objective']-r['outcome']['objective'])<1e-6))
wf=js(OUT/'workflow.json');check('remote workflow identity and pre-outcome seal',wf['databaseId']==40995788260 and wf['headSha']==receipt['source']['harness'] and wf['conclusion']=='success' and js(RELEASE/'ready.json')['recorded_utc']<wf['createdAt'])
for p in [REPORT/'PROTOCOL.md',REPORT/'README.md',REPORT/'report/README.md',REPORT/'report/tools/README.md',REPORT/'report/tools/analyze_run.py',REPORT/'report/chapters/book-star-theory.tex',REPORT/'report/chapters/introduction.tex',REPORT/'report/baselines/execution-and-controls.tex',REPORT/'report/baselines/frozen-references.tex',PACKET.parent.parent.parent/'protocol-preflight.md',Path('/home/sgusev/work/minlp-theory-speed-20261030/handoffs/book-discopt-data-r1.md')]:read(p)
bench=receipt['source']['harness'];old='172fd5139b7ad508a3a459cbb5027ff51644623a'
for f in ['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
 check('historical build recipe file unchanged '+f,git(REPORT,bench,f)==git(REPORT,old,f))
for sha in [bench,old]:git(REPORT,sha,'bench.py');git(REPORT,sha,'.github/workflows/bench.yml')
check('historical worker executable AST unchanged',ast.dump(ast.parse(git(REPORT,bench,'solvers/discopt_worker.py')))==ast.dump(ast.parse(git(REPORT,old,'solvers/discopt_worker.py'))))
local=js(OUT/'local-recipe-check.json');read('/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps.lock')
check('local lock is not server recipe evidence',local['build']!='179b1dd7ed97' and local['results']!='ef1da1dff85c')
nr=REPORT/'report/data/discopt-baseline/40441271447';ns=js(nr/'summary.json');noise=list(csv.DictReader(io.StringIO(read(nr/'instances.csv').decode()))); refs={r['name']:r for r in csv.DictReader(io.StringIO(read('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').decode()),delimiter=';')}
check('historical reference columns exact',all(r['ref_primal']==refs[r['instance']]['primalbound'] and r['ref_dual']==refs[r['instance']]['dualbound'] for r in noise))
bounds={}
for a in ['base','cand']:
 xs=[float(r[a+'_time']) for r in noise if r[a+'_class'] in ('solved','unverified')];lim=len(noise)-len(xs)
 lo=math.expm1((math.fsum(math.log1p(max(0,x-.005)) for x in xs)+lim*math.log(61))/len(noise));hi=math.expm1((math.fsum(math.log1p(x+.005) for x in xs)+lim*math.log(61))/len(noise));bounds[a]=[lo,hi];check('historical raw SGM consistent with CSV rounding '+a,lo<=ns['sgm'][0 if a=='base' else 1]<=hi)
comp=js(OUT/'analyzer-comparison.json');check('independent and root analyzer match',all(all(r['independent_comparisons'].values()) and all(r['own_analyzer_comparisons'].values()) for r in comp))
for f in ['analysis-full/analysis.json','analysis-raw-leads/analysis.json']:read(PACKET/f)
receipt['report_HEAD_at_review']=subprocess.check_output(['git','-C',str(REPORT),'rev-parse','HEAD'],text=True).strip()
receipt['support_checks']=checks;receipt['historical_raw_sgm_possible_intervals_from_rounding']=bounds;receipt['recipe_limit']='Server lock, binaries and remote cache files are not downloaded artifacts. Metadata recipe and build suffix are authenticated, and current BASE bytes match its original measured raw bytes. A separate local lock reconstructs different tokens and is not substituted for the server lock.'
receipt['tools']={f:{'sha256':hashlib.sha256(read(OUT/f)).hexdigest(),'bytes':(OUT/f).stat().st_size} for f in ['audit.py','verify-support.py','bench-measured.py']}
(OUT/'source-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'support_checks':len(checks),'all_pass':all(c['pass'] for c in checks),'historical_possible_raw_SGM':bounds,'report_HEAD':receipt['report_HEAD_at_review']},indent=2))
