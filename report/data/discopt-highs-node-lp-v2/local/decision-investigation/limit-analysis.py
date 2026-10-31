"""Author-side audit of completed decision data; no solver execution."""
from pathlib import Path
import collections,csv,hashlib,importlib.util,json,math

HERE=Path(__file__).resolve().parent
ART=Path('/home/sgusev/work/minlp-campaign/downloads/40526250898/bench-40526250898')
spec=importlib.util.spec_from_file_location('bench','/home/sgusev/repo/minlp-bench/bench.py')
bench=importlib.util.module_from_spec(spec);spec.loader.exec_module(bench)
refs=bench.reference()
rows=list(csv.DictReader((ART/'instances.csv').open()))
raw={(x['name'],x['arm']):x for x in map(json.loads,(ART/'results.jsonl').read_text().splitlines())}
summary=json.loads((ART/'summary.json').read_text())

def maybe(value):return bench.fnum(value)
def oriented(n,value):
    value=maybe(value)
    return value if value is None or refs[n]['objsense']!='max' else -value
def changes(n,row,field):
    b,c=[oriented(n,row[f'{arm}_{field}']) for arm in ['base','cand']]
    if field=='bound':b,c=[None if z is None else -z for z in [b,c]]
    return 'missing' if b is None and c is None else {1:'better',-1:'worse',0:'same'}[bench.compare(b,c)]
def nonnegative_gap(a,b):return bench.gap(maybe(a),maybe(b))

def detail(row,field):
    n=row['instance'];b,c=[maybe(row[f'{arm}_{field}']) for arm in ['base','cand']]
    pb,db=[maybe(refs[n][k]) for k in ['primalbound','dualbound']]
    s=-1 if refs[n]['objsense']=='max' else 1
    normalized=None if b is None or c is None else ((b-c)*s if field=='objective' else (c-b)*s)/max(1,abs(b),abs(c))
    out={'instance':n,'change':changes(n,row,field),'sense':refs[n]['objsense'],'base':b,'candidate':c,'normalized_improvement':normalized,
        'base_nodes':maybe(row['base_nodes']),'candidate_nodes':maybe(row['cand_nodes']),
        'ref_primal':pb,'ref_dual':db,'base_gap_to_ref':bench.gap(b,pb),'candidate_gap_to_ref':bench.gap(c,pb),
        'base_killed':raw[n,'base'].get('killed',False),'candidate_killed':raw[n,'cand'].get('killed',False)}
    if field=='bound':
        # Whether each bound cuts off a known feasible point beyond tolerance.
        out['cuts_off_reference']={arm:value is not None and pb is not None and s*value>s*pb+bench.tol(pb) for arm,value in [('base',b),('candidate',c)]}
    else:
        out['beyond_reference_dual']={arm:value is not None and db is not None and s*value<s*db-bench.tol(db) for arm,value in [('base',b),('candidate',c)]}
    return out

limits=[r for r in rows if r['base_class']==r['cand_class']=='limit']
counts={f:dict(collections.Counter(changes(r['instance'],r,f) for r in limits)) for f in ['objective','bound']}
assert counts['objective']==summary['limits']['incumbent_change']
assert counts['bound']==summary['limits']['bound_change']
changed={f:[detail(r,f) for r in limits if changes(r['instance'],r,f) in ['better','worse']] for f in ['objective','bound']}
for f,items in changed.items():
    assert not any(any(v.values()) for i in items for k,v in i.items() if k in ['cuts_off_reference','beyond_reference_dual'])

finished=lambda r,a:r[f'{a}_class'] in bench.FINISHED
all_sgm=[bench.sgm([float(r[f'{a}_time']) if finished(r,a) else 60 for r in rows]) for a in ['base','cand']]
both=[r for r in rows if finished(r,'base') and finished(r,'cand')]
both_sgm=[bench.sgm([float(r[f'{a}_time']) for r in both]) for a in ['base','cand']]
raw_sgm=[bench.sgm([raw[r['instance'],a]['wall'] if finished(r,a) else 60 for r in rows]) for a in ['base','cand']]
raw_both_sgm=[bench.sgm([raw[r['instance'],a]['wall'] for r in both]) for a in ['base','cand']]
gained=[r for r in rows if finished(r,'cand') and not finished(r,'base')]
lost=[r for r in rows if finished(r,'base') and not finished(r,'cand')]
slowdowns=[r for r in rows if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5]
flips=[{'instance':r['instance'],'kind':k,'base_time':float(r['base_time']),'candidate_time':float(r['cand_time']),
        'borderline_finished_after_55':any(finished(r,a) and float(r[f'{a}_time'])>55 for a in ['base','cand'])} for k,xs in [('gained',gained),('lost',lost)] for r in xs]
