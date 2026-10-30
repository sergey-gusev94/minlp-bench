#!/usr/bin/env python3
"""Seal prepared evidence without granting any DATA or publication authority."""
import datetime
from pathlib import Path
from intake import ROOT, INTAKE, ARTIFACT, FILES, BASE, CAND, HARNESS, binding, dump, read_json

def main():
    excluded={'preparation/preparation-manifest.json','preparation/receipt.json'}
    payload=[]
    for area in ('intake','analysis','preparation'):
        for p in sorted((ROOT/area).rglob('*')):
            if p.is_file() and p.relative_to(ROOT).as_posix() not in excluded:
                payload.append({'relative_path':p.relative_to(ROOT).as_posix(),**binding(p)})
    original=read_json(INTAKE/'artifact-intake.json')['artifacts']
    for f in FILES:
        assert binding(ARTIFACT/f)==original[f],f
    manifest={
        'schema':1,'scope':'IM02 run41036228871 preparation only; no official DATA vote or decision',
        'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'root':str(ROOT),'source':CAND,'baseline':BASE,'measured_harness':HARNESS,
        'original_artifacts_unchanged':original,
        'payload_files':len(payload),'files':payload,
        'excluded_to_avoid_self_reference':sorted(excluded),
        'prospective_103_sha256':'653dce6edc86c4910d53e2aa105224f426bf9e96d5edbf0ae3722645101bff91',
        'canonical_report_writes':0,'native_solves_builds_tests':0,'remote_mutations':0,
    }
    dest=ROOT/'preparation/preparation-manifest.json'
    dump(dest,manifest)
    checks=read_json(INTAKE/'artifact-intake.json')['checks']
    reconciliation=read_json(ROOT/'analysis/raw-csv-reconciliation.json')
    baseid=read_json(ROOT/'analysis/base-identity.json')
    assert all(checks.values()) and not reconciliation['mismatches']
    assert all(reconciliation['replayed_measured_harness_bytes_equal'].values())
    assert baseid['raw_base_original_line_sequence_byte_equal'] and baseid['raw_base_full_objects_keyed_equal'] and not baseid['csv_base_and_reference_mismatch_names']
    receipt={
        'schema':1,'status':'COMPLETE_PREPARATION_ONLY_NOT_DATA_ACCEPTED',
        'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'author':'/root/im02_result_intake','worked_alone':True,'children':0,
        'run_id':'41036228871','source':CAND,'baseline':BASE,'measured_harness':HARNESS,
        'candidate_options':{'DISCOPT_ONEHOT_TRANSPORT_FLOOR':'1'},'base_options':{},
        'profile':{'set':'full','instances':1609,'time_limit':60,'workers':24,'cpus':None,'results_recipe':'ef1da1dff85c','fresh_base':False},
        'base_origin':'40616068911','historical_self_context_only':'40441271447',
        'manifest':binding(dest),'payload_files':len(payload),'original_five':original,
        'check_results':{'metadata_census':checks,'raw_csv_mismatches':0,
                         'measured_harness_replay_byte_identical':reconciliation['replayed_measured_harness_bytes_equal'],
                         'base_1609_line_sequence_and_object_identity':True,'base_reference_csv_identity':True,
                         'source_payload_hashes':207,'ready_descriptors':93,'unchanged_rust_build_blobs':140,
                         'calculator_three_views_completed':True},
        'preliminary_observations':{'finished':[609,607],'gains':0,'losses':2,'losses_both_borderline':True,
                 'wrong':[0,0],'errors':[0,0],'strict_large_slowdowns_csv_and_raw':0,'kills':[4,4],
                 'csv_full_sgm_ratio':1.0202233204092568,'csv_prospective103_sgm_ratio':1.0238808177175756,
                 'full_paired_limit_incumbent_better_worse':[6,37],'full_paired_limit_bound_better_worse':[23,182]},
        'authority':{'official_DATA_review_vote':False,'accepted_measurement':False,'ROOT_decision':False,
                     'report_publication':False,'measurement_admission':False,'advice_or_matrix_or_ledger_change':False,
                     'server_activation_census':False,'causal_attribution':False,'new_experiment_authority':False},
        'writes_confined_to':str(ROOT)+'/{intake,analysis,preparation}',
        'prohibited_actions_performed':{'native_solver_build_rerun':0,'shared_report_edit':0,'solver_checkout_index_edit':0,
                                        'PR_workflow_tag_cache_mutation':0,'remote_mutation':0,'watch_poll':0},
        'remaining_for_ROOT':['Bind/publish a complete new unaccepted results report after the currently frozen report batch.',
                              'Supply its exact transitive source and build/PDF-readback hashes before assigning two fresh independent official DATA reviews, including gpt-6.1-sol.',
                              'Retain unresolved losses, process/cost/quality risks and server-activation attribution limits; do not treat this preparation as a review vote.'],
        'report':'preparation/intake-report.md','fresh_review_brief':'preparation/fresh-data-review-brief.md',
        'verification_command':'PYTHONDONTWRITEBYTECODE=1 python3 preparation/verify.py',
    }
    dump(ROOT/'preparation/receipt.json',receipt)
    print({'manifest':binding(dest),'receipt':binding(ROOT/'preparation/receipt.json'),'files':len(payload)})

if __name__=='__main__':
    main()
