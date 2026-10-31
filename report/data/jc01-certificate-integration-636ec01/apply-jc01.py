"""Begin next JC01 report draft after exact25-family publication; no code release."""
from pathlib import Path
import json,hashlib,shutil,subprocess,re,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-jc01-integration-636ec01';P=B/'report-jc01-proposal-after-r2';N=R/'report/data/jc01-certificate-integration-636ec01';BASE='636ec0144a52910bc9a98f7e78457dd47e7ba715'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==BASE;pub=json.loads((B/'final-actual-reviews-3db-r2/published-verification.json').read_text());assert pub['status']=='PASS' and pub['published_head']==BASE;assert not N.exists();N.mkdir();paths=set()
assert sha(P/'manifest.json')=='ecc7ed163780132ce6843491d7dbf0d5a55f14e7c8ae62ab341790c2b8d554c4';app=json.loads((P/'application-manifest.json').read_text());assert len(app['files'])==101
for e in app['files']:assert e['action']=='ADD' and e['preimage'] is None and not (R/e['path']).exists() and sha(P/e['source'])==e['sha256'],e['path']
for e in app['files']:
 dst=R/e['path'];dst.parent.mkdir(parents=True,exist_ok=True)
 with dst.open('xb') as f:f.write((P/e['source']).read_bytes())
 paths.add(e['path'])
p=R/'report/main.tex';s=p.read_text();anchor='\\include{chapters/im08-bt02-bt10-bt10}\n';add='\\include{chapters/jc01-cardinality-anchors}\n';assert s.count(anchor)==1 and add not in s;p.write_text(s.replace(anchor,anchor+add));paths.add(str(p.relative_to(R)))
p=R/'report/chapters/jc01-cardinality-anchors.tex';s=p.read_text();a='''checkpoint. This proposed chapter adds no measured port, experiment,
recommendation or speed result. The family counts may change only when
ROOT adopts the chapter in a later complete report update. ROOT must build
and read back that actual report, obtain two fresh whole-actual-report
reviews and complete its publication gate. Any native implementation needs
a separate release. The report currently under review is not changed by
this private component proposal.''';b='''checkpoint. This chapter adds no measured port, experiment,
recommendation or speed result. The current draft includes JC01 as its26th
complete theory/source family, subject to ROOT's separate actual-publication
gate under \\path{data/jc01-certificate-integration-636ec01/}. ROOT must build
and read back the complete report and obtain two fresh whole-actual reviews
before publication. Any native implementation needs a separate release.
The earlier25-family publication at \\texttt{636ec014} remains preserved.''';assert a in s;p.write_text(s.replace(a,b))
oldplan=R/'report/data/measurement-followup-3db-integration/work-remaining.json';plan=json.loads(oldplan.read_text());assert plan['counts']['completed_report_theory_packets']==25;family=next(x for x in plan['families'] if x['family']=='JC01');assert family['full_report_theory_packet'] is False;family['full_report_theory_packet']=True;family['report_leaf']={'path':'report/chapters/evidence/jc01-cardinality-anchors.tex','sha256':sha(R/'report/chapters/evidence/jc01-cardinality-anchors.tex')};family['ports']={s:'reviewed_family_without_accepted_measurement' for s in ['discopt','scip']};c=plan['counts'];c['completed_report_theory_packets']=26;c['remaining_family_theory_source_packets']=19;c['other_unmeasured_ports_in_reviewed_families']=47;c['port_slots_in_remaining_families']=38
for s in ['discopt','scip']:
 c['per_solver'][s]['reviewed_family_without_accepted_measurement']+=1;c['per_solver'][s]['family_theory_source_packet_not_completed_here']=19
