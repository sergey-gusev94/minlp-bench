from pathlib import Path
import collections,hashlib,json,shutil,subprocess,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt07-ot06-integration-20261031';N=R/'report/data/bt07-ot06-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
app=json.loads((D/'composed-application.json').read_text());allowed={x['target'] for x in app['operations']}
for x in app['operations']:ck('postimage '+x['target'],h(R/x['target'])==x['sha256'] and (R/x['target']).stat().st_size==x['bytes'])
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f,x in prot.items():ck('protected '+f,h(R/f)==x and f not in staged)
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('only allowed tracked changes',changed<=allowed|set(prot)|{'report/main.pdf'})
old=json.loads((D/'entry.json').read_text())['old_source_inputs'];same=[];changed_old=[];current={}
for f,x in old.items():
 if f in allowed and h(R/f)!=x['sha256']:changed_old.append(f)
 else:ck('unchanged old source '+f,h(R/f)==x['sha256']);same.append(f)
for line in (R/'report/main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
 if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.md','.csv','.json','.sty','.cls']:current[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
ck('all834 old inputs retained',len(old)==834 and set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text())
ck('parent checkpoint exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'] and parent['counts']['completed_report_theory_packets']==32)
ck('ordered45 IDs same',len(v['families'])==45 and [q['family'] for q in v['families']]==[q['family'] for q in parent['families']])
ck('other43 records same',[q for q in v['families'] if q['family'] not in ['BT07','OT06']]==[q for q in parent['families'] if q['family'] not in ['BT07','OT06']])
ck('34complete11remaining',sum(q['full_report_theory_packet'] for q in v['families'])==34 and v['counts']['remaining_family_theory_source_packets']==11)
ck('seven admissions same',len(v['accepted_first_admissions'])==7 and v['accepted_first_admissions']==parent['accepted_first_admissions'])
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,values in [('discopt',[4,0,30,11]),('scip',[3,0,31,11])]:
 c=collections.Counter(q['ports'][solver] for q in v['families']);ck('all45 slots '+solver,[c[k] for k in keys]==values and [v['counts']['per_solver'][solver][k] for k in keys]==values)
ck('partition90',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,61,22])
ck('old measuredmetadata same',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for q in v['families']:
 if 'report_leaf' in q:ck('source leaf '+q['family'],h(R/q['report_leaf']['path'])==q['report_leaf']['sha256'])
for stem,sha in [('bt07','1b728906e3d34b520e154331406e8d535d8da07da0f524841b34e168f59a16fe'),('ot06','d61ba918b6b4bd3801949f70648b1735957b989c045f91a5f7f88dc513e4b1d3')]:ck('exact body '+stem,h(R/'report/chapters/evidence'/('bt07-ot06-'+stem+'-body.tex'))==sha)
ck('BT07 retention explicit', 'Strict complete\nintermediate-original retention is not met' in (R/'report/chapters/bt07-ot06-bt07.tex').read_text())
ck('OT06 onefull nine summaries','one full historical certificate and nine additional summary-only' in (R/'report/chapters/bt07-ot06-ot06.tex').read_text())
log=(R/'report/main.log').read_text();critical=[s for s in log.splitlines() if any(t in s for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical layout/glyph/reference diagnostic',not critical)
pages=(D/'main.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
# Headings on complete chapter opening pages: exclude TOC lines by requiring chapter number as a standalone line.
starts=[]
for i,s in enumerate(pages,1):
 if re.search(r'(?m)^Chapter (69|70)\s*$',s):starts.append(i)
ck('two new chapter starts',len(starts)==2)
appendix=next(i for i,s in enumerate(pages,1) if i>starts[-1] and re.search(r'(?m)^Appendix A\s*$',s))
selected=sorted(set(list(range(1,13))+list(range(70,74))+list(range(77,82))+list(range(86,90))+list(range(457,470))+list(range(starts[0]-1,appendix+1))))
readback=D/'actual-readback';readback.mkdir(exist_ok=True)
for i in selected:(readback/f'page-{i:04d}.txt').write_text(pages[i-1])
dump(D/'affected-pages.json',{'physical_pages_one_based':selected,'count':len(selected),'BT07':list(range(starts[0],starts[1])),'OT06':list(range(starts[1],appendix)),'appendix_first_page':appendix,'whole_report_review':False,'scope':'new chapters/body/model tables/retention exceptions, current counts and adoption context, dated BT11/DC02 checkpoint, surrounding layout and TOC'})
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,D/dst)
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(same),'changed_old_inputs':changed_old,'new_inputs':sorted(set(current)-set(old)),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json')})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_METADATA','checks':checks,'total':len(checks),'PDF_pages':len(pages),'critical_diagnostics':critical,'old_warning_scope':'Existing underfull/foreign-over diagnostics retained; no globally clean-log claim.','actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(selected),'PDF_pages':len(pages),'new_chapter_starts':starts,'appendix':appendix,'project_inputs':len(current),'old_same':len(same),'old_changed':len(changed_old),'PDF_sha256':h(R/'report/main.pdf')}))
