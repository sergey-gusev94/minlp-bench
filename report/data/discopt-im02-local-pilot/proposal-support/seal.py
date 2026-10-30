"""Bind complete proposal after output-local build/readback. No shared writes."""
from pathlib import Path
import datetime,hashlib,json,re,subprocess
H=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'native-pilots/discopt-im02'
DATA='report/data/discopt-im02-local-pilot'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
assert json.loads((H/'final-verification.json').read_text())['status']=='PASS'
log=(H/'build-r1/standalone.log').read_text(errors='replace')
bad=[s for s in log.splitlines() if any(k in s for k in ['Overfull','undefined','multiply defined','LaTeX Warning'])]
assert not bad,bad
text=(H/'build-r1/standalone-readback.txt').read_text();assert len(text.split('\f'))-1==4
for needle in ['13092','12992','600-second','Server activation remains pending','duration/absolute-deadline','90d0dd45']:
    assert needle in text,needle
assert (H/'proposed/report/chapters/evidence/discopt-im02-integer-floor.tex').read_bytes()==(P/'implementation.tex').read_bytes()
pre=(H/'wrapper-preimage.tex').read_text()
old='Both solvers retain separate native source,\ncertification, efficacy and cost gates, with \\texttt{ready\\_for\\_code=false}.'
new='Those flags describe the dated author checkpoint. The later Discopt local\npilot and its outstanding gates are recorded below; SCIP retains its separate\nsource/cost gate.'
assert old in pre
dump(H/'header-status-suggestion.json',{'planning_only':True,'wrapper':'report/chapters/onehot-transport-monge.tex','original_sha256':sha(H/'wrapper-preimage.tex'),'replace_exact_prose':old,'suggested_new_prose':new,'reason':'Prevent the earlier unqualified-both-solvers checkpoint from being read as current status. ROOT must decide final wording after pre-dispatch review; no author proof bytes change.'})
commands=[{'command':'python3 -B assemble.py','role':'Read-only identity/transport assembly; no native/test/scientific runs','result':'PASS'},{'command':'latexmk -pdf -interaction=nonstopmode -halt-on-error standalone.tex','cwd':'build-r1','log':'build-r1/console-build.log','result':'PASS'},{'command':'pdftotext -layout standalone.pdf standalone-readback.txt','cwd':'build-r1','result':'PASS'},{'command':'pdftoppm selected physical pages1,2,3 with scale-to1400 then view_image','result':'Legible context, source/native costs and clock/observability passages; no clipping.'},{'command':'python3 -B verify_proposal.py > final-verification.json','role':'Read-only all415source/transport identities,266applications,268knownoriginals and476protected hashes','result':'PASS'}]
dump(H/'commands.json',commands)
dump(H/'build-readback.json',{'status':'PASS','PDF':{'path':'build-r1/standalone.pdf','sha256':sha(H/'build-r1/standalone.pdf'),'pages':4},'text':{'path':'build-r1/standalone-readback.txt','sha256':sha(H/'build-r1/standalone-readback.txt')},'visual_physical_pages':[1,2,3],'final_warnings':bad,'preamble':'Exact immutable a1b8 report preamble; two local report inputs only.','source_proof_leaf_byte_identical':True,'scope':'Output-local report build/readback only; ROOT actual integration remains pending.'})
support=['README.md','assemble.py','verify_proposal.py','seal.py','append-context.tex','append-instructions.json','header-status-suggestion.json','wrapper-preimage.tex','verification.json','assembly.json','final-verification.json','final-verification-after-seal.json','commands.json','failed-attempts.md','build-readback.json','application-manifest.json','build-r1/standalone.tex','build-r1/chapters/im02-later-pilot.tex','build-r1/chapters/evidence/discopt-im02-integer-floor.tex','build-r1/console-build.log','build-r1/standalone.log','build-r1/standalone.pdf','build-r1/standalone-readback.txt','readback-context.png','readback-clock.png','readback-native.png']
rows=[]
for rel in support:
    p=H/rel;assert p.is_file(),rel
    rows.append({'source':rel,'destination':DATA+'/proposal-support/'+rel,'sha256':sha(p),'bytes':p.stat().st_size,'preimage_sha256':None})
