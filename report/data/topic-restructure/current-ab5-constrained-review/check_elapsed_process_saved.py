from pathlib import Path
import json, hashlib, datetime

C=Path("/home/sgusev/work/minlp-campaign")
W=Path("/home/sgusev/worktrees/minlp-campaign-report")
D=C/"topic-restructure/next-data-current-ab5-constrained"
P=D/"preparation-anchors.json"
B=C/"scip-baseline-transition/report-preparation/scip-constrained-corrected-40822539609"
E=W/"report/data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence"
Q=W/"report/data/topic-restructure/current-ab5-constrained-review"
DISC=W/"report/topics/discussion/constrained-counts.tex"
CONTROL=C/"supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688/root-metrics/root-metrics-prejudgment-v1.json"

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def n(v,k):return "---" if v is None else format(float(v),"."+str(k)+"g")
def row(c):return " & ".join(c)+r" \\"
def rows(p,prefix):return [x for x in p.read_text().splitlines() if x.startswith(prefix)]

a=json.loads(P.read_text())
root=Path(a["canonical_root"])
d=json.loads(root.read_text())
analysis=json.loads((E/"analysis.json").read_text())
control=json.loads(CONTROL.read_text())
closs={x["instance"]:x for x in control["finished_flips"]}
checks={"prep_anchor_unchanged":sha(P)=="6f56742f29e50cdcf8cd67b648def85cf3b85d49351d5f52e7a85a3b8716c4d6",
        "canonical_v2_unchanged":sha(root)==a["input_hashes"][str(root)],
        "OFF_default_no_override":d["recommendation"]=="off" and d["numerical_default"]=="off" and not d["explicit_default_override"]}
summary=[]
for label,x in [("Feature full",d["full"]),("Frozen AB5 self full",d["matching_current_self_noise"]["full"]),("Control 1 full",d["completed_control1_context"]["full"])]:
    summary.append(row([label,str(x["instances"]),str(x["finished"]["base"])+r"$\to$"+str(x["finished"]["cand"]),n(x["sgm"]["base"],12),n(x["sgm"]["cand"],12),n(x["sgm_ratio"],13),n(x["both_finished_sgm_ratio"],13)]))
checks["three_full_summary_rows_exact"]=rows(E/"summary.tex",("Feature full","Frozen AB5 self full","Control 1 full"))==summary
empty=[d["original_cohort"]["metrics"],d["matching_current_self_noise"]["original_cohort"],d["completed_control1_context"]["current_original_cohort_metrics"]]
checks["EMPTY_feature_self_control_all_means_ratios_null"]=all(x["instances"]==0 and x["sgm"]=={"base":None,"cand":None} and x["sgm_ratio"] is None and x["both_finished"]==0 and x["both_finished_sgm"]=={"base":None,"cand":None} and x["both_finished_sgm_ratio"] is None for x in empty)
emptyrows=[row([label,"0","---","---","---","---"]) for label in ["Feature original EMPTY","Self original EMPTY","Control original EMPTY"]]
checks["three_EMPTY_rows_exact"]=rows(E/"cohort.tex",("Feature original EMPTY","Self original EMPTY","Control original EMPTY"))==emptyrows
checks["EMPTY_no_instance_rows"]=d["original_cohort"]["rows"]==[]
checks["outside_EMPTY_equals_full"]=d["original_cohort"]["outside_metrics"]==d["full"]
lossrows=[]
controlrows=[]
for x in a["loss_anchors"]:
    b,c=x["raw"]["base"],x["raw"]["cand"]
    ref=x["reference"]
    lossrows.append(row([r"\path{"+x["instance"]+"} ("+ref["objsense"]+")",r"BASE/\path{"+b["status"]+"}",n(b["wall"],12),str(int(b["nodes"])),n(b["objective"],10),n(b["bound"],10),n(ref["primalbound"],10)]))
    lossrows.append(row(["",r"Feature CAND/\path{"+c["status"]+"}",n(c["wall"],12),str(int(c["nodes"])),n(c["objective"],10),n(c["bound"],10),""]))
    cc=closs[x["instance"]]["raw"]["cand"]
    controlrows.append(row([r"\path{"+x["instance"]+"}",n(c["wall"],12),n(cc["wall"],12),str(int(c["nodes"])),str(int(cc["nodes"])),n(c["bound"],10),n(cc["bound"],10),n(c["objective"],10)]))
