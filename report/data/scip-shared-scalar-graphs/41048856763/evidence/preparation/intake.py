#!/usr/bin/env python3
"""PRELIMINARY / UNACCEPTED. Preserve saved inputs. No solves or builds."""
import collections,csv,datetime,hashlib,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; PILOT=ROOT.parent; INTAKE=ROOT/'intake'
HARNESS_REPO=Path('/home/sgusev/repo/minlp-bench'); REPORT_REPO=Path('/home/sgusev/worktrees/minlp-campaign-report'); SOLVER_REPO=Path('/home/sgusev/repo/scip-dev')
HARNESS='255831890a6a446257916e8f9e2df039976a9456'; REPORT='9b332a9fed93a04c11213296581c923cbefb78e5'; BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'; CAND='8cb2898625bb82136e9276f7037ace461912f7fb'
ARTIFACT=ROOT/'download/bench-41048856763'; ORIGIN=Path('/home/sgusev/work/minlp-campaign/downloads/40779254550/bench-40779254550'); CANONICAL=REPORT_REPO/'report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
FILES=('run.json','summary.json','instances.csv','report.md','results.jsonl')
def read_json(p): return json.loads(p.read_text())
def binding(p):
 b=p.read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def dump(p,o):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,indent=2,sort_keys=True)+'\n')
