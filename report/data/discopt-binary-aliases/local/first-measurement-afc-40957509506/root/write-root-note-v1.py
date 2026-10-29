from pathlib import Path
import hashlib
import json

O = Path(__file__).parent
P = O.parent
A = P / 'decision-investigation/40957509506/author-audit'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
load = lambda p: json.loads(Path(p).read_text())
fmt = lambda v: 'missing' if v is None or v == '' else str(v)
M, Q = O / 'root-metrics-prejudgment-v1.json', O / 'root-paired-limit-quality-v1.json'
m, q = map(load, [M, Q])
rawpath = A / 'data-audit-receipt-v1.json'
raw = load(rawpath)
assert raw['result'].startswith('PASS within the recorded ')
defect = P / 'postrun-diagnosis/confirmed-api-defect-afc-v1.json'
assert sha(defect) == 'f5899cd614d67b23aae63a2bd671928357bed085f400974d033cd46c5dc5ca2e'
f, co, s = m['full'], m['original_cohort']['metrics'], q['summary']
text = f'''Independent ROOT recorded-DATA audit: first Discopt aliases head afc, run40957509506

The recorded metrics, complete actual BASE, all uncapped walls and paired-limit quality reconcile. This first head has a clear Ising completion gain inside the original147 exposure, two outside borderline losses,20 wall costs above5seconds and191 adverse paired-limit rows. A separate confirmed public-option forwarding bug has superseded afc's source qualification. Root has authorized one qualified corrected-head repeat; there is no current afc recommendation. This packet preserves the first measurement as historical source-afc evidence. The API defect is not established as the cause of its measured losses, timing, kill or quality changes.

Immutable metrics are root-metrics-prejudgment-v1.json, SHA256{sha(M)}, and quality is root-paired-limit-quality-v1.json, SHA256{sha(Q)}. All191 adverse rows,45 improved rows,24 availability events and all147 original/control rows are in the separately hashed supporting tables. Final raw DATA is {sha(rawpath)}; its saved-record consistency PASS is distinct from source/API approval, performance judgment or release.

Exact candidate `{m['candidate']}` is compared with frozen Discopt `{m['baseline']}`, sole`DISCOPT_BINARY_ALIASES=1`, empty BASE options, harness255831890a6a446257916e8f9e2df039976a9456/full1609/60seconds/24workers/explicitCPU null/16000MB/noFresh, recipeef1da1dff85c, hostdantzig.ecn.purdue.edu. CPU null requests automatic placement, not observed affinity. Recorded host-naive timestamps remain unchanged. One new separate follow-up does not reopen the completed selected42 campaign or its terminal services.

Every1609 BASE object, original byte line including terminators and16090 BASE/reference CSV strings equals actual24 origin40616068911 BASE exactly: canonical raw0bf28ae7, original lines e7573d9c and CSV94b3cb20. The reported origin is /local/scratch/a/sgusev/minlp-bench-data/runs/40616068911-discopt-full, measured2026-10-28T00:26:20.770985. Independent identity44ec8e65 has75 passing checks. The origin's BASE is874 with empty options; its CAND is count-frontier10e73 with a feature option and is not another baseline observation or noise sample.

The unchanged prospective147 header exposure has SHA25668a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc. It retains every later refusal/no-change case. Thirteen clock-disabled source-admission plans remain a separate diagnostic, never the performance selector or runtime activation count. All1609 and the fixed1462 complement remain primary. Exact source/body/review/declaration metadata and the earlier declaration-head chronology remain preserved; the postrun defect supersedes approval without rewriting those bytes.

Full results are608solved+1unverified→607solved+1unverified,609→608 finishes,1000→1001 limits,0→0 WRONG and0→0 errors. ball_mk4_15 remains unverified infeasible in both arms because the saved feasible primal reference is absent; it is not a newly externally verified proof. Official timing views are:

| Scope | Finishes BASE→CAND | BASE SGM s | CAND SGM s | Ratio | Common count / ratio |
|---|---:|---:|---:|---:|---:|
'''
for label, v in [('Full1609', f), ('Original147 exposure', co), ('Outside1462', m['original_cohort']['outside_metrics'])]:
    text += f"| {label} | {v['finished']['base']}→{v['finished']['cand']} | {v['sgm']['base']:.15f} | {v['sgm']['cand']:.15f} | {v['sgm_ratio']:.16f} | {v['both_finished']} / {v['both_finished_sgm_ratio']:.16f} |\n"
