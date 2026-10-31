from pathlib import Path
import hashlib,json,re,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'correction-dc10-integration-20261031';N=R/'report/data/correction-dc10-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
app=json.loads((D/'composed-application.json').read_text());allowed={x['target'] for x in app['operations']};checks=[]
def check(name,value):
    checks.append({'check':name,'pass':bool(value)});assert value,name
for x in app['operations']:check('postimage '+x['target'],(R/x['target']).stat().st_size==x['bytes'] and h(R/x['target'])==x['sha256'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():check('protected '+n,h(R/n)==v and n not in staged)
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''}
check('no unapproved existing tracked modification',changed <= allowed|set(pro)|{'report/main.pdf'})
entry=json.loads((D/'entry.json').read_text());old=entry['old_project_TeX_inputs'];unchanged=[];changedtex=[]
for n,v in old.items():
    if n in allowed and h(R/n)!=v['sha256']:changedtex.append(n)
    else:check('unchanged old TeX '+n,h(R/n)==v['sha256']);unchanged.append(n)
current={}
for line in (R/'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
        if p.is_relative_to(R) and p.is_file() and p.suffix=='.tex':current[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
check('all prior TeX inputs retained',set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text());check('parent exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'])
check('45 same ordered families',[x['family'] for x in v['families']]==[x['family'] for x in parent['families']] and len(v['families'])==45)
check('other44family records unchanged',[x for x in v['families'] if x['family']!='DC10']==[x for x in parent['families'] if x['family']!='DC10'])
check('30 full15remaining',sum(x['full_report_theory_packet'] for x in v['families'])==30 and v['counts']['remaining_family_theory_source_packets']==15)
check('accepted7 unchanged',v['accepted_first_admissions']==parent['accepted_first_admissions'] and len(v['accepted_first_admissions'])==7)
for s,expected in [('discopt',[4,0,26,15]),('scip',[3,0,27,15])]:check('port categories '+s,list(v['counts']['per_solver'][s].values())==expected and sum(expected)==45)
check('90slot partition',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,53,30])
check('measured count metadata unchanged',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for f in v['families']:
    if 'report_leaf' in f:check('source leaf '+f['family'],h(R/f['report_leaf']['path'])==f['report_leaf']['sha256'])
check('DC10sealed scientific body',h(R/'report/chapters/evidence/dc10-passive-mixed-port-gas-body.tex')=='a91d6567148457f97b9c2d2a96e33fba011b07d5244caf82b15e19ec8f9a5f6b')
log=(R/'report/main.log').read_text();critical=[s for s in log.splitlines() if any(t in s for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])]
check('no overflow undefined duplicate missing-glyph diagnostic',not critical)
text=(D/'main.txt').read_text();pages=text.split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
check('PDFpagecount1709',len(pages)==1709)
selected=sorted(set([1,2,7,11,69,70,78,86,87,88,457,458,459,460,461,462,463]+list(range(71,78))+list(range(1200,1212))))
readback=D/'actual-readback';readback.mkdir(exist_ok=True)
for i in selected:(readback/f'page-{i:04d}.txt').write_text(pages[i-1])
dump(D/'affected-pages.json',{'physical_pages_one_based':selected,'count':len(selected),'new_correction':list(range(71,78)),'new_DC10':list(range(1201,1211)),'adjacent_and_affected':'front TOC, updated summaries/status/inventory/ROOT adoption, adjacent chapter boundaries','unrelated_pages_review_required':False})
shutil.copy2(R/'report/main.pdf',D/'actual-report.pdf');shutil.copy2(R/'report/main.log',D/'actual-report.log');shutil.copy2(R/'report/main.fls',D/'actual-report.fls')
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(unchanged),'changed_old_inputs':changedtex,'new_inputs':sorted(set(current)-set(old)),'actual_main_source_sha256':h(R/'report/main.tex'),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json')})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_AND_METADATA','checks':checks,'total':len(checks),'critical_diagnostics':critical,'other_latex_diagnostics':'Existing underfull-box/foreign-over warnings remain; no global clean-log claim.','selected_actual_pages':selected,'actual_PDF_sha256':h(R/'report/main.pdf'),'actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(selected),'project_TeX_inputs':len(current),'unchanged_old_inputs':len(unchanged),'PDF_sha256':h(R/'report/main.pdf')}))
