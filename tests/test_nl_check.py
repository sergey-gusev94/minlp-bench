import argparse
import csv
import json
import shutil
import struct
import subprocess
import tarfile
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import bench
from solvers import discopt_worker
from tools import check_solutions, collect, metrics

ROOT = Path(__file__).resolve().parent.parent
NL_DIR = check_solutions.DATA / "nl"
ZIP_PATH = check_solutions.DATA / "minlplib_nl.zip"
HAS_ASL = (check_solutions.SCIP_DEPS / "include/asl/asl.h").is_file()
HAS_MINLPLIB = (NL_DIR / "alan.nl").is_file() and ZIP_PATH.is_file()


def _eval(cons_abs=0.0, cons_rel=None, cons_jac=0.0, bnd_abs=0.0, bnd_rel=0.0, int_viol=0.0,
          sos_viol=0.0, obj_eval=10.0, obj_diff=0.0, eval_errors=0, obj_error=False):
    return {
        "eval_errors": eval_errors,
        "obj_error": obj_error,
        "first_error_con": None,
        "obj_eval": obj_eval,
        "obj_diff": obj_diff,
        "max_bound_abs": bnd_abs,
        "max_bound_rel": bnd_rel,
        "worst_bound_var": None,
        "max_int_viol": int_viol,
        "worst_int_var": None,
        "max_cons_abs": cons_abs,
        "max_cons_rel": cons_abs if cons_rel is None else cons_rel,
        "max_cons_jac": cons_jac,
        "worst_cons_abs": None,
        "worst_cons_rel": None,
        "worst_cons_jac": None,
        "max_sos_viol": sos_viol,
        "worst_sos_group": None,
    }


