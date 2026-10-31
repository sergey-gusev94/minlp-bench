from pathlib import Path
import collections,hashlib,json,shutil,subprocess,re,os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-three-DATA-integration-20261031';N=R/'report/data/final-three-DATA-actual-integration-20261031'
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
ck('all865 old inputs retained',len(old)==865 and set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text())
ck('parent checkpoint exact',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'] and parent['counts']['completed_report_theory_packets']==42)
ck('ordered45 IDs same',len(v['families'])==45 and [q['family'] for q in v['families']]==[q['family'] for q in parent['families']])
ck('other42 records same',[q for q in v['families'] if q['family'] not in ['JC10','DC05','DC09']]==[q for q in parent['families'] if q['family'] not in ['JC10','DC05','DC09']])
ck('45complete0remaining',sum(q['full_report_theory_packet'] for q in v['families'])==45 and v['counts']['remaining_family_theory_source_packets']==0)
ck('seven admissions same',len(v['accepted_first_admissions'])==7 and v['accepted_first_admissions']==parent['accepted_first_admissions'])
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,values in [('discopt',[4,0,41,0]),('scip',[3,0,42,0])]:
 c=collections.Counter(q['ports'][solver] for q in v['families']);ck('all45 slots '+solver,[c[k] for k in keys]==values and [v['counts']['per_solver'][solver][k] for k in keys]==values)
ck('partition90',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,83,0])
ck('old measuredmetadata same',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for q in v['families']:
 if 'report_leaf' in q:ck('source leaf '+q['family'],h(R/q['report_leaf']['path'])==q['report_leaf']['sha256'])
for f,sha in [('jc10','846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49'),('dc05','2aa82d12c780f6f16c77636c3c0ba65be24b54ff6d8d4fc42980769baf9b717b'),('dc09','fce2e6e81e47bc568746a1355a079693d09edf3070c51670d197b52ab862b396')]:
 ck('exact body '+f,h(R/('report/chapters/evidence/'+f+'-complete-body.tex'))==sha)
 ck('new preparation loss visible '+f,'first-pass LaTeX PDF and auxiliary' in (R/('report/chapters/'+f+'-final-evidence.tex')).read_text())
j=json.loads((N/'ROOT-SCIP-DATA-judgment.json').read_text());ck('Both official DATA accepted only',j['official_DATA_accepted'] and not j['baseline_transition_approved'] and j['both_feature_comparison_holds_remain'])
oldscip=subprocess.check_output(['git','-C',str(R),'show','HEAD:report/chapters/scip-correction-results-41167673425.tex'],text=True);newscip=(R/'report/chapters/scip-correction-results-41167673425.tex').read_text();marker='\\section{Correctness prerequisite and scope}';ck('SCIP entire original narrative/body unchanged',oldscip.split(marker,1)[1]==newscip.split(marker,1)[1])
log=(R/'report/main.log').read_text();critical=[s for s in log.splitlines() if any(t in s for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical layout/glyph/reference diagnostic',not critical)
pages=(D/'main.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages
# Locate all new chapters and changed-current context in actual page text.
starts={}
for i,t in enumerate(pages,1):
 m=re.search(r'(?m)^Chapter (80|81|82)\s*$',t)
 if m:starts[int(m.group(1))]=i
ck('three new chapter starts',set(starts)=={80,81,82})
appendix=next(i for i,t in enumerate(pages,1) if i>starts[82] and re.search(r'(?m)^Appendix A\s*$',t));first_chapter=next(i for i,t in enumerate(pages,1) if re.search(r'(?m)^Chapter 1\s*$',t))
selected=set(range(1,first_chapter+1))|set(range(starts[80]-1,appendix+1));located={}
needles=['Completed 45-family theory inventory','Four final theory families and the completed SCIP','Current work remaining in the 45-family inventory','all 45 notes families','all 45 complete','complete theory/source families','Current integration and accepted DATA authority','Later official DATA accuracy acceptance','Shared-core correction progress','Later SCIP completion evidence']
for needle in needles:
 hits=[i for i,t in enumerate(pages,1) if needle in ' '.join(t.split())];located[needle]=hits
 for i in hits:
  if i>first_chapter:selected.update(range(max(1,i-1),min(len(pages),i+2)+1))
# Changed summary/status context only; do not repeat complete old SCIP chapter.
for i in range(450,490):
 if any(word in ' '.join(pages[i-1].split()) for word in ['Development status','Current work remaining','theory/source','native','reviewed']):selected.update(range(max(1,i-1),min(len(pages),i+2)+1))
selected=sorted(selected);readback=D/'actual-readback';readback.mkdir(exist_ok=True)
for i in selected:(readback/f'page-{i:04d}.txt').write_text(pages[i-1])
dump(D/'affected-pages.json',{'physical_pages_one_based':selected,'count':len(selected),'new_math_pages':list(range(starts[80],appendix)),'chapter_starts':starts,'located_context':located,'appendix_first_page':appendix,'whole_report_review':False,'scope':'three complete new math/source-cost chapters,45-family current summaries,dated42checkpoint,SCIP DATA acceptance paragraphs/currentwrapper,pointers,ordinarynavigation,boundaries; unchanged raw DATA and94-page historical chapter authority reused'})
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,D/dst)
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(same),'changed_old_inputs':changed_old,'new_inputs':sorted(set(current)-set(old)),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json')})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_METADATA','checks':checks,'total':len(checks),'PDF_pages':len(pages),'critical_diagnostics':critical,'old_warning_scope':'Existing underfull/foreign-over diagnostics retained; no globally clean-log claim.','actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(selected),'PDF_pages':len(pages),'new_chapter_starts':starts,'appendix':appendix,'project_inputs':len(current),'old_same':len(same),'old_changed':len(changed_old),'PDF_sha256':h(R/'report/main.pdf')}))
