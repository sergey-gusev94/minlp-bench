import unittest

from tools.decide import format_result
from tools.metrics import (band, fairness_controls, fairness_numbers, family, identical_search, material_change, names_of,
                           noise_at, recommend, sgm_ratio, triage)

FLAKY = "unstable"


def arm(name, cls="solved", time=10.0, nodes=100, obj=10.0, bound=10.0, lp=None, pdi=None, acted=None, seconds=None):
    return {f"{name}_class": cls, f"{name}_time": time, f"{name}_nodes": nodes, f"{name}_objective": obj,
            f"{name}_bound": bound, f"{name}_lp_iterations": lp, f"{name}_pdi": pdi, f"{name}_feat_acted": acted,
            f"{name}_feat_seconds": seconds}


def row(instance, base=None, cand=None, ref=10.0, **columns):
    return {"instance": instance, "ref_primal": ref, **arm("base", **(base or {})), **arm("cand", **(cand or {})), **columns}


def limit(bound, **kw):
    return {"cls": "limit", "time": 60.0, "obj": None, "bound": bound, **kw}


def noise(s=0.0, r=0.0, flaky=(), nondeterministic=(), at="60", known_wrong=()):
    return {"limits": {at: {"s": s, "r": r, "flaky": list(flaky), "nondeterministic": list(nondeterministic),
                            "known_wrong": list(known_wrong)}}}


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

    def test_a_base_error_is_no_gain(self):
        fixed = row("fixed", {"cls": "error"}, {"time": 20.0})
        m = run([fixed, GAIN], ("fixed", "gain"))["affected"]["60"]
        self.assertEqual(m["clear_gains"]["counted"], ["gain"])
        self.assertEqual(run([fixed, SAME], ("fixed", "same"))["recommended"], "not-merged")
        late = row("fixed", {"cls": "error"}, {"time": 58.0})
        self.assertEqual(run([late], ("fixed",))["affected"]["60"]["unproven_gains"], [])
        outside = run([GAIN, fixed], ("gain",))["outside"]["60"]
        self.assertEqual(outside["clear_gains"], [])

    def test_a_gain_needs_twice_the_speed_with_a_base_at_the_limit_counted_at_the_limit(self):
        for cand, counted in ((29.5, True), (30.5, False)):  # (29.5 + 1) / (60 + 1) = 0.5
            with self.subTest(cand=cand):
                m = run([row("g", limit(9.0), {"time": cand})], ("g",))["affected"]["60"]
                self.assertEqual(m["clear_gains"]["counted"], ["g"] if counted else [])
                self.assertEqual(m["unproven_gains"], [] if counted else ["g"])

    def test_a_base_that_stopped_early_at_a_limit_counts_at_the_limit(self):
        # Discopt's sub-budgets stop some solves early with a limit status; the base still did not finish.
        early = row("early", limit(9.0, time=8.0), {"time": 9.0})
        self.assertEqual(run([early], ("early",))["affected"]["60"]["clear_gains"]["counted"], ["early"])

    def test_a_gain_where_both_finish_needs_twice_the_speed_and_five_seconds(self):
        cases = ((50.0, 5.0, True), (50.0, 30.0, False), (6.0, 0.5, True), (4.0, 0.1, False))
        for base, cand, counted in cases:
            with self.subTest(base=base, cand=cand):
                m = run([row("g", {"time": base}, {"time": cand})], ("g",))["affected"]["60"]
                self.assertEqual(m["clear_gains"]["counted"], ["g"] if counted else [])

    def test_the_rule_is_the_same_at_every_limit(self):
        for time_limit in (60.0, 600.0):
            with self.subTest(time_limit=time_limit):
                rows = [row("g", {"time": 30.0}, {"time": 3.0}), row("s", {"time": 10.0}, {"time": 30.0})]
                result = recommend([(rows, time_limit)], ["g", "s"], "G", noise(at=f"{time_limit:g}"), True)
                m = result["affected"][f"{time_limit:g}"]
                self.assertEqual(m["clear_gains"]["counted"], ["g"])
                self.assertEqual(m["clear_losses"]["counted"], ["s"])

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
        self.assertTrue(any("gate seconds outside A are known on 0 of 1" in n for n in result["notes"]))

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

    def test_a_share_of_five_percent_of_the_candidate_time(self):
        fill = row("fill", {"time": 100000.0}, {"time": 100000.0, "seconds": 0.0})  # keeps the total share far below 0.1%
        def small(seconds, cand, base=None):
            return run([GAIN, fill, self.outside(seconds, cand, base)])["cost"]["small"]
        self.assertTrue(small(1.0, 20.0))
        self.assertFalse(small(1.02, 20.0))
        self.assertFalse(small(2.0, 20.0, base=100.0))  # 5% of the base time would allow it
        self.assertTrue(small(2.0, 100.0, base=20.0))

    def test_the_total_share_of_a_tenth_of_a_percent(self):
        fill = row("fill", {"time": 1000.0}, {"time": 1000.0, "seconds": 0.0})
        self.assertTrue(run([GAIN, fill, self.outside(0.9, 40.0)])["cost"]["small"])  # 0.087%
        self.assertFalse(run([GAIN, fill, self.outside(1.1, 40.0)])["cost"]["small"])  # 0.106%, within 5% of the instance

    def test_unknown_gate_seconds_pass_up_to_a_slowdown_of_1_05(self):
        def recommended(cand):
            rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": cand}) for i in range(5)]
            return run(rows, ("gain",), "C")["recommended"]
        self.assertEqual(recommended(10.54), "on")  # 1.049
        self.assertEqual(recommended(10.56), "off")  # 1.051

    def test_a_costly_gate_passes_up_to_a_slowdown_of_1_05(self):
        def recommended(cand):
            rows = [row(f"g{i}", limit(9.0), {"time": 1.0}) for i in range(5)]
            rows += [row(f"o{i}", {"time": 10.0}, {"time": cand, "seconds": 1.0}) for i in range(5)]
            return run(rows, [f"g{i}" for i in range(5)], "C")["recommended"]
        self.assertEqual(recommended(10.54), "on")
        self.assertEqual(recommended(10.56), "off")

    def test_a_small_gate_cost_does_not_skip_the_slowdown_check(self):
        def result(cand):
            rows = [GAIN] + [row(f"o{i}", {"time": 1000.0}, {"time": 1000.0 * cand, "seconds": 0.0}) for i in range(5)]
            return run(rows, ("gain",), "C")
        close = result(1.055)
        self.assertTrue(close["cost"]["small"])
        self.assertEqual(close["recommended"], "on")
        self.assertTrue(close["close_call"])
        above = result(1.065)
        self.assertTrue(above["cost"]["small"])
        self.assertEqual(above["recommended"], "off")
        self.assertTrue(above["close_call"])
        self.assertIn("-> step 3", above["next_action"])

    def test_gate_seconds_may_be_missing_on_a_small_allowance(self):
        def cost(rows_total, missing):
            rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": 10.0, "seconds": None if i < missing else 0.0})
                             for i in range(rows_total)]
            return run(rows)["cost"]
        self.assertTrue(cost(100, 15)["small"])
        self.assertIsNone(cost(100, 16)["small"])
        self.assertEqual((cost(100, 16)["gate_rows"], cost(100, 16)["outside_rows"]), (84, 100))
        self.assertTrue(cost(1000, 20)["small"])  # 2% is larger than 15
        self.assertIsNone(cost(1000, 21)["small"])

    def test_partial_gate_data_fall_back_to_the_unknown_cost_rule(self):
        rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": 11.0, "seconds": 0.0 if i == 0 else None}) for i in range(30)]
        result = run(rows, ("gain",), "C")
        self.assertIsNone(result["cost"]["small"])
        self.assertIsNone(result["cost"]["use"])
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(any("known on 1 of 30" in n for n in result["notes"]))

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
        self.assertEqual(result["next_action"], "investigate: Safe failed, identity at 60 s: leak")

    def test_a_clear_winner_with_hidden_harm_is_off_and_a_close_call(self):
        gains = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(20)]
        worse = [row(f"w{i}", limit(90.0), limit(70.0), ref=100.0) for i in range(3)]
        result = run(gains + worse, [r["instance"] for r in gains + worse])
        self.assertTrue(result["benefit"])
        self.assertTrue(result["hidden_harm"])
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(result["close_call"])
        self.assertIn("hidden harm rules out on: w0, w1, w2 -> step 2", result["next_action"])

    def test_a_cost_that_rules_out_on_is_off_and_a_close_call(self):
        rows = [row("gain", {"time": 21.0}, {"time": 20.0}), row("costly", {"time": 1000.0}, {"time": 1000.0, "seconds": 2.0})]
        rows += [row(f"o{i}", {"time": 10.0}, {"time": 10.3, "seconds": 0.0}) for i in range(5)]
        result = run(rows, ("gain",), "C")
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(result["close_call"])
        self.assertIn("cost above the small limits rules out on", result["next_action"])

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

    def test_an_outside_slowdown_from_1_04_points_to_step_3(self):
        for cand, close in ((10.43, False), (10.45, True), (10.7, True)):  # 1.039, 1.041 and 1.064, with unknown gate seconds
            with self.subTest(cand=cand):
                rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": cand}) for i in range(5)]
                result = run(rows, ("gain",), "C")
                self.assertEqual("-> step 3" in result["next_action"], close)
                self.assertEqual(result["close_call"], close)

    def test_step_3_names_the_most_slowed_instances(self):
        rows = [GAIN, row("same", {"time": 10.0}, {"time": 10.0})] + [row(f"o{i}", {"time": 10.0}, {"time": 10.45 + i / 100}) for i in range(25)]
        slowed = run(rows, ("gain",), "C")["step_instances"][3]
        self.assertEqual(len(slowed), 20)
        self.assertEqual(slowed[:2], ["o10", "o11"])  # by name, and the five least slowed are left out
        self.assertNotIn("o0", slowed)
        self.assertNotIn("same", slowed)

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
        self.assertIn("finished after 11/12 of the limit at 60 s: late", result["next_action"])

    def test_an_unproven_gain_when_the_recommendation_is_not_on(self):
        slow_gain = row("slow_gain", limit(80.0), {"time": 40.0})
        result = run([slow_gain, SAME], ("slow_gain", "same"))
        self.assertEqual(result["recommended"], "not-merged")
        self.assertIn("finished where the base stopped at the limit, but not a clear gain at 60 s: slow_gain -> step 2",
                      result["next_action"])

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
        self.assertNotIn("could be noise", run([SAME, near], ("same",))["next_action"])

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

    def test_a_speed_near_miss_needs_two_thirds_of_the_seconds(self):
        def close(cand, time_limit=60.0):  # s = 0.05 on one instance gives a band of 0.1
            rows = [row("a", {"time": 10.0 if time_limit == 60.0 else 100.0}, {"time": cand})]
            return recommend([(rows, time_limit)], ["a"], "G", noise(s=0.05, at=f"{time_limit:g}"), True)["close_call"]
        self.assertTrue(close(9.33))  # 0.67 s
        self.assertFalse(close(9.34))  # 0.66 s
        self.assertTrue(close(93.3, 600.0))  # 6.7 s
        self.assertFalse(close(93.4, 600.0))  # 6.6 s

    def test_materially_worse_outside_a_above_noise_is_a_close_call(self):
        rows = [GAIN, QUIET] + [row(f"w{i}", limit(90.0), limit(70.0), ref=100.0) for i in range(2)]
        result = run(rows)
        self.assertTrue(result["close_call"])
        self.assertIn("2 materially worse outside A, noise allows 0: w0, w1 -> step 3", result["next_action"])
        self.assertEqual(result["recommended"], "on")
        rows += [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(2)]
        self.assertEqual(run(rows, noise=noise(r=0.5))["next_action"], "decide now")  # ceil(0.5 * 4) = 2

    def test_one_gain_of_unknown_activity_on_a_large_a_is_a_close_call(self):
        fill = [row(f"f{i}") for i in range(99)]
        names = ["gain"] + [r["instance"] for r in fill]
        result = run([GAIN] + fill, names, deterministic=False)
        self.assertEqual(result["recommended"], "on")
        self.assertTrue(result["close_call"])
        self.assertIn("one clear gain of unknown activity on 100 instances: gain -> step 2", result["next_action"])
        self.assertFalse(run([GAIN] + fill[:98], names[:99], deterministic=False)["close_call"])  # A of 99
        acted = row("gain", limit(9.0), {"time": 20.0, "acted": 1})
        self.assertFalse(run([acted] + fill, names, deterministic=False)["close_call"])
        second = row("second", limit(9.0), {"time": 20.0})
        self.assertFalse(run([GAIN, second] + fill, names + ["second"], deterministic=False)["close_call"])

    def test_a_run_above_60_s_ends_step_2_only_for_the_instances_that_triggered_it(self):
        def moved(name, t):
            return row(name, limit(80.0, time=t), limit(90.0, acted=1, time=t), ref=100.0)
        working = row("working", cand={"acted": 1})
        at_60 = [moved("m1", 60.0), moved("m2", 60.0), working]
        names = ["m1", "m2", "working"]
        other = [row("unrelated", {"time": 300.0}, {"time": 300.0})]
        action = recommend([(at_60, 60.0), (other, 600.0)], names, "G", None, True)["next_action"]
        self.assertIn("m1, m2 -> step 2", action)
        action = recommend([(at_60, 60.0), ([moved("m1", 600.0)], 600.0)], names, "G", None, True)["next_action"]
        self.assertIn("m2 -> step 2", action)
        result = recommend([(at_60, 60.0), ([moved("m1", 600.0), moved("m2", 600.0)], 600.0)], names, "G", None, True)
        self.assertEqual(result["next_action"], "decide with reconsider note")

    def test_step_3_ends_only_when_the_slowed_instances_ran_at_600_s(self):
        rows = [GAIN] + [row(f"o{i}", {"time": 10.0}, {"time": 10.5}) for i in range(5)]
        family_member = [row("family2", {"time": 300.0}, {"time": 300.0})]  # a step 2 row that is not in A
        def action(extra):
            return recommend([(rows, 60.0), (extra, 600.0)], ["gain"], "C", None, True)["next_action"]
        self.assertIn("-> step 3", action(family_member))
        self.assertIn("-> step 3", action([row("o0", {"time": 100.0}, {"time": 100.0})]))
        slowed_at_600 = [row(f"o{i}", {"time": 100.0}, {"time": 100.0}) for i in range(5)]
        self.assertEqual(action(slowed_at_600), "decide with reconsider note")

    def test_steps_are_listed_in_order_with_their_reasons(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        outside = [row(f"o{i}", {"time": 10.0}, {"time": 10.5}) for i in range(5)]
        action = run([GAIN, near] + outside, ("gain",), "C", deterministic=False)["next_action"]
        self.assertTrue(action.startswith("investigate: "))
        self.assertIn("near -> step 3", action)
        self.assertEqual(action.count("-> step 3"), 1)


class CorrectnessActionTest(unittest.TestCase):
    def test_a_wrong_result_in_both_arms_is_investigated(self):
        result = run([GAIN, QUIET, row("x", {"cls": "wrong"}, {"cls": "wrong"})])
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["next_action"], "investigate: wrong results in either arm: x")
        self.assertFalse(result["close_call"])

    def test_a_wrong_result_in_both_arms_on_a_known_instance_is_only_noted(self):
        wrong = row("x", {"cls": "wrong"}, {"cls": "wrong"})
        result = run([GAIN, QUIET, wrong], noise=noise(known_wrong=["x"]))
        self.assertEqual(result["next_action"], "decide now")
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(result["correctness"]["wrong_either"], ["x"])
        self.assertTrue(any("as in the baseline's self-comparison: x" in n for n in result["notes"]))
        self.assertFalse(any("to investigate" in n for n in result["notes"]))

    def test_other_wrong_results_are_investigated_beside_a_known_one(self):
        known = row("known", {"cls": "wrong"}, {"cls": "wrong"})
        other = row("other", {"cls": "wrong"}, {"cls": "wrong"})
        result = run([GAIN, QUIET, known, other], noise=noise(known_wrong=["known"]))
        self.assertEqual(result["next_action"], "investigate: wrong results in either arm: other")

    def test_a_wrong_candidate_is_investigated_whether_or_not_the_instance_is_known(self):
        for listed in ((), ("x",)):
            with self.subTest(listed=listed):
                result = run([GAIN, row("x", cand={"cls": "wrong"})], noise=noise(known_wrong=listed))
                self.assertEqual(result["recommended"], "fail-correctness")
                self.assertIn("wrong results in either arm: x", result["next_action"])

    def test_a_wrong_base_alone_on_a_known_instance_is_investigated(self):
        result = run([GAIN, row("x", {"cls": "wrong"})], noise=noise(known_wrong=["x"]))
        self.assertIn("wrong results in either arm: x", result["next_action"])

    def test_known_wrong_applies_only_at_its_own_limit(self):
        wrong = row("x", {"cls": "wrong", "time": 300.0}, {"cls": "wrong", "time": 300.0})
        result = recommend([([GAIN, QUIET], 60.0), ([wrong], 600.0)], ["gain"], "G", noise(known_wrong=["x"]), True)
        self.assertEqual(result["next_action"], "investigate: wrong results in either arm: x")

    def test_a_known_wrong_instance_where_the_arms_disagree_is_investigated(self):
        for name, cand in (("objective", {"cls": "wrong", "obj": 99.0}), ("bound", {"cls": "wrong", "bound": 99.0}),
                           ("lost objective", {"cls": "wrong", "obj": None})):
            with self.subTest(name=name):
                wrong = row("x", {"cls": "wrong", "obj": 5.0, "bound": 5.0}, {"obj": 5.0, "bound": 5.0, **cand})
                result = run([GAIN, QUIET, wrong], noise=noise(known_wrong=["x"]))
                self.assertEqual(result["correctness"]["wrong_unexplained"], ["x"])
                self.assertIn("wrong results in either arm: x", result["next_action"])

    def test_a_known_wrong_instance_where_the_arms_agree_within_tolerance_is_only_noted(self):
        wrong = row("x", {"cls": "wrong", "obj": 5.0}, {"cls": "wrong", "obj": 5.0 + 1e-6})
        result = run([GAIN, QUIET, wrong], noise=noise(known_wrong=["x"]))
        self.assertEqual(result["correctness"]["wrong_known"], ["x"])
        self.assertEqual(result["next_action"], "decide now")

    def test_a_base_finish_with_no_candidate_result_is_investigated(self):
        half = {"instance": "half", "base_class": "solved", "base_time": 1.0, "cand_class": "missing"}
        for affected in (("gain", "half"), ("gain",)):  # on A and outside it
            with self.subTest(affected=affected):
                alone = run([GAIN, QUIET], affected)
                result = run([GAIN, QUIET, half], affected)
                self.assertEqual(result["next_action"], "investigate: the base finished and the candidate has no result: half")
                self.assertEqual(result["recommended"], alone["recommended"])

    def test_no_candidate_result_where_the_base_did_not_finish_does_not_trigger(self):
        half = {"instance": "half", "base_class": "limit", "base_time": 60.0, "cand_class": "missing"}
        self.assertEqual(run([GAIN, QUIET, half])["next_action"], "decide now")

    def test_a_failed_correctness_check_is_investigated(self):
        result = run([GAIN, row("x", cand={"cls": "error"})])
        self.assertEqual(result["recommended"], "fail-correctness")
        self.assertEqual(result["next_action"], "investigate: new errors: x")

    def test_a_wrong_result_stays_with_nothing_else_to_run(self):
        moved = lambda t: row("moved", limit(80.0, time=t), limit(90.0, acted=1, time=t), ref=100.0)  # noqa: E731
        wrong = row("x", {"cls": "wrong"}, {"cls": "wrong"})
        working = row("working", cand={"acted": 1})
        result = recommend([([moved(60.0), working, wrong], 60.0), ([moved(600.0)], 600.0)], ["moved", "working"], "G", None, True)
        self.assertEqual(result["next_action"], "investigate: wrong results in either arm: x")

    def test_a_wrong_result_is_investigated_when_a_is_empty(self):
        wrong = row("x", {"cls": "wrong"}, {"cls": "wrong"})
        self.assertEqual(run([QUIET, wrong], ())["next_action"], "investigate: wrong results in either arm: x")


