import unittest

from tools.metrics import band, family, material_change, recommend, sgm_ratio, triage

FLAKY = "unstable"


def arm(name, cls="solved", time=10.0, nodes=100, obj=10.0, bound=10.0, lp=None, pdi=None, acted=None, seconds=None):
    return {f"{name}_class": cls, f"{name}_time": time, f"{name}_nodes": nodes, f"{name}_objective": obj,
            f"{name}_bound": bound, f"{name}_lp_iterations": lp, f"{name}_pdi": pdi, f"{name}_feat_acted": acted,
            f"{name}_feat_seconds": seconds}


def row(instance, base=None, cand=None, ref=10.0, **columns):
    return {"instance": instance, "ref_primal": ref, **arm("base", **(base or {})), **arm("cand", **(cand or {})), **columns}


def limit(bound, **kw):
    return {"cls": "limit", "time": 60.0, "obj": None, "bound": bound, **kw}


def noise(s=0.0, r=0.0, flaky=(), nondeterministic=(), at="60"):
    return {"limits": {at: {"s": s, "r": r, "flaky": list(flaky), "nondeterministic": list(nondeterministic)}}}


GAIN = row("gain", limit(9.0), {"time": 20.0})
SAME = row("same")
QUIET = row("quiet")  # outside A


def run(rows, affected=("gain",), cls="G", **kw):
    kw.setdefault("deterministic", True)
    return recommend([(rows, 60.0)], affected, cls, kw.pop("noise", noise()), **kw)


class ClearCompletionTest(unittest.TestCase):
    def test_a_clear_gain_is_a_benefit(self):
        result = run([GAIN, QUIET])
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], ["gain"])

    def test_a_clear_loss_blocks(self):
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain", "lost"))
        self.assertEqual(result["recommended"], "off")
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], ["lost"])

    def test_a_loss_of_a_finish_after_eleven_twelfths_is_borderline(self):
        borderline = row("edge", {"time": 56.0}, limit(9.0))
        result = run([GAIN, borderline], ("gain", "edge"))
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["affected"]["60"]["borderline_losses"], ["edge"])
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], [])

    def test_exactly_eleven_twelfths_is_clear(self):
        edge = row("edge", {"time": 55.0}, limit(9.0))
        self.assertEqual(run([GAIN, edge], ("gain", "edge"))["affected"]["60"]["clear_losses"]["counted"], ["edge"])

    def test_a_flaky_loss_is_reported_and_does_not_count(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain", FLAKY), noise=noise(flaky=[FLAKY]))
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["affected"]["60"]["clear_losses"]["flaky"], [FLAKY])

    def test_a_flaky_gain_does_not_count_either(self):
        gain = row(FLAKY, limit(9.0), {"time": 20.0})
        result = run([gain, SAME], (FLAKY, "same"), noise=noise(flaky=[FLAKY]))
        self.assertEqual(result["recommended"], "not-merged")
        self.assertEqual(result["affected"]["60"]["clear_gains"]["flaky"], [FLAKY])

    def test_a_clear_loss_counts_even_where_the_feature_did_not_act(self):
        lost = row("lost", {"time": 20.0}, limit(9.0, acted=0))
        result = run([GAIN, lost], ("gain", "lost"))
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], ["lost"])
        self.assertFalse(result["no_harm"])
        self.assertEqual(result["recommended"], "off")

    def test_completions_count_only_where_the_feature_acted_when_that_is_known(self):
        idle = row("idle", limit(9.0), {"time": 20.0, "acted": 0})
        working = row("working", cand={"acted": 1})
        result = run([idle, working], ("idle", "working"))
        self.assertEqual(result["affected"]["60"]["clear_gains"]["inactive"], ["idle"])
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], [])
        self.assertEqual(result["recommended"], "not-merged")

    def test_unknown_activity_counts(self):
        result = run([GAIN])
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], ["gain"])
        self.assertTrue(any("identity is not checked" in n for n in result["notes"]))