plan['scope']='Next ROOT JC01 publication draft after immutable636ec014.26completefamilies19remaining only become current publication authority under this batch final actual-report gate. Theory acceptance alone qualifies neither native code nor speed.'
assert len(plan['accepted_first_admissions'])==4 and '86 slots' in plan['not_a_PR_commitment'];dump(N/'work-remaining.json',plan);paths.add(str((N/'work-remaining.json').relative_to(R)))
p=R/'report/data/measured-topic-extension/tranche.json';tranche=json.loads(p.read_text());assert not any(x['topic_id']=='jc01-common-scalar-cardinality-anchors' for x in tranche['pending']);oldtranche=sha(p);tranche['pending'].append({'topic_id':'jc01-common-scalar-cardinality-anchors','solvers':{'discopt':'deferred','scip':'deferred'}});dump(p,tranche);paths.add(str(p.relative_to(R)))
pin=R/'report/tools/measured_extension.py';s=pin.read_text();s,n=re.subn(r"^TRANCHE_SHA256 = '[0-9a-f]{64}'$","TRANCHE_SHA256 = '"+sha(p)+"'",s,flags=re.M);assert n==1;pin.write_text(s);paths.add(str(pin.relative_to(R)))
p=R/'report/chapters/development-status.tex';s=p.read_text();assert s.count('25 complete theory/source families and 20 remaining.')==1;s=s.replace('25 complete theory/source families and 20 remaining.','26 complete theory/source families and19 remaining.');anchor='\\section{New theory and independent native dispositions}\n';paragraph='''JC01 now includes the complete finite-choice reciprocal cost hull, exact
source/export contract, cardinality/anchor pricing proofs and the cheaper
resource-control baselines. Its closed saved source model is authenticated;
actual loaded maps, consumer authority and full native cost remain independently
unqualified for both solvers. It adds no measured assessment or advice.
The full source-certificate follow-up remains a separate research diagnostic
until its own reviews and this report's final gate are complete.

''';assert anchor in s;s=s.replace(anchor,anchor+paragraph);p.write_text(s);paths.add(str(p.relative_to(R)))
p=R/'report/chapters/evidence/current-work-remaining.tex';s=p.read_text();s=s.replace('cover 25 of the45','cover26 of the45') if 'cover 25 of the45' in s else s.replace('cover 25 of the 45','cover26 of the45');s=s.replace('JC07, JC08, JC09;','JC01, JC07, JC08, JC09;').replace('Twenty families lack','Nineteen families lack').replace('22 & 23 & 45','23 &24 &47').replace('Port slots in the 20 remaining families & 20 & 20 & 40','Port slots in the19 remaining families &19 &19 &38').replace('Thus46 slots','Thus48 slots').replace('Thus 46 slots','Thus48 slots').replace('25 author-leaf hashes','26 author-leaf hashes').replace('data/measurement-followup-3db-integration/work-remaining.json','data/jc01-certificate-integration-636ec01/work-remaining.json');p.write_text(s);paths.add(str(p.relative_to(R)))
for rel in ['report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/final.tex']:
 p=R/rel;s=p.read_text();assert 'records25 complete' in s or 'records 25 complete' in s;s=s.replace('records 25 complete','records26 complete').replace('records25 complete','records26 complete').replace('notes families and 20 remaining.','notes families and19 remaining.');p.write_text(s);paths.add(rel)
p=R/'report/README.md';s=p.read_text();s=s.replace('packets cover 25 of the 45 inventory families;\n20 remain.','packets cover26 of the45 inventory families;\n19 remain.');s=s.replace('The new IM08, BT02, BT10 and OT05 chapters','The IM08, BT02, BT10, OT05 and new JC01 chapters');s=s.replace('(data/measurement-followup-3db-integration/root-integration.json)','(data/jc01-certificate-integration-636ec01/root-integration.json)',1);s=s.replace('checkpoint has 25 complete theory/source families.','checkpoint has26 complete theory/source families.');p.write_text(s);paths.add(str(p.relative_to(R)))
copies=[]
for f in P.rglob('*'):
 if not f.is_file() or f.is_relative_to(P/'proposed'):continue
 dst=N/'proposal-support'/f.relative_to(P);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dst);paths.add(str(dst.relative_to(R)));copies.append({'source':str(f),'destination':str(dst.relative_to(R)),'sha256':sha(dst)})
for name in ['published-verification.json','committed-head.json']:
 src=B/'final-actual-reviews-3db-r2'/name;dst=N/'antecedent-publication'/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
script=N/'apply-jc01.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
record={'schema':1,'status':'NEXT_JC01_DRAFT_APPLIED_NO_NEW_PUBLICATION_OR_CODE_RELEASE','input_published_report':BASE,'old_root_gate_sha256':sha(R/'report/data/measurement-followup-3db-integration/root-integration.json'),'new_packet_manifest_sha256':sha(P/'manifest.json'),'application_manifest_sha256':sha(P/'application-manifest.json'),'full_scientific_leaf_sha256':sha(R/'report/chapters/evidence/jc01-cardinality-anchors.tex'),'work_remaining_sha256':sha(N/'work-remaining.json'),'old_tranche_sha256':oldtranche,'new_tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),'source_history_unchanged':sha(R/'report/data/source-history/revisions.json'),'next_scope':{'complete_families':26,'remaining':19,'accepted_first_ports':4,'conditional_unmeasured':86,'qualified_unaccepted':1,'other_reviewed':47,'unreviewed':38,'main_topics':23,'main_assessments':44,'ON':13,'OFF':31},'support':copies,'scientific_diagnostic_in_progress_not_yet_integrated':True,'two_new_whole_actual_reviews_required':True,'ready_for_code':False,'no_source_science_DATA_gate_history_or_solver_changes':True};dump(N/'ROOT-application.json',record);paths.add(str((N/'ROOT-application.json').relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert not paths&set(protected);assert all(sha(R/p)==v for p,v in protected.items());dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':'NEXT_JC01_DRAFT_APPLIED','owned':len(paths),'full_family_count':26,'remaining':19,'new_tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),'shared_old_publication_preserved_at_Git':BASE}))
