import unittest

from tools.metrics import band, decide, material_change, sgm_ratio, triage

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
    return decide([(rows, 60.0)], affected, cls, kw.pop("noise", noise()), **kw)


class ClearCompletionTest(unittest.TestCase):
    def test_a_clear_gain_is_a_benefit(self):
        result = run([GAIN, QUIET])
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], ["gain"])

    def test_a_clear_loss_blocks(self):
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain", "lost"))
        self.assertEqual(result["outcome"], "off")
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], ["lost"])

    def test_a_loss_of_a_finish_after_eleven_twelfths_is_borderline(self):
        borderline = row("edge", {"time": 56.0}, limit(9.0))
        result = run([GAIN, borderline], ("gain", "edge"))
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["affected"]["60"]["borderline_losses"], ["edge"])
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], [])

    def test_exactly_eleven_twelfths_is_clear(self):
        edge = row("edge", {"time": 55.0}, limit(9.0))
        self.assertEqual(run([GAIN, edge], ("gain", "edge"))["affected"]["60"]["clear_losses"]["counted"], ["edge"])

    def test_a_flaky_loss_is_reported_and_does_not_count(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain", FLAKY), noise=noise(flaky=[FLAKY]))
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["affected"]["60"]["clear_losses"]["flaky"], [FLAKY])

    def test_a_flaky_gain_does_not_count_either(self):
        gain = row(FLAKY, limit(9.0), {"time": 20.0})
        result = run([gain, SAME], (FLAKY, "same"), noise=noise(flaky=[FLAKY]))
        self.assertEqual(result["outcome"], "off")
        self.assertEqual(result["affected"]["60"]["clear_gains"]["flaky"], [FLAKY])

    def test_a_clear_loss_counts_even_where_the_feature_did_not_act(self):
        lost = row("lost", {"time": 20.0}, limit(9.0, acted=0))
        result = run([GAIN, lost], ("gain", "lost"))
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], ["lost"])
        self.assertFalse(result["no_harm"])
        self.assertEqual(result["outcome"], "off")

    def test_completions_count_only_where_the_feature_acted_when_that_is_known(self):
        idle = row("idle", limit(9.0), {"time": 20.0, "acted": 0})
        working = row("working", cand={"acted": 1})
        result = run([idle, working], ("idle", "working"))
        self.assertEqual(result["affected"]["60"]["clear_gains"]["inactive"], ["idle"])
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], [])
        self.assertEqual(result["outcome"], "off")

    def test_unknown_activity_counts(self):
        result = run([GAIN])
        self.assertEqual(result["affected"]["60"]["clear_gains"]["counted"], ["gain"])
        self.assertTrue(any("identity is not checked" in n for n in result["notes"]))


class CorrectnessTest(unittest.TestCase):
    def test_a_new_wrong_result_or_error_fails(self):
        for cls in ("wrong", "error"):
            with self.subTest(cls=cls):
                self.assertEqual(run([GAIN, row("x", cand={"cls": cls})])["outcome"], "fail-correctness")

    def test_a_shared_wrong_result_is_not_new_and_is_listed_for_investigation(self):
        result = run([GAIN, row("x", {"cls": "wrong"}, {"cls": "wrong"})])
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["correctness"]["wrong_either"], ["x"])
        self.assertTrue(any("to investigate" in n for n in result["notes"]))

    def test_arms_finishing_with_different_objectives_fail_without_a_reference(self):
        split = row("split", {"cls": "unverified", "obj": 5.0}, {"cls": "unverified", "obj": 6.0}, ref=None)
        result = run([GAIN, split])
        self.assertEqual(result["outcome"], "fail-correctness")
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
                self.assertEqual(result["outcome"], "fail-correctness")
                self.assertEqual(result["correctness"][key], ["half"])
                self.assertEqual(result["unpaired"], ["half"])

    def test_a_base_wrong_result_with_the_candidate_missing_is_listed_for_investigation(self):
        half = {"instance": "half", "base_class": "wrong", "base_time": 1.0, "cand_class": "missing"}
        result = run([GAIN, half])
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["correctness"]["wrong_either"], ["half"])

    def test_errors_are_counted_per_arm(self):
        result = run([GAIN, row("x", {"cls": "error"}, {"cls": "error"})])
        self.assertEqual(result["correctness"]["errors"], [1, 1])

    def test_a_failure_outside_a_also_fails(self):
        self.assertEqual(run([GAIN, row("x", cand={"cls": "error"})], ("gain",))["outcome"], "fail-correctness")


