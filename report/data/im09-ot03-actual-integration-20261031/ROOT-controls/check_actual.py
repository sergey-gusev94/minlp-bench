from pathlib import Path
import collections,hashlib,json,shutil,subprocess,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'im09-ot03-integration-20261031';N=R/'report/data/im09-ot03-actual-integration-20261031'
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
ck('all839 old inputs retained',len(old)==839 and set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text())
ck('parent checkpoint exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'] and parent['counts']['completed_report_theory_packets']==34)
ck('ordered45 IDs same',len(v['families'])==45 and [q['family'] for q in v['families']]==[q['family'] for q in parent['families']])
ck('other43 records same',[q for q in v['families'] if q['family'] not in ['IM09','OT03']]==[q for q in parent['families'] if q['family'] not in ['IM09','OT03']])
ck('36complete9remaining',sum(q['full_report_theory_packet'] for q in v['families'])==36 and v['counts']['remaining_family_theory_source_packets']==9)
ck('seven admissions same',len(v['accepted_first_admissions'])==7 and v['accepted_first_admissions']==parent['accepted_first_admissions'])
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,values in [('discopt',[4,0,32,9]),('scip',[3,0,33,9])]:
 c=collections.Counter(q['ports'][solver] for q in v['families']);ck('all45 slots '+solver,[c[k] for k in keys]==values and [v['counts']['per_solver'][solver][k] for k in keys]==values)
ck('partition90',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,65,18])
ck('old measuredmetadata same',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for q in v['families']:
 if 'report_leaf' in q:ck('source leaf '+q['family'],h(R/q['report_leaf']['path'])==q['report_leaf']['sha256'])
for name,sha in [('im09-affine-norm-cycle-shortcut','84f8213b5df8dee7b5f8b7a970d3e98939f98cddf414e85fde6297acde0601a3'),('ot03-regional-augmented-lagrangian-floors','ac33b165299df69c1eab4dff386b27cd9280bf5818f9534627d55d76dced423b')]:ck('exact body '+name,h(R/'report/data'/name/'normalization/body.tex')==sha)
ck('OT03 exact source cost Verbatim input retained','report/data/ot03-regional-augmented-lagrangian-floors/packet/source-cost.md' in current)
ck('IM09 historical limit explicit','closure and the raw supplement remain absent' in (R/'report/chapters/im09-affine-norm-cycle-shortcut.tex').read_text())
ck('OT03 historical identity denominator explicit','identity records include ten dispatch metadata files' in (R/'report/chapters/ot03-regional-augmented-lagrangian-floors.tex').read_text())
log=(R/'report/main.log').read_text();critical=[s for s in log.splitlines() if any(t in s for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical layout/glyph/reference diagnostic',not critical)
pages=(D/'main.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
# Headings on complete chapter opening pages: exclude TOC lines by requiring chapter number as a standalone line.
starts=[]
for i,s in enumerate(pages,1):
 if re.search(r'(?m)^Chapter (71|72)\s*$',s):starts.append(i)
ck('two new chapter starts',len(starts)==2)
appendix=next(i for i,s in enumerate(pages,1) if i>starts[-1] and re.search(r'(?m)^Appendix A\s*$',s))
first_chapter=next(i for i,t in enumerate(pages,1) if re.search(r'(?m)^Chapter 1\s*$',t))
selected=set(range(1,first_chapter+1))|set(range(starts[0]-1,appendix+1))
# Actual text identifies changed inventory/adoption/status summaries; include adjacent continuation pages.
needles=['IM09 and OT03 reviewed-family','BT07 and OT06 reviewed-family','Current work remaining in the 45-family inventory','36 of 45 notes families','36 complete notes families','36 complete theory/source','complete theory/source families and 9 remaining']
located={}
for needle in needles:
 hits=[i for i,t in enumerate(pages,1) if needle in ' '.join(t.split())];located[needle]=hits
 for i in hits:
  if i>first_chapter:selected.update(range(max(1,i-1),min(len(pages),i+2)+1))
# The complete affected development-status account and summary chapter boundaries remain narrow context.
for i in range(457,476):selected.add(i)
selected=sorted(selected)
readback=D/'actual-readback';readback.mkdir(exist_ok=True)
for i in selected:(readback/f'page-{i:04d}.txt').write_text(pages[i-1])
dump(D/'affected-pages.json',{'physical_pages_one_based':selected,'count':len(selected),'IM09':list(range(starts[0],starts[1])),'OT03':list(range(starts[1],appendix)),'located_context':located,'appendix_first_page':appendix,'whole_report_review':False,'scope':'new IM09/OT03 chapters/exact source-cost display, current counts/adoption/status, dated BT07/OT06 checkpoint, boundaries and TOC'})
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,D/dst)
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(same),'changed_old_inputs':changed_old,'new_inputs':sorted(set(current)-set(old)),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json')})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_METADATA','checks':checks,'total':len(checks),'PDF_pages':len(pages),'critical_diagnostics':critical,'old_warning_scope':'Existing underfull/foreign-over diagnostics retained; no globally clean-log claim.','actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(selected),'PDF_pages':len(pages),'new_chapter_starts':starts,'appendix':appendix,'project_inputs':len(current),'old_same':len(same),'old_changed':len(changed_old),'PDF_sha256':h(R/'report/main.pdf')}))