class ClassifyEvalTest(unittest.TestCase):
    def test_graduated_tolerance_tiers(self):
        # Exact binary64 zero
        v = check_solutions.classify_eval({"status": "ok", "raw": _eval(), "polished": _eval()}, 10.0)
        self.assertEqual(v["tier"], "zero_fp")
        self.assertEqual(v["tier_vector"], "polished")
        self.assertTrue(v["flags"]["zero_fp"] and v["flags"]["minlplib"] and v["flags"]["solver"])

        # MINLPLib tier (<= 1e-8 unscaled)
        v = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=5e-9, cons_jac=5e-9, int_viol=1e-9),
            "polished": _eval(cons_abs=5e-9, cons_jac=5e-9),
        }, 10.0)
        self.assertEqual(v["tier"], "minlplib")
        self.assertEqual(v["tier_vector"], "polished")
        self.assertFalse(v["flags"]["zero_fp"])
        self.assertTrue(v["flags"]["minlplib"] and v["flags"]["solver"])

        # Solver tier (<= 1e-6 scaled, > 1e-8 unscaled)
        v = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=5e-7, cons_jac=5e-7, int_viol=2e-6),
            "polished": _eval(cons_abs=5e-7, cons_jac=5e-7),
        }, 10.0)
        self.assertEqual(v["tier"], "solver")
        self.assertEqual(v["tier_vector"], "polished")
        self.assertFalse(v["flags"]["minlplib"])
        self.assertTrue(v["flags"]["solver"] and v["flags"]["marginal"])

        # Marginal tier (between 1e-6 and 1e-4, and bound gate allows 1e-4 + 1e-6)
        v = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=3e-5, cons_jac=3e-5, bnd_abs=1.005e-4, bnd_rel=1.005e-4),
            "polished": _eval(cons_abs=3e-5, cons_jac=3e-5),
        }, 10.0)
        self.assertEqual(v["tier"], "marginal")
        self.assertEqual(v["tier_vector"], "raw")  # bnd_rel > 1e-6 => polish inadmissible
        self.assertFalse(v["polish_admissible"])
        self.assertFalse(v["flags"]["solver"])
        self.assertTrue(v["flags"]["marginal"])

        # Hard failure (> 1e-4)
        v = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=5e-3, cons_jac=5e-3),
            "polished": _eval(cons_abs=5e-3, cons_jac=5e-3),
        }, 10.0)
        self.assertEqual(v["tier"], "fail")
        self.assertEqual(v["tier_vector"], "raw")
        self.assertIn("cons_jac=", v["reason"])

    def test_five_dispute_2_raw_and_polished_cases(self):
        # Case 1: 1e6*b = 0, binary b = 1e-6 -> raw fails (cons_jac=1), admissible polish earns zero_fp.
        v1 = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=1.0, cons_rel=1.0, cons_jac=1.0, int_viol=1e-6),
            "polished": _eval(),
        }, 10.0)
        self.assertEqual((v1["tier"], v1["tier_vector"], v1["raw_tier"], v1["polished_tier"]),
                         ("zero_fp", "polished", "fail", "zero_fp"))
        self.assertTrue(v1["polish_admissible"])

        # Case 2: sqrt(x), x = -1e-12, x >= 0 -> raw domain error, admissible clamp earns zero_fp.
        v2 = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(bnd_abs=1e-12, bnd_rel=1e-12, eval_errors=1),
            "polished": _eval(),
        }, 10.0)
        self.assertEqual((v2["tier"], v2["tier_vector"], v2["raw_tier"], v2["polished_tier"]),
                         ("zero_fp", "polished", "fail", "zero_fp"))
        self.assertTrue(v2["polish_admissible"])

        # Case 3a: 1000*x = 0.005 at x = 5e-6 -> raw earns solver, polished violates row by 0.005 (fail).
        v3a = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=0.0, cons_rel=0.0, cons_jac=0.0, int_viol=5e-6),
            "polished": _eval(cons_abs=0.005, cons_rel=0.005, cons_jac=0.005),
        }, 10.0)
        self.assertEqual((v3a["tier"], v3a["tier_vector"], v3a["raw_tier"], v3a["polished_tier"]),
                         ("solver", "raw", "solver", "fail"))

        # Case 3b: 1e6*b - y = 0 at b = 0.9999995, y = 999999.5 -> raw exact row (solver),
        # polished violates row by 0.5 (term_scale_only solver) -> raw preferred over term_scale_only polish.
        v3b = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=0.0, cons_rel=0.0, cons_jac=0.0, int_viol=5e-7),
            "polished": _eval(cons_abs=0.5, cons_rel=0.5, cons_jac=5e-7),
        }, 10.0)
        self.assertEqual((v3b["tier"], v3b["tier_vector"], v3b["raw_tier"], v3b["polished_tier"]),
                         ("solver", "raw", "solver", "solver"))
        self.assertFalse(v3b["flags"]["term_scale_only"])

        # Case 4: binary at 0.4 that rounds to a feasible point -> polish inadmissible -> fail.
        v4 = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(int_viol=0.4),
            "polished": _eval(),
        }, 10.0)
        self.assertEqual((v4["tier"], v4["tier_vector"], v4["raw_tier"], v4["polished_tier"]),
                         ("fail", "raw", "fail", None))
        self.assertFalse(v4["polish_admissible"])

        # Case 5: raw passes (solver), polished has a domain error -> solver from raw.
        v5 = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(cons_abs=5e-7, cons_rel=5e-7, cons_jac=5e-7, int_viol=1e-6),
            "polished": _eval(eval_errors=1),
        }, 10.0)
        self.assertEqual((v5["tier"], v5["tier_vector"], v5["raw_tier"], v5["polished_tier"]),
                         ("solver", "raw", "solver", "fail"))

    def test_obj_mismatch_and_nonfinite_overflow_do_not_crash(self):
        v = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(obj_eval=10.0, obj_diff=0.5),
            "polished": _eval(obj_eval=10.0, obj_diff=0.5),
        }, 10.5)
        self.assertEqual(v["tier"], "fail")
        self.assertFalse(v["flags"]["obj_ok"])

        # Non-finite (None/inf) residual from overflow in C JSON must not raise TypeError,
        # and a non-finite raw bound must make polishing inadmissible.
        v_ov = check_solutions.classify_eval({
            "status": "ok",
            "raw": _eval(bnd_abs=None, bnd_rel=None, cons_jac=None, eval_errors=1),
            "polished": _eval(),
        }, 10.0)
        self.assertEqual(v_ov["tier"], "fail")
        self.assertFalse(v_ov["polish_admissible"])
        self.assertIn("nonfinite", v_ov["reason"])

    def test_conservative_epigraph_slack_on_unfinished_solves_only(self):
        # Unfinished min solve (densitymod-like): reported 100000, evaluated 1.0 (strictly better).
        v_min = check_solutions.classify_eval({
            "status": "ok", "n_obj": 1, "objsense": "min",
            "raw": _eval(obj_eval=1.0, obj_diff=99999.0),
            "polished": _eval(obj_eval=1.0, obj_diff=99999.0),
        }, 100000.0, reported_status="time_limit")
        self.assertEqual(v_min["tier"], "zero_fp")
        self.assertTrue(v_min["flags"]["obj_ok"])
        self.assertTrue(v_min["flags"]["obj_conservative"])

        # Unfinished max solve (chimera_rfr-02-like): reported 188, evaluated 323.3 (strictly better).
        v_max = check_solutions.classify_eval({
            "status": "ok", "n_obj": 1, "objsense": "max",
            "raw": _eval(obj_eval=323.3, obj_diff=135.3),
            "polished": _eval(obj_eval=323.3, obj_diff=135.3),
        }, 188.0, reported_status="time_limit")
        self.assertEqual(v_max["tier"], "zero_fp")
        self.assertTrue(v_max["flags"]["obj_ok"])
        self.assertTrue(v_max["flags"]["obj_conservative"])

        # Unfinished optimistic claim (min: reported 1.0, evaluated 100.0) MUST still fail.
        v_opt_min = check_solutions.classify_eval({
            "status": "ok", "n_obj": 1, "objsense": "min",
            "raw": _eval(obj_eval=100.0, obj_diff=99.0),
            "polished": _eval(obj_eval=100.0, obj_diff=99.0),
        }, 1.0, reported_status="time_limit")
        self.assertEqual(v_opt_min["tier"], "fail")
        self.assertFalse(v_opt_min["flags"]["obj_ok"])

        # Unfinished optimistic claim (max: reported 300.0, evaluated 100.0) MUST still fail.
        v_opt_max = check_solutions.classify_eval({
            "status": "ok", "n_obj": 1, "objsense": "max",
            "raw": _eval(obj_eval=100.0, obj_diff=200.0),
            "polished": _eval(obj_eval=100.0, obj_diff=200.0),
        }, 300.0, reported_status="time_limit")
        self.assertEqual(v_opt_max["tier"], "fail")
        self.assertFalse(v_opt_max["flags"]["obj_ok"])

        # Optimal solve with eval strictly better than reported MUST still fail (contradicts optimality).
        v_optimal = check_solutions.classify_eval({
            "status": "ok", "n_obj": 1, "objsense": "min",
            "raw": _eval(obj_eval=1.0, obj_diff=99999.0),
            "polished": _eval(obj_eval=1.0, obj_diff=99999.0),
        }, 100000.0, reported_status="optimal")
        self.assertEqual(v_optimal["tier"], "fail")
        self.assertFalse(v_optimal["flags"]["obj_ok"])

        # Zero-objective model (n_obj == 0) never accepts conservative slack.
        v_noobj = check_solutions.classify_eval({
            "status": "ok", "n_obj": 0, "objsense": "min",
            "raw": _eval(obj_eval=0.0, obj_diff=5.0),
            "polished": _eval(obj_eval=0.0, obj_diff=5.0),
        }, 5.0, reported_status="time_limit")
        self.assertEqual(v_noobj["tier"], "fail")

    def test_non_ok_tiers_follow_dispute_3(self):
        for st in ("missing_primal", "missing_file", "sol_error"):
            v_miss = check_solutions.classify_eval({"status": st, "reason": "bad"}, 5.0, sol_export_error="oops")
            self.assertEqual(v_miss["tier"], "missing", st)
            self.assertIn("sol_export_error: oops", v_miss["reason"])
            v_no = check_solutions.classify_eval({"status": st, "reason": "bad"}, None)
            self.assertEqual(v_no["tier"], "no_incumbent", st)
        self.assertEqual(
            check_solutions.classify_eval({"status": "unsupported", "reason": "n_cc=1"}, 5.0)["tier"],
            "unsupported",
        )
        for st in ("error", "timeout"):
            self.assertEqual(
                check_solutions.classify_eval({"status": st, "reason": "boom"}, 5.0)["tier"],
                "check_error",
                st,
            )

    def test_check_one_nonzero_exit_and_invalid_json_give_check_error(self):
        with tempfile.TemporaryDirectory() as d:
            nl = Path(d) / "m.nl"
            sol = Path(d) / "m.sol"
            nl.write_text("")
            sol.write_text("")
            bad_bin = Path(d) / "bad_checker.sh"
            bad_bin.write_text("#!/bin/sh\necho 'boom' >&2\nexit 1\n")
            bad_bin.chmod(0o755)
            res = check_solutions.check_one(nl, sol, reported_obj=1.0, checker=bad_bin)
            self.assertEqual(res["tier"], "check_error")
            self.assertIn("boom", res["reason"])

            garbled_bin = Path(d) / "garbled_checker.sh"
            garbled_bin.write_text("#!/bin/sh\necho '{not-json'\nexit 0\n")
            garbled_bin.chmod(0o755)
            res2 = check_solutions.check_one(nl, sol, reported_obj=1.0, checker=garbled_bin)
            self.assertEqual(res2["tier"], "check_error")
            self.assertIn("invalid nl_check JSON", res2["reason"])


