"""Fresh review-local binding/inventory writer. No subprocesses or retained imports."""
import datetime
import hashlib
import json
from pathlib import Path
import sys

OUT=Path(__file__).resolve().parent
AUTHOR=OUT.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101/bt11-current-bound-filter-authority'

def bind(path):
    p=Path(path); b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def write(name,data):
    p=OUT/name
    assert not p.exists(),name
    p.write_text(json.dumps(data,indent=2)+'\n')

def main():
    for n in ['protection-before-v1','protection-after-v1','authentication-v1','authentication-after-v1']:
        assert json.loads((OUT/(n+'.receipt.json')).read_text())['result']['passed'],n
    auth=json.loads((OUT/'authentication-after-v1.receipt.json').read_text())['result']
    inp=json.loads((AUTHOR/'input-source-bindings-v1.json').read_text())
    rec=json.loads((AUTHOR/'recovery-verification-v1.json').read_text())
    direct=[]
    for e in inp['bindings']:
        b=bind(e['path']); b['evidence_id']=e['evidence_id'];b['material_role']=e['material_role']
        b['match']=b['sha256']==e['sha256'] and b['bytes']==e['bytes']
        assert b['match'];direct.append(b)
    external=[]
    for e in rec['external_complete_bindings_rechecked']:
        b=bind(e['path']);assert b['sha256']==e['sha256'] and b['bytes']==e['bytes'];external.append(b)
    keys={(e['path'],e['bytes'],e['sha256']) for e in external}
    assert all((e['path'],e['bytes'],e['sha256']) in keys for e in direct)
    core=[e for e in direct if e['path'].endswith('/laminar-derivative-screening/core-manifest.json')]
    assert len(core)==1 and core[0]['sha256']=='b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983'
    write('input-bindings.json',{'direct_entries':direct,'direct_count':len(direct),'external_entries':external,'external_count':len(external),'all_direct_in_external':True,'instruction_and_ROOT_pins':auth['pins'],'author_instruction_bindings':auth['instruction_bindings'],'complete_b4_sources':auth['sources'],'accepted_core_sha256':core[0]['sha256'],'programs_in_inputs_are_data_only':True})
    sources=[]
    attempts=[]
    for p in sorted(OUT.glob('*.receipt.json')):
        d=json.loads(p.read_text());assert d['exit_status']==0
        attempts.append({'receipt':bind(p),'argv':d['argv'],'reader':d['reader'],'status':d['exit_status'],'result_passed':d.get('result',{}).get('passed'),'stdout':d.get('stdout_file'),'stderr':d.get('source',{}).get('stderr','')})
        if 'source' in d:
            sources.append({'source_argv':d['source']['argv'],'complete_stdout_sha256':d['source']['stdout_sha256'],'ranges':d['argv'][4],'selected_stdout':d['stdout_file'],'reader_receipt':bind(p)})
    write('coverage.json',{'full_scope':True,'scope':'Complete NEW frozen bounded BT11 current-bound filtering authority contract, not an executable transition, prior whole proof campaign, native qualification or release.','complete_new_documents':['HANDOFF.md','DEVELOPMENT.md','HAND-TRACES.md','CAPTURE-CONTRACT.md','semantic-bindings.json','failures-refusals-limits.json'],'all_manual_traces':[f'H{i:02}' for i in range(1,22)],'fresh_fixed_arithmetic_traces':['H03','H08','H10','H11'],'source_selections':sources,'complete_changed_diff':bind(AUTHOR/'b4-lp-var-diff-v1.txt'),'source_scope':'Only four complete b4 files were read semantically; exact source ranges include local helpers, callback, initialization and complete scalar transition. No transitive implementation approval.','reused_antecedents':'Accepted BT11 T0/T1/T5-T8 and original final reviews; BT08 original source scope; reconciled BT06 negative diagnostic and proposed capture. No reruns.','required_findings':[],'nonblocking_correction_findings':[]})
    holds=['No observer or code release','No accepted optional/native-output loss policy','No complete acquired current LP epoch or repeated authentic eligible workload','No qualified complete adapter, exact paid anchor producer or numeric exporter','Named probing, all-column, cutoff-conversion and transitive optional-output contracts remain held','No native differential/correctness qualification','No measured total payoff or performance authority','No report integration, scientific adoption or ROOT adoption']
    flags={'ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False,'native_correctness_qualified':False,'report_or_ROOT_adoption':False,'official_SOURCE_math_DATA_authority':False}
    write('verdict.json',{'verdict':'PASS','full_scope':True,'scope':'NEW bounded BT11 source/theory contract at frozen author manifest/seal; all21 manual traces.','reviewer':'review-b','independent':True,'required_findings':[],'nonblocking_correction_findings':[],'production_disposition':'DEFER','retained_holds':holds,'author_manifest':bind(AUTHOR/'MANIFEST.json'),'author_seal':bind(AUTHOR/'seal.json'),'input_bindings':bind(OUT/'input-bindings.json'),'coverage':bind(OUT/'coverage.json'),'review':bind(OUT/'review.md'),'children':0,'retained_program_executions':0,'native_calls':0,'shared_writes':0,**flags})
    write('execution-ledger.json',{'python':sys.version,'fresh_reader_attempts':attempts,'additional_fresh_programs':[{'program':bind(OUT/'source_navigation_v1.py'),'stdout':bind(OUT/'source-navigation-v1.stdout.json'),'status':0,'stderr':''},{'program':bind(OUT/'hand_checks_v1.py'),'stdout':bind(OUT/'hand-checks-v1.stdout.json'),'status':0,'stderr':''}],'finalizer':bind(__file__),'administrative_attempts_and_failures':bind(OUT/'execution-ledger.md'),'original_tool_transcript_retained':True,'administrative_stdout_not_locally_raw':True,'no_failed_substantive_reader_attempt':True,'display_path_failure_retained':True,'retained_input_programs_executed':False})
    write('recovery.json',{'unique_local_outputs':'Every local regular output retained; exhaustive relative-path, size and SHA256 inventory in MANIFEST.json and seal.json.','external_recovery':bind(OUT/'input-bindings.json'),'source_recovery':'git -C /home/sgusev/repo/scip-dev cat-file blob b4a481d944097755c652877421d4d40ba043f3fa:<source_path>; strip inherited GIT_* and set GIT_OPTIONAL_LOCKS=0. Compare complete size/SHA256/Git blob in input-bindings.json.','deleted_files':[],'actual_bytes_freed':0,'unique_evidence_discarded':False,'historical_missing_retention_waived':False,'original_failures_unwaived':True,'protection_before':bind(OUT/'protection-before-v1.receipt.json'),'protection_after':bind(OUT/'protection-after-v1.receipt.json')})
    def inventory():
        result=[]
        for p in sorted(OUT.iterdir()):
            assert p.is_file() and not p.is_symlink(),str(p)
            if p.name=='seal.json':continue
            b=bind(p);b['path']=p.name;result.append(b)
        return result
    payload=inventory()
    write('MANIFEST.json',{'status':'INDEPENDENT_BOUNDED_REVIEW_COMPLETE','files':payload,'payload_count':len(payload),'external_bindings':'input-bindings.json','convention':'Every regular output except MANIFEST.json and seal.json; no circular self-hash.',**flags})
    terminal=inventory()
    for e in terminal:
        b=bind(OUT/e['path']);assert b['sha256']==e['sha256'] and b['bytes']==e['bytes']
    write('seal.json',{'status':'SEALED_INDEPENDENT_REVIEW_STOP_FOR_ROOT','verdict':'PASS','full_scope':True,'production_disposition':'DEFER','files':terminal,'entry_count':len(terminal),'convention':'Complete regular output inventory except seal.json itself.','protected476_exact_unstaged_before_after':True,'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456','author_and_external_bindings_reverified':True,'actual_bytes_freed':0,**flags})
    seal=json.loads((OUT/'seal.json').read_text())
    actual={p.name for p in OUT.iterdir()}
    assert actual=={e['path'] for e in seal['files']}|{'seal.json'}
    assert len(seal['files'])==len({e['path'] for e in seal['files']})
    for e in seal['files']:
        b=bind(OUT/e['path']);assert b['sha256']==e['sha256'] and b['bytes']==e['bytes']
    print(json.dumps({'status':seal['status'],'verdict':'PASS','full_scope':True,'payloads':len(payload),'seal_entries':len(terminal),'manifest':bind(OUT/'MANIFEST.json'),'seal':bind(OUT/'seal.json'),'all_final_bindings_verified':True,'production_disposition':'DEFER',**flags}))

if __name__=='__main__':main()
