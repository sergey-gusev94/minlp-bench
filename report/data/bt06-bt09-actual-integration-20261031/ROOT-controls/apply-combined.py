from pathlib import Path
import hashlib,json,copy,shutil,subprocess,os,stat,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt06-bt09-actual-integration-20261031';N=R/'report/data/bt06-bt09-actual-integration-20261031';P1=B/'report-bt06-proposal-20261031';P2=B/'report-bt09-proposal-20261031';HEAD='bd86f6e62bcc374a7a3f6c33f24bd8ffdd8f2a6b'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(p,v):assert h(p)==v['sha256'] and p.stat().st_size==v['bytes'],str(p)
def writejson(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip()==HEAD
assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']);assert not N.exists()
pro=json.loads((B/'preserved-worktree.json').read_text())['files']
for n,v in pro.items():assert h(R/n)==v,n
for p,expected in [(P1,'4723b5ee1541897a90ec93779d187530275e845970a1c3c88a3741ece25aab10'),(P2,'646a75209d9d736f9731e8314e8f615775fd145c90a1b098c2acc9faaf8d62a4')]:
 assert h(p/'PROPOSAL-MANIFEST.json')==expected
 m=json.loads((p/'PROPOSAL-MANIFEST.json').read_text());fs=m['files'];pairs=list(fs.items()) if isinstance(fs,dict) else [(x['path'],x) for x in fs]
 for n,v in pairs:check(p/n,v)
 ready=json.loads((p/'ready-for-root-inspection.json').read_text());assert ready['ready_for_root_inspection'] and ready['actual_report_integration_reviewed'] is False
 for key,name in [('manifest','PROPOSAL-MANIFEST.json'),('seal','SEAL.json')]:
  if 'path' in ready[key]:assert ready[key]['path']==name
  check(p/name,ready[key])
a1=json.loads((P1/'APPLICATION-MANIFEST.json').read_text());a2=json.loads((P2/'APPLICATION-MANIFEST.json').read_text());creates=[]
for x in a1['files']:
 p=R/x['target'];check(P1/x['postimage']['path'],x['postimage'])
 if x['action']=='create_if_absent':assert not p.exists();creates.append((x['target'],P1/x['postimage']['path'],x['postimage']))
 else:check(p,x['preimage']);assert p.read_bytes()==(P1/x['preimage']['path']).read_bytes()
for x in a2['existing_file_changes']:
 check(R/x['path'],x['preimage']);check(P2/x['postimage_path'],x['postimage']);assert (R/x['path']).read_bytes()==(P2/x['preimage_path']).read_bytes()
for x in a2['new_files']:
 assert not (R/x['path']).exists();check(P2/x['postimage_path'],x['postimage']);creates.append((x['path'],P2/x['postimage_path'],x['postimage']))
assert len({n for n,p,v in creates})==len(creates)
for n,p,v in creates:assert not Path(n).is_absolute() and '..' not in Path(n).parts and n not in pro
old_sources=json.loads((R/'report/data/discopt-affine-observer-continuation-20261031/ROOT-controls/source-inputs.json').read_text())
for n,v in old_sources.items():check(R/n,v)
# Current authority files are immutable except the intentional main include insertion.
guards=json.loads((B/'report-discopt-native-followups-20261031/unchanged-authority-guards.json').read_text())['files']
for n,v in guards.items():check(R/n,v)
for n,p,v in creates:
 dest=R/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest);check(dest,v)
# Restore complete original directory entries/times for both plain packet mirrors.
restored_dirs=0
for p,stem in [(P1,'bt06-affine-forest-backend'),(P2,'bt09-series-parallel-flow-endpoints')]:
 src=p/'proposed/report/data'/stem;dest=R/'report/data'/stem
 for q in [src]+sorted(src.rglob('*')):
  if q.is_dir():(dest/q.relative_to(src)).mkdir(parents=True,exist_ok=True)
 for q in sorted([src]+[q for q in src.rglob('*') if q.is_dir()],key=lambda q:len(q.parts),reverse=True):
  out=dest/q.relative_to(src);shutil.copystat(q,out);s=q.stat();t=out.stat();assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(stat.S_IMODE(t.st_mode),t.st_uid,t.st_gid,t.st_mtime_ns);restored_dirs+=1