class CorrectnessTest(unittest.TestCase):
    def test_a_new_wrong_result_or_error_fails(self):
        for cls in ("wrong", "error"):
            with self.subTest(cls=cls):
                self.assertEqual(run([GAIN, row("x", cand={"cls": cls})])["recommended"], "fail-correctness")

    def test_a_shared_wrong_result_is_not_new_and_is_listed_for_investigation(self):
        result = run([GAIN, row("x", {"cls": "wrong"}, {"cls": "wrong"})])
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["correctness"]["wrong_either"], ["x"])
        self.assertTrue(any("to investigate" in n for n in result["notes"]))

    def test_arms_finishing_with_different_objectives_fail_without_a_reference(self):
        split = row("split", {"cls": "unverified", "obj": 5.0}, {"cls": "unverified", "obj": 6.0}, ref=None)
        result = run([GAIN, split])
        self.assertEqual(result["recommended"], "fail-correctness")
        self.assertEqual(result["correctness"]["disagreements"], ["split"])

    def test_one_arm_claiming_infeasibility_is_a_disagreement(self):
        split = row("split", {"cls": "unverified", "obj": 5.0}, {"cls": "unverified", "obj": None}, ref=None)
        self.assertEqual(run([split])["correctness"]["disagreements"], ["split"])

    def test_objectives_within_the_tolerance_agree(self):
        close = row("close", cand={"obj": 10.0 + 1e-6})
        self.assertEqual(run([GAIN, close])["correctness"]["disagreements"], [])

    def test_a_wrong_result_or_error_counts_when_the_other_arm_is_missing(self):
        for cls, key in (("wrong", "new_wrong"), ("error", "new_errors")):
            with self.subTest(cls=cls):
                half = {"instance": "half", "base_class": "missing", "cand_class": cls, "cand_time": 1.0}
                result = run([GAIN, half])
                self.assertEqual(result["recommended"], "fail-correctness")
                self.assertEqual(result["correctness"][key], ["half"])
                self.assertEqual(result["unpaired"], ["half"])

    def test_a_base_wrong_result_with_the_candidate_missing_is_listed_for_investigation(self):
        half = {"instance": "half", "base_class": "wrong", "base_time": 1.0, "cand_class": "missing"}
        result = run([GAIN, half])
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["correctness"]["wrong_either"], ["half"])

    def test_errors_are_counted_per_arm(self):
        result = run([GAIN, row("x", {"cls": "error"}, {"cls": "error"})])
        self.assertEqual(result["correctness"]["errors"], [1, 1])

    def test_a_failure_outside_a_also_fails(self):
        self.assertEqual(run([GAIN, row("x", cand={"cls": "error"})], ("gain",))["recommended"], "fail-correctness")


class EmptyAndUnknownTest(unittest.TestCase):
    def test_empty_a_of_class_g_needs_no_run(self):
        result = run([QUIET], ())
        self.assertEqual(result["recommended"], "not-merged")
        self.assertTrue(any("no run needed" in n for n in result["notes"]))

    def test_class_g_that_acted_nowhere_on_a_says_fix_the_gate(self):
        idle = row("idle", cand={"acted": 0})
        result = run([idle], ("idle",))
        self.assertEqual(result["recommended"], "not-merged")
        self.assertTrue(any("fix the gate or A" in n for n in result["notes"]))

    def test_unknown_activity_is_not_never_acted(self):
        idle = row("idle", cand={"acted": 0})
        self.assertEqual(run([GAIN, idle], ("gain", "idle"))["recommended"], "on")

    def test_harm_on_an_empty_population_passes_with_a_note_and_benefit_fails(self):
        result = run([row("open", limit(9.0), limit(9.0))], ("open",))
        self.assertTrue(result["no_harm"])
        self.assertFalse(result["benefit"])
        self.assertTrue(any("no finished-by-both A instance" in n for n in result["notes"]))

    def test_unknown_overhead_does_not_block_and_is_noted(self):
        result = run([GAIN, QUIET])
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(any("gate seconds outside A are unknown" in n for n in result["notes"]))

    def test_old_files_without_the_new_columns_are_accepted(self):
        old = {"instance": "gain", "ref_primal": "10", "ref_dual": "10", "base_class": "limit", "base_time": "60",
               "base_objective": "", "base_bound": "9", "base_gap": "1", "base_nodes": "5", "base_status": "time_limit",
               "cand_class": "solved", "cand_time": "20", "cand_objective": "10", "cand_bound": "10", "cand_gap": "",
               "cand_nodes": "5", "cand_status": "optimal"}
        quiet = {**old, "instance": "quiet", "base_class": "solved", "base_objective": "10", "base_bound": "10",
                 "base_time": "20", "cand_nodes": "6"}
        result = recommend([([old, quiet], 60.0)], ["gain"], "G", noise(), True)
        self.assertEqual(result["recommended"], "off")  # identity fails on nodes
        self.assertEqual(result["outside"]["60"]["identity_basis"], "nodes")
        self.assertIsNone(result["affected"]["60"]["pdi_ratio"])
        self.assertIsNone(result["outside"]["60"]["gate_fraction"])

    def test_an_unpaired_instance_is_reported_and_left_out(self):
        half = {"instance": "half", "base_class": "solved", "base_time": 1.0, "cand_class": "missing"}
        result = run([GAIN, half], ("gain", "half"))
        self.assertEqual(result["unpaired"], ["half"])
        self.assertEqual(result["affected"]["60"]["instances"], 1)
        self.assertTrue(any("unpaired" in n for n in result["notes"]))

    def test_an_instance_of_a_without_a_row_is_reported(self):
        result = run([GAIN], ("gain", "absent"))
        self.assertTrue(any("no paired result" in n and "absent" in n for n in result["notes"]))