class_counts={a:dict(collections.Counter(r[f'{a}_class'] for r in rows)) for a in ['base','cand']}
classes_rechecked=[(n,a) for (n,a),rr in raw.items() if bench.classify(rr,refs[n])!=next(r for r in rows if r['instance']==n)[f'{a}_class']]
assert not classes_rechecked
missing={f:{'newly_available':[x['instance'] for x in changed[f] if x['base'] is None],
              'newly_missing':[x['instance'] for x in changed[f] if x['candidate'] is None]} for f in changed}
# Quantify gap means using the full-precision raw values, as bench.report does.
known=[r for r in limits if maybe(refs[r['instance']]['primalbound']) is not None]
limit_means={}
for key,target in [('final_gap',None),('primal_gap','objective'),('dual_gap','bound')]:
    out=[]
    for a in ['base','cand']:
        rr=limits if target is None else known
        gaps=[]
        for r in rr:
            n=r['instance'];record=raw[n,a]
            if target is None:gaps.append(bench.gap(maybe(record.get('objective')),maybe(record.get('bound'))))
            else:gaps.append(bench.gap(maybe(record.get(target)),maybe(refs[n]['primalbound'])))
        out.append(sum(gaps)/len(gaps))
    limit_means[key]=out
    assert all(abs(out[i]-summary['limits'][key][i])<1e-12 for i in range(2))
result={'run':40526250898,'artifact_dir':str(ART),'bench_commit':'e8843128c3c362e74ff9658ec190a2cfb4e2a9da',
        'artifact_sha256':{f:hashlib.sha256((ART/f).read_bytes()).hexdigest() for f in ['instances.csv','results.jsonl','summary.json','run.json','report.md']},
        'class_counts':class_counts,'raw_classification_mismatches':classes_rechecked,'gained':gained,'lost':lost,'flips':flips,
        'slowdowns_over2x_cost_over5s':slowdowns,
        'sgm_from_csv':{'all':all_sgm,'all_ratio':all_sgm[1]/all_sgm[0],'both_finished':both_sgm,'both_finished_ratio':both_sgm[1]/both_sgm[0],'both_finished_count':len(both)},
        'sgm_from_raw':{'all':raw_sgm,'all_ratio':raw_sgm[1]/raw_sgm[0],'both_finished':raw_both_sgm,'both_finished_ratio':raw_both_sgm[1]/raw_both_sgm[0]},
        'both_limit':len(limits),'both_limit_with_reference':len(known),'limit_counts':counts,'limit_missing':missing,'limit_means_from_raw':limit_means,
        'changed_limit_values':changed}
(HERE/'limit-analysis.json').write_text(json.dumps(result,indent=2)+'\n')

fmt=lambda x:'missing' if x is None else f'{x:.12g}'
L=['# Completed HiGHS run: author-side numerical audit','',
'This is author-side support for the feature investigation, not an independent whole-feature or independent decision-data review. It executes no solver and makes no source changes. The source is run `40526250898`, candidate `1e36857ba96807ac8d025385532cb2fb89ee3278`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The original `bench.py` classification, tolerance, gap and comparison functions were imported directly. All 3218 raw records reproduce their CSV classes; all reported limit counts and raw gap means reproduce the artifact summary.',
'', '## Full run and required investigations','',
f"- Solved: {class_counts['base'].get('solved',0)} to {class_counts['cand'].get('solved',0)}; one unverified in each arm; wrong/error zero in either arm. Candidate-only completions: ex1244 and tln6; lost completions: none.",
f"- From rounded `instances.csv`, all-instance SGM = {all_sgm[0]:.12g} to {all_sgm[1]:.12g} s, ratio {all_sgm[1]/all_sgm[0]:.12g}. Both-finished ({len(both)}) = {both_sgm[0]:.12g} to {both_sgm[1]:.12g} s, ratio {both_sgm[1]/both_sgm[0]:.12g}.",
f"- From full-precision raw times (matching `summary.json`), all-instance ratio {raw_sgm[1]/raw_sgm[0]:.12g}; both-finished ratio {raw_both_sgm[1]/raw_both_sgm[0]:.12g}. The report chapter should use the CSV values under the protocol; the small precision difference is rounding, not a new measurement.",
'- Neither gained finish is borderline: ex1244 finishes at 18.79 s and tln6 at 22.36 s, both below 55 s. Their base arms hit time limits at 60.41/60.42 s. Those unfinished base times are not a borderline finished result.',
'- The complete >2x slowdown costing >5 s list has exactly one instance: nous1, 20.30 to 47.75 s (2.35221675x, +27.45 s); nodes 11685 to 21862 (1.870946x). This audit does not explain the backend mechanism; the parent author is investigating it locally. No server LP-counter or activation claim can be derived from these artifacts.',
'', '## Both arms stopped at a limit','',
f'{len(limits)} instances, {len(known)} with a finite reference feasible value. Incumbents present: 553 to 556. Candidate incumbents improve on 10, worsen on 6, agree within the harness tolerance on 542, and are missing in both on 444. Candidate bounds improve on 97, worsen on 40, agree within tolerance on 600, and are missing in both on 265.',
'Comparison uses original objective sense and `1e-6 + 1e-4*max(1,abs(base))`; missing values rank worse than finite values. The relative gaps are distances to the reference feasible value, not signed shortfalls. These paired counts do not prove that this feature activated on every changed row.',
'', '| Mean gap (raw precision) | Base | Candidate |','| --- | ---: | ---: |']
for k in ['final_gap','primal_gap','dual_gap']:L.append(f'| {k} | {limit_means[k][0]:.12g} | {limit_means[k][1]:.12g} |')
L+=['', '### Availability changes','']
for f in ['objective','bound']:
 L.append(f"- {f}: newly available: {', '.join(missing[f]['newly_available']) or 'none'}; newly missing: {', '.join(missing[f]['newly_missing']) or 'none'}.")