class RepeatRunsTest(unittest.TestCase):
    def test_runs_that_share_no_instance_merge_at_one_limit(self):
        family = [row("gain", limit(9.0, time=600.0), {"time": 20.0})]
        slowed = [row("slow", {"time": 100.0}, {"time": 100.0})]
        result = recommend([([GAIN, QUIET], 60.0), (family, 600.0), (slowed, 600.0)], ["gain"], "G", None, True)
        self.assertEqual(result["affected"]["600"]["instances"], 1)
        self.assertEqual(result["outside"]["600"]["instances"], 1)
        self.assertEqual(result["repeats"], [])

    def test_a_repeat_is_reported_apart_and_changes_no_number(self):
        lost = row("gain", limit(9.0), limit(9.0))
        alone = recommend([([GAIN, QUIET], 60.0)], ["gain"], "G", None, True)
        result = recommend([([GAIN, QUIET], 60.0), ([lost], 60.0)], ["gain"], "G", None, True)
        self.assertEqual(result["affected"], alone["affected"])
        self.assertEqual(result["recommended"], "on")
        self.assertEqual(len(result["repeats"]), 1)
        self.assertEqual(result["repeats"][0]["class_changes"], ["gain"])
        self.assertEqual(result["repeats"][0]["instances"], 1)

    def test_a_smaller_run_given_first_never_replaces_full(self):
        repeat = [row("quiet", cand={"time": 11.0})]
        result = recommend([(repeat, 60.0), ([GAIN, QUIET], 60.0)], ["gain"], "G", None, True)
        self.assertEqual(result["full"]["60"]["instances"], 2)
        self.assertEqual(result["repeats"][0]["instances"], 1)

    def test_a_wrong_result_in_a_repeat_still_counts(self):
        result = recommend([([GAIN, QUIET], 60.0), ([row("quiet", cand={"cls": "wrong"})], 60.0)], ["gain"], "G", None, True)
        self.assertEqual(result["recommended"], "fail-correctness")

    def test_a_repeat_ends_step_4(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        first = run([GAIN, near], ("gain", "near"))
        self.assertIn("near -> step 4", first["next_action"])
        result = recommend([([GAIN, near], 60.0), ([near], 60.0)], ["gain", "near"], "G", noise(), True)
        self.assertEqual(result["next_action"], "decide with reconsider note")


class FamilyTest(unittest.TestCase):
    def test_the_family_ends_at_the_first_digit_underscore_or_dash(self):
        self.assertEqual(family("graphpart_clique-30"), "graphpart")
        self.assertEqual(family("autocorr_bern35-35fix"), "autocorr")
        self.assertEqual(family("tln12"), "tln")
        self.assertEqual(family("cvxnonsep-x"), "cvxnonsep")
        self.assertEqual(family("alan"), "alan")
        self.assertEqual(family("4stufen"), "4stufen")

    def test_gains_are_counted_by_family_with_at_least_the_seconds_saved(self):
        rows = [row("tln2", limit(9.0), {"time": 20.0}), row("tln4", limit(9.0), {"time": 25.0}), row("nvs01", limit(9.0), {"time": 10.0})]
        m = run(rows, ("tln2", "tln4", "nvs01"))["affected"]["60"]
        self.assertEqual(m["gains_by_family"], {"nvs": 1, "tln": 2})
        self.assertEqual(m["gains_min_seconds"], 40.0 + 35.0 + 50.0)

    def test_a_base_that_stopped_early_counts_its_observed_time(self):
        for status in ("feasible", "time_limit"):  # discopt reports time_limit on some early stops too
            with self.subTest(status=status):
                early = row("clique30", limit(9.0, time=39.73), {"time": 0.73}, base_status=status)
                self.assertAlmostEqual(run([early], ("clique30",))["affected"]["60"]["gains_min_seconds"], 39.0)

    def test_a_base_past_the_limit_counts_the_limit(self):
        killed = row("killed", limit(9.0, time=120.0), {"time": 20.0})
        self.assertEqual(run([killed], ("killed",))["affected"]["60"]["gains_min_seconds"], 40.0)

    def test_the_minimum_saved_is_never_negative(self):
        early = row("early", limit(9.0, time=5.0), {"time": 20.0})
        self.assertEqual(run([early], ("early",))["affected"]["60"]["gains_min_seconds"], 0.0)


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
        return result["affected"][f"{time_limit:g}"]["clear_losses"]["counted"]

    def test_twice_as_slow_losing_five_seconds_is_a_clear_loss_at_every_limit(self):
        self.assertEqual(self.slowed(1.0, 7.0, 60.0), ["slow"])
        self.assertEqual(self.slowed(1.0, 5.5, 60.0), [])  # 4.5 s
        self.assertEqual(self.slowed(30.0, 70.0, 600.0), ["slow"])

    def test_it_must_be_twice_as_slow(self):
        self.assertEqual(self.slowed(40.0, 50.0, 60.0), [])

    def test_a_clear_slowdown_blocks_on(self):
        self.assertEqual(run([GAIN, row("slow", {"time": 10.0}, {"time": 30.0})], ("gain", "slow"))["recommended"], "off")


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
        self.assertIsNone(result["pdi"]["ratio"])
        self.assertEqual(result["pdi"]["instances"], 0)
        self.assertTrue(any("material counts only" in n for n in result["notes"]))

    def test_a_better_count_within_noise_gives_no_benefit(self):
        rows = self.rows(3) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(17)]
        result = self.decide(rows, noise=noise(r=0.2))  # ceil(0.2 * 20) = 4
        self.assertEqual(result["recommended"], "not-merged")
        self.assertEqual(result["benefit_routes"], [])
        self.assertTrue(any("within noise" in n for n in result["notes"]))

    def test_a_better_instance_where_the_feature_did_not_act_does_not_count(self):
        idle = [row(f"b{i}", limit(80.0), limit(90.0, acted=0), ref=100.0) for i in range(3)]
        working = row("working", cand={"acted": 1})
        result = run(idle + [working], [r["instance"] for r in idle] + ["working"])
        self.assertEqual(result["benefit_routes"], [])
        self.assertEqual(result["recommended"], "not-merged")
        self.assertEqual(result["affected"]["60"]["better"], [])
        self.assertEqual(result["affected"]["60"]["better_inactive"], ["b0", "b1", "b2"])
        self.assertEqual(result["totals"]["better"], 0)

    def test_two_better_are_not_enough(self):
        self.assertEqual(self.decide(self.rows(2))["recommended"], "not-merged")

    def test_with_a_known_integral_the_ratio_must_reach_the_goal(self):
        self.assertEqual(self.decide(self.rows(3, pdi=0.94))["recommended"], "on")
        self.assertEqual(self.decide(self.rows(3, pdi=0.97))["recommended"], "not-merged")

    def test_an_integral_above_the_band_rules_out_on(self):
        rows = [GAIN] + self.rows(1, pdi=1.5)
        result = run(rows, [r["instance"] for r in rows])
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(result["benefit"])
        self.assertTrue(result["hidden_harm"])
        self.assertTrue(result["close_call"])

    def test_worse_above_a_third_of_better_is_hidden_harm(self):
        self.assertEqual(self.decide(self.rows(3, 1))["recommended"], "on")
        result = self.decide(self.rows(3, 2))
        self.assertEqual(result["recommended"], "off")
        self.assertTrue(result["hidden_harm"])

    def test_noise_can_allow_more_worse_on_the_progress_route(self):
        rows = self.rows(3, 2) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(15)]
        self.assertEqual(self.decide(rows, noise=noise(r=0.1))["recommended"], "on")  # ceil(0.1 * 20) = 2

    def test_worse_counts_allowed_by_noise_do_not_block_other_routes(self):
        rows = [GAIN] + self.rows(0, 1) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(9)]
        names = [r["instance"] for r in rows]
        self.assertEqual(run(rows, names, noise=noise(r=0.0))["recommended"], "off")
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

    def test_a_clear_slowdown_counts_against_the_gains(self):
        rows = [row(f"s{i}", {"time": 99.0}, {"time": 89.0}) for i in range(30)]
        rows.append(row("slow", {"time": 1.0}, {"time": 7.0}))
        result = run(rows, (), "B")
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], ["slow"])
        self.assertEqual(result["recommended"], "off")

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
    def test_partial_step_2_uses_one_integral_ratio_over_all_of_a(self):
        def moved(i, time, ratio):
            return row(f"b{i}", limit(80.0, time=time, pdi=time),
                       limit(90.0, time=time, pdi=(time + 1) * ratio - 1, acted=1), ref=100.0)

        idle = [row(f"idle{i}", limit(80.0, pdi=60.0), limit(80.0, pdi=60.0, acted=0), ref=100.0)
                for i in range(10)]
        at_60 = [moved(i, 60.0, 0.5) for i in range(3)] + idle
        # Only the three improved models and one unchanged model run at 600 s.
        at_600 = [moved(i, 600.0, 0.2) for i in range(3)] + [
            row("idle0", limit(80.0, time=600.0, pdi=600.0),
                limit(80.0, time=600.0, pdi=600.0, acted=0), ref=100.0)]
        names = names_of(at_60)
        self.assertEqual(run(at_60, names)["recommended"], "on")
        result = recommend([(at_60, 60.0), (at_600, 600.0)], names, "G", None, True)
        self.assertEqual(result["affected"]["60"]["pdi_ratio"], 1.0)
        self.assertAlmostEqual(result["affected"]["600"]["pdi_ratio"], 0.2 ** (3 / 4))
        self.assertAlmostEqual(result["pdi"]["ratio"], 0.2 ** (3 / 13))
        self.assertEqual(result["pdi"]["instances"], 13)
        self.assertEqual(result["benefit_routes"], ["progress"])
        self.assertFalse(result["hidden_harm"])
        self.assertEqual(result["recommended"], "on")

    def test_per_limit_and_all_of_a_integral_rules_agree_when_ratios_agree(self):
        for ratio, recommendation in ((0.9, "on"), (0.97, "not-merged"), (1.1, "not-merged")):
            with self.subTest(ratio=ratio):
                def moved(i, time):
                    return row(f"b{i}", limit(80.0, time=time, pdi=time),
                               limit(90.0, time=time, pdi=(time + 1) * ratio - 1), ref=100.0)
                at_60 = [moved(i, 60.0) for i in range(3)]
                at_600 = [moved(0, 600.0)]
                result = recommend([(at_60, 60.0), (at_600, 600.0)], names_of(at_60), "G", None, True)
                self.assertAlmostEqual(result["pdi"]["ratio"], ratio)
                self.assertEqual(result["pdi"]["band"], 0.01)
                self.assertEqual(result["recommended"], recommendation)
                self.assertEqual(result["hidden_harm"], ratio > 1.01)

    def test_hidden_harm_uses_the_combined_integral_and_noise_variance(self):
        at_60 = [GAIN | {"base_pdi": 10.0, "cand_pdi": 10.0},
                 row("solved", base={"pdi": 10.0}, cand={"pdi": 10.0}),
                 row("unfinished", limit(80.0, pdi=60.0), limit(80.0, pdi=60.0), ref=100.0),
                 row("unknown", base={"pdi": 10.0}),
                 QUIET | {"base_pdi": 1.0, "cand_pdi": 1000.0}]
        noises = noise(s=0.1)
        noises["limits"].update(noise(s=0.2, at="600")["limits"])
        for ratio, recommendation in ((1.13, "on"), (1.14, "off")):
            with self.subTest(ratio=ratio):
                at_600 = [row("long", limit(80.0, time=600.0, pdi=600.0),
                              limit(80.0, time=600.0, pdi=601.0 * ratio ** 4 - 1), ref=100.0)]
                result = recommend([(at_60, 60.0), (at_600, 600.0)],
                                   ["gain", "solved", "unfinished", "unknown", "long"], "G", noises, True)
                self.assertEqual(result["pdi"]["instances"], 4)  # excludes unknown pairs and outside A
                self.assertAlmostEqual(result["pdi"]["ratio"], ratio)
                self.assertAlmostEqual(result["pdi"]["band"], 2 * (3 * 0.1 ** 2 + 0.2 ** 2) ** 0.5 / 4)
                self.assertGreater(result["affected"]["600"]["pdi_ratio"],
                                   1 + result["affected"]["600"]["pdi_band"])
                self.assertEqual(result["recommended"], recommendation)
                self.assertEqual(result["hidden_harm"], recommendation == "off")

    def test_unknown_integral_at_longest_limit_does_not_reuse_the_shorter_one(self):
        at_60 = [row("a", base={"pdi": 10.0}, cand={"pdi": 100.0})]
        at_600 = [row("a")]
        result = recommend([(at_60, 60.0), (at_600, 600.0)], ["a"], "G", None, True)
        self.assertIsNone(result["pdi"]["ratio"])
        self.assertEqual(result["pdi"]["instances"], 0)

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



