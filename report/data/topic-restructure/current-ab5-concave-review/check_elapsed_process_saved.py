from pathlib import Path
import json, hashlib, datetime

C=Path("/home/sgusev/work/minlp-campaign")
W=Path("/home/sgusev/worktrees/minlp-campaign-report")
D=C/"topic-restructure/next-data-current-ab5-concave"
P=D/"preparation-anchors.json"
E=W/"report/data/scip-corrected-ab5d7f0d/scip-concave-cardinality/local/decision-evidence"
Q=W/"report/data/topic-restructure/current-ab5-concave-review"
DISC=W/"report/topics/discussion/concave-cardinality.tex"
WRAP=W/"report/results/scip-concave-cardinality.tex"

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def n(v,k):return format(float(v),"."+str(k)+"g")
def row(c):return " & ".join(c)+r" \\"
def lines(p,prefix):return [x for x in p.read_text().splitlines() if x.startswith(prefix)]

a=json.loads(P.read_text())
B=Path(a["external_packet"])
root=Path(a["canonical_root"])
d=json.loads(root.read_text())
analysis=json.loads((E/"analysis.json").read_text())
checks={"preparation_anchor_unchanged":sha(P)=="2628ddd7f146682d5680fbb4f77235236341eaeeae64640b65f0cef5088e5acd",
        "canonical_root_unchanged":sha(root)==a["input_hashes"][str(root)],
        "four_summary_rows_exact":lines(E/"summary.tex",tuple(x.split(" & ")[0] for x in a["checked_summary_rows"]))==a["checked_summary_rows"],
        "same_full_coverage_metrics":d["full"]==d["original_cohort"]["metrics"],
        "analysis_same_observation_flag":analysis["coverage_equals_full_observation"] is True,
        "analysis_full_canonical_join":analysis["full"]==d["full"],
        "self_current407792":d["matching_current_self_noise"]["run_id"]==40779254550,
        "control1_current408177":d["completed_control1_context"]["run_id"]==40817702688}
outside=d["original_cohort"]["outside_metrics"]
checks["empty_outside_all_SGM_and_ratios_null"]=outside["instances"]==0 and outside["sgm"]=={"base":None,"cand":None} and outside["sgm_ratio"] is None and outside["both_finished_sgm_ratio"] is None
checks["analysis_empty_outside_join"]=analysis["outside_metrics_empty_and_null"]==outside
control=d["completed_control1_context"]["finished_flip_context_rows"]
checks["control_own_both_actual_loss_classes"]={x["instance"] for x in control}=={"blend480","fo8"} and all(x["base_class"]=="solved" and x["cand_class"]=="limit" for x in control)
lossrows=[]
for x in a["loss_anchors"]:
    b,c=x["raw"]["base"],x["raw"]["cand"]
    ref=x["reference"]
    lossrows.append(row([r"\path{"+x["instance"]+"} ("+ref["objsense"]+")",r"BASE/\path{"+b["status"]+"}",n(b["wall"],12),str(int(b["nodes"])),n(b["objective"],10),n(b["bound"],10),n(ref["primalbound"],10)]))
    lossrows.append(row(["",r"CAND/\path{"+c["status"]+"}",n(c["wall"],12),str(int(c["nodes"])),n(c["objective"],10),n(c["bound"],10),""]))