checks["four_own_loss_arm_rows_exact"]=rows(E/"losses.tex",(r"\path{"," & "))==lossrows
checks["two_control_loss_comparison_rows_exact"]=rows(E/"control-losses.tex",r"\path{")==controlrows
checks["both_actual_borderline_outside_EMPTY_losses"]=len(a["loss_anchors"])==2 and all(x["direction"]=="loss" and x["borderline"] and not x["in_original_cohort"] for x in a["loss_anchors"])
checks["self407792_control1408177"]=d["matching_current_self_noise"]["run_id"]==40779254550 and d["completed_control1_context"]["run_id"]==40817702688
prose=" ".join((E/"results.tex").read_text().split())
disc=" ".join(DISC.read_text().split())
checks["v2_sole_decision_unpublished_v1_not_event"]="unpublished v1 was a draft, not a separate decision or publication" in prose and "accepted v2 OFF is the sole current decision" in prose
checks["EMPTY_not_numeric_subgroup_or_full_self_replacement"]=r"\emph{N/A} (null), not zero or one" in prose and "do not convert empty cohort noise into a number" in prose and "execution of that full set does not create a declared cohort" in disc
checks["own_BASE_self_control_no_second"]= "40779254550" in disc and "control 1 is explicitly descriptive" in disc and "Shared BASE counts once" in disc and "no second-control outcome is assumed" in disc
checks["full_and_common_slower"]=str(d["full"]["sgm_ratio"]) in prose and str(d["full"]["both_finished_sgm_ratio"]) in prose
checks["all316directions301cases_fullmeans_worse"]="316 directions across 301 adverse cases" in prose and "All three aggregate gap means worsen" in disc
checks["two_costs_and_positive_polygon_kept"]="truck" in disc and "kriging_peaks-full050" in disc and "polygon100" in prose
checks["new25k_initial_and_separate_consistency_roles"]="25k" in disc and "UNRESOLVED" in prose and "consistency only" in prose and "inherited waiver" in disc and "unknown cause" in disc
cl=B/"checklist.json"
checks["final_checklist_pin"]=sha(cl).startswith("c8e7629c")
checks["copied_final_checklist"]=sha(E/"checklist.json")==sha(cl)
manifest=json.loads(cl.read_text())
bindings=[]
for name,expected in manifest["output_hash_manifest"].items():
    frozen=Path(name)
    if not frozen.is_absolute():frozen=B/frozen
    live=E/frozen.name
    checks["frozen_"+frozen.name]=sha(frozen)==expected
    checks["live_"+frozen.name]=live.read_bytes()==frozen.read_bytes()
    bindings.append({"name":frozen.name,"frozen_path":str(frozen),"live_path":str(live),"sha256":sha(live),"comparison":"Exact bytes"})
checks["all14_preferred_outputs"]=len(bindings)==14
peer=B.parent/(B.name+"-peer.json")
peerdata=json.loads(peer.read_text())
checks["final_peer_pin"]=sha(peer).startswith("4f0eefd5")
checks["final_peer_PASS"]=peerdata.get("status",peerdata.get("result"))=="PASS"
checks["copied_peer_exact"]=sha(Q/"preferred-packet-peer.json")==sha(peer)
portable=Q/"portable-input-manifest.json"
print(json.dumps({"kind":"Final saved-value and byte-binding review: corrected-AB5 constrained-counts finalV2",
"status":"PASS" if all(checks.values()) else "FAIL","reviewed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
"reviewer":"/root/local_environment/decision16_check/cpu_tests_review","run_id":40822539609,
"preparation_anchor":{"path":str(P),"sha256":sha(P)},"checks":checks,"checked_full_summary_rows":summary,
"checked_EMPTY_rows":emptyrows,"checked_own_loss_arm_rows":lossrows,"checked_control_loss_rows":controlrows,
"live_output_bindings":bindings,"discussion_binding":{"path":str(DISC),"sha256":sha(DISC),"scope":"Current data and EMPTY/decision/process role statements only; source-policy/resource/mathematics and legacy solver claims excluded."},
"final_packet_seals":{"checklist_path":str(cl),"checklist_sha256":sha(cl),"peer_path":str(peer),"peer_sha256":sha(peer)},
"portable_input_manifest":{"path":str(portable),"sha256":sha(portable),"scope":"Manifest byte binding only; existing producer portable-input checks carried, no source-body re-review."}}))