class BenchAndMetricsIntegrationTest(unittest.TestCase):
    def test_only_primal_fail_promotes_to_wrong_in_classify(self):
        ref = {"objsense": "min", "primalbound": "10", "dualbound": "9"}
        rec = {"status": "time_limit", "objective": 11.0, "bound": 9.5, "killed": False,
               "primal_check": {"tier": "fail", "reason": "cons_jac=0.1"}}
        self.assertEqual(bench.classify(rec, ref), "wrong")

        for ok_tier in ("zero_fp", "minlplib", "solver", "marginal", "missing",
                        "no_incumbent", "unsupported", "check_error"):
            rec["primal_check"] = {"tier": ok_tier}
            self.assertEqual(bench.classify(rec, ref), "limit", ok_tier)

        # Conservative epigraph slack stays limit if obj_eval >= max(db, solver bound),
        # but becomes wrong if obj_eval contradicts either dual bound.
        rec_cons = {
            "status": "time_limit", "objective": 20.0, "bound": 9.5, "killed": False,
            "primal_check": {
                "tier": "zero_fp", "tier_vector": "polished", "objsense": "min",
                "flags": {"obj_ok": True, "obj_conservative": True},
                "polished": _eval(obj_eval=10.5, obj_diff=9.5),
            },
        }
        self.assertEqual(bench.classify(rec_cons, ref), "limit")
        rec_cons["primal_check"]["polished"] = _eval(obj_eval=9.2, obj_diff=10.8)  # beats solver bound 9.5
        self.assertEqual(bench.classify(rec_cons, ref), "wrong")
        rec_cons["bound"] = 8.0
        rec_cons["primal_check"]["polished"] = _eval(obj_eval=8.5, obj_diff=11.5)  # beats ref dualbound 9.0
        self.assertEqual(bench.classify(rec_cons, ref), "wrong")

    def test_known_wrong_does_not_exempt_candidate_only_primal_fail(self):
        base_row = {
            "instance": "x1", "objsense": "min", "ref_primal": "10", "ref_dual": "10",
            "base_class": "wrong", "base_status": "optimal", "base_time": "1.0",
            "base_objective": "9.0", "base_bound": "9.0", "base_nodes": "1",
            "cand_class": "wrong", "cand_status": "optimal", "cand_time": "1.0",
            "cand_objective": "9.0", "cand_bound": "9.0", "cand_nodes": "1",
        }
        noise = {"limits": {"60": {"s": 0.02, "r": 0.01, "flaky": [], "nondeterministic": [], "known_wrong": ["x1"]}}}

        # Candidate-only primal fail must stay unexplained (blocks merge).
        r_cand_fail = {**base_row, "base_primal_tier": "solver", "cand_primal_tier": "fail"}
        d1 = metrics.recommend([([r_cand_fail], 60.0)], ["x1"], "G", noise)
        self.assertEqual(d1["correctness"]["wrong_unexplained"], ["x1"])
        self.assertEqual(d1["correctness"]["wrong_known"], [])

        # Shared primal fail in both arms on a known_wrong instance with matching obj/bound is exempted.
        r_both_fail = {**base_row, "base_primal_tier": "fail", "cand_primal_tier": "fail"}
        d2 = metrics.recommend([([r_both_fail], 60.0)], ["x1"], "G", noise)
        self.assertEqual(d2["correctness"]["wrong_unexplained"], [])
        self.assertEqual(d2["correctness"]["wrong_known"], ["x1"])

    def test_solve_commands_in_save_and_legacy_modes(self):
        usage = mock.Mock(ru_utime=0.1, ru_stime=0.0, ru_minflt=1)
        with tempfile.TemporaryDirectory() as d:
            fake_nl_dir = Path(d) / "nl"
            fake_nl_dir.mkdir()
            (fake_nl_dir / "case.nl").write_text("g3 0 1 0\n")
            with mock.patch.object(bench, "DATA", Path(d)), \
                 mock.patch.object(bench, "wait_with_usage", return_value=(0, False, usage)), \
                 mock.patch.object(bench.subprocess, "Popen") as popen:
                # SCIP save_solutions=True -> -AMPL mode with symlink + display/statistics
                run_scip = {"solver": "scip", "time_limit": 60, "memory_mb": 16000, "dir": d,
                            "scip_deps": "/deps", "save_solutions": True,
                            "arms": {"cand": {"build": "/build", "opts": {}}}}
                work = Path(d) / "work/case.cand"
                work.mkdir(parents=True)
                (work / "case.sol").write_text("stale")
                bench.solve({"name": "case", "arm": "cand"}, run_scip)
                cmd = popen.call_args.args[0]
                self.assertEqual(cmd, ["/build/build/bin/scip", str(work / "case.nl"), "-AMPL"])
                self.assertTrue((work / "case.nl").is_symlink())
                self.assertIn("display/statistics = TRUE", (work / "scip.set").read_text())
                self.assertFalse((work / "case.sol").exists())

                # SCIP save_solutions=False -> legacy -c mode
                run_scip["save_solutions"] = False
                bench.solve({"name": "case", "arm": "cand"}, run_scip)
                cmd_legacy = popen.call_args.args[0]
                self.assertIn("-c", cmd_legacy)
                self.assertNotIn("-AMPL", cmd_legacy)

                # Discopt save_solutions=True -> passes sol_path and unlinks stale result.json & .sol
                run_disc = {"solver": "discopt", "time_limit": 30, "dir": d,
                            "save_solutions": True,
                            "arms": {"cand": {"build": "/build", "opts": {}}}}
                (work / "result.json").write_text('{"status":"stale"}')
                (work / "case.sol").write_text("stale")
                bench.solve({"name": "case", "arm": "cand"}, run_disc)
                cmd_disc = popen.call_args.args[0]
                self.assertEqual(cmd_disc[-1], str(work / "case.sol"))
                self.assertFalse((work / "result.json").exists())
                self.assertFalse((work / "case.sol").exists())

    def test_run_bench_packs_and_reports_even_when_checker_fails_and_clears_stale_jsonl(self):
        with tempfile.TemporaryDirectory() as d:
            home = Path(d)
            data = home / "minlplib"
            (data / "nl").mkdir(parents=True)
            (data / "nl/case.nl").write_text("")
            out = home / "run1"
            out.mkdir()
            (out / "primal_check.jsonl").write_text('{"stale": true}\n')

            pack_mock = mock.Mock(return_value=2)
            report_mock = mock.Mock()
            replacements = {
                "HOME": home, "DATA": data,
                "load_set": mock.Mock(return_value=["case"]),
                "resolve": mock.Mock(return_value="a" * 40),
                "recipe": mock.Mock(return_value="recipe-1"),
                "deps": mock.Mock(return_value=["pkg"]),
                "build": mock.Mock(return_value=Path("/build")),
                "git": mock.Mock(return_value="commit"),
                "solve": mock.Mock(side_effect=lambda t, r: {**t, "wall": 0.1, "status": "optimal"}),
                "build_checker": mock.Mock(side_effect=RuntimeError("no compiler")),
                "pack_run_solutions": pack_mock,
                "check_run": mock.Mock(side_effect=RuntimeError("checker crashed")),
                "report": report_mock,
            }
            args = argparse.Namespace(
                solver="scip", set="test", base="baseline", cand="cand", time_limit=60,
                memory_mb=16000, workers=1, base_opt=[], cand_opt=[], out=str(out),
                feature=None, affected=None, no_save_solutions=False, no_check_solutions=False,
            )
            with mock.patch.multiple(bench, **replacements), redirect_stdout(StringIO()):
                bench.run_bench(args)

            self.assertFalse((out / "primal_check.jsonl").exists())
            pack_mock.assert_called_once_with(out)
            report_mock.assert_called_once_with(out)
            meta = json.loads((out / "run.json").read_text())
            self.assertIn("checker crashed", meta["primal_check_error"])

    def test_parse_scip_records_orig_sol_infeasible_warning(self):
        clean = "SCIP Status        : problem is solved [optimal solution found]\nPrimal Bound       : +1.0\n"
        self.assertNotIn("orig_sol_infeasible", bench.parse_scip(clean))
        warn = clean + "best solution is not feasible in original problem\n"
        self.assertTrue(bench.parse_scip(warn)["orig_sol_infeasible"])

    def test_report_includes_primal_columns_flags_term_scale_rescues_and_escaping(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            run = {
                "solver": "scip", "set": "smoke", "instances": ["a", "b"], "time_limit": 60,
                "workers": 1, "arms": {"base": {"ref": "b", "sha": "0" * 40, "opts": {}},
                                       "cand": {"ref": "c", "sha": "1" * 40, "opts": {}}},
                "host": "test",
            }
            (out / "run.json").write_text(json.dumps(run))
            recs = [
                {"name": "a", "arm": "base", "wall": 1.0, "status": "optimal", "objective": 10.0,
                 "bound": 10.0, "nodes": 1, "features": {}},
                {"name": "a", "arm": "cand", "wall": 1.0, "status": "optimal", "objective": 10.0,
                 "bound": 10.0, "nodes": 1, "features": {}},
                {"name": "b", "arm": "base", "wall": 1.0, "status": "optimal", "objective": 10.0,
                 "bound": 10.0, "nodes": 1, "features": {}},
                {"name": "b", "arm": "cand", "wall": 1.0, "status": "optimal", "objective": 10.0,
                 "bound": 10.0, "nodes": 1, "features": {}},
            ]
            (out / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in recs))
            pchecks = [
                # a.base: raw_tier=fail rescued by admissible polish -> zero_fp
                {"name": "a", "arm": "base", "status": "ok", "tier": "zero_fp", "tier_vector": "polished",
                 "raw_tier": "fail", "polished_tier": "zero_fp",
                 "flags": {"zero_fp": True, "minlplib": True, "solver": True, "marginal": True,
                           "obj_ok": True, "term_scale_only": False},
                 "raw": _eval(cons_abs=1.0, cons_rel=1.0, cons_jac=1.0, int_viol=1e-6),
                 "polished": _eval()},
                # a.cand: fail with pipe and newline in reason
                {"name": "a", "arm": "cand", "status": "ok", "tier": "fail", "tier_vector": "raw",
                 "raw_tier": "fail", "polished_tier": "fail", "reason": "cons_jac=0.05|bad\nline2",
                 "raw": _eval(cons_abs=0.05, cons_jac=0.05), "polished": _eval(cons_abs=0.05, cons_jac=0.05)},
                # b.base: passes on term scale only (max_cons_rel > 1e-4)
                {"name": "b", "arm": "base", "status": "ok", "tier": "solver", "tier_vector": "raw",
                 "raw_tier": "solver", "polished_tier": "fail",
                 "flags": {"zero_fp": False, "minlplib": False, "solver": True, "marginal": True,
                           "obj_ok": True, "term_scale_only": True},
                 "raw": _eval(cons_abs=0.5, cons_rel=0.5, cons_jac=5e-7),
                 "polished": _eval(cons_abs=1.0, cons_rel=1.0, cons_jac=1.0)},
                # b.cand: check_error
                {"name": "b", "arm": "cand", "status": "timeout", "tier": "check_error",
                 "tier_vector": None, "reason": "nl_check timed out"},
            ]
            (out / "primal_check.jsonl").write_text("".join(json.dumps(r) + "\n" for r in pchecks))

            # Add one real exported .sol and one failed metadata-only entry.
            notable = out / "notable_solutions"
            notable.mkdir()
            (notable / "a.base.sol").write_text("objvar 10\n")
            (notable / "a.base.meta.json").write_text(json.dumps({"minlplib_sol": "a.base.sol"}))
            (notable / "b.base.meta.json").write_text(json.dumps({"minlplib_export_error": "boom"}))

            orig_ref = bench.reference
            bench.reference = lambda: {
                "a": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
                "b": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
            }
            try:
                with redirect_stdout(StringIO()):
                    bench.report(out)
            finally:
                bench.reference = orig_ref

            summary = json.loads((out / "summary.json").read_text())
            self.assertEqual(summary["classes"]["solved"], [2, 1])
            self.assertEqual(summary["classes"]["wrong"], [0, 1])
            self.assertEqual(summary["primal_check"]["check_error"], [0, 1])
            report_md = (out / "report.md").read_text()
            self.assertIn("### Primal solution check", report_md)
            self.assertIn("cons_jac=0.05\\|bad line2", report_md)
            self.assertIn("passed after admissible polishing", report_md)
            self.assertIn("pass on the term scale only", report_md)
            self.assertIn("Exported 1 notable solution file(s)", report_md)
            with open(out / "instances.csv") as f:
                rows = {r["instance"]: r for r in csv.DictReader(f)}
            self.assertEqual(rows["a"]["base_primal_tier"], "zero_fp")
            self.assertEqual(rows["a"]["base_primal_vector"], "polished")
            # Numeric CSV columns are consistently from raw vector (1.0, not polished 0.0).
            self.assertEqual(float(rows["a"]["base_primal_max_viol_abs"]), 1.0)
            self.assertEqual(rows["b"]["cand_primal_tier"], "check_error")


