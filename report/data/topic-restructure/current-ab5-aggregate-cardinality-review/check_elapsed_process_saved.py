from pathlib import Path
import json, hashlib, datetime

C = Path("/home/sgusev/work/minlp-campaign")
W = Path("/home/sgusev/worktrees/minlp-campaign-report")
DEST = C / "topic-restructure/next-data-current-ab5-aggregate-cardinality"
PREP = DEST / "preparation-anchors.json"
CONTROL = C / "supplementary-baseline-controls/scip/scip-corrected-ab5d7f0d/measurement-epoch-control-1/40817702688/root-metrics/root-metrics-prejudgment-v1.json"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def num(value, precision):
    return format(float(value), "." + str(precision) + "g")

def row(cells):
    return " & ".join(cells) + r" \\"

def rows(path, prefix):
    return [line for line in path.read_text().splitlines() if line.startswith(prefix)]

prep = json.loads(PREP.read_text())
control = json.loads(CONTROL.read_text())
control_losses = {item["instance"]: item for item in control["finished_flips"]}
checks = {"preparation_anchor_unchanged": sha(PREP) == "b84ddb31e9b25f533495f7c2283f988b7cce1684c5aa6293955cb3aee1d73b6b"}
packets = []
total = 0

for anchor in prep["packets"]:
    feature = anchor["feature"]
    aggregate = feature == "integer-aggregate-row"
    short = "aggregate" if aggregate else "cardinality"
    root = Path(anchor["canonical_root"])
    packet = Path(anchor["external_packet"])
    live = W / "report/data/scip-corrected-ab5d7f0d" / ("scip-" + feature) / "local/decision-evidence"
    discussion = W / "report/topics/discussion" / (feature + ".tex")
    own = {"canonical_root_unchanged": sha(root) == anchor["input_hashes"][str(root)]}
    own["six_summary_views_exact"] = rows(live / "summary.tex", tuple(line.split(" & ")[0] for line in anchor["checked_summary_rows"])) == anchor["checked_summary_rows"]
    loss_rows = []
    for item in anchor["finish_flip_anchors"]:
        base, cand = item["raw"]["base"], item["raw"]["cand"]
        ref = item["reference"]
        base_cells = [
            r"\path{" + item["instance"] + "} (" + ref["objsense"] + ")",
            r"BASE/\path{" + base["status"] + "}",
            num(base["wall"], 12), str(int(base["nodes"])),
            num(base["objective"], 10), num(base["bound"], 10),
            num(ref["primalbound"], 10),
        ]
        cand_cells = [
            "", ("CAND" if aggregate else "Feature CAND") + r"/\path{" + cand["status"] + "}",
            num(cand["wall"], 12), str(int(cand["nodes"])),
            num(cand["objective"], 10), num(cand["bound"], 10), "",
        ]
        if aggregate:
            base_cells.append(num(ref["dualbound"], 10))
            cand_cells.append("")
        loss_rows.extend([row(base_cells), row(cand_cells)])
    own["four_own_loss_raw_arm_rows_exact"] = rows(live / "losses.tex", (r"\path{", " & ")) == loss_rows
    own["two_actual_borderline_losses"] = len(anchor["finish_flip_anchors"]) == 2 and all(item["direction"] == "loss" and item["borderline"] for item in anchor["finish_flip_anchors"])
    additional = {}
    if not aggregate:
        comparison_rows = []
        for item in anchor["finish_flip_anchors"]:
            cand = item["raw"]["cand"]
            ctrl = control_losses[item["instance"]]["raw"]["cand"]
            comparison_rows.append(row([
                r"\path{" + item["instance"] + "}", num(cand["wall"], 12), num(ctrl["wall"], 12),
                str(int(cand["nodes"])), str(int(ctrl["nodes"])),
                num(cand["bound"], 10), num(ctrl["bound"], 10), num(cand["objective"], 10),
            ]))
        own["two_control_loss_rows_exact"] = rows(live / "control-losses.tex", r"\path{") == comparison_rows
        analysis = json.loads((packet / "analysis.json").read_text())
        sq, cq = analysis["primary_singleton_raw_quality"], analysis["control_singleton_raw_quality"]
        target_rows = []
        for label, quality, arm in [("Fixed BASE", sq, "base"), ("Feature CAND", sq, "cand"), ("Control 1 CAND", cq, "cand")]:
            arm_data = quality["raw"][arm]
            target_rows.append(row([label, num(arm_data["wall"], 12), str(int(arm_data["nodes"])), num(arm_data["objective"], 10), num(arm_data["bound"], 10), num(quality["final_gap"][arm], 10)]))
        own["three_singleton_observation_rows_exact"] = rows(live / "cohort.tex", ("Fixed BASE", "Feature CAND", "Control 1 CAND")) == target_rows
        singleton_views = [value for label, value in anchor["summary_expectations"].items() if "1" in label and "full" not in label]
        own["all_three_singleton_common_ratios_absent"] = len(singleton_views) == 3 and all(value["both_finished"] == 0 and value["both_finished_sgm_ratio"] is None for value in singleton_views)
        additional = {"checked_control_loss_rows": comparison_rows, "checked_singleton_rows": target_rows, "saved_singleton_analysis_sha256": sha(packet / "analysis.json")}
    prose = " ".join((live / "results.tex").read_text().split())
    disc = " ".join(discussion.read_text().split())
    own["self_control_roles_retained"] = "40779254550" in prose and "40817702688" in prose and "descriptive" in prose.lower() and ("control2" in prose or "control-2" in prose)
    own["initial_UNRESOLVED_separate_consistency_unknown_cause"] = "UNRESOLVED" in prose and "consistency" in prose and ("unknown cause" in prose or "Cause is unknown" in prose)
    own["discussion_new25k_risk_qualified"] = "25k" in disc and "UNRESOLVED" in disc and ("waiver" in disc or "unknown cause" in disc or "unique cause" in disc)
    own["discussion_both_losses_full_slowdown"] = "blend480" in disc and "fo8" in disc and r"798\to796" in disc
    if aggregate:
        own["losses_inside_original848_exposure"] = "Both actual proof losses are inside the 848 exposure screen" in " ".join((live / "losses.tex").read_text().split()) and "inside that screen" in disc
        own["exposure_not_activation"] = "not an admission or runtime-activation list" in prose
        own["317directions300cases_allmeans_worse"] = "317 adverse directions" in prose and "300 distinct cases" in prose and "All three mean gaps worsen" in prose
        own["positive_polygon_bound_kept"] = "sole improved bound" in prose and "polygon100" in prose
        own["e304_measurement_a61_pending_no_transfer"] = "e304924b" in disc and "a61bd394" in disc and "40848954543" in disc and "Its performance remains pending" in disc and "not measurements of a61" in disc
        own["topic_not_complete"] = "topic is not complete" in prose
    else:
        own["losses_outside_singleton"] = "Both actual proof losses, outside the singleton" in " ".join((live / "losses.tex").read_text().split())
        own["charged_ratio1_not_runtime_equivalence"] = r"common ratio is \emph{N/A} (null), not zero or one" in prose and "not evidence of equal runtime" in prose and "common-finished ratio is undefined" in disc
        own["singleton_weaker_bound_and_nodes_kept"] = r"2102.912679203\to2076.92740397906" in prose and r"21234\to18191" in prose and "lower bound weakens" in disc
        own["317directions301cases_radar_and_improvements"] = "317 directions across 301 adverse cases" in prose and "All three full paired-limit means worsen" in prose and "radar-2000-10-a-6_lat_7" in prose and "optmass" in prose and "polygon100" in prose
        own["OFF_no_override_no_target_benefit"] = "no target completion or measured speed benefit" in prose and "not an explicit default override" in prose
    checklist = packet / "checklist.json"
    own["final_checklist_copied_exactly"] = sha(live / "checklist.json") == sha(checklist)
    own["final_checklist_pin"] = sha(checklist).startswith("fbf09" if aggregate else "2c2f4dd0")
    bindings = []
    for path, expected in anchor["preferred_output_hashes"].items():
        frozen = Path(path)
        if not frozen.is_absolute():
            frozen = packet / frozen
        current = live / frozen.name
        own["frozen_" + frozen.name] = sha(frozen) == expected
        exact = current.read_bytes() == frozen.read_bytes()
        binding = {"name": frozen.name, "frozen_path": str(frozen), "frozen_sha256": sha(frozen), "live_path": str(current), "sha256": sha(current), "comparison": "Exact bytes"}
        layout_path = W / "report/data/topic-restructure/current-ab5-aggregate-cardinality-review/owner-layout-deltas.json"
        if not exact and aggregate and frozen.name == "results.tex":
            layout = json.loads(layout_path.read_text())
            changes = [item for item in layout["changes"] if W / item["path"] == current]
            restored = current.read_text()
            counts = []
            for item in reversed(changes):
                counts.append(restored.count(item["after"]))
                restored = restored.replace(item["after"], item["before"])
            exact = len(changes) == 1 and counts == [1] and restored.encode() == frozen.read_bytes()
            binding.update(comparison="Exact after reversing the documented single ragged-right control-context paragraph", layout_record=str(layout_path), layout_record_sha256=sha(layout_path), reversal_counts=counts)
        own["live_" + frozen.name] = exact
        bindings.append(binding)
    peer = packet.parent / (packet.name + "-peer.json")
    peer_record = json.loads(peer.read_text())
    own["final_peer_pin"] = sha(peer).startswith("4e8aa" if aggregate else "4156f495")
    own["final_peer_PASS"] = peer_record.get("status", peer_record.get("result")) == "PASS"
    total += len(bindings)
    packets.append({
        "feature": feature, "run_id": anchor["run_id"], "status": "PASS" if all(own.values()) else "FAIL", "checks": own,
        "checked_summary_rows": anchor["checked_summary_rows"], "checked_loss_raw_arm_rows": loss_rows, "additional_checks": additional,
        "canonical_root": {"path": str(root), "sha256": sha(root)},
        "final_packet_seals": {"checklist_path": str(checklist), "checklist_sha256": sha(checklist), "peer_path": str(peer), "peer_sha256": sha(peer)},
        "discussion_binding": {"path": str(discussion), "sha256": sha(discussion), "scope": "Current native data and measured/follow-up performance boundary only; source, mathematics and legacy solver claims excluded."},
        "live_output_bindings": bindings,
    })
checks["all30_preferred_outputs"] = total == 30
checks["both_feature_reviews_PASS"] = all(packet["status"] == "PASS" for packet in packets)
result = {
    "kind": "Final saved-value and byte-binding review: corrected-AB5 aggregate and cardinality",
    "status": "PASS" if all(checks.values()) else "FAIL",
    "reviewed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reviewer": "/root/local_environment/decision16_check/cpu_tests_review",
    "preparation_anchor": {"path": str(PREP), "sha256": sha(PREP)}, "checks": checks, "preferred_output_count": total, "packets": packets,
    "saved_control_reference": {"path": str(CONTROL), "sha256": sha(CONTROL)},
}
print(json.dumps(result))
