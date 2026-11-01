from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,subprocess,traceback
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101');O=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output';D=O/'review-tenth-01';R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT')};env['GIT_OPTIONAL_LOCKS']='0'
def info(p):
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def write(n,v):
 with (D/n).open('x') as f:json.dump(v,f,indent=2);f.write('\n')
def git(root,*args):
 q=subprocess.run(['git','--no-optional-locks','-C',str(root),*args],env=env,capture_output=True);assert q.returncode==0,q.stderr;return q.stdout.decode()
try:
 inputs={}
 for n in ['input-bindings-audit.json','input-bindings-audit-v2.json','input-bindings-pdf.json','input-bindings-supplement.json']:
  for p,v in json.loads((D/n).read_text()).items():
   if p in inputs:assert inputs[p]==v,('conflicting observation',p)
   inputs[p]=v
 # Bind the adopted complete source-packet manifest, plus actual personally viewed parent rasters.
 subject=B/'delegated/three-accepted-serial-normalizations/packet/MANIFEST.json';assert info(subject)['sha256']=='2b0ad120b8182b71d5850b73faf0e81dadd847d0fba4a581841ed71b33df7f61';inputs[str(subject)]=info(subject)
 for n in ['advice-01.png','advice-02.png','status-table-13.png','status-table-14.png','status-table-15.png']:
  p=O/'tenth-report-preview-01'/n;inputs[str(p)]=info(p)
 for p,v in inputs.items():assert info(Path(p))==v,('final input drift',p)
 write('INPUT-MANIFEST.json',{'schema':1,'files':inputs,'scope':'Exact bytes read for this assigned actual tenth review; original complete coverage reused through its verified sealed artifacts. Parent/private programs were data only.'})
 before=json.loads((D/'entry-safety.json').read_text());after={'R_head':git(R,'rev-parse','HEAD').strip(),'R_status':git(R,'status','--porcelain=v1'),'R_index':git(R,'diff','--cached','--name-only'),'H_head':git(H,'rev-parse','HEAD').strip(),'H_status':git(H,'status','--porcelain=v1')}
 assert before==after and after['R_index']==after['H_status']==''
 protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files'];assert len(protected)==476
 for n,h in protected.items():assert info(R/n)['sha256']==h
 write('exit-safety.json',{'state':after,'matches_entry':True,'all_protected_originals_exact_unstaged':476,'input_identities_reverified':len(inputs),'all_GIT_environment_variables_stripped':True,'no_shared_write':True})
 for name in ['audit-02','pdf-and-table-01','supplement-01']:
  assert (D/(name+'.stderr')).read_bytes()==b''
  assert 'PASS' in (D/(name+'.stdout')).read_text()
 audit=json.loads((D/'audit-results.json').read_text());pdf=json.loads((D/'pdf-and-table-results.json').read_text());supp=json.loads((D/'supplement-results.json').read_text())
 utc=datetime.now(timezone.utc).isoformat()
 receipt={'schema':1,'verdict':'PASS','complete_assigned_scope':True,'unconditional':True,'findings':[],'objections':[],'completed_UTC':utc,'reviewer':{'role':'Actual tenth scoped review sub-agent','runtime':'T3 Code, Codex harness','model':'gpt-6.1-sol','reasoning_effort':'ultra','children':0},'R_head':after['R_head'],'authority':{'TASK':'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2','COMMON':'6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0','ROOT_10':'82904e0f82a1b276e0e3842c84c1736134613a26e3bd7cc92d3596678411b3b5','batch_manifest':'752656237fc4e34e46e21b98f0723d483aab37ba0e19821a68183a5ac9f2031f','admin_review':'15d4bac9404e7dcb700708625088c907a4e9362728b6a994408a7544cb42c10c','admin_manifest':'f1d50cf8be58323961235e3d11c1acb3c14c16fa16a714d66582afdb57ded3e5'},'metadata':audit['metadata'],'source_graph':audit['source_graph'],'reused_reviews':audit['reused_reviews'],'original_report_tree_files_exact_to_HEAD':665,'current_preview':{'path':str(O/'tenth-report-preview-01/wrapper.pdf'),**info(O/'tenth-report-preview-01/wrapper.pdf'),'pages':15,'personally_viewed_and_fully_read':[1,2,13,14,15],'science3_to12_reused':True,'original_forms_exact':10,'advice_live_URI_targets':4,'outer_table_references_undefined_expected':47,'table_annotations':0,'no_global_link_PASS':True},'main_registry':supp['main_registry'],'historical_main':audit['historical_main'],'original_metadata':supp['original_metadata_absences_and_timestamps'],'whole_report_check':'Actual inherited FAIL on unchanged seven duplicate-label groups; not rerun, relabeled or waived.','deferred_distinct_scope':'Eleventh final full-main build/review: actual final pagination and both rendered table links. Current review is complete assigned source+preview scope.','unwaived_debt':['legacy unaffected paragraph-anchor discrepancy','original grid receipt and failed-fixture gaps','parent disclosed link/scope/driver incidents; no strict permission-compliance claim'],'scientific_state':{'path':'OFF','numerical_ON_predicate':False,'override':False,'losses_explained':False,'finish_change':False,'adverse_quality_cases':93,'Potts_and_aggregate_canonical_admission':'pending','twelfth':'HELD, no schema repair'},'scope_actions':{'fresh_readers':True,'one_current_canonical_table_generation_with_real_loader':True,'PDF_tools':True,'saved_parent_or_private_program_execution':False,'children':0,'network':False,'PR':False,'watch':False,'native':False,'solver':False,'benchmark':False,'scientific_recalculation':False,'shared_writes':False,'cleanup_or_deletion':False,'freed_bytes':0},'protection':{'originals_exact_unstaged':476,'H_head':after['H_head'],'H_clean':True,'R_HEAD_status_index_unchanged':True,'input_files':len(inputs)},'diagnostics':'All failed review readers, inputs, observed discovery results, direct audit captures and corrected successors retained; see diagnostics.json.','outputs':'Exhaustive MANIFEST plus terminal SEAL; no self-hash cycle.'}
 write('receipt.json',receipt)
 files={}
 for p in sorted(D.rglob('*')):
  assert not p.is_symlink(),p
  if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json']:files[str(p.relative_to(D))]=info(p)
 write('MANIFEST.json',{'schema':1,'root':str(D),'status':'SEALED_COMPLETE_ASSIGNED_SCOPE_PASS','files':files,'excluded':['MANIFEST.json','SEAL.json'],'rule':'MANIFEST binds every other output, including review/receipt/INPUT-MANIFEST/readers/diagnostics. Terminal SEAL binds MANIFEST/review/receipt/input bindings. No self-hash cycle.'})
 # Terminal artifact: do not write or execute further review work after this.
 write('SEAL.json',{'schema':1,'status':'SEALED','verdict':'PASS','complete_assigned_scope':True,'unconditional':True,'findings':[],'objections':[],'sealed_UTC':utc,'bindings':{n:info(D/n) for n in ['MANIFEST.json','review.md','receipt.json','INPUT-MANIFEST.json']},'terminal':'STOP SEALED'})
 print(json.dumps({'verdict':'PASS','complete_assigned_scope':True,'findings':[],'sealed':str(D),'output_members':len(files),'input_files':len(inputs),'SEAL_sha256':info(D/'SEAL.json')['sha256'],'review_sha256':info(D/'review.md')['sha256']}))
except BaseException:
 write('terminal-failure-01.json',{'traceback':traceback.format_exc()});raise