class EmptyAndUnknownTest(unittest.TestCase):
    def test_empty_a_of_class_g_needs_no_run(self):
        result = run([QUIET], ())
        self.assertEqual(result["outcome"], "off")
        self.assertTrue(any("no run needed" in n for n in result["notes"]))

    def test_class_g_that_acted_nowhere_on_a_says_fix_the_gate(self):
        idle = row("idle", cand={"acted": 0})
        result = run([idle], ("idle",))
        self.assertEqual(result["outcome"], "off")
        self.assertTrue(any("fix the gate or A" in n for n in result["notes"]))

    def test_harm_on_an_empty_population_passes_with_a_note_and_benefit_fails(self):
        result = run([row("open", limit(9.0), limit(9.0))], ("open",))
        self.assertTrue(result["no_harm"])
        self.assertFalse(result["benefit"])
        self.assertTrue(any("no finished-by-both A instance" in n for n in result["notes"]))

    def test_unknown_overhead_does_not_block_and_is_noted(self):
        result = run([GAIN, QUIET])
        self.assertEqual(result["outcome"], "on")
        self.assertTrue(any("overhead at 60 s is unknown" in n for n in result["notes"]))

    def test_old_files_without_the_new_columns_are_accepted(self):
        old = {"instance": "gain", "ref_primal": "10", "ref_dual": "10", "base_class": "limit", "base_time": "60",
               "base_objective": "", "base_bound": "9", "base_gap": "1", "base_nodes": "5", "base_status": "time_limit",
               "cand_class": "solved", "cand_time": "20", "cand_objective": "10", "cand_bound": "10", "cand_gap": "",
               "cand_nodes": "5", "cand_status": "optimal"}
        quiet = {**old, "instance": "quiet", "base_class": "solved", "base_objective": "10", "base_bound": "10",
                 "base_time": "20", "cand_nodes": "6"}
        result = decide([([old, quiet], 60.0)], ["gain"], "G", noise(), True)
        self.assertEqual(result["outcome"], "off")  # identity fails on nodes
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
        self.assertEqual(result["outcome"], "off")
        self.assertFalse(result["safe"])
        self.assertEqual(result["outside"]["60"]["identity_differs"], ["leak"])

    def test_class_g_fails_when_lp_iterations_differ_outside_a(self):
        leak = row("leak", {"lp": 5}, {"lp": 6})
        self.assertEqual(run([GAIN, leak])["outcome"], "off")

    def test_an_instance_nondeterministic_in_the_self_comparison_is_exempt(self):
        result = run([GAIN, row("wobbly", cand={"nodes": 101})], noise=noise(nondeterministic=["wobbly"]))
        self.assertEqual(result["outcome"], "on")
        self.assertEqual(result["outside"]["60"]["identity_exempt"], ["wobbly"])

    def test_a_solver_that_is_not_deterministic_uses_the_sgm_instead(self):
        other = row("other", {"time": 10.0}, {"time": 10.0, "nodes": 101})
        self.assertEqual(run([GAIN, other], deterministic=False)["outcome"], "on")
        slow = row("other", {"time": 10.0}, {"time": 20.0, "nodes": 101})
        self.assertEqual(run([GAIN, slow], deterministic=False)["outcome"], "off")

    def test_a_clear_loss_outside_a_fails_safe_for_every_class_and_solver(self):
        lost = row("lost", {"time": 20.0}, limit(9.0))
        for cls, deterministic in (("G", True), ("G", False), ("C", True), ("C", False)):
            with self.subTest(cls=cls, deterministic=deterministic):
                result = run([GAIN, lost], ("gain",), cls, deterministic=deterministic)
                self.assertFalse(result["safe"])
                self.assertEqual(result["outcome"], "off")
                self.assertTrue(any("clear loss outside A" in r for r in result["reasons"]))

    def test_a_flaky_clear_loss_outside_a_does_not_fail(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        self.assertEqual(run([GAIN, lost], ("gain",), noise=noise(flaky=[FLAKY]))["outcome"], "on")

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
        self.assertEqual(result["outcome"], "off")
        self.assertTrue(any("wrong-name" in r for r in result["reasons"]))

    def test_a_named_feature_that_matched_a_solve_passes(self):
        seen = row("quiet", {"seconds": 0.0}, {"seconds": 0.0})
        self.assertEqual(run([GAIN, seen], feature="gate")["outcome"], "on")

    def test_an_unmatched_feature_is_a_note_for_other_classes(self):
        result = run([GAIN, QUIET], cls="C", feature="wrong-name")
        self.assertEqual(result["outcome"], "on")
        self.assertTrue(any("wrong-name" in n for n in result["notes"]))

    def test_gate_overhead_above_the_limits_blocks(self):
        for seconds in (0.2, 0.05):  # 0.2 s on one instance; 0.05 s of 10 s is 0.5% of solve time
            with self.subTest(seconds=seconds):
                costly = row("costly", cand={"seconds": seconds})
                self.assertEqual(run([GAIN, costly])["outcome"], "off")

    def test_negligible_gate_overhead_passes(self):
        cheap = row("cheap", cand={"seconds": 0.005})
        self.assertEqual(run([GAIN, cheap])["outcome"], "on")


class BandTest(unittest.TestCase):
    def test_band_shrinks_with_the_subset_down_to_the_floor(self):
        self.assertEqual(band(0.1, 4), 0.1)
        self.assertEqual(band(0.001, 4), 0.01)
        self.assertEqual(band(None, 4), 0.01)
        self.assertEqual(band(0.1, 0), 0.01)

    def test_speed_needs_the_ratio_below_one_minus_the_band(self):
        rows = [row("a", {"time": 99.0}, {"time": 89.0}), row("b", {"time": 99.0}, {"time": 89.0})]
        self.assertAlmostEqual(sgm_ratio([(99.0, 89.0)], 1.0), 0.9)
        self.assertEqual(run(rows, ("a", "b"), noise=noise(s=0.02))["outcome"], "on")
        # With s = 0.1 and two instances the band is 0.141: the ratio 0.9 is inside it.
        self.assertEqual(run(rows, ("a", "b"), noise=noise(s=0.1))["outcome"], "off")

    def test_a_ratio_of_exactly_the_goal_passes_and_above_it_does_not(self):
        rows = [row("a", {"time": 99.0}, {"time": 94.0})]  # 95 / 100
        self.assertEqual(run(rows, ("a",))["outcome"], "on")
        rows = [row("a", {"time": 99.0}, {"time": 95.0})]
        self.assertEqual(run(rows, ("a",))["outcome"], "off")

    def test_a_slower_a_beyond_the_band_is_harm(self):
        rows = [GAIN, row("a", {"time": 10.0}, {"time": 12.0})]
        result = run(rows, ("gain", "a"))
        self.assertFalse(result["no_harm"])
        self.assertEqual(result["outcome"], "off")


class SlowdownTest(unittest.TestCase):
    def slowed(self, base, cand, time_limit):
        rows = [GAIN, row("slow", {"time": base}, {"time": cand})]
        result = decide([(rows, time_limit)], ["gain", "slow"], "G", None, True)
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
        self.assertEqual(result["outcome"], "on")
        self.assertTrue(any("material counts only" in n for n in result["notes"]))

    def test_a_better_count_within_noise_gives_no_benefit(self):
        rows = self.rows(3) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(17)]
        result = self.decide(rows, noise=noise(r=0.2))  # ceil(0.2 * 20) = 4
        self.assertEqual(result["outcome"], "off")
        self.assertEqual(result["benefit_routes"], [])
        self.assertTrue(any("within noise" in n for n in result["notes"]))

    def test_two_better_are_not_enough(self):
        self.assertEqual(self.decide(self.rows(2))["outcome"], "off")

    def test_with_a_known_integral_the_ratio_must_reach_the_goal(self):
        self.assertEqual(self.decide(self.rows(3, pdi=0.94))["outcome"], "on")
        result = self.decide(self.rows(3, pdi=0.97))
        self.assertEqual(result["outcome"], "off")
        self.assertTrue(result["inconclusive_600s"])

    def test_an_integral_above_the_band_blocks_every_route(self):
        rows = [GAIN] + self.rows(1, pdi=1.5)
        result = run(rows, [r["instance"] for r in rows])
        self.assertEqual(result["outcome"], "off")
        self.assertFalse(result["benefit"])
        self.assertTrue(result["inconclusive_600s"])

    def test_worse_above_a_third_of_better_is_hidden_harm(self):
        self.assertEqual(self.decide(self.rows(3, 1))["outcome"], "on")
        self.assertEqual(self.decide(self.rows(3, 2))["outcome"], "off")

    def test_noise_can_allow_more_worse_on_the_progress_route(self):
        rows = self.rows(3, 2) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(15)]
        self.assertEqual(self.decide(rows, noise=noise(r=0.1))["outcome"], "on")  # ceil(0.1 * 20) = 2

    def test_worse_counts_allowed_by_noise_do_not_block_other_routes(self):
        rows = [GAIN] + self.rows(0, 1) + [row(f"u{i}", limit(80.0), limit(80.0), ref=100.0) for i in range(9)]
        names = [r["instance"] for r in rows]
        self.assertEqual(run(rows, names, noise=noise(r=0.0))["outcome"], "off")
        result = run(rows, names, noise=noise(r=0.05))  # ceil(0.05 * 10) = 1
        self.assertEqual(result["affected"]["60"]["worse_allowance"], 1)
        self.assertEqual(result["outcome"], "on")