class DiscoptExportAndCollectTest(unittest.TestCase):
    def test_extract_nl_vector_ignores_auxiliaries_and_rejects_missing(self):
        class FakeRep:
            def var_names(self): return ["x0", "x1"]
            def var_shapes(self): return [(), (2,)]
        class FakeModel:
            _nl_repr = FakeRep()

        vec = discopt_worker._extract_nl_vector(
            FakeModel(), {"x0": 1.25, "x1": [2.0, -3.5], "_gdp_aux_0": 1.0}, nvar=3)
        self.assertEqual(vec, [1.25, 2.0, -3.5])

        with self.assertRaisesRegex(ValueError, "missing original .nl variable"):
            discopt_worker._extract_nl_vector(FakeModel(), {"x0": 1.25}, nvar=3)

        with self.assertRaisesRegex(ValueError, "non-finite"):
            discopt_worker._extract_nl_vector(FakeModel(), {"x0": float("nan"), "x1": [0.0, 0.0]}, nvar=3)

    def test_write_ampl_sol_uses_scip_options_header_and_objno(self):
        vals = [0.0, -0.0, 1.0 / 3.0, -42.5]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "test.sol"
            discopt_worker._write_ampl_sol(str(p), "optimal", 2, vals)
            lines = p.read_text().splitlines()
            self.assertEqual(lines[:11], ["optimal", "", "Options", "3", "0", "1", "0", "2", "0", "4", "4"])
            self.assertEqual(lines[11], "0")
            self.assertEqual(lines[12], "0")
            self.assertEqual(lines[-1], "objno 0 0")

    def test_improves_reference_requires_reference_row(self):
        self.assertFalse(check_solutions._improves_reference(1.0, {}))
        self.assertFalse(check_solutions._improves_reference(None, {"objsense": "min", "primalbound": "10"}))
        self.assertTrue(check_solutions._improves_reference(5.0, {"objsense": "min", "primalbound": ""}))
        self.assertTrue(check_solutions._improves_reference(9.0, {"objsense": "min", "primalbound": "10"}))
        self.assertFalse(check_solutions._improves_reference(10.0, {"objsense": "min", "primalbound": "10"}))

    def test_check_run_refuses_missing_results_or_solution_sources(self):
        with tempfile.TemporaryDirectory() as d:
            run_dir = Path(d)
            with self.assertRaisesRegex(RuntimeError, "missing results.jsonl"):
                check_solutions.check_run(run_dir)
            (run_dir / "results.jsonl").write_text(json.dumps({"name": "a", "arm": "base", "objective": 1.0}) + "\n")
            with self.assertRaisesRegex(RuntimeError, "no solution source"):
                check_solutions.check_run(run_dir)

    def test_collect_notable_solutions_tiers_and_safety(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d) / "notable", Path(d) / "solutions"
            src.mkdir()
            (src / "tls12.cand.sol").write_text("objvar 93.8\nx25 1\n")
            (src / "tls12.cand.meta.json").write_text(json.dumps({
                "instance": "tls12", "arm": "cand", "solver": "scip",
                "tier": "zero_fp", "reasons": ["improves_primalbound"], "minlplib_sol": "tls12.cand.sol",
            }))
            # Solver-tier points must NOT be curated into report/solutions/.
            (src / "solv.cand.sol").write_text("objvar 1\nx1 1\n")
            (src / "solv.cand.meta.json").write_text(json.dumps({
                "instance": "solv", "arm": "cand", "solver": "scip",
                "tier": "solver", "reasons": ["improves_primalbound"], "minlplib_sol": "solv.cand.sol",
            }))
            # Path traversal metadata must be rejected.
            (src / "evil.cand.meta.json").write_text(json.dumps({
                "instance": "../evil", "arm": "cand", "solver": "scip",
                "tier": "minlplib", "reasons": ["improves_primalbound"], "minlplib_sol": "tls12.cand.sol",
            }))
            # Oversized (> 5 MB) file must be skipped.
            big = src / "big.cand.sol"
            big.write_bytes(b"x 1\n" * (1_400_000))
            (src / "big.cand.meta.json").write_text(json.dumps({
                "instance": "big", "arm": "cand", "solver": "scip",
                "tier": "minlplib", "reasons": ["improves_primalbound"], "minlplib_sol": "big.cand.sol",
            }))

            copied = collect.collect_notable_solutions(src, "999", solutions_dir=dst)
            self.assertEqual([p.name for p in copied], ["tls12.scip.999.cand.sol"])
            self.assertTrue((dst / "tls12.scip.999.cand.meta.json").is_file())


