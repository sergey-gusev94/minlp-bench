from pathlib import Path
import collections,hashlib,json,shutil,subprocess,re,os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';N=R/'report/data/four-family-correction-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
app=json.loads((D/'composed-application.json').read_text());allowed={x['target'] for x in app['operations']}
for x in app['operations']:
 p=R/x['target'];raw=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();ck('postimage '+x['target'],hashlib.sha256(raw).hexdigest()==x['sha256'] and len(raw)==x['bytes'])
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f,x in prot.items():ck('protected '+f,h(R/f)==x and f not in staged)
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('only allowed tracked changes',changed<=allowed|set(prot)|{'report/main.pdf'})
old=json.loads((D/'entry.json').read_text())['prior_source_inputs'];same=[];changed_old=[];current={}
for f,x in old.items():
 if f in allowed and h(R/f)!=x['sha256']:changed_old.append(f)
 else:ck('unchanged old source '+f,h(R/f)==x['sha256']);same.append(f)
for line in (R/'report/main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
 if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.md','.csv','.json','.sty','.cls']:current[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
ck('all851 old inputs retained',len(old)==851 and set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text())
ck('parent checkpoint exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'] and parent['counts']['completed_report_theory_packets']==38)
ck('ordered45 IDs same',len(v['families'])==45 and [q['family'] for q in v['families']]==[q['family'] for q in parent['families']])
ck('other41 records same',[q for q in v['families'] if q['family'] not in ['DC03','DC06','DC04','DC07']]==[q for q in parent['families'] if q['family'] not in ['DC03','DC06','DC04','DC07']])
ck('42complete3remaining',sum(q['full_report_theory_packet'] for q in v['families'])==42 and v['counts']['remaining_family_theory_source_packets']==3)
ck('seven admissions same',len(v['accepted_first_admissions'])==7 and v['accepted_first_admissions']==parent['accepted_first_admissions'])
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,values in [('discopt',[4,0,38,3]),('scip',[3,0,39,3])]:
 c=collections.Counter(q['ports'][solver] for q in v['families']);ck('all45 slots '+solver,[c[k] for k in keys]==values and [v['counts']['per_solver'][solver][k] for k in keys]==values)
ck('partition90',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,77,6])
ck('old measuredmetadata same',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for q in v['families']:
 if 'report_leaf' in q:ck('source leaf '+q['family'],h(R/q['report_leaf']['path'])==q['report_leaf']['sha256'])
for f,sha in [('report/data/dc03-dc06-evidence-20261031/normalization/DC03/body.tex','58fb05d5244dbb4658f4c7e3e9e818439c4a6f264f647d7e9e735e1412dee87a'),('report/data/dc03-dc06-evidence-20261031/normalization/DC06/body.tex','c995466524746894b589bc11ed3fa9d09e39a780b7cb066fcaa6594308c086e7'),('report/data/dc04-feasible-affine-low-cycle-grids/normalization/body.tex','2d880f9efeede28082285b3ca2d58212c32309757a3513758b5e0fdc3699e47f'),('report/data/dc07-certified-scenario-grouping-completion/normalization/body.tex','fce8e0639c8f0380d6028f48a49f2a1064b87219343e003fa0ec4f7b8c8cb2f4')]:ck('exact body '+f,h(R/f)==sha)
ck('DC03 loss disclosed','not authenticated surviving originals' in (R/'report/chapters/dc03-final-evidence.tex').read_text())
ck('DC06 loss disclosed','first pre-review generated TeX' in (R/'report/chapters/dc06-final-evidence.tex').read_text())
ck('DC07 old checker limitation disclosed','unauthenticated reconstructions' in (R/'report/chapters/dc07-certified-scenario-grouping-completion.tex').read_text())
log=(R/'report/main.log').read_text();critical=[s for s in log.splitlines() if any(t in s for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical layout/glyph/reference diagnostic',not critical)
pages=(D/'main.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
# New complete chapter starts in the combined actual build.
starts={}
for i,t in enumerate(pages,1):
 m=re.search(r'(?m)^Chapter (75|76|77|78|79)\s*$',t)
 if m:starts[int(m.group(1))]=i
ck('five new chapter starts',set(starts)=={75,76,77,78,79})
appendix=next(i for i,t in enumerate(pages,1) if i>starts[79] and re.search(r'(?m)^Appendix A\s*$',t))
first_chapter=next(i for i,t in enumerate(pages,1) if re.search(r'(?m)^Chapter 1\s*$',t))
shared=set(range(1,first_chapter+1));located={}
needles=['Four final theory families and the completed SCIP','BT08 and DC01 final-evidence','Current work remaining in the 45-family inventory','42 of 45 notes families','42 complete notes families','42 complete theory/source','complete theory/source families and 3 remaining','Complete SCIP implementation','Shared-core correction progress','complete correction comparison is documented']
for needle in needles:
 hits=[i for i,t in enumerate(pages,1) if needle in ' '.join(t.split())];located[needle]=hits
 for i in hits:
  if i>first_chapter:shared.update(range(max(1,i-1),min(len(pages),i+2)+1))
# Full current summary/status account; fixed earlier location expands by new ROOT context.
for i in range(450,490):
 if any(word in ' '.join(pages[i-1].split()) for word in ['Development status','Current work remaining','theory/source','native','reviewed']):shared.update(range(max(1,i-1),min(len(pages),i+2)+1))
newfamilies=list(range(starts[75],starts[79]));scip=list(range(starts[79],appendix));allselected=sorted(shared|set(range(starts[75]-1,appendix+1)))
readback=D/'actual-readback';readback.mkdir(exist_ok=True)
for i in allselected:(readback/f'page-{i:04d}.txt').write_text(pages[i-1])
familyselected=sorted(shared|set(range(starts[75]-1,starts[79]+1)));scipselected=sorted(shared|set(range(starts[79]-1,appendix+1)))
dump(D/'affected-pages.json',{'physical_pages_one_based':allselected,'count':len(allselected),'four_family_review_pages':familyselected,'SCIP_DATA_affected_pages':scipselected,'new_family_pages':newfamilies,'SCIP_new_pages':scip,'chapter_starts':starts,'located_context':located,'appendix_first_page':appendix,'whole_report_review':False,'scope':'four new complete math/source-cost chapters, complete correction DATA chapter, current counts/status/context, dated BT08/DC01, navigation and boundaries'})
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,D/dst)
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(same),'changed_old_inputs':changed_old,'new_inputs':sorted(set(current)-set(old)),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json')})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_METADATA','checks':checks,'total':len(checks),'PDF_pages':len(pages),'critical_diagnostics':critical,'old_warning_scope':'Existing underfull/foreign-over diagnostics retained; no globally clean-log claim.','actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(allselected),'PDF_pages':len(pages),'new_chapter_starts':starts,'appendix':appendix,'project_inputs':len(current),'old_same':len(same),'old_changed':len(changed_old),'PDF_sha256':h(R/'report/main.pdf')}))