class ClassPopulationTest(unittest.TestCase):
    def test_class_b_judges_all_instances_as_a_even_with_a_list(self):
        rows = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(3)] + [SAME]
        result = run(rows, ("g0",), "B")
        self.assertEqual(result["affected"]["60"]["instances"], 4)
        self.assertEqual(result["outcome"], "on")
        self.assertTrue(any("no instances outside A" in n for n in result["notes"]))

    def test_class_b_needs_net_gains_of_three(self):
        rows = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(3)]
        self.assertEqual(run(rows, (), "B")["outcome"], "on")
        self.assertEqual(run(rows[:2], (), "B")["outcome"], "off")
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run(rows + [lost], (), "B")  # one loss is a third of three gains, but the net gain is two
        self.assertTrue(result["no_harm"])
        self.assertEqual(result["outcome"], "off")

    def test_class_b_tolerates_losses_up_to_a_third_of_gains(self):
        gains = [row(f"g{i}", limit(9.0), {"time": 20.0}) for i in range(6)]
        losses = [row(f"l{i}", {"time": 20.0}, limit(9.0)) for i in range(3)]
        self.assertTrue(run(gains + losses[:2], (), "B")["no_harm"])
        self.assertFalse(run(gains + losses, (), "B")["no_harm"])

    def test_class_b_is_judged_by_speed_too(self):
        rows = [row(f"s{i}", {"time": 99.0}, {"time": 89.0}) for i in range(5)]
        self.assertEqual(run(rows, (), "B")["outcome"], "on")

    def test_a_slowdown_blocks_class_b_too(self):
        rows = [row(f"s{i}", {"time": 99.0}, {"time": 89.0}) for i in range(30)]
        rows.append(row("slow", {"time": 1.0}, {"time": 7.0}))
        result = run(rows, (), "B")
        self.assertEqual(result["affected"]["60"]["slowdowns"], ["slow"])
        self.assertFalse(result["no_harm"])

    def test_the_progress_route_is_open_to_class_b(self):
        rows = [row(f"b{i}", limit(80.0), limit(90.0), ref=100.0) for i in range(3)]
        self.assertEqual(run(rows, (), "B")["outcome"], "on")

    def test_class_c_outside_a_needs_no_clear_loss_and_no_identity(self):
        other = row("other", cand={"nodes": 101})
        self.assertEqual(run([GAIN, other], ("gain",), "C")["outcome"], "on")
        lost = row("lost", {"time": 20.0}, limit(9.0))
        result = run([GAIN, lost], ("gain",), "C")
        self.assertFalse(result["safe"])
        self.assertEqual(result["outside"]["60"]["clear_losses"], ["lost"])

    def test_class_c_gate_cost_shows_in_the_sgm_outside_a(self):
        slow = [row(f"o{i}", {"time": 10.0}, {"time": 11.0}) for i in range(20)]
        result = run([GAIN] + slow, ("gain",), "C")
        self.assertFalse(result["safe"])
        self.assertEqual(result["outcome"], "off")

    def test_class_b_with_no_affected_list_runs_on_all(self):
        self.assertEqual(run([GAIN, GAIN | {"instance": "g2"}, GAIN | {"instance": "g3"}], (), "B")["outcome"], "on")


