import pathlib,json,hashlib,re,datetime
from pypdf import PdfReader
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';A=F/'ROOT-bt11-event-review-and-audit-report-intake-20261101';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');nav=json.loads((O/'navigation-final-classification.json').read_text());remote=[]
for x in nav['remote']:
 p=R/'report'/x['file'];assert p.is_file();n=int(re.match(r'\[(\d+),',x['destination'])[1]);pr=PdfReader(p);assert 0<=n<len(pr.pages);remote.append({**x,'absolute_target':str(p),'target_pages':len(pr.pages),'numeric_target_in_range':True})
(O/'remote-navigation-receipt.json').write_text(json.dumps(remote,indent=2)+'\n')
inputs={}
def add(p,role):
 p=pathlib.Path(p);assert p.is_absolute() and p.is_file();b=p.read_bytes();v={'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'roles':[role]}
 if str(p) in inputs:
  assert inputs[str(p)]['sha256']==v['sha256'];inputs[str(p)]['roles'].append(role)
 else:inputs[str(p)]=v
for x in json.loads((O/'input-map-05.json').read_text()):
 add(x['path'],'complete fresh byte/hash authentication under proposal/custody/application/subject/science guards')
for x in json.loads((O/'build-pass-input-map.json').read_text())['inputs']:add(x['path'],'all three full build passes / exact prior-pass auxiliary inputs')
for x in json.loads((O/'parent-command-input-map.json').read_text())['files']:add(x['path'],'retained parent command/true stdout/stderr/status data only')
for x in remote:add(x['absolute_target'],'actual existing GoToR target and numeric destination range')
for p in [P.parent/'TASK.md',F/'ROOT-next-publication-and-intake-20261101/COMMON.md',A/'ROOT-report-application-adoption.json',P/'bt11audit-actual-review-subject-01.json',P/'bt11audit-owned-with-build.json',P/'bt11audit_install_01.py',P/'bt11audit_install_02.py',P/'audit_full_main_01.py',P/'publish.py',Q/'faithful-body-bindings-v3.json',B if False else P/'final-main-build-07/historical-pre-audit-main.pdf']:
 add(p,'authority or relevant retained preparation/build program read as DATA ONLY')
for p in sorted(A.iterdir()):
 if p.name.startswith(('reader-01','reader-02')) and p.is_file():add(p,'original mixed file/Git reference reader failure and corrected reader data; no execution')
for p in (P/'bt11audit-report-edit-01').rglob('*'):
 if p.is_file():add(p,'precise actual main semantic insertion / scoped editorial amendment')
for p in [R/x for x in json.loads((O/'table-headers-and-data-contracts.json').read_text())['exact_inputs']]:add(p,'normal current data identity and literal counts; no scientific calculation')
# The exact prior packet map separately enumerates 18 packets and every5413 manifest member.
reuse=json.loads((O/'exact-prior-review-reuse-map.json').read_text())
for p in [P/'review-bt11-01/review.md',P/'review-dc07-01/review.md',F/'delegated/finish-IQ-and-seventh/HANDOFF.md',F/'delegated/finish-IQ-and-seventh/MANIFEST.json',F/'delegated/finish-IQ-and-seventh/SEAL.json']:
 add(p,'complete old accepted actual scope/2122-page handoff reuse; no new whole-science review')
(O/'exact-input-map.json').write_text(json.dumps({'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'inputs':sorted(inputs.values(),key=lambda x:x['path']),'separate_exact_reuse_map':'exact-prior-review-reuse-map.json','read_rule':'Retained executable programs are DATA ONLY. All substantive current readers are new and retained with original command/return/streams. Hash authentication is not a new scientific review.','current_final_subject':'inputs/bt11audit-actual-review-subject-01.json'},indent=2)+'\n')
print('Exact distinct input paths',len(inputs),'GoToR paths/pages valid',len(remote));print('Reuse map top-level shape',type(reuse).__name__,str(reuse)[:100]);print('own inputs', [x.name for x in (O/'inputs').iterdir()])
