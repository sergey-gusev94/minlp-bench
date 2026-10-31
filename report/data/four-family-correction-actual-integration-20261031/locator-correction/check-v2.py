from pathlib import Path
import json,hashlib,shutil,os,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';E=B/'four-family-correction-locator-delta-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):
 s=json.dumps(x,indent=2)+'\n'
 if p.exists():assert p.read_text()==s,p
 else:p.write_text(s)
a=json.loads((E/'application.json').read_text());over={x['target']:x for x in a['operations']};app=json.loads((D/'composed-application.json').read_text())
for x in app['operations']:
 p=R/x['target'];raw=os.readlink(p).encode() if p.is_symlink() else p.read_bytes();expected=over[x['target']]['after_sha256'] if x['target'] in over else x['sha256'];assert hashlib.sha256(raw).hexdigest()==expected,x['target']
old=json.loads((D/'actual-input-binding.json').read_text());current={}
for line in (R/'report/main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
  if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.md','.csv','.json','.sty','.cls']:current[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
assert current.keys()==old['source_inputs'].keys();changed_inputs=[f for f,x in current.items() if x['sha256']!=old['source_inputs'][f]['sha256']];assert changed_inputs==['report/chapters/evidence/current-work-remaining.tex'],changed_inputs
z=dict(old);z.update(source_inputs=current,actual_report_pdf_sha256=h(R/'report/main.pdf'),locator_delta_application_sha256=h(E/'application.json'),superseded_candidate_binding_sha256=h(D/'actual-input-binding.json'),locator_only_changed_inputs=changed_inputs);dump(E/'actual-input-binding.json',z)
before=(D/'main.txt').read_text().split('\f');after=(E/'main.txt').read_text().split('\f');assert len(before)==len(after);changed=[i for i,(x,y) in enumerate(zip(before,after),1) if x!=y];assert changed==[466,467],changed
assert 'report/data/four-family-correction-actual-integration-20261031/work-remaining.json' not in (R/'report/README.md').read_text();assert 'data/four-family-correction-actual-integration-20261031/work-remaining.json' in (R/'report/README.md').read_text();assert (R/'report/data/four-family-correction-actual-integration-20261031/work-remaining.json').exists()
log=(R/'report/main.log').read_text();critical=[x for x in log.splitlines() if any(t in x for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];assert not critical,critical
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for f,x in prot.items():assert h(R/f)==x and f not in staged
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,E/dst)
pages=json.loads((D/'affected-pages.json').read_text());pages['physical_pages_one_based']=sorted(set(pages['physical_pages_one_based'])|{79});pages['count']=len(pages['physical_pages_one_based']);pages['four_family_review_pages']=sorted(set(pages['four_family_review_pages'])|{79,1432});pages['SCIP_DATA_affected_pages']=sorted(set(pages['SCIP_DATA_affected_pages'])|{79});pages['late_coverage_addition']='79: exact later-completion append, plus1432 boundary in family scope; no source/math change.';dump(E/'affected-pages.json',pages)
checks=json.loads((D/'integration-checks.json').read_text());checks.update(locator_delta_checked=True,original_1578_postimages_retained_except_two_exact_locator_overrides=True,only_one_865_input_changed=True,all_other_1928_page_texts_byte_identical=True,changed_page_texts=changed,source_count=865,protected_exact_UNSTAGED=476);dump(E/'integration-checks.json',checks)
(E/'changed-page-466.txt').write_text(after[465]);(E/'changed-page-467.txt').write_text(after[466]);dump(E/'result.json',{'status':'PASS_NARROW_RELATIVE_LOCATOR_CORRECTION','PDF_pages':len(after)-1,'PDF_sha256':h(E/'actual-report.pdf'),'only_changed_actual_pages':[466,467],'only_changed_input':changed_inputs,'all_other_page_texts_identical':True,'review_coverage_added':[79,1432],'SCIP94_page_texts_unchanged':True,'four_new_math_chapters_unchanged':True,'critical_diagnostics':critical});print(json.dumps(json.loads((E/'result.json').read_text())))
