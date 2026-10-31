"""Metadata and custody only, no native imports or archived program execution."""
import json,pathlib,hashlib,subprocess,os,datetime
B=pathlib.Path(__file__).resolve().parent
D=pathlib.Path('/home/sgusev/repo/discopt-dev')
def ref(p):
 p=pathlib.Path(p)
 if p.is_symlink():return {'link':os.readlink(p)}
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def cmd(*a):return subprocess.check_output(a,text=True)
def save(n,x):(B/n).write_text(json.dumps(x,indent=2)+'\n')
x=json.loads((B/'custody-before.json').read_text());mismatches=[]
for p,r in x['files'].items():
 if ref(p)!=r:mismatches.append(p)
assert not mismatches,mismatches
root=pathlib.Path(x['protected_root']);status={l[3:]:l[:2] for l in cmd('git','-C',str(root),'status','--porcelain=v1','--untracked-files=all').splitlines()}
for p,r in x['protected'].items():assert ref(root/p)=={k:v for k,v in r.items() if k!='status'} and status[p]==r['status'],p
assert cmd('git','-C',str(D),'branch','--show-current').strip()==x['branch']
assert cmd('git','-C',str(D),'rev-parse','HEAD').strip()==x['head']
assert not cmd('git','-C',str(D),'status','--porcelain')
oldrefs={l.split()[1]:l.split()[0] for l in x['refs'].splitlines()};nowrefs={l.split()[1]:l.split()[0] for l in cmd('git','-C',str(D),'show-ref').splitlines()}
assert all(nowrefs[k]==v for k,v in oldrefs.items())
assert ref(D/'python/discopt/_rust.abi3.so')==x['extension_link_record']
save('custody-after.json',{'verified_prior_file_records':len(x['files']),'mismatches':mismatches,'all476_originals_exact_UNSTAGED':True,'initial_branch_restored':x['branch'],'head':x['head'],'status_clean':True,'all_prior_refs_preserved':True,'new_refs':{k:v for k,v in nowrefs.items() if k not in oldrefs},'extension_symlink_preserved':True,'cached_dependency_bytes_unchanged':True})
# Correct overly grouped observer delivery accounting; original reservations remain intact.
ledger=json.loads((B/'budget.json').read_text())
if not ledger.get('delivery_correction'):
 ledger['extra']+=2;ledger['delivery_correction']=2;ledger['original_extra_reserved']=ledger['extra']-2
 with (B/'journal.jsonl').open('a') as f:
  f.write(json.dumps({'event':'conservative_delivery_accounting_correction','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'extra':2,'reason':'Count the two second automatic probe checkpoint deliveries individually. Original four-slot probe reservations grouped delivery with tree entry; five slots per probe is clearer. All other reservations precede launches; actual corrected total remains below32.','cumulative':ledger})+'\n');f.flush();os.fsync(f.fileno())
 (B/'budget.json').write_text(json.dumps(ledger,indent=2)+'\n')
assert ledger['extra']<=32
summary={}
for name in ('nvs13','nvs18'):
 a=json.loads((B/(name+'-observer-control.json')).read_text());p=json.loads((B/(name+'-probe.json')).read_text());before,after=p['calls'][0]['observations']
 summary[name]={'input':a['input'],'reference_control_outcome':a['outcome'],'probe_ordinary_outcome':p['outcome'],'control_wall_s':a['wall_s'],'probe_wall_s':p['wall_s'],'rows_before_after':[before['m'],after['m']],'total_cols_before_after':[before['n'],after['n']],'oa_rows':before['oa_added'],'oa_rounds':before['oa_rounds'],'before_obj':before['obj'],'after_obj':after['obj'],'before_safe_bound':before['bound'],'after_safe_bound':after['bound'],'stages':after['probe_stages'],'paid_work':after['probe_paid_work'],'disposition':after['probe_disposition'],'actual_start_basis_exact_extension':after['actual_start_col_status'][:len(before['end_col_status'])]==before['end_col_status'] and after['actual_start_basic_vars'][:len(before['end_basic_vars'])]==before['end_basic_vars']}
struct=[]
for p in sorted(B.glob('nvs*.json')):
 if '-partial' in p.name or '-process' in p.name or '-failed' in p.name:continue
 a=json.loads(p.read_text())
 if 'structural_accesses' in a:struct.append({'file':p.name,**a['structural_accesses']})
save('analysis.json',{'summary':summary,'budget':ledger,'structural_accesses':struct,'structural_getter_invocations':0,'automatic_observer_deliveries':sum(x['automatic_node_observer_deliveries'] for x in struct),'failed_setup_native_import':1,'actual_Model_solve_calls':7,'direct_kernel_solves':0,'native_contract_test_processes':1,'new_certified_rows_stored':16,'no_solver_speed_claim':True,'ready_for_code':False})
save('failures.json',{'native_setup':[{'label':'nvs13-reference-0','error':'discopt package lacks _rust attribute when submodule preloaded; attach explicitly in fresh subprocess','original_program':'observe-initial-import-failure.py','streams_preserved':True,'charged_process_solve_slots_and_extra':True}], 'build':[{'label':'observer-build-0','error':'deny(missing_docs), 24 errors','logs_preserved':True,'exact_failed_source_bytes_preserved_before_build':False,'scope':'Procedural all-attempt source capture gap. No solver ran that failed build. Do not describe reconstruction/logs as its original exact source.'}], 'accounting':[{'label':'probe deliveries','original_extra_slots_reserved':4,'corrected_conservative_slots':5,'correction_after_execution':True,'total_corrected_extra':ledger['extra'],'cap':32}], 'code_review_corrections_before_acquisition':['Commit path originally replaced the pending node and counted new pivots twice; corrected and pure-transition tested before any observer/probe acquisition.','Malformed n_orig and basis consistency guards added before acquisition.'], 'native_timeouts_or_solve_failures':0})
print(json.dumps({'custody':True,'budget':ledger,'summary':{k:{x:v[x] for x in ['stages','paid_work','before_obj','after_obj','actual_start_basis_exact_extension']} for k,v in summary.items()}},indent=2))