class PerLimitTest(unittest.TestCase):
    def test_an_a_instance_is_judged_at_the_longest_limit_it_ran(self):
        at_60 = [row("a", limit(80.0, time=60.0), limit(80.0, time=60.0), ref=100.0), QUIET, row("b", cand={"time": 10.0})]
        at_600 = [row("a", {"time": 500.0, "obj": 100.0, "bound": 100.0}, {"time": 300.0, "obj": 100.0, "bound": 100.0}, ref=100.0)]
        result = decide([(at_60, 60.0), (at_600, 600.0)], ["a", "b"], "G", None, True)
        self.assertEqual(result["affected"]["600"]["instances"], 1)
        self.assertEqual(result["affected"]["60"]["instances"], 1)  # b ran at 60 s only
        self.assertEqual(result["affected"]["600"]["shift"], 10.0)
        self.assertEqual(result["affected"]["60"]["shift"], 1.0)
        self.assertEqual(result["outcome"], "on")

    def test_correctness_and_outside_a_come_from_the_short_run(self):
        broken = row("q", cand={"cls": "wrong"})
        at_600 = [row("gain", limit(9.0, time=600.0), {"time": 20.0})]
        self.assertEqual(decide([([GAIN, broken], 60.0), (at_600, 600.0)], ["gain"], "G", None, True)["outcome"],
                         "fail-correctness")
        leak = row("q", cand={"nodes": 101})
        self.assertFalse(decide([([GAIN, leak], 60.0), (at_600, 600.0)], ["gain"], "G", None, True)["safe"])

    def test_noise_values_are_used_only_at_their_limit(self):
        lost = row(FLAKY, {"time": 20.0}, limit(9.0))
        result = decide([([GAIN, lost], 60.0)], ["gain", FLAKY], "G", noise(flaky=[FLAKY], at="600"), True)
        self.assertEqual(result["affected"]["60"]["clear_losses"]["counted"], [FLAKY])
        self.assertTrue(any("no noise data at 60 s" in n for n in result["notes"]))

    def test_limit_dominated_data_at_the_longest_limit_are_inconclusive(self):
        rows = [row(f"u{i}", limit(80.0), limit(80.0)) for i in range(3)] + [SAME]
        result = run(rows, [r["instance"] for r in rows])
        self.assertEqual(result["outcome"], "off")
        self.assertTrue(result["inconclusive_600s"])

    def test_a_clearly_empty_benefit_with_finished_data_is_not_inconclusive(self):
        self.assertFalse(run([SAME], ("same",))["inconclusive_600s"])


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

    def test_three_promising_instances_trigger_the_long_run(self):
        rows = [row(f"f{i}") for i in range(3)]
        self.assertIsNone(triage(rows + [self.promising("p0"), self.promising("p1")], 60.0)["suggestion"])
        self.assertEqual(triage(rows + [self.promising(f"p{i}") for i in range(3)], 60.0)["suggestion"],
                         "queue the 600 s run on all of A")

    def test_all_of_a_small_a_is_enough(self):
        self.assertIsNotNone(triage([self.promising("p0"), self.promising("p1")], 60.0)["suggestion"])
        self.assertIsNone(triage([self.promising("p0"), row("f")], 60.0)["suggestion"])

    def test_late_finishers_count_toward_the_trigger(self):
        late = [row(f"l{i}", {"time": 58.0}, {"time": 20.0}) for i in range(2)]
        self.assertIsNotNone(triage(late + [self.promising("p0"), row("f")], 60.0)["suggestion"])

    def test_the_reference_triggers_when_the_feature_acted_on_an_instance_it_solves(self):
        acted = row("reach", limit(80.0), limit(80.0, acted=1), ref=100.0)
        rows = [acted, row("f1"), row("f2"), row("f3")]
        reference = [row("reach", {"time": 300.0}, {"time": 300.0})]
        self.assertIsNone(triage(rows, 60.0)["suggestion"])
        result = triage(rows, 60.0, reference)
        self.assertEqual(result["reference_reach"], ["reach"])
        self.assertIsNotNone(result["suggestion"])

    def test_the_reference_does_not_trigger_when_the_feature_did_not_act(self):
        idle = row("reach", limit(80.0), limit(80.0, acted=0), ref=100.0)
        rows = [idle, row("f1"), row("f2"), row("f3")]
        self.assertIsNone(triage(rows, 60.0, [row("reach", {"time": 300.0}, {"time": 300.0})])["suggestion"])

    def test_a_longer_run_on_a_removes_the_suggestion(self):
        rows = [self.promising(f"p{i}") for i in range(3)]
        self.assertIsNone(triage(rows, 60.0, longer_run=True)["suggestion"])
        at_600 = [row(f"p{i}", limit(80.0, time=600.0), limit(90.0, time=600.0), ref=100.0) for i in range(3)]
        result = decide([(rows, 60.0), (at_600, 600.0)], [r["instance"] for r in rows], "G", None, True)
        self.assertIsNone(result["triage"]["60"]["suggestion"])

    def test_triage_is_reported_only_for_runs_up_to_60_s(self):
        at_600 = [row("a", cand={"time": 5.0})]
        self.assertEqual(decide([(at_600, 600.0)], ["a"], "G", None, True)["triage"], {})


if __name__ == "__main__":
    unittest.main()
