#!/usr/bin/env python3
"""Independent CSV-only SCIP baseline-only diagnostic audit. Standard library only.

Usage: python scip_baseline_diagnostic_review.py /path/to/report --output audit.json
No report calculator or benchmark harness module is imported. Inputs are never
modified. All paths inside report_root are relative, making this script portable.
"""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('report_root',type=Path)
p.add_argument('--output',type=Path)
p.add_argument('--plan',type=Path)
p.add_argument('--artifact-verification',type=Path)
p.add_argument('--raw-jsonl',type=Path,help='Optional original server records, used only to check inherited errors and hard kills')
args=p.parse_args()
root=args.report_root
run=root/'data/scip-baseline-diagnostic/40555497107'
base=root/'data/scip-baseline/40077599340'
inspection_targets=['crudeoil_lee2_09','crudeoil_lee3_05','p_ball_30b_5p_3d_m','wastepaper4']
senses_path=root/'data/baseline-audit/objective-senses.csv'
def read_csv(path,**kw):
    with path.open(newline='') as f:return list(csv.DictReader(f,**kw))
rows=read_csv(run/'instances.csv'); noise=read_csv(base/'instances.csv')
names=inspection_targets
senses={r['name']:r['objsense'] for r in read_csv(senses_path,delimiter=';')}
meta=json.loads((run/'run.json').read_text()); summary=json.loads((run/'summary.json').read_text())
by={r['instance']:r for r in rows};nb={r['instance']:r for r in noise}
assert len(rows)==len(by)==len(noise)==len(nb)==1609
assert len(names)==len(set(names))==4 and set(names)<=set(by)
assert set(by)==set(nb) and set(by)<=set(senses)
F={'solved','unverified'}
def number(v):
    try:x=float(v)
    except (TypeError,ValueError):return None
    return x if math.isfinite(x) else None

def tol(x):return 1e-6+1e-4*max(1,abs(x))
def signed(name,x):return -x if x is not None and senses[name]=='max' else x
def sgm(values):
    return math.expm1(math.fsum(math.log1p(x) for x in values)/len(values)) if values else None