class IdentityTest(unittest.TestCase):
    def test_class_g_fails_when_nodes_differ_outside_a(self):
        result = run([GAIN, row("leak", cand={"nodes": 101})])
        self.assertEqual(result["recommended"], "off")
        self.assertFalse(result["safe"])
        self.assertEqual(result["outside"]["60"]["identity_differs"], ["leak"])

    def test_class_g_fails_when_lp_iterations_differ_outside_a(self):
        leak = row("leak", {"lp": 5}, {"lp": 6})
        self.assertEqual(run([GAIN, leak])["recommended"], "off")

    def test_an_instance_nondeterministic_in_the_self_comparison_is_exempt(self):
        result = run([GAIN, row("wobbly", cand={"nodes": 101})], noise=noise(nondeterministic=["wobbly"]))
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["outside"]["60"]["identity_exempt"], ["wobbly"])

    def test_a_solver_that_is_not_deterministic_has_no_identity_check(self):
        other = row("other", {"time": 10.0}, {"time": 10.0, "nodes": 101})
        self.assertEqual(run([GAIN, other], deterministic=False)["recommended"], "on")

    def test_a_clear_loss_outside_a_fails_safe_for_every_class_and_solver(self):
        lost = row("lost", {"time": 20.0}, limit(9.0))
        for cls, deterministic in (("G", True), ("G", False), ("C", True), ("C", False)):
            with self.subTest(cls=cls, deterministic=deterministic):
                result = run([GAIN, lost], ("gain",), cls, deterministic=deterministic)
                self.assertFalse(result["safe"])
                self.assertEqual(result["recommended"], "off")
                self.assertTrue(any("clear loss outside A" in r for r in result["reasons"]))

    def test_a_flaky_clear_loss_outside_a_does_not_fail(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        self.assertTrue(run([GAIN, lost], ("gain",), noise=noise(flaky=[FLAKY]))["safe"])

    def test_identity_also_covers_a_rows_where_the_feature_did_not_act(self):
        idle = row("idle", cand={"nodes": 101, "acted": 0})
        result = run([GAIN, idle, QUIET], ("gain", "idle"))
        self.assertFalse(result["safe"])
        self.assertEqual(result["outside"]["60"]["identity_differs"], ["idle"])

    def test_identity_on_idle_a_rows_runs_with_nothing_outside_a(self):
        idle = row("idle", cand={"nodes": 101, "acted": 0})
        self.assertFalse(run([GAIN, idle], ("gain", "idle"))["safe"])

    def test_a_rows_where_the_feature_acted_may_differ(self):
        working = row("working", cand={"nodes": 50, "acted": 1})
        self.assertEqual(run([GAIN, working, QUIET], ("gain", "working"))["outside"]["60"]["identity_differs"], [])

    def test_a_named_feature_that_matched_no_solve_fails_class_g(self):
        result = run([GAIN, QUIET], feature="wrong-name")
        self.assertFalse(result["safe"])
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(any("wrong-name" in r for r in result["reasons"]))

    def test_a_named_feature_that_matched_a_solve_passes(self):
        seen = row("quiet", {"seconds": 0.0}, {"seconds": 0.0})
        self.assertEqual(run([GAIN, seen], feature="gate")["recommended"], "on")

    def test_an_unmatched_feature_is_a_note_for_other_classes(self):
        result = run([GAIN, QUIET], cls="C", feature="wrong-name")
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(any("wrong-name" in n for n in result["notes"]))


class CostTest(unittest.TestCase):
    @staticmethod
    def outside(seconds=None, time=1000.0, base_time=None):
        return row("other", {"time": time if base_time is None else base_time}, {"time": time, "seconds": seconds})

    def test_a_cheap_gate_is_small(self):
        result = run([GAIN, self.outside(0.5)])  # 0.05% of solve time, within 5% of the instance
        self.assertTrue(result["cost"]["small"])
        self.assertEqual(result["recommended"], "on")
        self.assertFalse(any("on with cost" in n for n in result["notes"]))

    def test_the_instance_limit_is_the_larger_of_a_share_and_a_tenth_of_a_second(self):
        fill = row("fill", {"time": 1000.0}, {"time": 1000.0, "seconds": 0.0})
        def small(seconds, time):
            return run([GAIN, fill, self.outside(seconds, time)])["cost"]["small"]
        self.assertTrue(small(0.1, 0.5))  # 0.1 s on a short solve
        self.assertFalse(small(0.11, 0.5))
        self.assertTrue(small(0.9, 20.0))  # 5% of 20 s
        self.assertFalse(small(1.1, 20.0))

    def test_above_the_small_limits_on_needs_a_full_ratio_below_one_and_a_small_slowdown(self):
        costly = self.outside(2.0)  # 0.2% of solve time
        result = run([GAIN, costly])
        self.assertFalse(result["cost"]["small"])
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(any(n.startswith("on with cost: ") for n in result["notes"]))
        self.assertIn("clear gains, but the cost is above the small limits -> step 1", result["next_action"])
        # The same gate where the gain does not outweigh it over all of full.
        speed = row("gain", {"time": 21.0}, {"time": 20.0})
        fill = [row(f"o{i}", {"time": 10.0}, {"time": 10.6}) for i in range(5)]
        result = run([speed, costly] + fill)
        self.assertGreater(result["cost"]["full_ratio"], 1)
        self.assertEqual(result["recommended"], "off")

    def test_an_outside_slowdown_above_the_limit_disqualifies_a_costly_feature(self):
        rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": 11.0, "seconds": 0.5}) for i in range(100)]
        result = run(rows, ("gain",), "C")
        self.assertTrue(result["safe"])
        self.assertGreater(result["cost"]["outside_slowdown"], 1.05)
        self.assertEqual(result["recommended"], "off")

    def test_unknown_gate_seconds_are_judged_by_the_outside_slowdown(self):
        self.assertEqual(run([GAIN, self.outside()])["recommended"], "on")
        slow = [row(f"o{i}", {"time": 10.0}, {"time": 11.0}) for i in range(20)]
        self.assertEqual(run([GAIN] + slow, ("gain",), "C")["recommended"], "off")

    def test_detection_time_is_not_a_safety_failure(self):
        self.assertTrue(run([GAIN, self.outside(50.0)])["safe"])

    def test_unfinished_instances_count_at_the_limit_in_the_slowdown(self):
        rows = [GAIN, row("out", limit(9.0), limit(9.0, time=75.0))]
        self.assertEqual(run(rows)["outside"]["60"]["sgm_all"], 1.0)

    def test_cost_comes_from_the_full_run_and_not_a_shorter_list_at_600_s(self):
        at_60 = [GAIN, QUIET]
        at_600 = [row("gain", limit(9.0, time=600.0), {"time": 20.0})]
        result = recommend([(at_60, 60.0), (at_600, 600.0)], ["gain"], "G", None, True)
        self.assertEqual(result["cost"]["limit"], 60.0)


class RecommendationTest(unittest.TestCase):
    def test_no_benefit_is_not_merged_and_inside_noise_too(self):
        self.assertEqual(run([SAME], ("same",))["recommended"], "not-merged")
        inside = [row("a", {"time": 99.0}, {"time": 98.5})]  # ratio 0.995 is inside the band
        self.assertEqual(run(inside, ("a",))["recommended"], "not-merged")

    def test_a_safety_failure_without_a_benefit_stays_not_merged_with_no_flag(self):
        result = run([SAME, row("leak", cand={"nodes": 101})], ("same",))
        self.assertFalse(result["safe"])
        self.assertEqual(result["recommended"], "not-merged")
        self.assertEqual(result["flags"], [])

    def test_a_safety_failure_with_a_benefit_is_off_and_flagged(self):
        result = run([GAIN, row("leak", cand={"nodes": 101})])
        self.assertEqual(result["recommended"], "off")
        self.assertIn("leak", result["flags"][0])
        self.assertIn("must be investigated", result["flags"][0])

    def test_a_cost_or_harm_with_a_safe_benefit_is_off_with_no_flag(self):
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain", "lost"))
        self.assertEqual((result["recommended"], result["flags"]), ("off", []))


class NextActionTest(unittest.TestCase):
    def test_a_plain_result_says_decide_now(self):
        result = run([GAIN, QUIET])
        self.assertEqual(result["next_action"], "decide now")
        self.assertFalse(result["close_call"])

    def test_a_speed_ratio_just_above_its_limit_is_a_close_call(self):
        rows = [row(f"a{i}", {"time": 99.0}, {"time": 97.0}) for i in range(2)]  # ratio 0.98, band 0.03
        result = run(rows, ("a0", "a1"), noise=noise(s=0.02))
        self.assertEqual(result["recommended"], "not-merged")
        self.assertTrue(result["close_call"])
        self.assertIn("-> step 2", result["next_action"])

    def test_identical_times_are_not_a_close_call(self):
        self.assertFalse(run([SAME], ("same",))["close_call"])

    def test_a_better_count_exactly_at_its_limit_is_a_close_call(self):
        rows = [row(f"b{i}", limit(80.0), limit(90.0), ref=100.0) for i in range(3)]
        names = [r["instance"] for r in rows]
        result = run(rows, names)
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(result["close_call"])
        rows.append(row("b3", limit(80.0), limit(90.0), ref=100.0))
        self.assertEqual(run(rows, names + ["b3"])["next_action"], "decide now")

    def test_an_outside_slowdown_near_the_limit_points_to_step_3(self):
        for cand, close in ((10.5, True), (10.7, False)):  # 1.045 and 1.064, with unknown gate seconds
            with self.subTest(cand=cand):
                rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": cand}) for i in range(5)]
                result = run(rows, ("gain",), "C")
                self.assertEqual("-> step 3" in result["next_action"], close)

    def test_a_large_outside_slowdown_is_unexplained_when_the_gate_is_cheap(self):
        rows = [GAIN] + [row(f"o{i}", {"time": 1000.0}, {"time": 1500.0, "seconds": 0.0}) for i in range(5)]
        result = run(rows, ("gain",), "C")
        self.assertEqual(result["recommended"], "on")
        self.assertIn("-> step 3", result["next_action"])
        self.assertTrue(result["close_call"])

    def test_a_cost_near_a_small_limit_points_to_step_1(self):
        for seconds, close in ((1.2, True), (2.0, False)):  # 0.12% and 0.2% of solve time
            with self.subTest(seconds=seconds):
                outside = row("other", {"time": 1000.0}, {"time": 1000.0, "seconds": seconds})
                self.assertEqual("gate cost at" in run([GAIN, outside])["next_action"], close)

    def test_a_better_instance_where_it_acted_when_the_recommendation_is_not_on(self):
        moved = row("moved", limit(80.0), limit(90.0, acted=1), ref=100.0)
        working = row("working", cand={"acted": 1})
        action = run([moved, working], ("moved", "working"))["next_action"]
        self.assertIn("materially better where it acted at 60 s: moved -> step 2", action)
        idle = row("idle", limit(80.0), limit(90.0, acted=0), ref=100.0)
        self.assertEqual(run([idle, working], ("idle", "working"))["next_action"], "decide now")
        self.assertNotIn("materially better", run([GAIN, moved], ("gain", "moved"))["next_action"])  # already on

    def test_a_low_node_ratio_with_no_time_benefit(self):
        rows = [row("a", {"time": 0.5, "nodes": 100}, {"time": 0.4, "nodes": 10})]
        self.assertIn("node or LP-iteration ratio", run(rows, ("a",))["next_action"])
        with_gain = rows + [GAIN]
        self.assertEqual(run(with_gain, ("a", "gain"))["next_action"], "decide now")

    def test_a_late_finish_on_a_when_the_recommendation_is_not_on(self):
        late = row("late", limit(80.0, time=60.0), {"time": 58.0})
        result = run([late, SAME], ("late", "same"))
        self.assertEqual(result["recommended"], "not-merged")
        self.assertIn("finished after 11/12 of the limit at 60 s: late -> step 2", result["next_action"])

    def test_a_loss_that_could_be_noise_points_to_a_new_seed_in_scip_and_600_s_otherwise(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        result = run([GAIN, near], ("gain", "near"))
        self.assertEqual(result["recommended"], "off")
        self.assertIn("losses on A that could be noise at 60 s: near -> step 4", result["next_action"])
        result = run([GAIN, near], ("gain", "near"), deterministic=False)
        self.assertIn("near -> step 2", result["next_action"])
        result = run([GAIN, near], ("gain",), deterministic=False)
        self.assertIn("near -> step 3", result["next_action"])
        early = row("early", {"time": 20.0}, limit(9.0))
        self.assertEqual(run([GAIN, early], ("gain", "early"))["next_action"], "decide now")

    def test_no_loss_trigger_without_a_benefit(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        self.assertEqual(run([SAME, near], ("same",))["next_action"], "decide now")

    def test_a_600_s_run_on_a_ends_the_question_with_a_reconsider_note(self):
        moved = lambda t: row("moved", limit(80.0, time=t), limit(90.0, acted=1, time=t), ref=100.0)  # noqa: E731
        working = row("working", cand={"acted": 1})
        result = recommend([([moved(60.0), working], 60.0), ([moved(600.0)], 600.0)], ["moved", "working"], "G", None, True)
        self.assertEqual(result["next_action"], "decide with reconsider note")

    def test_a_600_s_run_on_a_does_not_answer_a_question_about_outside_a(self):
        rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": 10.5}) for i in range(5)]
        at_600 = [row("gain", limit(9.0, time=600.0), {"time": 20.0})]
        result = recommend([(rows, 60.0), (at_600, 600.0)], ["gain"], "C", None, True)
        self.assertIn("-> step 3", result["next_action"])

    def test_steps_are_listed_in_order_with_their_reasons(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        outside = [row(f"o{i}", {"time": 10.0}, {"time": 10.5}) for i in range(5)]
        action = run([GAIN, near] + outside, ("gain",), "C", deterministic=False)["next_action"]
        self.assertTrue(action.startswith("investigate: "))
        self.assertIn("near -> step 3", action)
        self.assertEqual(action.count("-> step 3"), 1)


class FamilyTest(unittest.TestCase):
    def test_the_family_ends_at_the_first_digit_underscore_or_dash(self):
        self.assertEqual(family("graphpart_clique-30"), "graphpart")
        self.assertEqual(family("autocorr_bern35-35fix"), "autocorr")
        self.assertEqual(family("tln12"), "tln")
        self.assertEqual(family("cvxnonsep-x"), "cvxnonsep")
        self.assertEqual(family("alan"), "alan")
        self.assertEqual(family("4stufen"), "4stufen")

    def test_gains_are_counted_by_family_with_at_least_the_seconds_saved(self):
        rows = [row("tln2", limit(9.0), {"time": 20.0}), row("tln4", limit(9.0), {"time": 50.0}), row("nvs01", limit(9.0), {"time": 10.0})]
        m = run(rows, ("tln2", "tln4", "nvs01"))["affected"]["60"]
        self.assertEqual(m["gains_by_family"], {"nvs": 1, "tln": 2})
        self.assertEqual(m["gains_min_seconds"], 40.0 + 10.0 + 50.0)


class BandTest(unittest.TestCase):
    def test_band_shrinks_with_the_subset_down_to_the_floor(self):
        self.assertEqual(band(0.1, 4), 0.1)
        self.assertEqual(band(0.001, 4), 0.01)
        self.assertEqual(band(None, 4), 0.01)
        self.assertEqual(band(0.1, 0), 0.01)

    def test_speed_needs_the_ratio_below_one_minus_the_band(self):
        rows = [row("a", {"time": 99.0}, {"time": 89.0}), row("b", {"time": 99.0}, {"time": 89.0})]
        self.assertAlmostEqual(sgm_ratio([(99.0, 89.0)], 1.0), 0.9)
        self.assertEqual(run(rows, ("a", "b"), noise=noise(s=0.02))["recommended"], "on")
        # With s = 0.1 and two instances the band is 0.141: the ratio 0.9 is inside it.
        self.assertEqual(run(rows, ("a", "b"), noise=noise(s=0.1))["recommended"], "not-merged")

    def test_speed_has_no_limit_besides_the_band_and_needs_seconds_saved(self):
        small_gain = [row("a", {"time": 99.0}, {"time": 96.0})]  # ratio 0.97, 3 s saved
        self.assertEqual(run(small_gain, ("a",))["benefit_routes"], ["speed"])
        tiny = [row("a", {"time": 0.5}, {"time": 0.1})]  # ratio 0.73, 0.4 s saved
        self.assertEqual(run(tiny, ("a",))["recommended"], "not-merged")

    def test_the_600_s_limit_needs_ten_seconds_saved(self):
        def routes(saved):
            rows = [row("a", {"time": 100.0}, {"time": 100.0 - saved})]
            return recommend([(rows, 600.0)], ["a"], "G", None, True)["benefit_routes"]
        self.assertEqual(routes(10.0), ["speed"])
        self.assertEqual(routes(9.0), [])

    def test_a_slower_a_beyond_the_band_is_harm(self):
        rows = [GAIN, row("a", {"time": 10.0}, {"time": 12.0})]
        result = run(rows, ("gain", "a"))
        self.assertFalse(result["no_harm"])
        self.assertEqual(result["recommended"], "off")


class SlowdownTest(unittest.TestCase):
    def slowed(self, base, cand, time_limit):
        rows = [GAIN, row("slow", {"time": base}, {"time": cand})]
        result = recommend([(rows, time_limit)], ["gain", "slow"], "G", None, True)
        return result["affected"][f"{time_limit:g}"]["slowdowns"]

    def test_the_cost_threshold_is_a_twelfth_of_the_limit(self):
        self.assertEqual(self.slowed(1.0, 7.0, 60.0), ["slow"])
        self.assertEqual(self.slowed(1.0, 5.5, 60.0), [])
        self.assertEqual(self.slowed(30.0, 70.0, 600.0), [])  # 40 s
        self.assertEqual(self.slowed(30.0, 90.0, 600.0), ["slow"])  # 60 s

    def test_it_must_also_exceed_twice_the_time(self):
        self.assertEqual(self.slowed(40.0, 50.0, 60.0), [])


class MaterialChangeTest(unittest.TestCase):
    @staticmethod
    def change(base, cand, ref=100.0, **kw):
        return material_change(row("x", limit(base), limit(cand), ref=ref, **kw))

    def test_by_the_dual_gap_to_the_reference(self):
        self.assertEqual(self.change(80.0, 90.0), 1)  # gap 0.2 to 0.1
        self.assertEqual(self.change(90.0, 80.0), -1)
        self.assertEqual(self.change(80.0, 81.0), 0)  # 0.01 is below 10% of the base gap
        self.assertEqual(self.change(99.0, 99.2), 0)  # 0.002 is below the absolute 0.005

    def test_a_maximization_problem_reads_the_same(self):
        self.assertEqual(self.change(120.0, 110.0), 1)
        self.assertEqual(self.change(110.0, 120.0), -1)

    def test_a_zero_reference_uses_the_absolute_bound_change(self):
        self.assertEqual(self.change(-1.0, -0.5, ref=0.0), 1)
        self.assertEqual(self.change(-0.5, -1.0, ref=0.0), -1)
        self.assertEqual(self.change(-1.0, -0.996, ref=0.0), 0)

    def test_a_sign_change_uses_the_absolute_bound_change(self):
        self.assertEqual(self.change(-50.0, -30.0), 1)  # both gaps are 1
        self.assertEqual(self.change(-1.0, 1.0), 1)
        self.assertEqual(self.change(-50.0, -49.8), 0)  # below 0.005 * 100

    def test_no_reference_uses_the_bound_change_and_never_the_final_gap(self):
        # The final gap changes a lot through the incumbent alone; the bound does not move.
        moved = row("x", limit(5.0, obj=100.0), limit(5.0, obj=6.0), ref=None)
        self.assertEqual(material_change(moved), 0)
        self.assertEqual(material_change(row("x", limit(5.0), limit(6.0), ref=None, objsense="min")), 1)
        self.assertEqual(material_change(row("x", limit(5.0), limit(6.0), ref=None, objsense="max")), -1)
        self.assertEqual(material_change(row("x", limit(5.0), limit(5.01), ref=None, objsense="min")), 0)

    def test_without_a_reference_an_incumbent_gives_the_direction_in_old_files(self):
        self.assertEqual(material_change(row("x", limit(5.0, obj=9.0), limit(6.0), ref=None)), 1)
        self.assertEqual(material_change(row("x", limit(5.0), limit(6.0, obj=1.0), ref=None)), -1)
        self.assertEqual(material_change(row("x", limit(5.0), limit(6.0), ref=None)), 0)  # unknown sense

    def test_gaining_or_losing_a_bound(self):
        self.assertEqual(self.change(None, 5.0, ref=None), 1)
        self.assertEqual(self.change(5.0, None, ref=None), -1)
        self.assertEqual(self.change(None, None), 0)


class ProgressTest(unittest.TestCase):
    def rows(self, better, worse=0, pdi=None):
        def pair(cand_bound):
            return dict(base=limit(80.0, pdi=None if pdi is None else 10.0),
                        cand=limit(cand_bound, pdi=None if pdi is None else (10.0 + 1) * pdi - 1), ref=100.0)
        return ([row(f"b{i}", **pair(90.0)) for i in range(better)]
                + [row(f"w{i}", **pair(70.0)) for i in range(worse)])

    def decide(self, rows, **kw):
        return run(rows, [r["instance"] for r in rows], **kw)

    def test_without_an_integral_the_material_counts_decide(self):
        result = self.decide(self.rows(3))
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(any("material counts only" in n for n in result["notes"]))

    def test_a_better_count_within_noise_gives_no_benefit(self):
        rows = self.rows(3) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(17)]
        result = self.decide(rows, noise=noise(r=0.2))  # ceil(0.2 * 20) = 4
        self.assertEqual(result["recommended"], "not-merged")
        self.assertEqual(result["benefit_routes"], [])
        self.assertTrue(any("within noise" in n for n in result["notes"]))

    def test_two_better_are_not_enough(self):
        self.assertEqual(self.decide(self.rows(2))["recommended"], "not-merged")

    def test_with_a_known_integral_the_ratio_must_reach_the_goal(self):
        self.assertEqual(self.decide(self.rows(3, pdi=0.94))["recommended"], "on")
        self.assertEqual(self.decide(self.rows(3, pdi=0.97))["recommended"], "not-merged")

    def test_an_integral_above_the_band_blocks_every_route(self):
        rows = [GAIN] + self.rows(1, pdi=1.5)
        result = run(rows, [r["instance"] for r in rows])
        self.assertEqual(result["recommended"], "not-merged")
        self.assertFalse(result["benefit"])

    def test_worse_above_a_third_of_better_is_hidden_harm(self):
        self.assertEqual(self.decide(self.rows(3, 1))["recommended"], "on")
        self.assertEqual(self.decide(self.rows(3, 2))["recommended"], "not-merged")

    def test_noise_can_allow_more_worse_on_the_progress_route(self):
        rows = self.rows(3, 2) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(15)]
        self.assertEqual(self.decide(rows, noise=noise(r=0.1))["recommended"], "on")  # ceil(0.1 * 20) = 2

    def test_worse_counts_allowed_by_noise_do_not_block_other_routes(self):
        rows = [GAIN] + self.rows(0, 1) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(9)]
        names = [r["instance"] for r in rows]
        self.assertEqual(run(rows, names, noise=noise(r=0.0))["recommended"], "not-merged")
        result = run(rows, names, noise=noise(r=0.05))  # ceil(0.05 * 10) = 1
        self.assertEqual(result["affected"]["60"]["worse_allowance"], 1)
        self.assertEqual(result["recommended"], "on")


class ClassPopulationTest(unittest.TestCase):
    def test_class_b_judges_all_instances_as_a_even_with_a_list(self):
        rows = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(3)] + [SAME]
        result = run(rows, ("g0",), "B")
        self.assertEqual(result["affected"]["60"]["instances"], 4)
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(any("no instances outside A" in n for n in result["notes"]))

    def test_class_b_needs_net_gains_of_three(self):
        rows = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(3)]
        self.assertEqual(run(rows, (), "B")["recommended"], "on")
        self.assertEqual(run(rows[:2], (), "B")["recommended"], "not-merged")
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run(rows + [lost], (), "B")  # one loss is a third of three gains, but the net gain is two
        self.assertTrue(result["no_harm"])
        self.assertEqual(result["recommended"], "not-merged")

    def test_class_b_tolerates_losses_up_to_a_third_of_gains(self):
        gains = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(6)]
        losses = [row(f"l{i}", {"time": 20.0}, limit(9.0)) for i in range(3)]
        self.assertTrue(run(gains + losses[:2], (), "B")["no_harm"])
        self.assertFalse(run(gains + losses, (), "B")["no_harm"])

    def test_class_b_is_judged_by_speed_too(self):
        rows = [row(f"s{i}", {"time": 99.0}, {"time": 89.0}) for i in range(5)]
        self.assertEqual(run(rows, (), "B")["recommended"], "on")

    def test_a_slowdown_is_a_close_call_and_does_not_block(self):
        rows = [row(f"s{i}", {"time": 99.0}, {"time": 89.0}) for i in range(30)]
        rows.append(row("slow", {"time": 1.0}, {"time": 7.0}))
        result = run(rows, (), "B")
        self.assertEqual(result["affected"]["60"]["slowdowns"], ["slow"])
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(result["close_call"])
        self.assertIn("-> step 4", result["next_action"])

    def test_the_progress_route_is_open_to_class_b(self):
        rows = [row(f"b{i}", limit(80.0), limit(90.0), ref=100.0) for i in range(3)]
        self.assertEqual(run(rows, (), "B")["recommended"], "on")

    def test_class_c_outside_a_needs_identity_and_no_clear_loss(self):
        self.assertFalse(run([GAIN, row("other", cand={"nodes": 101})], ("gain",), "C")["safe"])
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain",), "C")
        self.assertFalse(result["safe"])
        self.assertEqual(result["outside"]["60"]["clear_losses"], ["lost"])

    def test_class_b_with_no_affected_list_runs_on_all(self):
        self.assertEqual(run([GAIN, GAIN | {"instance": "g2"}, GAIN | {"instance": "g3"}], (), "B")["recommended"], "on")