dump(H/'publication-support-manifest.json',{'schema':1,'scope':'Copy all listed support files, plus publication-support-manifest.json, packet-manifest.json and ready.json administrative controls separately. No whole fixture or environment copied.','files':rows})
files=[]
for p in sorted(H.rglob('*')):
    if not p.is_file():continue
    rel=str(p.relative_to(H))
    if rel in ['packet-manifest.json','ready.json']:continue
    if rel.startswith('build-r1/') and p.suffix in ['.aux','.out','.fls','.fdb_latexmk']:continue
    files.append({'path':rel,'sha256':sha(p),'bytes':p.stat().st_size})
dump(H/'packet-manifest.json',{'schema':1,'scope':'Complete proposal/application/source-transport/support/build-readback target, excluding this manifest, ready receipt and reproducible new TeX auxiliaries. Original author scientific/compiled dispositions are separate in the exhaustive inventory.','files':files})
original=json.loads((P/'ready.json').read_text());verification=json.loads((H/'final-verification.json').read_text())
ready={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'SEALED_PROPOSAL_ONLY_READY_FOR_ROOT','ready_for_root_application':True,'actual_report_integration_reviewed':False,'required_parent_commit':'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548','source_head':original['head'],'base':original['base'],'PR':original['PR']['url'],'option':'DISCOPT_ONEHOT_TRANSPORT_FLOOR=1','default':'OFF','application_manifest':{'path':'application-manifest.json','sha256':sha(H/'application-manifest.json'),'new_files':len(json.loads((H/'application-manifest.json').read_text())['files'])},'support_manifest':{'path':'publication-support-manifest.json','sha256':sha(H/'publication-support-manifest.json'),'files':len(rows)},'packet_manifest':{'path':'packet-manifest.json','sha256':sha(H/'packet-manifest.json'),'files':len(files)},'original_ready':{'path':str(P/'ready.json'),'sha256':sha(P/'ready.json'),'status':original['status'],'scope':'Local pilot/PR qualification only; pre-dispatch/baseline/server/report/DATA/speed gates remain.'},'transport_verification':verification,'author_leaf':{'source':str(P/'implementation.tex'),'sha256':sha(P/'implementation.tex'),'byte_identical':True},'original_source_reviews':[{'model':e['model'],'verdict':e['verdict'],'receipt':e['receipt'],'report':e['report']} for e in original['reviews']],'PDF':json.loads((H/'build-readback.json').read_text())['PDF'],'gates':{'new_independent_source_or_DATA_votes':0,'ROOT_pre_dispatch_baseline_bug_disposition':'PENDING ROOT independent audit','standard_server_activation':'PENDING; no persistent production marker','experiment_release':False,'DATA_accepted':False,'speed_judgment':'UNKNOWN','implementation_source_change_in_this_proposal':False,'current_measured_counts_changed':False,'new_math_family_or_topic':False,'source_history_successor':False,'merge_authorized':False},'preservation':{'original268files_unchanged':True,'frozen207payload_verified':True,'fourteen_capacity_rows_and_fractional_integer_distinction_retained':True,'budget600retraction_and_failed_reviews_preserved':True,'protected_files_unchanged':476,'no_children':True,'shared_original_solver_index_or_remote_writes':0,'native_scientific_test_or_capture_runs':0},'ROOT_next':['Copy 266 new application files and 26 support files, plus three administrative controls.','Append the exact context inside the existing IM02 chapter after the theory; preserve later ROOT changes and update only old status prose if needed.','Keep the baseline clock defect, nonbinding-control retraction and server observability gates explicit; no automatic dispatch.','ROOT must build and read back the actual full report and obtain two fresh whole-actual reviews before publication; source, metadata and experiment decisions remain separate.']}
dump(H/'ready.json',ready)
print(json.dumps({'status':ready['status'],'application_files':266,'support_files':len(rows),'administrative_control_files':3,'inventory_entries':415,'pages':4,'packet_manifest_sha256':sha(H/'packet-manifest.json')}))