L+=['', 'Availability changes are not hard-kill artifacts: none of the 16 changed incumbent rows or 137 changed bound rows was killed in either arm. Seven changed incumbent rows and 21 changed bound rows have the same reported node count in both arms; this shows that changed limit values are not uniformly explained by processing more nodes. The artifacts do not identify the route or engine of each row and therefore do not support a stronger per-instance mechanism claim.', '', '### Largest normalized movements','',
'Among pairs with both values finite, the normalized improvement is the objective-sense adjusted change divided by max(1, abs(base), abs(candidate)). This is descriptive, not another decision rule.']
for f in ['objective','bound']:
 finite=[x for x in changed[f] if x['normalized_improvement'] is not None]
 for direction,items in [('largest improvements',sorted([x for x in finite if x['change']=='better'],key=lambda x:x['normalized_improvement'],reverse=True)[:5]),('largest adverse changes',sorted([x for x in finite if x['change']=='worse'],key=lambda x:x['normalized_improvement'])[:5])]:
  L += ['',f'**{f}: {direction}**','']
  for x in items:L.append(f"- {x['instance']}: {fmt(x['base'])} to {fmt(x['candidate'])} ({x['sense']}); normalized improvement {x['normalized_improvement']:.6g}; distance to reference {x['base_gap_to_ref']:.6g} to {x['candidate_gap_to_ref']:.6g}.")
L+=['', '### Reference validity and interpretation','',
'All changed incumbent/bound pairs retain their reference direction: no reported candidate or base bound cuts off a known feasible reference beyond the harness tolerance, and no incumbent exceeds the proven reference bound in the favorable direction beyond tolerance. This follows from reclassifying every raw record and explicit direction checks on every changed limit pair. A reference feasible value need not be the optimum, so being better than it can increase the absolute reference distance without being wrong. These checks compare objective values; they do not independently validate each returned MINLP point.',
'The artifact contains generic solver records, with no node-LP engine/counter output. Therefore changes to limit results can be observed exactly, but the active engine, LP fallback cause, specific branching decisions, and counterfactual contribution are unknown for the server run. Local traces may clarify a mechanism on separately labeled local runs; they cannot retroactively establish activation on these server rows.',
'', '## Every changed limit incumbent','',
'| Instance | Sense | Direction | Base incumbent | Candidate incumbent | Base nodes | Candidate nodes | Reference feasible | Reference bound |','| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |']
for x in changed['objective']:L.append('| '+' | '.join([x['instance'],x['sense'],x['change'],fmt(x['base']),fmt(x['candidate']),fmt(x['base_nodes']),fmt(x['candidate_nodes']),fmt(x['ref_primal']),fmt(x['ref_dual'])])+' |')
L+=['', '## Every changed limit bound','',
'| Instance | Sense | Direction | Base bound | Candidate bound | Base nodes | Candidate nodes | Reference feasible |','| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |']
for x in changed['bound']:L.append('| '+' | '.join([x['instance'],x['sense'],x['change'],fmt(x['base']),fmt(x['candidate']),fmt(x['base_nodes']),fmt(x['candidate_nodes']),fmt(x['ref_primal'])])+' |')
L+=['', 'Reproduction: `python3 /home/sgusev/work/minlp-campaign/discopt-highs/limit-analysis.py`. Full precision values and artifact SHA-256 hashes are in `limit-analysis.json`.','']
(HERE/'limit-analysis.md').write_text('\n'.join(L))
print(json.dumps({k:result[k] for k in ['class_counts','sgm_from_csv','sgm_from_raw','limit_counts','limit_missing','flips']},indent=2))