def same_search(count, ratio, prefix="same"):
    """Rows outside A where both arms ran the same search, the candidate taking `ratio` times the base time."""
    return [row(f"{prefix}{i}", {"time": 10.0, "lp": 50}, {"time": 10.0 * ratio, "lp": 50}) for i in range(count)]


def fairness_noise(p10, p90, instances=100):
    entry = noise()
    entry["limits"]["60"]["fairness"] = {"self": {"instances": instances, "median": 1.0, "p10": p10, "p90": p90}}
    return entry


class FairnessTest(unittest.TestCase):
    def test_only_instances_with_the_same_search_and_a_base_of_a_second_count(self):
        rows = [row("same"), row("lp-unknown-in-one-arm", {"lp": 7}),
                row("nodes", cand={"nodes": 101}), row("lp", {"lp": 7}, {"lp": 8}),
                row("short", {"time": 0.9}, {"time": 0.9}), row("unfinished", limit(9.0), limit(9.0))]
        self.assertEqual(names_of(identical_search(rows)), ["lp-unknown-in-one-arm", "same"])

    def test_the_numbers_are_the_median_and_the_tenth_and_ninetieth_percentiles(self):
        rows = [row(f"x{i}", cand={"time": 10.0 * (1 + i / 100)}) for i in range(11)]
        numbers = fairness_numbers(rows)
        self.assertEqual(numbers["instances"], 11)
        for key, expected in (("median", 1.05), ("p10", 1.01), ("p90", 1.09)):
            self.assertAlmostEqual(numbers[key], expected)

    def test_fewer_than_fifty_instances_are_unknown_and_block_nothing(self):
        result = run([GAIN] + same_search(49, 1.2))
        self.assertIsNone(result["fairness"][0]["disturbed"])
        self.assertNotIn("repeat", result["next_action"])
        self.assertEqual(result["flags"], [])
        self.assertTrue(any("fairness at 60 s is unknown" in n for n in result["notes"]))

    def test_a_median_outside_its_range_asks_for_a_repeat_and_the_recommendation_stands(self):
        result = run([GAIN] + same_search(60, 0.97))
        self.assertTrue(result["fairness"][0]["disturbed"])
        self.assertEqual(result["next_action"], "repeat the run: disturbed (median 0.970, p10 0.970, p90 0.970)")
        self.assertEqual(result["recommended"], "on")
        self.assertIn("rests on a disturbed run", result["flags"][0])
        self.assertFalse(run([GAIN] + same_search(60, 0.98))["fairness"][0]["disturbed"])

    def test_a_spread_wider_than_the_self_comparisons_by_the_margin_is_disturbed(self):
        rows = [GAIN] + same_search(30, 0.9, "fast") + same_search(30, 1.1, "slow")  # median 1.0
        self.assertTrue(run(rows, noise=fairness_noise(0.98, 1.02))["fairness"][0]["disturbed"])
        self.assertFalse(run(rows, noise=fairness_noise(0.92, 1.08))["fairness"][0]["disturbed"])
        self.assertFalse(run(rows)["fairness"][0]["disturbed"])  # no spread at this limit: the median alone

    def test_the_reference_is_the_widest_spread_of_self_comparisons_with_enough_instances(self):
        entry = noise()
        entry["limits"]["60"]["fairness"] = {"a": {"instances": 100, "median": 1.0, "p10": 0.97, "p90": 1.02},
                                             "b": {"instances": 80, "median": 1.0, "p10": 0.98, "p90": 1.04},
                                             "c": {"instances": 10, "median": 1.0, "p10": 0.5, "p90": 2.0}}
        self.assertEqual(noise_at(entry, 60)["spread"], (0.97, 1.04))
        self.assertIsNone(noise_at(noise(), 60)["spread"])

    def test_correctness_comes_before_the_repeat_and_other_reasons_after_it(self):
        wrong = row("wrong", {"cls": "wrong"}, {"cls": "wrong"})
        action = run([GAIN, wrong] + same_search(60, 0.9))["next_action"]
        self.assertTrue(action.startswith("investigate: wrong results in either arm: wrong, then repeat the run: disturbed"))
        leak = row("leak", cand={"nodes": 101})
        self.assertTrue(run([GAIN, leak] + same_search(60, 0.9))["next_action"].startswith("repeat the run"))

    def test_each_run_of_the_measurement_is_checked_on_its_own(self):
        runs = [([GAIN] + same_search(60, 1.0, "a"), 60.0), (same_search(60, 0.9, "b"), 60.0)]
        result = recommend(runs, ["gain"], "G", noise(), True)
        self.assertEqual([(f["run"], f["disturbed"]) for f in result["fairness"]], [(0, False), (1, True)])
        self.assertTrue(result["next_action"].startswith("repeat the run: disturbed (median 0.900"))

    def test_controls_are_rows_the_feature_cannot_have_changed(self):
        rows = [row("a-acted", cand={"acted": 1}), row("a-unknown"), row("a-idle", cand={"acted": 0}),
                row("out-unknown"), row("out-zero", cand={"seconds": 0.0}), row("out-gated", cand={"seconds": 0.5}),
                row("out-acted", cand={"acted": 1}), row("out-idle-gated", cand={"acted": 0, "seconds": 0.5, "time": 10.5})]
        controls = fairness_controls(rows, {"a-acted", "a-unknown", "a-idle"})
        self.assertEqual(names_of(controls), ["a-idle", "out-idle-gated", "out-unknown", "out-zero"])
        self.assertEqual(next(r for r in controls if r["instance"] == "out-idle-gated")["cand_time"], 10.0)

    def test_a_feature_that_speeds_up_a_does_not_make_the_run_disturbed(self):
        faster = [row(f"a{i}", {"time": 10.0}, {"time": 8.0, "acted": 1}) for i in range(60)]
        names = [f"a{i}" for i in range(60)]
        self.assertIsNone(run(faster, names)["fairness"][0]["disturbed"])  # no controls left
        result = run(faster + same_search(60, 1.0), names)
        self.assertEqual((result["fairness"][0]["instances"], result["fairness"][0]["disturbed"]), (60, False))
        self.assertNotIn("repeat", result["next_action"])

    def test_known_gate_seconds_are_taken_off_the_candidate_time(self):
        gated = [row(f"g{i}", {"time": 10.0}, {"time": 10.5, "acted": 0, "seconds": 0.5}) for i in range(60)]
        self.assertEqual(run([GAIN] + gated)["fairness"][0]["median"], 1.0)