def measure(rs):
    common=[r for r in rs if all(r[a+'_class'] in F for a in ('base','cand'))]
    gain=[r for r in rs if r['base_class'] not in F and r['cand_class'] in F]
    loss=[r for r in rs if r['base_class'] in F and r['cand_class'] not in F]
    means=[sgm([float(r[a+'_time']) if r[a+'_class'] in F else 60.0 for r in rs]) for a in ('base','cand')]
    commons=[sgm([float(r[a+'_time']) for r in common]) for a in ('base','cand')]
    large=[r for r in rs if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
    return {'n':len(rs),'classes':{a:dict(Counter(r[a+'_class'] for r in rs)) for a in ('base','cand')},
      'finished':[sum(r[a+'_class'] in F for r in rs) for a in ('base','cand')],
      'gained':[r['instance'] for r in gain],'lost':[r['instance'] for r in loss],
      'borderline_gains':[r['instance'] for r in gain if float(r['cand_time'])>55],
      'borderline_losses':[r['instance'] for r in loss if float(r['base_time'])>55],
      'sgm':means,'sgm_ratio':means[1]/means[0] if means[0] else None,
      'common_finished':len(common),'common_sgm':commons,
      'common_ratio':commons[1]/commons[0] if commons[0] else None,
      'large_slowdowns_all_raw':large,
      'large_slowdowns_common_finished':[r for r in large if r['base_class'] in F and r['cand_class'] in F]}

def ref_gap(a,b):
    if a is None or b is None:return 1.0
    if abs(a-b)<=tol(b):return 0.0
    if a*b<0:return 1.0
    return abs(a-b)/max(abs(a),abs(b))

def compare_pairs(pairs,higher):
    counts=Counter(); changes=[]
    for r,b,c in pairs:
        if b is None and c is None:state='missing'
        elif b is None:state='better'
        elif c is None:state='worse'
        elif abs(c-b)<=tol(b):state='same'
        elif (c>b)==higher:state='better'
        else:state='worse'
        counts[state]+=1
        if state in ('better','worse'):changes.append({'instance':r['instance'],'sense':senses[r['instance']],'change':state,'base_normalized':b,'candidate_normalized':c,'row':r})
    return dict(counts),changes

def limits(rs):
    rs=[r for r in rs if r['base_class']==r['cand_class']=='limit']
    known=[r for r in rs if number(r['ref_primal']) is not None]
    def v(r,a,k):return signed(r['instance'],number(r[a+'_'+k]))
    obj={a:[v(r,a,'objective') for r in rs] for a in ('base','cand')}
    bnd={a:[v(r,a,'bound') for r in rs] for a in ('base','cand')}
    oc,och=compare_pairs([(r,v(r,'base','objective'),v(r,'cand','objective')) for r in rs],False)
    bc,bch=compare_pairs([(r,v(r,'base','bound'),v(r,'cand','bound')) for r in rs],True)
    def mean(xs):return math.fsum(xs)/len(xs) if xs else None
    return {'instances':len(rs),'with_reference':len(known),
      'incumbents':[sum(x is not None for x in obj[a]) for a in ('base','cand')],
      'final_gap':[mean([ref_gap(o,b) for o,b in zip(obj[a],bnd[a])]) for a in ('base','cand')],
      'primal_gap':[mean([ref_gap(v(r,a,'objective'),signed(r['instance'],number(r['ref_primal']))) for r in known]) for a in ('base','cand')],
      'dual_gap':[mean([ref_gap(v(r,a,'bound'),signed(r['instance'],number(r['ref_primal']))) for r in known]) for a in ('base','cand')],
      'incumbent_change':oc,'bound_change':bc,'incumbent_changed_rows':och,'bound_changed_rows':bch}

out={'scope':'Independent CSV-only computations; no solver, report calculator or harness imports.',
 'metadata':meta,'full':measure(rows),
 'original_self_comparison_retained':measure(noise),
 'limits':limits(rows),'original_self_limit_context':limits(noise),
 'fixed_inspection_targets':[by[n] for n in names],
 'original_self_inspection_context':[nb[n] for n in names]}
out['all_base_fields_match_noise']=all(all(r[k]==nb[r['instance']][k] for k in r if k.startswith('base_')) for r in rows)
assert out['all_base_fields_match_noise']
wrong=[r for r in rows if 'wrong' in (r['base_class'],r['cand_class'])]
errors=[r for r in rows if 'error' in (r['base_class'],r['cand_class'])]
out['wrong_rows']=wrong;out['error_rows']=errors
for label,rs in [('wrong',wrong),('error',errors)]:
    keys=['class','status','objective','bound','nodes']
    out[label+'_scalar_status_node_fields_identical_all_four_arms']=all(r['base_'+k]==r['cand_'+k]==nb[r['instance']]['base_'+k]==nb[r['instance']]['cand_'+k] for r in rs for k in keys)
out['gained_rows']=[by[n] for n in out['full']['gained']]
out['lost_rows']=[by[n] for n in out['full']['lost']]
flips=set(out['full']['gained'])|set(out['full']['lost'])
out['original_self_for_diagnostic_flips']={n:nb[n] for n in sorted(flips)}
limit_names={r['instance'] for r in rows if r['base_class']==r['cand_class']=='limit'}
out['original_self_limits_same_diagnostic_common_limit_names']=limits([r for r in noise if r['instance'] in limit_names])
common_names={r['instance'] for r in rows if r['base_class'] in F and r['cand_class'] in F}
out['original_self_common_finished_diagnostic_names']=measure([r for r in noise if r['instance'] in common_names])
out['common_finished_exact_differences']={k:[r for r in rows if r['instance'] in common_names and r['base_'+k]!=r['cand_'+k]] for k in ('status','objective','bound','nodes')}
material=[];strict=[]
for r in rows:
    n=r['instance'];pb=signed(n,number(r['ref_primal']));db=signed(n,number(r['ref_dual']))
    for a in ('base','cand'):
        obj=signed(n,number(r[a+'_objective']));bnd=signed(n,number(r[a+'_bound']));reasons=[]
        if obj is not None and bnd is not None and bnd>obj:
            strict.append({'instance':n,'arm':a,'normalized_inversion':bnd-obj,'row':r})
        if obj is not None and bnd is not None and bnd>obj+tol(obj):reasons.append('dual exceeds incumbent')
        if bnd is not None and pb is not None and bnd>pb+tol(pb):reasons.append('dual excludes known feasible value')
        if obj is not None and db is not None and obj<db-tol(db):reasons.append('incumbent beats known bound')
        if r[a+'_status']=='optimal' and pb is not None and (obj is None or obj>pb+tol(pb)):reasons.append('claimed optimum worse than known feasible value')
        if r[a+'_status']=='infeasible' and pb is not None:reasons.append('infeasible despite known feasible value')
        if reasons:material.append({'instance':n,'arm':a,'reasons':reasons,'row':r})
out['reference_or_primal_dual_anomalies_beyond_tolerance']=material
out['strict_primal_dual_inversions']=strict
out['summary_checks']={
 'classes':all([sum(r[a+'_class']==k for r in rows) for a in ('base','cand')]==v for k,v in summary['classes'].items()),
 'gained':set(summary['gained'])==set(out['full']['gained']),
 'lost':set(summary['lost'])==set(out['full']['lost']),
 'wrong':set(summary['wrong'])=={r['instance'] for r in wrong},
 'limit_integer_and_change_counts':all(out['limits'][k]==summary['limits'][k] for k in ('instances','with_reference','incumbents','incumbent_change','bound_change')),
 'limit_mean_gaps':{k:{'computed':out['limits'][k],'artifact':summary['limits'][k],'equal_to_1e-14':all(abs(a-b)<1e-14 for a,b in zip(out['limits'][k],summary['limits'][k]))} for k in ('final_gap','primal_gap','dual_gap')},
 'raw_summary_sgm':summary['sgm'],'raw_summary_sgm_ratio':summary['sgm'][1]/summary['sgm'][0],
 'hard_kills_summary_only':summary['killed']}
assert all(out['summary_checks'][k] for k in ('classes','gained','lost','wrong','limit_integer_and_change_counts'))
assert all(x['equal_to_1e-14'] for x in out['summary_checks']['limit_mean_gaps'].values())
expected={'solver':'scip','set':'full','time_limit':60.0,'workers':48,'memory_mb':16000,'results_recipe':'ec76801e5129'}
assert all(meta[k]==v for k,v in expected.items())
assert meta['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' and meta['arms']['base']['opts']=={}
assert meta['arms']['cand']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
assert meta['arms']['cand']['opts']=={}
assert meta['base_reused_from']['run'].endswith('/40077599340-scip-full')
out['metadata_validation']='PASS'
out['diagnostic_role']='Separate current execution of identical frozen SCIP; not a feature cohort, new self-comparison, noise reference, freeze, baseline event or recommendation. No causality inferred.'
if args.plan:
    plan=json.loads(args.plan.read_text())
    assert plan['run_id']==40555497107 and plan['kind']=='diagnostic'
    assert plan['candidate']==plan['base']==meta['arms']['base']['sha']
    assert plan['base_opts']==plan['cand_opts']=={}
    assert plan['targeted_inspection']==inspection_targets
    out['authorized_plan']={'content':plan,'sha256':hashlib.sha256(args.plan.read_bytes()).hexdigest()}
if args.artifact_verification:
    out['coordinator_verification']={'content':json.loads(args.artifact_verification.read_text()),'sha256':hashlib.sha256(args.artifact_verification.read_bytes()).hexdigest()}
# Saved feature measurements are context for the fixed targets only, not a
# new feature analysis or source of causal attribution.
contexts={
 'scip-boolean-initial':('scip-boolean-lowreach','40526279754'),
 'scip-boolean-main-only':('scip-boolean-lowreach','40540761157'),
 'scip-grid-initial':('scip-grid-counts','40526309748'),
 'scip-grid-main-only':('scip-grid-counts','40551787665'),
 'scip-integer-quadratic-initial':('scip-integer-quadratic','40530506259'),
 'scip-reflection':('scip-reflection-rescue','40548556025'),
}
out['fixed_target_saved_measurement_context']={}
for label,(feature,runid) in contexts.items():
    path=root/'data'/feature/runid/'instances.csv'
    if path.exists():
        context={r['instance']:r for r in read_csv(path)}
        out['fixed_target_saved_measurement_context'][label]={'run':runid,'csv_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'rows':[context[n] for n in inspection_targets],'scope':'Observed saved data only; no cohort, noise or causal inference.'}

inputs=[run/name for name in ('instances.csv','summary.json','report.md','run.json')]+[base/'instances.csv',senses_path,root/'../README.md']
out['input_sha256']={str(q.relative_to(root)):hashlib.sha256(q.read_bytes()).hexdigest() for q in inputs}
if args.raw_jsonl:
    raw=[json.loads(line) for line in args.raw_jsonl.read_text().splitlines()]
    assert len(raw)==3218
    raw_by={(r['name'],r['arm']):r for r in raw}
    error_details=[]
    for row in errors:
        n=row['instance']; records={a:raw_by[n,a] for a in ('base','cand')}
        fields=('rc','killed','status','objective','bound','nodes')
        assert all(records['base'][k]==records['cand'][k] for k in fields)
        tails=[records[a].get('output_tail','') for a in ('base','cand')]
        if n.startswith('ann_'):
            diagnostic='unsupported: tanh'; assert all(diagnostic in text for text in tails)
        elif n=='fuzzy':
            diagnostic='unsupported: vararg expression'; assert all(diagnostic in text for text in tails)
        else:
            node,lp=(688,2021) if n=='batchs201210m' else (1616,8016)
            diagnostic=f'(node {node}) unresolved numerical troubles in LP {lp} cannot be dealt with'
            assert all(diagnostic in text and 'SCIP Error (-6): error in LP solver' in text for text in tails)
        error_details.append({'instance':n,'identical_record_fields':{k:records['base'][k] for k in fields},'same_fatal_diagnostic':diagnostic,'raw_records':records})
    out['raw_error_diagnostic_check']={'scope':'Original server JSONL; no solver rerun. Diagnostics agree in meaning, not byte-for-byte full output tails.','errors':error_details,'hard_kills':[sum(r['killed'] for r in raw if r['arm']==a) for a in ('base','cand')],'raw_file_sha256':hashlib.sha256(args.raw_jsonl.read_bytes()).hexdigest()}
    assert out['raw_error_diagnostic_check']['hard_kills']==summary['killed']
    out['fixed_target_raw_records']={name:{arm:raw_by[name,arm] for arm in ('base','cand')} for name in inspection_targets}
    downloads=args.raw_jsonl.resolve().parents[2]
    out['fixed_target_raw_saved_measurement_context']={}
    for label,(_,runid) in contexts.items():
        path=downloads/runid/('bench-'+runid)/'results.jsonl'
        if path.exists():
            context={(r['name'],r['arm']):r for r in (json.loads(line) for line in path.read_text().splitlines())}
            out['fixed_target_raw_saved_measurement_context'][label]={'raw_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'records':{name:context[name,'cand'] for name in inspection_targets},'scope':'Retained candidate observations only; no causal attribution.'}
    def inspection_record(csvrow,rawrecord,arm,source_sha,runid):
        return {'run':runid,'source_sha':source_sha,'class':csvrow[arm+'_class'],'status':csvrow[arm+'_status'],
                'actual_wall_csv':csvrow[arm+'_time'],'actual_wall_raw':rawrecord['wall'],
                'incumbent_csv':csvrow[arm+'_objective'],'incumbent_raw':rawrecord.get('objective'),
                'bound_csv':csvrow[arm+'_bound'],'bound_raw':rawrecord.get('bound'),
                'nodes_csv':csvrow[arm+'_nodes'],'nodes_raw':rawrecord.get('nodes'),
                'return_code':rawrecord['rc'],'killed':rawrecord['killed']}
    out['fixed_inspection_matrix']={}
    for name in inspection_targets:
        views={
          'original_stored_baseline':inspection_record(by[name],raw_by[name,'base'],'base',meta['arms']['base']['sha'],'40077599340'),
          'current_baseline_only_diagnostic':inspection_record(by[name],raw_by[name,'cand'],'cand',meta['arms']['cand']['sha'],'40555497107'),
        }
        for label,(_,runid) in contexts.items():
            if label in out['fixed_target_raw_saved_measurement_context']:
                csvrow=next(r for r in out['fixed_target_saved_measurement_context'][label]['rows'] if r['instance']==name)
                rawrow=out['fixed_target_raw_saved_measurement_context'][label]['records'][name]
                feature=contexts[label][0]
                source=json.loads((root/'data'/feature/runid/'run.json').read_text())['arms']['cand']['sha']
                views[label]=inspection_record(csvrow,rawrow,'cand',source,runid)
        out['fixed_inspection_matrix'][name]=views
    out['fixed_inspection_matrix_scope']='Exactly the four predeclared targets; full raw+CSV fields across stored baseline, diagnostic and retained feature observations. Context only, not a cohort, noise calibration, causal or decision inference.'


if args.output:args.output.write_text(json.dumps(out,indent=2)+'\n')
for label in ('full','original_self_comparison_retained'):
    print(label,json.dumps(out[label],indent=2))
print('limits',json.dumps({k:v for k,v in out['limits'].items() if not k.endswith('_rows')},indent=2))
print('wrong_error_all_four_identity',out['wrong_scalar_status_node_fields_identical_all_four_arms'],out['error_scalar_status_node_fields_identical_all_four_arms'])
print('beyond_tolerance_anomaly_names',sorted({r['instance'] for r in material}))
print('summary_checks',json.dumps(out['summary_checks'],indent=2))