def git(repo,*a): return subprocess.check_output(['git','-C',str(repo),*a])
def snapshot(src,dest):
 assert not dest.exists(),dest
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(src.read_bytes());return {'source':binding(src),'snapshot':binding(dest)}
def main():
 freeze=read_json(INTAKE/'original-five-freeze.json')
 assert all(binding(ARTIFACT/f)==freeze['artifacts'][f] for f in FILES)
 run=read_json(ARTIFACT/'run.json');rows=list(csv.DictReader((ARTIFACT/'instances.csv').open(newline='')));raw=[json.loads(l) for l in (ARTIFACT/'results.jsonl').read_text().splitlines()]
 fullbytes=git(HARNESS_REPO,'show',HARNESS+':sets/full.txt');full=[n.strip() for n in fullbytes.decode().splitlines() if n.strip() and not n.startswith('#')]
 cohort=read_json(PILOT/'cohort-binding.json')['structural_expected_names'];assert len(cohort)==len(set(cohort))==9 and all(n.endswith('.nl') for n in cohort)
 names=[n.removesuffix('.nl') for n in cohort]
 checks={'solver_scip':run['solver']=='scip','harness_exact':run['bench_commit']==HARNESS,'base_exact':run['arms']['base']['sha']==BASE,'candidate_exact':run['arms']['cand']['sha']==CAND,'base_options_empty':run['arms']['base']['opts']=={},'candidate_options_exact':run['arms']['cand']['opts']=={'separating/sharedscalar/enabled':'TRUE'},'profile_exact':(run['set'],run['time_limit'],run['workers'],run['cpus'],run['memory_mb'],run['shift'])==('full',60,24,None,16000,1),'base_origin_40779254550':run['base_reused_from']['run'].endswith('/40779254550-scip-full'),'base_not_fresh':run['arms']['base']['build'] is None and bool(run['base_reused_from']),'full_unique_1609':len(full)==len(set(full))==1609,'csv_exact_1609':len(rows)==len({r['instance'] for r in rows})==1609 and {r['instance'] for r in rows}==set(full),'raw_exact_3218':len(raw)==len({(r['name'],r['arm']) for r in raw})==3218 and {(r['name'],r['arm']) for r in raw}=={(n,a) for n in full for a in ['base','cand']},'all_cpu_null':all(r['cpu'] is None for r in raw),'prospective9_in_full':set(names)<=set(full),'root_preflight_exact':binding(PILOT/'root-independent-preflight/receipt.json')['sha256']=='d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf'}
 dump(INTAKE/'artifact-intake.json',{'status':'PRELIMINARY_UNACCEPTED','run_id':'41048856763','actual_run':run,'checks':checks,'original_artifacts':freeze['artifacts'],'census':{'csv_rows':len(rows),'raw_records':len(raw),'raw_arms':dict(collections.Counter(r['arm'] for r in raw)),'raw_status':{a:dict(collections.Counter(str(r.get('status')) for r in raw if r['arm']==a)) for a in ['base','cand']},'raw_fields':dict(collections.Counter(k for r in raw for k in r))},'time_interpretation':'Naive host datetime.now started/finished/base measured timestamps are not UTC. Explicit workflow Z timestamps are UTC.','workflow_completion':read_json(ROOT/'root-completion-checkpoint.json')})
 assert all(checks.values()),checks
 inputs={'status':'PRELIMINARY_UNACCEPTED','snapshots':{},'git_objects':{}}
 for f in ['bench.py','sets/full.txt','data/minlplib.sha256','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh','solvers/toolchain.env','env/setup.sh','.github/workflows/bench.yml','README.md']:
  dest=INTAKE/'harness'/HARNESS/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(git(HARNESS_REPO,'show',HARNESS+':'+f));inputs['git_objects']['harness/'+f]={'commit':HARNESS,'git_blob':git(HARNESS_REPO,'rev-parse',HARNESS+':'+f).decode().strip(),**binding(dest)}
 inputs['snapshots']['reference']=snapshot(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),INTAKE/'reference/instancedata.csv')
 pin=next(l.split()[0] for l in (INTAKE/'harness'/HARNESS/'data/minlplib.sha256').read_text().splitlines() if l.endswith('  instancedata.csv'))
 assert inputs['snapshots']['reference']['snapshot']['sha256']==pin
 for f in ['report/tools/analyze_run.py','report/tools/README.md','PROTOCOL.md']:
  b=git(REPORT_REPO,'show',REPORT+':'+f);dest=INTAKE/('calculator' if f.startswith('report/tools') else 'protocol')/Path(f).name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
  if f.endswith('analyze_run.py'):assert b==(REPORT_REPO/f).read_bytes()
  inputs['git_objects']['report/'+f]={'commit':REPORT,'git_blob':git(REPORT_REPO,'rev-parse',REPORT+':'+f).decode().strip(),**binding(dest)}
 for label,src in [('origin40779254550',ORIGIN),('canonical40779254550',CANONICAL)]:
  inputs['snapshots'][label]={f:snapshot(src/f,INTAKE/label/f) for f in FILES if (src/f).exists()}
 assert len(inputs['snapshots']['origin40779254550'])==5 and len(inputs['snapshots']['canonical40779254550'])==4
 manifest=read_json(PILOT/'final-manifest.json')['files'];mismatch=[]
 for f,h in manifest.items():
  actual=binding(PILOT/f)
  if actual['sha256']!=h:mismatch.append(f)
 assert not mismatch,mismatch
 # Retain the entire 212-file qualified source packet, including rejected evidence.
 for f in list(manifest)+['final-manifest.json','ready.json','root-pre-dispatch.json','dispatch-41048856763.json','root-pr-after-dispatch.json','root-pr-before.json','root-pr-body.txt']:
  inputs['snapshots']['source-packet/'+f]=snapshot(PILOT/f,INTAKE/'source-packet'/f)
 for src in sorted((PILOT/'root-independent-preflight').rglob('*')):
  if src.is_file():
   f=src.relative_to(PILOT).as_posix();inputs['snapshots']['source-packet/'+f]=snapshot(src,INTAKE/'source-packet'/f)
 inputs['source_packet_check']={'files':len(manifest),'mismatches':mismatch,'full_packet_copied':True}
 # Explicit binding from fixture filenames to measured logical instance names.
 (INTAKE/'prospective9.txt').write_text('\n'.join(names)+'\n');(INTAKE/'target-waterno2_06.txt').write_text('waterno2_06\n')
 inputs['cohort_mapping']={'rule':'Remove exactly the declared .nl filename suffix; no raw/CSV name changes.','declared_fixture_filenames':cohort,'measured_names':names,'names':binding(INTAKE/'prospective9.txt')}
 for ref in [BASE,CAND]:
  d=INTAKE/'solver-source'/ref;d.mkdir(parents=True,exist_ok=True)
  (d/'commit.txt').write_bytes(git(SOLVER_REPO,'cat-file','commit',ref));(d/'tree.txt').write_bytes(git(SOLVER_REPO,'ls-tree','-r','--full-tree',ref))
  archive=d/'source.tar.gz';archive.write_bytes(git(SOLVER_REPO,'archive','--format=tar.gz',ref));inputs['git_objects']['solver/'+ref]={'commit':ref,'tree':git(SOLVER_REPO,'rev-parse',ref+'^{tree}').decode().strip(),'archive':binding(archive),'commit_object':binding(d/'commit.txt'),'tree_inventory':binding(d/'tree.txt')}
 changed=git(SOLVER_REPO,'diff','--name-only',BASE,CAND).decode().splitlines();sourceblobs=[]
 for f in changed:
  for ref in [BASE,CAND]:
   p=subprocess.run(['git','-C',str(SOLVER_REPO),'show',ref+':'+f],capture_output=True)
   if p.returncode==0:
    d=INTAKE/'solver-source'/ref/'changed'/f;d.parent.mkdir(parents=True,exist_ok=True);d.write_bytes(p.stdout);sourceblobs.append({'source_path':f,'commit':ref,'git_blob':git(SOLVER_REPO,'rev-parse',ref+':'+f).decode().strip(),**binding(d)})
 (INTAKE/'solver-source/base-to-candidate.patch').write_bytes(git(SOLVER_REPO,'diff','--binary',BASE,CAND))
 inputs['changed_source_files']=changed;inputs['changed_source_objects']=sourceblobs
 # Only one small conda lock, never an environment dump. It is local context.
 lock=Path('/home/sgusev/minlp-bench-data/conda/scip-deps.lock')
 if lock.exists(): inputs['snapshots']['local-lock-context']=snapshot(lock,INTAKE/'build-context/local-scip-deps.lock')
 commands=[]
 for label,argv in [('workflow-log',['gh','run','view','41048856763','-R','sergey-gusev94/minlp-bench','--log']),('origin-workflow-metadata',['gh','run','view','40779254550','-R','sergey-gusev94/minlp-bench','--json','status,conclusion,headSha,createdAt,updatedAt,url,jobs'])]:
  p=subprocess.run(argv,capture_output=True);(INTAKE/(label+'.stdout')).write_bytes(p.stdout);(INTAKE/(label+'.stderr')).write_bytes(p.stderr);commands.append({'argv':argv,'returncode':p.returncode,'stdout':binding(INTAKE/(label+'.stdout')),'stderr':binding(INTAKE/(label+'.stderr')),'read_only':True})
 dump(INTAKE/'commands.json',commands);dump(INTAKE/'input-bindings.json',inputs)
 print(json.dumps({'checks':checks,'qualified_packet_files':len(manifest),'changed_source_files':changed,'gh_commands':[(c['returncode'],c['stdout']['bytes']) for c in commands]},indent=2))
if __name__=='__main__':main()