class PerLimitTest(unittest.TestCase):
    def test_an_a_instance_is_judged_at_the_longest_limit_it_ran(self):
        at_60 = [row("a", limit(80.0, time=60.0), limit(80.0, time=60.0), ref=100.0), QUIET, row("b", cand={"time": 10.0})]
        at_600 = [row("a", {"time": 500.0, "obj": 100.0, "bound": 100.0}, {"time": 300.0, "obj": 100.0, "bound": 100.0}, ref=100.0)]
        result = recommend([(at_60, 60.0), (at_600, 600.0)], ["a", "b"], "G", None, True)
        self.assertEqual(result["affected"]["600"]["instances"], 1)
        self.assertEqual(result["affected"]["60"]["instances"], 1)  # b ran at 60 s only
        self.assertEqual(result["affected"]["600"]["shift"], 10.0)
        self.assertEqual(result["affected"]["60"]["shift"], 1.0)
        self.assertEqual(result["recommended"], "on")

    def test_correctness_and_outside_a_come_from_the_short_run(self):
        broken = row("q", cand={"cls": "wrong"})
        at_600 = [row("gain", limit(9.0, time=600.0), {"time": 20.0})]
        self.assertEqual(recommend([([GAIN, broken], 60.0), (at_600, 600.0)], ["gain"], "G", None, True)["recommended"],
                         "fail-correctness")
        leak = row("q", cand={"nodes": 101})
        self.assertFalse(recommend([([GAIN, leak], 60.0), (at_600, 600.0)], ["gain"], "G", None, True)["safe"])

    def test_noise_values_are_used_only_at_their_limit(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        result = recommend([([GAIN, lost], 60.0)], ["gain", FLAKY], "G", noise(flaky=[FLAKY], at="600"), True)
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], [FLAKY])
        self.assertTrue(any("no noise data at 60 s" in n for n in result["notes"]))