@unittest.skipUnless(HAS_ASL and HAS_MINLPLIB, "requires local ampl-asl (scip-deps) and MINLPLib .nl data")
class LiveNlCheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.checker = check_solutions.build_checker(bin_dir=Path(cls._tmp.name) / "bin")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def _run(self, inst, vec=None, sol_path=None, reported_obj=None, **kw):
        nl = NL_DIR / f"{inst}.nl"
        with tempfile.TemporaryDirectory() as d:
            if sol_path is None:
                sol_path = Path(d) / "pt.f64"
                sol_path.write_bytes(struct.pack(f"<{len(vec)}d", *vec))
                return check_solutions.check_one(nl, sol_path, reported_obj=reported_obj,
                                                 raw_f64=True, checker=self.checker, **kw)
            return check_solutions.check_one(nl, sol_path, reported_obj=reported_obj,
                                             raw_f64=False, checker=self.checker, **kw)

    def test_nl_check_compiles_cleanly_with_werror_and_hashed_name(self):
        self.assertRegex(self.checker.name, r"^nl_check-[0-9a-f]{16}$")
        self.assertFalse(self.checker.with_suffix(".sha256").exists())
        cc = check_solutions.find_c_compiler(check_solutions.SCIP_DEPS)
        deps = check_solutions.SCIP_DEPS
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "nl_check_werror"
            p = subprocess.run([
                cc, "-O2", "-Wall", "-Wextra", "-Werror",
                f"-I{deps / 'include/asl'}", str(check_solutions.CHECKER_SRC),
                f"-L{deps / 'lib'}", f"-Wl,-rpath,{deps / 'lib'}", "-lasl", "-lm", "-o", str(out),
            ], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr or p.stdout)

    def test_positive_negative_and_truncated_sol_on_alan(self):
        # Known exact optimum of alan.nl: x0..x3 = (0.375, 0, 0.525, 0.1), b4..b7 = (1, 0, 1, 1), obj = 2.925
        opt = [0.375, 0.0, 0.525, 0.1, 1.0, 0.0, 1.0, 1.0]
        res = self._run("alan", opt, reported_obj=2.925)
        self.assertIn(res["tier"], ("zero_fp", "minlplib"))
        self.assertTrue(res["flags"]["minlplib"] and res["flags"]["obj_ok"])

        # Round-trip through discopt_worker's Options 3 / 0 1 0 format.
        with tempfile.TemporaryDirectory() as d:
            sol = Path(d) / "alan.sol"
            discopt_worker._write_ampl_sol(str(sol), "optimal", 7, opt)
            res_sol = self._run("alan", sol_path=sol, reported_obj=2.925)
            self.assertIn(res_sol["tier"], ("zero_fp", "minlplib"))

            # Truncated .sol missing trailing objno line -> sol_error -> missing (NOT fail!).
            trunc = Path(d) / "trunc.sol"
            lines = sol.read_text().splitlines()[:-1]
            trunc.write_text("\n".join(lines) + "\n")
            res_trunc = self._run("alan", sol_path=trunc, reported_obj=2.925)
            self.assertEqual(res_trunc["status"], "sol_error")
            self.assertEqual(res_trunc["tier"], "missing")

        # Fractional binary must fail (polishing must NOT rescue it).
        frac = [0.375, 0.0, 0.525, 0.1, 0.5, 0.0, 1.0, 1.0]
        res_frac = self._run("alan", frac, reported_obj=2.925)
        self.assertEqual(res_frac["tier"], "fail")
        self.assertAlmostEqual(res_frac["raw"]["max_int_viol"], 0.5)

        # Swapped columns violate constraints.
        swapped = [0.0, 0.375, 0.525, 0.1, 1.0, 0.0, 1.0, 1.0]
        res_swap = self._run("alan", swapped, reported_obj=2.925)
        self.assertEqual(res_swap["tier"], "fail")
        self.assertGreater(res_swap["raw"]["max_cons_abs"], 0.1)

        # Wrong reported objective fails even on a feasible point.
        res_obj = self._run("alan", opt, reported_obj=1.0)
        self.assertEqual(res_obj["tier"], "fail")
        self.assertFalse(res_obj["flags"]["obj_ok"])

    def test_logical_constraint_nl_is_unsupported_not_fail(self):
        # Crafted minimal .nl header with 1 logical constraint (line 1 field 6 = 1).
        nl_text = (
            "g3 0 1 0\n"
            " 1 0 1 0 0 1\n"
            " 0 0\n"
            " 0 0\n"
            " 0 0 0\n"
            " 0 0 0 1\n"
            " 0 0 0 0 0\n"
            " 0 0\n"
            " 0 0\n"
            " 0 0 0 0 0\n"
            "L0\nn1\n"
            "O0 0\nn0\n"
            "b\n3\n"
        )
        with tempfile.TemporaryDirectory() as d:
            nl = Path(d) / "logic.nl"
            sol = Path(d) / "logic.sol"
            nl.write_text(nl_text)
            discopt_worker._write_ampl_sol(str(sol), "optimal", 0, [0.0])
            res = check_solutions.check_one(nl, sol, reported_obj=0.0, checker=self.checker)
            self.assertEqual(res["status"], "unsupported")
            self.assertEqual(res["tier"], "unsupported")

    def test_memory_limit_exceeded_maps_to_check_error(self):
        big_nl = NL_DIR / "acopf_caseactivsg70k_qcqp.nl"
        if not big_nl.is_file():
            self.skipTest("acopf_caseactivsg70k_qcqp.nl not present")
        with tempfile.TemporaryDirectory() as d:
            with open(big_nl, "rb") as f:
                f.readline()
                nvar = int(f.readline().split()[0])
            pt = Path(d) / "zero.f64"
            pt.write_bytes(b"\x00" * (8 * nvar))
            res = check_solutions.check_one(big_nl, pt, reported_obj=0.0, raw_f64=True,
                                            checker=self.checker, memory_mb=32)
            self.assertEqual(res["tier"], "check_error")

    def test_export_minlplib_objvar_rules_on_prob06_and_camcns(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            with zipfile.ZipFile(ZIP_PATH) as z:
                (d / "prob06.col").write_bytes(z.read("minlplib/nl/prob06.col"))
                (d / "camcns.col").write_bytes(z.read("minlplib/nl/camcns.col"))

            # prob06.col already contains "objvar": must NOT emit a duplicate objvar line.
            col_prob06 = [ln.strip() for ln in (d / "prob06.col").read_text().splitlines() if ln.strip()]
            self.assertIn("objvar", col_prob06)
            pt_prob06 = d / "prob06.f64"
            pt_prob06.write_bytes(struct.pack(f"<{len(col_prob06)}d", *([1.0] * len(col_prob06))))
            out_prob06 = d / "prob06.minlplib.sol"
            check_solutions.export_minlplib_sol(
                NL_DIR / "prob06.nl", pt_prob06, d / "prob06.col", out_prob06,
                use_polished=False, raw_f64=True, checker=self.checker,
            )
            objvar_lines = [ln for ln in out_prob06.read_text().splitlines() if ln.startswith("objvar ")]
            self.assertEqual(len(objvar_lines), 1)

            # camcns has n_obj == 0: must NOT emit a synthetic objvar line.
            col_camcns = [ln.strip() for ln in (d / "camcns.col").read_text().splitlines() if ln.strip()]
            pt_camcns = d / "camcns.f64"
            pt_camcns.write_bytes(struct.pack(f"<{len(col_camcns)}d", *([1.0] * len(col_camcns))))
            out_camcns = d / "camcns.minlplib.sol"
            check_solutions.export_minlplib_sol(
                NL_DIR / "camcns.nl", pt_camcns, d / "camcns.col", out_camcns,
                use_polished=False, raw_f64=True, checker=self.checker,
            )
            self.assertFalse(any(ln.startswith("objvar ") for ln in out_camcns.read_text().splitlines()))

    def test_sos1_violation_detected_on_water3(self):
        res = self._run("water3", [1.0] * 195)
        self.assertEqual(res["n_sos"], 14)
        self.assertEqual(res["tier"], "fail")
        self.assertAlmostEqual(res["raw"]["max_sos_viol"], 1.0)

    def test_domain_errors_trapped_cleanly(self):
        res_obj = self._run("cesam2cent", [-1.0] * 316)
        self.assertEqual(res_obj["tier"], "fail")
        self.assertTrue(res_obj["raw"]["obj_error"])
        self.assertGreater(res_obj["raw"]["eval_errors"], 0)

        res_con = self._run("camcns", [-1.0] * 280)
        self.assertEqual(res_con["tier"], "fail")
        self.assertGreater(res_con["raw"]["eval_errors"], 0)
        self.assertIsNotNone(res_con["raw"]["first_error_con"])

    def test_check_run_packing_partial_work_and_offline_recheck(self):
        with tempfile.TemporaryDirectory() as d:
            run_dir = Path(d) / "run"
            col_dir = Path(d) / "col"
            col_dir.mkdir(parents=True)
            with zipfile.ZipFile(ZIP_PATH) as z:
                (col_dir / "alan.col").write_bytes(z.read("minlplib/nl/alan.col"))

            run_dir.mkdir(parents=True)
            (run_dir / "run.json").write_text(json.dumps({
                "solver": "scip", "arms": {"base": {"sha": "a" * 40}, "cand": {"sha": "b" * 40}},
            }))
            work_base = run_dir / "work/alan.base"
            work_cand = run_dir / "work/alan.cand"
            work_base.mkdir(parents=True)
            work_cand.mkdir(parents=True)
            opt = [0.375, 0.0, 0.525, 0.1, 1.0, 0.0, 1.0, 1.0]
            near_opt = [0.375, 0.0, 0.525, 0.1, 1.0 - 1e-10, 0.0, 1.0, 1.0]
            discopt_worker._write_ampl_sol(str(work_base / "alan.sol"), "optimal", 7, near_opt)
            discopt_worker._write_ampl_sol(str(work_cand / "alan.sol"), "optimal", 7, opt)
            recs = [
                {"name": "alan", "arm": "base", "status": "optimal", "objective": 2.925},
                {"name": "alan", "arm": "cand", "status": "optimal", "objective": 2.925},
            ]
            (run_dir / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in recs))
            data_dir = Path(d) / "data"
            data_dir.mkdir()
            (data_dir / "instancedata.csv").write_text("name;objsense;primalbound;dualbound\nalan;min;5.0;2.0\n")

            summary = check_solutions.check_run(run_dir, nl_dir=NL_DIR, col_dir=col_dir,
                                                data_dir=data_dir, workers=2, checker=self.checker)
            self.assertEqual(summary["checked"], 2)
            self.assertEqual(summary["exported_notable"], 2)
            self.assertTrue((run_dir / "solutions.tar.gz").is_file())
            with tarfile.open(run_dir / "solutions.tar.gz", "r:gz") as tf:
                self.assertEqual(sorted(tf.getnames()), ["alan.base.sol", "alan.cand.sol"])
            sol_text = (run_dir / "notable_solutions/alan.base.sol").read_text()
            self.assertTrue(sol_text.startswith("objvar 2.925"))
            self.assertIn("b6 1\n", sol_text)
            self.assertNotIn(" 0\n", sol_text)

            # Partial work/ (delete alan.base only): archive-only alan.base must be checked AND preserved!
            shutil.rmtree(work_base)
            summary_partial = check_solutions.check_run(run_dir, nl_dir=NL_DIR, col_dir=col_dir,
                                                        data_dir=data_dir, workers=2, checker=self.checker)
            self.assertEqual(summary_partial["checked"], 2)
            self.assertEqual(summary_partial["counts"], summary["counts"])
            with tarfile.open(run_dir / "solutions.tar.gz", "r:gz") as tf:
                self.assertEqual(sorted(tf.getnames()), ["alan.base.sol", "alan.cand.sol"])

            # Delete work/ completely and re-run check_run offline purely from solutions.tar.gz.
            shutil.rmtree(run_dir / "work")
            summary_offline = check_solutions.check_run(run_dir, nl_dir=NL_DIR, col_dir=col_dir,
                                                        data_dir=data_dir, workers=2, checker=self.checker)
            self.assertEqual(summary_offline["checked"], 2)
            self.assertEqual(summary_offline["counts"], summary["counts"])


if __name__ == "__main__":
    unittest.main()