SEED = ({}, {"randomization/randomseedshift": "0"})
OTHER_SEED = ({}, {"randomization/randomseedshift": "1"})


class FairnessRepeatTest(unittest.TestCase):
    def test_a_fairness_repeat_that_passes_replaces_the_disturbed_run(self):
        disturbed, fair = [GAIN] + same_search(60, 0.9), [GAIN] + same_search(60, 1.0)
        result = recommend([(disturbed, 60.0, SEED), (fair, 60.0, SEED)], ["gain"], "G", noise(), True)
        self.assertEqual([(f["kind"], f["disturbed"]) for f in result["fairness"]],
                         [("fairness repeat", True), ("measurement", False)])
        self.assertEqual(result["next_action"], "decide now")
        self.assertEqual(result["flags"], [])
        self.assertEqual(result["repeats"][0]["kind"], "fairness repeat")
        output = format_result(result, True, [("original", {}), ("repeat", {})])
        self.assertNotIn("rests on a disturbed run", output.splitlines()[0])
        self.assertIn("- original at 60 s (fairness repeat, not part of the measurement): disturbed", output)

    def test_a_repeat_with_unknown_fairness_does_not_clear_a_disturbed_run(self):
        disturbed, unknown = [GAIN] + same_search(60, 0.9), [GAIN] + same_search(10, 1.0)
        unknown += [row(f"pad{i}") for i in range(50)]  # the same instances, but too few controls
        names = {r["instance"] for r in disturbed}
        unknown = [r for r in unknown if r["instance"] in names] + same_search(60, 1.0)[10:]
        for r in unknown[11:]:
            r["base_nodes"], r["cand_nodes"] = "1", "2"  # no longer identical searches
        result = recommend([(disturbed, 60.0, SEED), (unknown, 60.0, SEED)], ["gain"], "G", noise(), True)
        self.assertEqual([f["kind"] for f in result["fairness"]], ["measurement", "fairness repeat"])
        self.assertIsNone(result["fairness"][1]["disturbed"])
        self.assertTrue(result["next_action"].startswith("repeat the run: disturbed"))

    def test_a_disturbed_run_and_a_disturbed_repeat_are_decided_with_a_reconsider_note(self):
        first, second = [GAIN] + same_search(60, 0.9), [GAIN] + same_search(60, 1.1)
        result = recommend([(first, 60.0, SEED), (second, 60.0, SEED)], ["gain"], "G", noise(), True)
        self.assertEqual(result["next_action"], "decide with reconsider note (both runs disturbed)")
        self.assertEqual([f["measured"] for f in result["fairness"]], [True, False])
        self.assertEqual(result["recommended"], "on")
        wrong = row("wrong", {"cls": "wrong"}, {"cls": "wrong"})
        result = recommend([(first + [wrong], 60.0, SEED), (second + [wrong], 60.0, SEED)], ["gain"], "G", noise(), True)
        self.assertTrue(result["next_action"].endswith(", then decide with reconsider note (both runs disturbed)"))

    def test_a_repeat_with_other_options_or_other_instances_does_not_clear_a_disturbed_run(self):
        disturbed = [GAIN] + same_search(60, 0.9)
        for repeat, options in (([GAIN] + same_search(60, 1.0), OTHER_SEED), ([GAIN] + same_search(59, 1.0), SEED)):
            result = recommend([(disturbed, 60.0, SEED), (repeat, 60.0, options)], ["gain"], "G", noise(), True)
            self.assertTrue(result["next_action"].startswith("repeat the run: disturbed"))
            self.assertEqual(result["fairness"][1]["kind"], "repeat")

    def test_only_a_repeat_with_another_seed_ends_step_4(self):
        near = row("near", {"time": 52.0}, limit(9.0))
        runs = lambda options: [([GAIN, near], 60.0, SEED), ([GAIN, near], 60.0, options)]  # noqa: E731
        self.assertIn("near -> step 4", recommend(runs(SEED), ["gain", "near"], "G", noise(), True)["next_action"])
        self.assertEqual(recommend(runs(OTHER_SEED), ["gain", "near"], "G", noise(), True)["next_action"],
                         "decide with reconsider note")


if __name__ == "__main__":
    unittest.main()