text += '''
The unchanged cf826 read_run/metrics functions use expm1(mean(log1p(t))), rounded CSV walls for solved/unverified and60seconds otherwise, removing the shift before ratios. Precise raw-wall summary scores are distinct. Full/common and the147/common timing ratios all worsen despite the target completion gain.

Historical source-specific noise is40441271447: both874 source arms,48 pinned workers/harness172/recipec83. Under the existing authorized profile exception, it supplies the historical147 ratios0.9997547230069277/common760.9994156029966179; full historical ratios are1.0002584752635009/common6051.0008138173578. It is not the actual24 BASE or a matching-profile noise distribution. The current BASE source874 guard passes independently; there is no new noise, self-comparison or control obligation.

Completed empty-option24 controls40644002760 and40771856920 remain descriptive. Their147 views have76→77 finishes and ratios0.9972095250518151/0.996504256203051, common ratios0.9983113622381529/0.9965187362240113. OriginBASE plus the two controlCANDs are three fresh24 baseline observations. Repeated BASE copies count once; administrative recovery40655812264 adds no observation, and the historical48 arms are not additional24 samples. No independence, distribution, confidence interval, unique cause, marginal feature cost or automatic prior-decision rescore follows.

All current completion flips, their senses, saved references and native records remain:

| Instance | Direction / in147 / borderline | Sense | BASE wall / nodes | afc wall / nodes | BASE incumbent / bound | afc incumbent / bound | Saved primal / dual |
|---|---|---|---:|---:|---:|---:|---:|
'''
for e in m['finished_flips']:
    b, c, r = e['raw']['base'], e['raw']['cand'], e['reference']
    text += f"| {e['instance']} | {e['direction']} / {e['in_original_cohort']} / {e['borderline']} | {r['objsense']} | {b['wall']} / {fmt(b['nodes'])} | {c['wall']} / {fmt(c['nodes'])} | {fmt(b['objective'])} / {fmt(b['bound'])} | {fmt(c['objective'])} / {fmt(c['bound'])} | {r['primalbound']} / {r['dualbound']} |\n"
text += '''
Ising is a clear reported completion: feasible8204037/no bound at62.345341seconds/1node becomes reportedoptimal8579363/upper8579791 at9.428157seconds/3nodes. Saved max primal8579363 and dual8656028.328 are distinct. The native incumbent/upper-bound pair has a nonzero gap; this is a reference/tolerance-based solved classification, not an independently proved exact mathematical optimum. Both baseline controls remain limited near62.3seconds with the same8204037/no-bound/1node tuple. Scalar records alone are not an independent replay of the original solution vector or runtime activation telemetry.

Both losses are outside147 and borderline under the fixed after55seconds rule. cvxnonsep_psig20 keeps incumbent93.81138766483132 but loses its finite bound and reaches4124rather than4795nodes. squfl020-150 keeps557.848649973387 and13nodes but leaves lower556.6237360411287. Both completed baseline controls still report them solved; they do not reproduce or explain these losses. Their precise old-control records and all current costs are bound in source-lead-requested-raw-context-v1.json, SHA256ad9bfee432bba63b28ce8ea3b9fcd0d08b581727572847b2d65aeb70b2691c9f. Borderline classification does not erase the raw net−1 finish change.

Every1609 uncapped raw wall pair is checked. Strict severe requires CAND>2×BASE and increase>5seconds; none meets both. All20 increases above5seconds remain, including large costs below2×. Only color_lab6b_4x20 is inside147:

| Cost | In147 | BASE wall s | afc wall s | Increase s | Ratio | Classes BASE→CAND | Nodes BASE→CAND |
|---|---|---:|---:|---:|---:|---|---:|
'''
for e in m['uncapped_all_class_raw_walls']['all_increases_over5s']:
    b, c = e['raw']['base'], e['raw']['cand']
    text += f"| {e['instance']} | {e['in_original_cohort']} | {e['base_wall']} | {e['cand_wall']} | {e['increase_seconds']} | {float(e['ratio']):.9f} | {e['base_class']}→{e['cand_class']} | {fmt(b['nodes'])}→{fmt(c['nodes'])} |\n"