class TriageTest(unittest.TestCase):
    def promising(self, name, acted=1):
        return row(name, limit(80.0), limit(90.0, acted=acted), ref=100.0)

    def test_classes(self):
        rows = [row("done"), self.promising("up"), row("flat", limit(80.0), limit(80.0, acted=1), ref=100.0),
                row("down", limit(90.0), limit(80.0, acted=1), ref=100.0),
                row("idle", limit(80.0), limit(90.0, acted=0), ref=100.0), self.promising("unknown", acted=None),
                row("gained", limit(80.0), {"time": 20.0}), row("late", {"time": 58.0}, {"time": 20.0}),
                row("late_gain", limit(80.0), {"time": 58.0})]
        self.assertEqual(triage(rows, 60.0)["classes"], {
            "done": "final", "up": "promising", "flat": "no-movement", "down": "no-movement", "idle": "never-acted",
            "unknown": "promising", "gained": "final", "late": "promising", "late_gain": "promising"})

    def test_the_reference_reach_lists_instances_it_solves_where_the_feature_acted(self):
        acted = row("reach", limit(80.0), limit(80.0, acted=1), ref=100.0)
        idle = row("idle", limit(80.0), limit(80.0, acted=0), ref=100.0)
        reference = [row(name, {"time": 300.0}, {"time": 300.0}) for name in ("reach", "idle")]
        self.assertEqual(triage([acted, idle], 60.0, reference)["reference_reach"], ["reach"])

    def test_triage_is_reported_only_for_runs_up_to_60_s(self):
        at_600 = [row("a", cand={"time": 5.0})]
        self.assertEqual(recommend([(at_600, 600.0)], ["a"], "G", None, True)["triage"], {})


if __name__ == "__main__":
    unittest.main()