checks["four_own_loss_arm_rows_exact"]=lines(E/"losses.tex",(r"\path{"," & "))==lossrows
checks["two_actual_borderline_inside_losses"]=len(a["loss_anchors"])==2 and all(x["direction"]=="loss" and x["borderline"] and x["in_original_cohort"] for x in a["loss_anchors"])
r=" ".join((E/"results.tex").read_text().split())
p=" ".join(DISC.read_text().split())
profile=" ".join((E/"profile.tex").read_text().split())
checks["measured7b1a_AB5_OFF_source"]=d["candidate"]=="7b1a3bc2fc14372cd54f6e56e0709d9967d29a6a" and d["recommendation"]=="off" and d["numerical_default"]=="off" and not d["explicit_default_override"] and (d["candidate"] in r or d["candidate"] in profile)
checks["coverage_no_independent_vote"]= "same observation, not independent corroboration" in r and "not independent results or votes" in p
checks["outside_undefined_not_zero_cost"]="undefined means and ratios rather than measured zero costs" in r and "outside set is empty" in p
checks["self_control_cache_noise_scope"]="control1 adds one fresh baseline CAND" in r and "No control2 outcome is used or assumed" in r and "own frozen self" in p and "automatically rescores another feature" in p
checks["full_common_slower_retained"]="1.0134284775400102" in r and "1.0371926673050547" in r and "no gain" in p
checks["all314directions299cases_and_positive_optmass"]="All 299 adverse cases remain, containing 314 directions" in r and "All three full/coverage gap means worsen" in r and "optmass" in r and "314 directions across 299 cases" in p
checks["six_costs_current25k_not_waived"]="All six costs above five seconds remain inside coverage" in r and "not an inherited-kill waiver" in r and "unknown cause" in p
checks["current_initial_and_dispositions_separate"]="786160e2" in r and "UNRESOLVED" in r and "1123ce1e" in r and "f86346e1" in r and "consistency only" in r
checks["no_foreign_main_only_or_copy_inactivity"]="do not establish a universal main-only policy" in r and "zero copied-instance cost" in p
wrapper=" ".join(WRAP.read_text().split())
checks["native_wrapper_OFF_same_full_coverage"]=r"SCIP (AB5) & OFF & $798\to796$ & 1.013428 & 1609 & same full" in wrapper
master=Q/"owner-mapping-preparation/master-record-draft.json"
m=json.loads(master.read_text())
checks["draft_coverage_not_independent_meaningful"]=m["affected_aggregate_meaningful"] is False
checks["draft_metadata_hash"]=sha(master)=="b5d2a2e4eea4975e33ff23752cc47bc5f4ea7961b1710e27809ce0680434e357"
bindings=[]
for name,expected in a["preferred_output_hashes"].items():
    f=Path(name)
    if not f.is_absolute():f=B/f
    live=E/f.name
    checks["frozen_"+f.name]=sha(f)==expected
    checks["live_"+f.name]=live.read_bytes()==f.read_bytes()
    bindings.append({"name":f.name,"frozen_path":str(f),"live_path":str(live),"sha256":sha(live),"comparison":"Exact bytes"})
checks["all21_preferred_outputs"]=len(bindings)==21
seals=[]
for path,expected in a["input_hashes"].items():
    f=Path(path)
    if f.name=="checklist.json" or f.name=="handoff.json" or "-peer" in f.name:
        checks["seal_"+f.name]=sha(f)==expected
        seals.append({"path":str(f),"sha256":sha(f)})
checks["copied_final_checklist"]=sha(E/"checklist.json")==sha(B/"checklist.json")
print(json.dumps({"kind":"Final saved-value and byte-binding review: first corrected-AB5 native concave-cardinality",
 "status":"PASS" if all(checks.values()) else "FAIL","reviewed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "reviewer":"/root/local_environment/decision16_check/cpu_tests_review","run_id":40822530083,
 "preparation_anchor":{"path":str(P),"sha256":sha(P)},"checks":checks,"checked_summary_rows":a["checked_summary_rows"],
 "checked_loss_raw_arm_rows":lossrows,"saved_control_loss_rows":control,"live_output_bindings":bindings,"final_seals":seals,
 "discussion_binding":{"path":str(DISC),"sha256":sha(DISC),"scope":"Current native data, coverage and role qualifications only; source/mathematical and legacy solver exposition excluded."},
 "wrapper_binding":{"path":str(WRAP),"sha256":sha(WRAP),"scope":"Current native comparison row and shared-observation qualification only."},
 "draft_metadata_binding":{"path":str(master),"sha256":sha(master),"affected_aggregate_meaningful":False},
 "full1609_table_scope":"Existing sealed5152-check producer review and20-check final closure carried through exact opaque table hashes; no duplicate1609-cell scan."}))