new=[n for n,p,v in creates];changes=[]
def putnew(n,data):
 p=R/n;assert not p.exists();p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);new.append(n)
def replace(n,data,meaning):
 p=R/n;before=p.read_bytes();assert before==subprocess.check_output(['git','-C',str(R),'show',HEAD+':'+n]),n
 q=D/'preimages'/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);p.write_bytes(data)
 changes.append({'path':n,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':h(p),'scope':meaning})
# Compose both guarded includes over their common old preimage, no proposal overwrite.
n='report/main.tex';old=(R/n).read_bytes();needle=b'\\appendix\n';assert old.count(needle)==1
replace(n,old.replace(needle,b'\\include{chapters/bt06-affine-forest-backend}\n\\include{chapters/bt09-series-parallel-flow-endpoints}\n\n'+needle),'Two new owning chapters before appendix; prior include order unchanged.')
parent_path='report/data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json';parent=json.loads((R/parent_path).read_text());families=copy.deepcopy(parent['families']);assert len(families)==45
replacements=[json.loads((P1/'guidance/BT06-family-replacement.json').read_text()),json.loads((P2/'guidance/BT09-family-replacement.json').read_text())]
for f in replacements:
 matches=[i for i,x in enumerate(families) if x['family']==f['family']];assert len(matches)==1 and families[matches[0]]['full_report_theory_packet'] is False;families[matches[0]]=f
accepted=json.loads((D/'accepted-port-inputs.json').read_text());portmap={'discopt-book-star-cuts':('JC03','discopt'),'discopt-quadratic-path-cuts':('JC02','discopt'),'scip-quadratic-path-cuts':('JC02','scip'),'discopt-onehot-transport-floor':('IM02','discopt'),'scip-shared-scalar-cubic-cuts':('JC04','scip'),'scip-nuclear-root-bounds':('OT02','scip'),'discopt-reciprocal-resource-certificate':('JC01','discopt')}
for x in accepted['admissions']:
 family,solver=portmap[x['feature']];f=next(f for f in families if f['family']==family);assert f['full_report_theory_packet'];f['ports'][solver]='accepted_measured_OFF'
for f in families:
 for v in [f.get('report_leaf')]+f.get('report_followups',[]):
  if v:assert h(R/v['path'])==v['sha256'],v['path']
counts_per={s:dict(collections.Counter(f['ports'][s] for f in families)) for s in ['discopt','scip']}
assert sum(f['full_report_theory_packet'] for f in families)==29
assert counts_per['discopt']=={'reviewed_family_without_accepted_measurement':25,'family_theory_source_packet_not_completed_here':16,'accepted_measured_OFF':4}
assert counts_per['scip']=={'reviewed_family_without_accepted_measurement':26,'family_theory_source_packet_not_completed_here':16,'accepted_measured_OFF':3}
counts={'inventory_families':45,'completed_report_theory_packets':29,'remaining_family_theory_source_packets':16,'conditional_first_port_slots':90,'accepted_measured_ports':7,'authorized_unmeasured_investigations':0,'other_unmeasured_ports_in_reviewed_families':51,'port_slots_in_remaining_families':32,'per_solver':{s:{'accepted_measured_OFF':counts_per[s].get('accepted_measured_OFF',0),'separate_authorized_investigation_without_accepted_measurement':0,'reviewed_family_without_accepted_measurement':counts_per[s]['reviewed_family_without_accepted_measurement'],'family_theory_source_packet_not_completed_here':counts_per[s]['family_theory_source_packet_not_completed_here']} for s in counts_per}}
checkpoint={'schema':2,'scope':'Current ROOT BT06+BT09 reviewed-family adoption. Planning classification only; no new SOURCE/DATA/measurement or performance judgment. Prior frozen checkpoints remain immutable.','counts':counts,'families':families,'accepted_first_admissions':[x['feature'] for x in accepted['admissions']],'parent_checkpoint':{'path':parent_path,'sha256':h(R/parent_path)},'current_accepted_input_binding':{'path':'accepted-port-inputs.json','sha256':h(D/'accepted-port-inputs.json')},'qualified_slot_definition':parent['qualified_slot_definition'],'not_a_PR_commitment':'The83 slots without accepted first measurements are conditional opportunities, not promised implementations, work-duration or additive-speed forecasts. Both new families remain source/cost deferred for both solvers.','book_R2':parent['book_R2'],'measured_metadata_unchanged':{'topics':26,'assessments':47,'ON':13,'OFF':34,'matrix':69,'ledger':80},'both_feature_comparison_holds_retained':True,'new_native_source_activation_speed_or_global_correctness_claim':False}
putnew('report/data/bt06-bt09-actual-integration-20261031/work-remaining.json',(json.dumps(checkpoint,indent=2)+'\n').encode())
current=r'''\section{Current work remaining in the 45-family inventory}
\label{sec:current-work-remaining}
This inventory is separate from the original 20-topic campaign. Complete
reviewed theory/source packets integrated in this report cover 29 of the
45 families: BT01, BT02, BT03, BT04, BT05, BT06, BT09, BT10, BT12;
JC01, JC02, JC03, JC04, JC05, JC06, JC07, JC08, JC09; DC08;
IM02, IM03, IM04, IM06, IM07, IM08, IM10; OT02, OT04 and OT05.
Sixteen families lack an integrated completed current full packet here.
Completed theory can still conclude source/cost deferral. The newly added
BT06 and BT09 each defer both native ports; their algorithmic bounds and
exact reference checks do not establish native usefulness or solver speed.

Seven first ports have accepted measurements, all OFF: Discopt book/star,
both quadratic-path ports, Discopt IM02, SCIP JC04, SCIP OT02 and repaired
Discopt JC01. Book R2 adds a later source measurement of the same feature,
with no extra family or first port. Each family contributes at most one
first slot per solver, and the categories below are disjoint.
\begin{center}\small
\begin{tabular}{p{.58\linewidth}rrr}
\hline
Inventory category & Discopt & SCIP & Total\\
\hline
Admitted measured first ports & 4 & 3 & 7\\
Qualified port without accepted measurement & 0 & 0 & 0\\
Other ports in reviewed families without accepted measurements & 25 & 26 & 51\\
Port slots in the 16 remaining families & 16 & 16 & 32\\
\hline
Conditional first-port ceiling & 45 & 45 & 90\\
\hline
\end{tabular}
\end{center}
Discopt JC01's first admission uses repaired source \texttt{ef302b56} and
run \texttt{41142523410}. Both complete independent new-run DATA reviews
PASS and ROOT adopted OFF without override. The earlier \texttt{bd5948af}/
run \texttt{41125218340} remains unaccepted history. SCIP JC01 remains
independently deferred. A qualified later source revision of an already
measured port does not create another first-port slot.

The 83 conditional slots without accepted first measurements are not promised
implementations or PRs. They include possible deferrals. Existing native
consequences, source ownership, numerical authority, acquisition and full
solve cost can rule out a port. No engineering-week or speed forecast follows.
Source revisions, engineering repairs and within-family follow-ups do not
increase the family or first-port counts. The current versioned 45-family
snapshot, source-leaf bindings and independently reconciled counts are in
\path{data/bt06-bt09-actual-integration-20261031/work-remaining.json}.
The earlier \path{data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json}
remains an exact historical checkpoint; its old admission counters are not
transplanted into this current snapshot. All earlier proposals and recorded
plans remain dated history. Current source epochs and holds are recorded in
Section~\ref{sec:root-adoption-current-20261031} and
Section~\ref{sec:root-affine-observer-continuation-20261031}.
'''
replace('report/chapters/evidence/current-work-remaining.tex',current.encode(),'Current29-family snapshot; historical parent JSON and old source/data decisions preserved.')
n='report/README.md';text=(R/n).read_text();before='''The report retains reviewed developments for **27 of 45 notes families**,
with 18 remaining. Its 90 first-port slots partition as seven admitted OFF,
zero qualified without an accepted measurement, 47 other reviewed slots and
36 slots in unreviewed families. These are conditional slots, not promised
implementations. Native source/cost deferrals remain separate from theory.''';after='''The report retains reviewed developments for **29 of 45 notes families**,
with 16 remaining to integrate as completed current packets. Its90 first-port
slots partition as seven admitted OFF, zero qualified without an accepted
measurement,51 other reviewed slots and32 slots in unreviewed families.
BT06 and BT09 add reviewed theory and four source/cost deferrals, with no
implementation or speed claim. These are conditional slots, not promised PRs.
The [current snapshot](data/bt06-bt09-actual-integration-20261031/work-remaining.json)
preserves the earlier frozen family records and reconciles current admissions.'''.replace('Its90','Its 90').replace('measurement,51','measurement, 51').replace('and32','and 32');assert text.count(before)==1;text=text.replace(before,after)
before='''and [cheap-quadratic owner](chapters/native-cheap-quadratic.tex). Cheap-cut
strength and incremental cost remain unmeasured because complete live state
and an actual warm sink are unavailable. Both solvers retain the correction
and baseline gates; local theory, diagnosis and source repair may continue.''';after='''and [cheap-quadratic owner](chapters/native-cheap-quadratic.tex). That installed-API
checkpoint could not acquire complete live state or a warm sink. The later
[source-bound local observer](chapters/evidence/discopt-root-transaction-observer-20261031.tex)
acquired actual post-OA state and bounded warm transactions, with no material
local LP-objective strengthening observed. Candidate/fallback tracing and
production source/cost qualification remain incomplete; no solver-speed result
follows. The [bounded affine correction contract](chapters/evidence/discopt-certified-affine-correction-20261031.tex)
now has a separate implementation/local-qualification release; this is no source
clearance or baseline transition. Both solvers retain the correction and baseline
gates; local theory, diagnosis and separately authorized source repair may continue.''';assert text.count(before)==1;text=text.replace(before,after)
replace(n,text.encode(),'Update current29/16 planning; correct stale installed-API overview by distinguishing later local observer; no old DATA or scientific body edit.')
n='report/chapters/development-status.tex';text=(R/n).read_text();before='27 complete theory/source families and 18 remaining.';assert text.count(before)==1;text=text.replace(before,'29 complete theory/source families and 16 remaining. BT06 and BT09 add\nreviewed theory with independent native deferrals; no new measured assessment\nor speed decision follows.');replace(n,text.encode(),'Update current integrated-family count, retain26/47/13/34 measured counts.')
n='report/chapters/features.tex';text=(R/n).read_text();before='records 27 complete notes families\nand 18 remaining.';assert text.count(before)==1;text=text.replace(before,'records29 complete notes families\nand16 remaining.'.replace('records29','records 29').replace('and16','and 16'));replace(n,text.encode(),'Current overview counts only; accepted feature/source advice unchanged.')
context=r'''\section{BT06 and BT09 reviewed-family adoption}
\label{sec:root-bt06-bt09-adoption-20261031}
ROOT adopts the complete reviewed BT06 affine-forest and BT09 ordinary-flow
profile packets in Chapters~\ref{ch:bt06-affine-forest-backend} and
\ref{ch:bt09-series-parallel-flow-endpoints}. Their complete mathematical bodies,
independent solver dispositions, exact reference evidence, improvements,
failures and original review scopes are preserved. Both native ports remain
source/cost deferred for each family. A proved arithmetic/allocation bound and
synthetic checks do not demonstrate a useful native consumer or net speed.
The current inventory in Section~\ref{sec:current-work-remaining} therefore has
29 integrated complete families and16 remaining, with90 first-port slots
partitioned7acceptedOFF,0qualified,51otherreviewed and32unreviewed.
These conditional counts are not promised implementations or time estimates.
The26 measured topics,47assessments,13ON/34OFF decisions,69matrix records
and80ledger rows stay unchanged. No case is rescored or assigned a new cause.

The new versioned checkpoint carries all45 existing family identities and
source-leaf bindings. It uses the seven already-applied admissions, rather than
the earlier frozen JSON's five-plus-two preparation counters. The historical
JSON, accepted source/data records, pins and all prior dated checkpoints stay
exact. Source revisions and correctness repairs add no family or first slot.
The prior installed-API cheap-cut limitation is also distinguished in the
current README from the later source-bound local warm-transaction observation;
the complete original bodies and their limited conclusions are unchanged.

After the published affine-theory gate at \texttt{bd86f6e6}, ROOT separately
released correction-only Discopt implementation and local source qualification.
The exact release/TASK are preserved in
\path{data/bt06-bt09-actual-integration-20261031/source-release/}.
That work is not production source acceptance, an experiment release or a
baseline transition. Both prospective production-feature comparison holds
remain. This family adoption releases no BT06/BT09 native implementation or
experiment. Reviews cover the changes and affected parts; prior unchanged
mathematical, SOURCE, DATA and report reviews keep their recorded authority.
'''
# Plain spacing in prose; preserve technical mathematical identifiers.
for before,after in [('and16','and 16'),('with90','with 90'),('partitioned7acceptedOFF,0qualified,51otherreviewed and32unreviewed','partitioned as seven accepted OFF, zero qualified,51 other reviewed and32 unreviewed'),('qualified,51','qualified, 51'),('and32','and 32'),('The26','The 26'),('topics,47assessments,13ON/34OFF decisions,69matrix records','topics,47 assessments,13 ON/34 OFF decisions,69 matrix records'),('topics,47','topics, 47'),('assessments,13','assessments, 13'),('decisions,69','decisions, 69'),('and80ledger','and 80 ledger'),('all45','all 45')]:context=context.replace(before,after)
putnew('report/chapters/evidence/root-bt06-bt09-adoption-20261031.tex',context.encode())
n='report/chapters/evidence/root-adoption-context-20261031.tex';replace(n,(R/n).read_bytes()+b'\n\\input{chapters/evidence/root-bt06-bt09-adoption-20261031}\n','Append current family adoption and separate correction-release context; old body prefix exact.')
for name in ['TASK.md','ROOT-release.json']:
 src=B/'discopt-affine-production-release-20261031'/name;putnew(str((N/'source-release'/name).relative_to(R)),src.read_bytes())
for src in [D/'accepted-port-inputs.json',D/'BT06-Root-adoption-intent.json',B/'bt09-root-intake-20261031/ROOT-intake.json']:
 putnew(str((N/'ROOT-controls'/src.name).relative_to(R)),src.read_bytes())
for n,v in pro.items():assert h(R/n)==v,n
for n,v in guards.items():
 if n!='report/main.tex':check(R/n,v)
receipt={'schema':1,'antecedent':HEAD,'status':'APPLIED_PENDING_ACTUAL_AFFECTED_REVIEW','proposal_manifests':{'BT06':h(P1/'PROPOSAL-MANIFEST.json'),'BT09':h(P2/'PROPOSAL-MANIFEST.json')},'new_files':[{'path':n,'bytes':(R/n).stat().st_size,'sha256':h(R/n)} for n in new],'changes':changes,'proposal_adjustments':'BT06 four conditional proposal replacements composed into adopted combined current summaries; main includes composed over common old preimage. Scientific new files exact proposed bytes. README stale installed-API synopsis separately corrected; no scientific body changes.','plain_transport_directories_restored':restored_dirs,'protected_exact_UNSTAGED':476,'unchanged_non_main_authority_guards':37,'counts':counts,'measured_source_DATA_advice_pins_algorithms_changed':False,'whole_report_rereview_required':False}
writejson(D/'application.json',receipt);writejson(N/'ROOT-controls/application.json',receipt);shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name)
print(json.dumps({'status':receipt['status'],'new_files':len(new),'changes':len(changes),'directories_restored':restored_dirs,'complete_families':29,'remaining':16}))