text += f'''
Current parabol_p changes from a normal fixedBASE limit at116.5732208210975seconds to a watchdog kill at120.05186444311403seconds/rc−9. Unlike a missing SCIP tail, this Discopt record retains worker JSON time_limit, no objective/bound,0nodes, solver117.78728115186095seconds and load0.7494261930696666seconds. Recorded Git255 may read result.json after killing the worker; populated status fields are therefore consistent with its saved process contract. The actual new kill remains an unknown process risk even below the strict wall gate. No prior-feature, unchanged-source or known-kill waiver is used.

Primary52034e0b remains immutable as UNRESOLVED. Preferred current-process-diagnostic-disposition-v2.json, SHA256011cbc69c3b6e17958dee07f176d2cd0fd52833a17ede791e952e17c1d43faa5, and the independent current review resolve recorded consistency only. The old process V1 is preserved; source-role correction7f962a02 explicitly distinguishes originBASE874 from featureCAND10e73. They do not explain the additional kill or make it harmless. Final raw DATA0c91e7e3 preserves those distinct stages.

There are999 paired limits and957 finite saved references. Parsed incumbents563→553 have9better/39worse/515same/436missing. Bounds have39better/161worse/541same/258missing. The191-row adverse union has9overlaps:20inside147 and171outside. The45-row improved union has3overlaps:5inside147 and40outside; four rows have mixed directions and remain in both appropriate tables. Inside147,70paired cases have4better/8worse incumbents and3better/16weaker bounds. Outside929 cases retain5better/31worse incumbents and36better/145weaker bounds. Positive directions do not erase adverse ones.

All24 availability events remain:10incumbent disappearances (color_lab6b_4x20 andqap inside147,8outside),11finite-bound disappearances and3finite-bound appearances (all outside), with no incumbent appearances. Their complete names, senses, references, raw scalar/process/wall/node/line and gap contexts are in Q and root-quality-availability-v1.md. Incumbent losses are color_lab6b_4x20,deb7,faclay30h,glider200,kan_r3_h1_n4,kan_r5_h1_n3,lop97icx,product,qap,st_e35. Bound losses are autocorr_bern35-26,autocorr_bern35-35fix,gabriel09,nd_netgen-2000-2-5-a-a-ns_7,nd_netgen-2000-3-4-b-a-ns_7,powerflow0300p,powerflow0300r,syn40m04hfsg,transswitch0118r,transswitch0300p,transswitch0300r. Bounds appear on gastrans582_cold13,kan_r3_h1_n9 andrsyn0810m04m.

All three mean gap measures worsen in full, inside147 and outside. Full final gap{s['final_gap'][0]}→{s['final_gap'][1]}, primal-reference distance{s['primal_gap'][0]}→{s['primal_gap'][1]}, dual-reference distance{s['dual_gap'][0]}→{s['dual_gap'][1]}. Saved-reference distances describe achieved quality, not independent feasibility or proof certificates. All999 scalar/reference/process/direction rows and191 adverse names reconcile against the author computation; maximum per-row gap arithmetic difference1.6132928326584306e−16 is below1e−14. The exact crosscheck is c603d363.

The separate confirmed-source-defect receipt is confirmed-api-defect-afc-v1.json, SHA256{sha(defect)}. It records that applying defaults and forwarding BoundArguments.args converts explicit keyword options into positional arguments, bypassing ordinary deterministic/highs_options decorators on enabled refusal paths. Actual worker defaultsFalse/None are unchanged in the source lead's bounded reproduction; no measured-loss, SGM, process or quality cause is established. The lead also found redundant fingerprint work that can be skipped only for results with explicit unchanged-original provenance. Local no-solver costs are diagnosis, not server speed or causal evidence. Root authorized the minimal correction, meaningful regressions, two whole-source approvals/local qualification and exactly one repeat. Those actions belong to the source lead/coordinator, not this DATA audit.

The original afc approvals remain premeasurement history and are superseded for current source/API acceptance. The corrected head and run must have separate data/roots while retaining the original147, current24BASE and historical-noise roles. Neither this DATA PASS nor the substantial Ising gain approves afc, repairs its API defect or supports a current afc recommendation. No source/proof/tests/solves/census, remote, report/ready/default/tag/cache/freeze/merge/runtime action or additional experiment is performed here.
'''
p = O / 'root-metrics-note-v1.md'
with p.open('x') as out:
    out.write(text)
print(sha(p))
