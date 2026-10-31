from pathlib import Path
import hashlib,json,subprocess,shutil,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-discopt-native-followups-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'native-followup-integration-20261031';N=R/'report/data/native-followup-integration-20261031';F=D/'build-r1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((D/'application.json').read_text())
for x in a['final_postimages']:assert h(R/x['path'])==x['sha256'] and (R/x['path']).stat().st_size==x['bytes'],x['path']
g=json.loads((P/'unchanged-authority-guards.json').read_text())['files']
for n,v in g.items():assert h(R/n)==v['sha256'],n
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
assert h(R/'report/main.pdf')==h(F/'main.pdf')
inputs={}
for line in (F/'main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
 if p.is_relative_to(R) and p.suffix in {'.tex','.sty','.cls','.bib','.bst'}:inputs[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
assert 'report/main.tex' in inputs and 'report/chapters/evidence/discopt-affine-first-inference-20261031.tex' in inputs and 'report/chapters/evidence/discopt-cheap-quadratic-native-20261031.tex' in inputs
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''}
expected={x['path'] for x in a['final_postimages']}|set(pro)|{'report/main.pdf'}
assert changed<=expected,sorted(changed-expected)
log=(F/'main.log').read_text(errors='replace');bad=[line for line in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|Missing character',line)];assert not bad,bad
prior=R/'report/data/jc01-ot02-actual-integration-20261031/root-integration.json';assert h(prior)=='e7f33bba68efe62799437a86b5055a92842fe9fc6d710fab61a5338b2921c454'
receipt={'schema':1,'status':'PASS','review_scope':'Changed diagnostic leaves, wrappers, adoption/status context and affected actual PDF pages. Reuse unchanged antecedent science, SOURCE, DATA and report reviews.','application_sha256':h(D/'application.json'),'postimages_verified':len(a['final_postimages']),'frozen_authority_files':len(g),'protected_files_exact_UNSTAGED':len(pro),'project_TeX_inputs':len(inputs),'frozen_pdf':json.loads((F/'build-receipt.json').read_text()),'prior_published_head':'8cc2beff1cf20766967180ac3b802777181182c6','prior_actual_gate_sha256':h(prior),'no_new_SOURCE_DATA_admission_speed_or_baseline_vote':True,'whole_report_rereview_required':False,'directory_repair_sha256':h(D/'directory-metadata-repair.json'),'custody_roundtrip_sha256':h(N/'custody/roundtrip.json'),'archived_programs_imported_or_executed':False}
save(D/'source-inputs.json',inputs);save(N/'source-inputs.json',inputs);save(D/'integration-check.json',receipt);save(N/'integration-check.json',receipt);shutil.copy2(Path(__file__),N/Path(__file__).name)
for name in ['main.pdf','main.log','main.fls','main.aux','main.toc','latexmk.stdout','latexmk.stderr','build-receipt.json','page-plan.json']:
 out=N/'build-r1'/name;out.parent.mkdir(exist_ok=True);shutil.copy2(F/name,out)
print(json.dumps({'status':'PASS','postimages':len(a['final_postimages']),'authority_guards':len(g),'protected_UNSTAGED':len(pro),'project_TeX_inputs':len(inputs),'pdf':h(F/'main.pdf')}))
