from pathlib import Path
import json,hashlib,subprocess,os,re,datetime
D=Path(__file__).parent;O=D.parent;F=O.parent.parent.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=F/'ROOT-final-source-and-two-accepted-reports-20261101/binary-count-forest-accepted-private-report'
def j(p):return json.loads(Path(p).read_text())
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
before=j(O/'forest-report-edit-01/graph-before.json');after=j(O/'forest-report-edit-01/graph-after.json');fresh=j(D/'active-include-graph.json')
assert list(fresh['counts'])==after['paths']
assert after['duplicates']==before['duplicates']==fresh['duplicate_labels_literal_active']
added={k:v for k,v in after['labels'].items() if k not in before['labels']}
assert set(added)=={'sec:bcf-b4-41283635455-advice','sec:bcf-b4-41283635455-limits'}
for k,v in before['labels'].items():assert after['labels'][k]==v
for k,v in after['labels'].items():
 if 'binary-count-forest' in k or 'bcf-b4-41283635455' in k:assert len(v)==1,(k,v)
for rel in after['paths']:
 p=R/rel
 for ancestor in [p,*p.parents]:assert not ancestor.is_symlink(),ancestor
assert j(O/'forest-report-edit-01/live-guards.json')['predecessor_merge']==j(O/'commands/twelfth-readback/stdout')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
tree=set(subprocess.check_output(['git','-C',str(R),'ls-tree','-r','--name-only','HEAD'],env=env).decode().splitlines())
for m in j(P/'payload-application-map.json')['payload_files']:assert m['relative_destination'] not in tree
wr='report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex'
assert (O/'forest-report-edit-01/preimages'/wr).read_bytes()==(O/'forest-application-01/postimages'/wr).read_bytes()
pub=R/'report/data/forest-publication-20261101'
for dst,src in [('proposal-MANIFEST.json',P/'MANIFEST.json'),('proposal-SEAL.json',P/'SEAL.json'),('proposal-ready.json',P/'ready.json'),('ROOT-forest-energy-report-application-adoption.json',F/'ROOT-next-native-owner-and-completed-data-20261101/ROOT-forest-energy-report-application-adoption.json')]:assert (pub/dst).read_bytes()==src.read_bytes()
# Preserve the exact external bytes that underlie the review; no whole tree copy.
inputs=j(D/'verified-inputs.json')
paths=set(Path(p) for p in inputs)
paths.update(R/rel for rel in j(O/'forest-owned.json'))
paths.update(R/rel for rel in after['paths'])
paths.update([R/'report/main.pdf',R/'report/tools/measured_extension.py',R/'report/tools/source_history.py',R/'report/tools/test_legacy_admission.py',O.parent/'TASK.md',F/'ROOT-next-publication-and-intake-20261101/COMMON.md'])
for name in ['forest-application-01','forest-report-edit-01','forest-report-preview-01']:
 paths.update(p for p in (O/name).rglob('*') if p.is_file())
for name in ['review-schema-01','review-twelfth-01']:
 paths.update(O/name/n for n in ['review.md','receipt.json','MANIFEST.json','SEAL.json'])
for name in ['forest-owned.json','forest-review-brief-01.txt','forest-loader-equivalence.json','ROOT-forest-energy-extension-receipt.json','RECOVERY-current.json','administrative-errors-01.txt','administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','administrative-incidents-05.json','accidental-placeholder-remediation.json','accidental-placeholder-recovery.bin','continuation-reader-disclosures-01.json']:
 paths.add(O/name)
for name in ['forest-loader-before','forest-loader-after','twelfth-readback']:
 paths.update(p for p in (O/'commands'/name).iterdir() if p.is_file())
for p in sorted(paths):
 actual={'sha256':h(p),'bytes':p.stat().st_size}
 if str(p) in inputs:assert inputs[str(p)]==actual,str(p)
 inputs[str(p)]=actual
(D/'INPUT_MANIFEST.json').write_text(json.dumps({'scope':'exact current reviewed inputs; complete preexisting scientific coverage reused through its immutable manifests and custody graph, not re-reviewed','files':inputs},indent=2)+'\n')
(D/'graph-closure.json').write_text(json.dumps({'before_paths':len(before['paths']),'after_paths':len(after['paths']),'new_literal_labels':added,'all_prior_label_locations_exact':True,'all_affected_labels_unique':True,'inherited_duplicate_groups':list(before['duplicates']),'create_destinations_absent_from_HEAD':37,'full_component_path_symlink_check':'PASS','publication_authority_copies_exact':True},indent=2)+'\n')
(D/'visual-inspection.json').write_text(json.dumps({'inspector':'Codex gpt-6.1-sol ultra; actual view_image tool inspection','actual_preview':str(O/'forest-report-preview-01/pass-02/wrapper.pdf'),'preview_sha256':h(O/'forest-report-preview-01/pass-02/wrapper.pdf'),'pages':[{'physical_page':1,'raster':'advice-01.png','sha256':h(D/'advice-01.png'),'observation':'All title, candidate/pending/accepted status, exact run/candidate/baseline/options/harness, full/cohort figures, raw/CSV costs and endpoint85/gap86 caveats legible. No clipping, overlap or missing text.'},{'physical_page':2,'raster':'advice-02.png','sha256':h(D/'advice-02.png'),'observation':'Both DATA hashes and ROOT hash, scientific/native/constructor limits, missing linker/clock/runtime/points/noise qualifications, original-PDF hash and context, pending gates and standalone evidence links legible. No clipping or overlap.'}],'original_nine_page_scientific_coverage':'Reused exact paired official DATA coverage by dd693359102468fced4b2e3ff67ee507b974315c252996da4554d5afc11004bc; no new whole scientific vote.'},indent=2)+'\n')
print(json.dumps({'input_files':len(inputs),'active_paths':len(after['paths']),'before_paths':len(before['paths']),'new_literal_labels':list(added),'all_prior_labels_unchanged':True,'all_active_path_components_safe':True}))

