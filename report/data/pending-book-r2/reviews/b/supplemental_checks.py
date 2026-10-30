from pathlib import Path
import json,csv,hashlib,subprocess,ast
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/benchmark-41010901828/report-proposal');Q=P/'reviews/b';R=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-theory-speed-20261030/export-refusal-assessment');C='977bc55b0fdd7d724a2b17605525b12b52a94a2b';H='255831890a6a446257916e8f9e2df039976a9456'
sha=lambda b:hashlib.sha256(b).hexdigest()
d=json.load(open(Q/'independent-calculations.json'));rows={x['instance']:x for x in csv.DictReader((P.parent/'download/bench-41010901828/instances.csv').open())}
rawfinal=set()
# independent full-quality exact final changes were saved as per-set data; recompute from raw scalars using own already-reviewed helper definitions via AST selection only.
src=ast.parse((Q/'calculate_only.py').read_text());functions=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in ('val','tolerance','gap')];ns={'math':__import__('math')};exec(compile(ast.Module(body=functions,type_ignores=[]),'<own-report-math>','exec'),ns)
records={(x['name'],x['arm']):x for x in map(json.loads,(P.parent/'download/bench-41010901828/results.jsonl').read_text().splitlines())}
for n,x in rows.items():
 if x['base_class']!='limit' or x['cand_class']!='limit':continue
 gs=[ns['gap'](ns['val'](records[n,a]['objective']),ns['val'](records[n,a]['bound'])) for a in ['base','cand']]
 if gs[1]>gs[0]:rawfinal.add(n)
csvfinal={n for n,x in rows.items() if x['base_class']==x['cand_class']=='limit' and float(x['cand_gap'])>float(x['base_gap'])}
assert len(rawfinal)==265 and len(csvfinal)==227 and len(rawfinal-csvfinal)==38 and not csvfinal-rawfinal
hist=list(csv.DictReader((R/'report/data/discopt-baseline/40441271447/instances.csv').open()));histrows={x['instance']:x for x in hist};leads=json.load(open(P/'derived/lead-rows.json'));assert len(leads)==41
for x in leads:
 assert x['historical_self']==histrows[x['name']];assert x['csv']==rows[x['name']]
 assert x['base']==records[x['name'],'base'] and x['cand']==records[x['name'],'cand']
run=json.load(open(P.parent/'download/bench-41010901828/run.json'));origin=json.load(open('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911/run.json'));historical=json.load(open(R/'report/data/discopt-baseline/40441271447/run.json'))
for k in ['solver','time_limit','memory_mb','workers','cpus','results_recipe','host']:assert run[k]==origin[k],k
assert run['arms']['base']['sha']==origin['arms']['base']['sha'];assert run['arms']['base']['opts']==origin['arms']['base']['opts']=={}
assert historical['workers']==48 and historical['cpus']==list(range(48));assert run['workers']==24 and run['cpus'] is None
for k in ['solver','time_limit','memory_mb','host']:assert run[k]==historical[k]
assert historical['arms']['base']['sha']==historical['arms']['cand']['sha']==run['arms']['base']['sha'];assert not historical['arms']['base']['opts'] and not historical['arms']['cand']['opts']
# Authenticate source qualification chain without rerunning any native code/tests.
m=json.load(open(E/'candidate-manifest.json'));s=json.load(open(E/'seal.json'));assert sha((E/'candidate-manifest.json').read_bytes())==s['candidate_manifest_sha256']
for p,h in m['files'].items():assert sha((E/p).read_bytes())==h
for p,h in m['external_inputs'].items():assert sha(Path(p).read_bytes())==h
for x in s['reviews']:assert sha((E/x['path']).read_bytes())==x['sha256']
source=json.load(open(E/'repair/source-hashes.json'))
for p,h in source['files'].items():assert sha(subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',source['head']+':'+p]))==h
# Inspect exactly the narrow repair AST: neutralizing one conversion try restores the old module.
old=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',m['original_book_head']+':python/discopt/_relax/book_cuts.py'],text=True);new=(E/'repair/source/python/discopt/_relax/book_cuts.py').read_text()
a=ast.parse(new);b=ast.parse(old);found=[]
class Neutralize(ast.NodeTransformer):
 def visit_Try(self,n):
  if len(n.handlers)==1 and isinstance(n.handlers[0].type,ast.Name) and n.handlers[0].type.id=='OverflowError':
   found.append(ast.unparse(n));return n.body
  return self.generic_visit(n)
a=Neutralize().visit(a);assert len(found)==1 and ast.dump(a,include_attributes=False)==ast.dump(b,include_attributes=False)
# Published canonical R2 inputs remain exact and are reused rather than rewritten.
intake=json.load(open(P.parent/'artifact-intake.json'))
for f,v in intake['files'].items():
 b=(P.parent/'download/bench-41010901828'/f).read_bytes();assert sha(b)==v['sha256'];assert b==subprocess.check_output(['git','-C',str(R),'show',C+':report/data/discopt-book-star-cuts/41010901828/'+f])
res={'raw_final_gap_increases':len(rawfinal),'csv_final_gap_increases':len(csvfinal),'raw_final_only_names':sorted(rawfinal-csvfinal),'csv_final_only_names':sorted(csvfinal-rawfinal),'41lead_historical_and_raw_CSV_rows_exact':True,'actualBASE_profile_and_historical_invariants_separately_checked':True,'source95bindings':len(m['files']),'source7external_bindings':len(m['external_inputs']),'current_six_source_Git_blobs_verified':True,'source_review_receipts_bound':s['reviews'],'narrow_overflow_AST_restoration':found[0],'original5artifacts_exact_against_download_intake_and_published_commit':True}
(Q/'supplemental-checks.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
