import argparse
import csv
import json
import os
import resource
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import bench


USAGE = resource.struct_rusage((12.5, 0.75) + (0,) * 4 + (321,) + (0,) * 9)


def no_wait(test):
    """Popen is mocked, so there is no process to wait for: return a fixed exit and usage."""
    patch = mock.patch.object(bench, "wait_with_usage", return_value=(0, False, USAGE))
    test.addCleanup(patch.stop)
    return patch.start()


class LaunchTest(unittest.TestCase):
    def setUp(self):
        self.wait = no_wait(self)

    def launch(self, solver):
        with tempfile.TemporaryDirectory() as d:
            run = {"solver": solver, "time_limit": 60, "memory_mb": 16000, "dir": d, "scip_deps": "/deps",
                   "arms": {"cand": {"build": "/build", "opts": {}}}}
            with mock.patch.object(bench.subprocess, "Popen") as popen:
                bench.solve({"name": "case", "arm": "cand"}, run)
            return popen.call_args

    def test_solvers_start_directly_with_one_thread_in_their_libraries(self):
        for solver, executable in (("discopt", "/build/venv/bin/python"), ("scip", "/build/build/bin/scip")):
            with self.subTest(solver=solver):
                call = self.launch(solver)
                self.assertEqual(call.args[0][0], executable)
                for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
                    self.assertEqual(call.kwargs["env"][key], "1")

    def test_scip_prints_the_statistics_after_the_solve(self):
        cmd = self.launch("scip").args[0]
        self.assertLess(cmd.index("optimize"), cmd.index("display statistics"))
        self.assertLess(cmd.index("display statistics"), cmd.index("quit"))

    def test_refusal_lines_add_a_refusals_key_and_change_nothing_else(self):
        data = Path(__file__).parent / "data"
        markers = (data / "termwise_scip_markers.txt").read_text()
        statistics = (data / "scip_statistics_tspn05.txt").read_text()
        log = markers + statistics
        refused = markers + "[chordalshor] refused: no positive accepted-point infeasibility margin\n" + statistics

        def record(text):
            with tempfile.TemporaryDirectory() as d:
                run = {"solver": "scip", "time_limit": 60, "memory_mb": 16000, "dir": d, "scip_deps": "/deps",
                       "arms": {"cand": {"build": "/build", "opts": {}}}}
                with mock.patch.object(bench.subprocess, "Popen") as popen:
                    popen.side_effect = lambda *args, **kw: kw["stdout"].write(text) and popen.return_value
                    rec = bench.solve({"name": "case", "arm": "cand"}, run)
            del rec["wall"]
            return rec

        plain, with_refusal = record(log), record(refused)
        self.assertNotIn("refusals", plain)
        self.assertEqual(with_refusal.pop("refusals"),
                         {"chordalshor": "no positive accepted-point infeasibility margin"})
        self.assertEqual(with_refusal, plain)
        self.assertEqual((plain["status"], set(plain["features"])), ("time_limit", {"termwiseconvexity"}))

    def test_discopt_command_environment_and_hard_limit_are_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            options = {"DISCOPT_TEST_OPTION": "1"}
            run = {"solver": "discopt", "time_limit": 12.5, "dir": d,
                   "arms": {"cand": {"build": "/build", "opts": options}}}
            with mock.patch.object(bench.subprocess, "Popen") as popen:
                rec = bench.solve({"name": "case", "arm": "cand"}, run)
            work = Path(d) / "work/case.cand"
            self.assertEqual(popen.call_args.args[0], [
                "/build/venv/bin/python", str(bench.ROOT / "solvers/discopt_worker.py"),
                str(bench.DATA / "nl/case.nl"), "12.5", str(work / "result.json")])
            self.assertEqual(popen.call_args.kwargs["env"], bench.clean_env(options))
            self.wait.assert_called_once_with(popen.return_value, 48.75)
        self.assertEqual((rec["user_time"], rec["system_time"], rec["minor_faults"]), (12.5, 0.75, 321))


class WaitTest(unittest.TestCase):
    def start(self, code, **kw):
        return subprocess.Popen([sys.executable, "-c", code], start_new_session=True, **kw)

    def test_a_finished_solve_reports_its_exit_code_and_resource_usage(self):
        # Touching 50 MB of new memory needs thousands of minor page faults.
        rc, killed, usage = bench.wait_with_usage(self.start("import sys; b = bytearray(50 << 20); sys.exit(3)"), 30)
        self.assertEqual((rc, killed), (3, False))
        self.assertGreater(usage.ru_minflt, 5000)
        self.assertGreater(usage.ru_utime + usage.ru_stime, 0)

    def test_a_solve_past_the_limit_is_killed_with_its_process_group_and_keeps_its_usage(self):
        p = self.start("import subprocess, time; print(subprocess.Popen(['sleep', '30']).pid, flush=True); time.sleep(30)",
                       stdout=subprocess.PIPE, text=True)
        grandchild = int(p.stdout.readline())  # it runs before the limit starts
        p.stdout.close()
        t0 = time.monotonic()
        rc, killed, usage = bench.wait_with_usage(p, 0.5)
        self.assertEqual((rc, killed), (-9, True))
        self.assertLess(time.monotonic() - t0, 10)
        self.assertGreater(usage.ru_utime + usage.ru_stime, 0)  # the kernel reports a killed solve's usage too

        def running():  # a killed process may stay a zombie until its new parent reaps it
            try:
                return Path(f"/proc/{grandchild}/stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
            except FileNotFoundError:
                return False
        deadline = time.monotonic() + 5
        while running() and time.monotonic() < deadline:
            time.sleep(0.05)
        self.assertFalse(running(), "the solve's process group outlived the kill")


class DepsTest(unittest.TestCase):
    def test_deps_names_the_package_lines_the_recipe_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            lock = Path(d) / "scip-deps.lock"
            lock.write_text("# platform: linux-64\n@EXPLICIT\n"
                            "https://conda.anaconda.org/conda-forge/linux-64/libblas-3.9.0-20_linux64_blis.conda#0a1b\n"
                            "https://conda.anaconda.org/conda-forge/linux-64/mumps-seq-5.8.2-h1.conda#2c3d\n")
            with mock.patch.object(bench, "DEPS_LOCK", lock):
                self.assertEqual(bench.deps("scip"),
                                 ["libblas-3.9.0-20_linux64_blis.conda", "mumps-seq-5.8.2-h1.conda"])
                first = bench.recipe("scip")
                lock.write_text(lock.read_text().replace("5.8.2", "5.8.1"))
                self.assertNotEqual(bench.recipe("scip"), first)


class SetNameTest(unittest.TestCase):
    def test_load_set_accepts_affected_lists_and_rejects_other_paths(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(bench, "ROOT", Path(d)):
            (Path(d) / "sets/affected").mkdir(parents=True)
            (Path(d) / "sets/full.txt").write_text("a\n# note\nb\n")
            (Path(d) / "sets/affected/scip-x.txt").write_text("b\n")
            self.assertEqual(bench.load_set("full"), ["a", "b"])
            self.assertEqual(bench.load_set("affected/scip-x"), ["b"])
            for bad in ("affected/absent", "../full", "other/full"):
                with self.subTest(bad=bad), self.assertRaisesRegex(SystemExit, "unknown test set"):
                    bench.load_set(bad)


class SideBySideRunTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        data = self.home / "minlplib"
        (data / "nl").mkdir(parents=True)
        for name in ("case", "other"):
            (data / f"nl/{name}.nl").touch()
        lists = {"test": ["case", "other"], "affected/scip-x": ["case"], "affected/scip-bad": ["absent"]}
        replacements = {
            "HOME": self.home, "DATA": data,
            "load_set": mock.Mock(side_effect=lists.__getitem__),
            "resolve": mock.Mock(return_value="a" * 40),
            "recipe": mock.Mock(return_value="recipe-1"),
            "deps": mock.Mock(return_value=["libblas-3.9.0-20_linux64_blis.conda"]),
            "build": mock.Mock(return_value=Path("/build")),
            "git": mock.Mock(return_value="harness-commit"),
            "solve": mock.Mock(side_effect=lambda task, run: {**task, "wall": 0.0, "status": "optimal"}),
            "build_checker": mock.Mock(return_value=self.home / "bin/nl_check-test"),
            "pack_run_solutions": mock.Mock(return_value=0),
            "check_run": mock.Mock(return_value={"checked": 4, "counts": {}, "exported_notable": 0}),
            "report": mock.Mock(),
        }
        patch = mock.patch.multiple(bench, **replacements)
        patch.start()
        self.addCleanup(patch.stop)

    def run_harness(self, out, workers=2, time_limit=60, solver="scip", affected=None, feature=None, set_name="test",
                    memory_mb=16000, cand_opt=(), no_save_solutions=False, no_check_solutions=False):
        args = argparse.Namespace(solver=solver, set=set_name, base="baseline", cand="candidate",
                                  time_limit=time_limit, memory_mb=memory_mb, workers=workers, base_opt=[],
                                  cand_opt=list(cand_opt), out=str(out), feature=feature, affected=affected,
                                  no_save_solutions=no_save_solutions, no_check_solutions=no_check_solutions)
        with redirect_stdout(StringIO()):
            bench.run_bench(args)
        records = [json.loads(line) for line in (Path(out) / "results.jsonl").read_text().splitlines()]
        return json.loads((Path(out) / "run.json").read_text()), records

    def test_every_run_solves_both_arms_of_every_instance(self):
        for out in ("first", "second"):
            run, records = self.run_harness(self.home / out)
            self.assertEqual(sorted((r["name"], r["arm"]) for r in records),
                             [("case", "base"), ("case", "cand"), ("other", "base"), ("other", "cand")])
        self.assertEqual(run["instances"], ["case", "other"])
        self.assertFalse((self.home / "baselines").exists())

    def test_the_shift_depends_on_the_time_limit(self):
        self.assertEqual(self.run_harness(self.home / "a", time_limit=60)[0]["shift"], 1.0)
        self.assertEqual(self.run_harness(self.home / "b", time_limit=600)[0]["shift"], 10.0)

    def test_the_memory_limit_is_recorded_for_scip_only(self):
        self.assertEqual(self.run_harness(self.home / "a", solver="scip")[0]["memory_mb"], 16000)
        self.assertIsNone(self.run_harness(self.home / "b", solver="discopt")[0]["memory_mb"])

    def test_the_affected_list_and_feature_are_copied_into_run_json(self):
        run, _ = self.run_harness(self.home / "a", affected="scip-x", feature="gate")
        self.assertEqual(run["affected"], {"name": "scip-x", "instances": ["case"]})
        self.assertEqual(run["feature"], "gate")

    def test_the_package_files_are_recorded(self):
        self.assertEqual(self.run_harness(self.home / "a")[0]["deps"], ["libblas-3.9.0-20_linux64_blis.conda"])

    def test_an_affected_instance_without_a_model_stops_before_any_build(self):
        with self.assertRaisesRegex(SystemExit, "absent"):
            self.run_harness(self.home / "a", affected="scip-bad")
        bench.build.assert_not_called()

    def test_a_relative_output_directory_becomes_absolute(self):
        previous = os.getcwd()
        os.chdir(self.home)
        self.addCleanup(os.chdir, previous)
        run, _ = self.run_harness("relative")
        self.assertEqual(Path(run["dir"]), (self.home / "relative").resolve())

    def test_resume_keeps_the_records_and_the_original_metadata(self):
        out = self.home / "a"
        first, records = self.run_harness(out)
        bench.solve.reset_mock()
        second, again = self.run_harness(out)
        bench.solve.assert_not_called()
        self.assertEqual(again, records)
        for key in ("started", "host", "platform", "instances", "recipe", "bench_commit"):
            self.assertEqual(second[key], first[key], key)

    def test_resume_stops_when_any_setting_differs(self):
        out = self.home / "a"
        self.run_harness(out)
        before = (out / "run.json").read_text()
        lists = dict(time_limit=600), dict(workers=1), dict(memory_mb=8000), dict(solver="discopt"), dict(feature="gate"), \
            dict(affected="scip-x"), dict(cand_opt=["k=v"]), dict(set_name="affected/scip-x"), dict(no_save_solutions=True)
        for changed in lists:
            with self.subTest(changed=changed), self.assertRaisesRegex(SystemExit, "differ from the existing run"):
                self.run_harness(out, **changed)
        for patch, message in ((dict(resolve=mock.Mock(return_value="b" * 40)), "base commit, cand commit"),
                               (dict(recipe=mock.Mock(return_value="recipe-2")), "recipe"),
                               (dict(git=mock.Mock(return_value="other-commit")), "bench_commit")):
            with self.subTest(patch=sorted(patch)), mock.patch.multiple(bench, **patch), \
                    self.assertRaisesRegex(SystemExit, message):
                self.run_harness(out)
        self.assertEqual((out / "run.json").read_text(), before)

    def test_resume_stops_before_any_build(self):
        out = self.home / "a"
        self.run_harness(out)
        bench.build.reset_mock()
        with self.assertRaises(SystemExit):
            self.run_harness(out, time_limit=600)
        bench.build.assert_not_called()

    def test_options_must_be_key_value(self):
        with self.assertRaisesRegex(SystemExit, "key=value"):
            self.run_harness(self.home / "a", cand_opt=["novalue"])
        bench.build.assert_not_called()

    def test_an_exception_in_a_solve_becomes_an_error_result_and_the_run_goes_on(self):
        def solve(task, run):
            if task["name"] == "case":
                raise OSError("cannot start")
            return {**task, "wall": 0.0, "status": "optimal"}
        bench.solve.side_effect = solve
        _, records = self.run_harness(self.home / "a", workers=1)
        self.assertEqual(len(records), 4)
        failed = [r for r in records if r["name"] == "case"]
        self.assertEqual({r["status"] for r in failed}, {"error"})
        self.assertIn("cannot start", failed[0]["error"])
        self.assertEqual({r["status"] for r in records if r["name"] == "other"}, {"optimal"})

    def test_resume_drops_a_truncated_last_line_and_new_records_stay_readable(self):
        out = self.home / "a"
        self.run_harness(out)
        lines = (out / "results.jsonl").read_text().splitlines()
        (out / "results.jsonl").write_text("\n".join(lines[:3]) + "\n" + lines[3][:10])
        _, records = self.run_harness(out)
        self.assertEqual(len(records), 4)
        for line in (out / "results.jsonl").read_text().splitlines():
            json.loads(line)

    def test_a_complete_last_line_without_a_newline_is_kept(self):
        out = self.home / "a"
        self.run_harness(out)
        text = (out / "results.jsonl").read_text()
        (out / "results.jsonl").write_text(text.rstrip("\n"))
        bench.solve.reset_mock()
        _, records = self.run_harness(out)
        bench.solve.assert_not_called()
        self.assertEqual(len(records), 4)

    def test_a_broken_line_in_the_middle_still_stops(self):
        path = self.home / "results.jsonl"
        path.write_text('{"a": 1}\nbroken\n{"a": 2}\n')
        with self.assertRaises(json.JSONDecodeError):
            bench.read_results(path)

    def test_resume_solves_only_what_is_missing(self):
        out = self.home / "a"
        self.run_harness(out)
        lines = (out / "results.jsonl").read_text().splitlines()
        (out / "results.jsonl").write_text("\n".join(lines[:3]) + "\n")
        bench.solve.reset_mock()
        _, records = self.run_harness(out)
        self.assertEqual(bench.solve.call_count, 1)
        self.assertEqual(len(records), 4)

    def test_the_server_load_is_summarized_in_run_json_and_kept_when_a_resume_has_nothing_to_solve(self):
        loadavg = self.home / "loadavg"
        loadavg.write_text("23.50 20.10 18.00 25/900 4321\n")
        with mock.patch.object(bench, "LOAD_FILE", loadavg):
            run, _ = self.run_harness(self.home / "a")
            expected = {"samples": 1, "min": 23.5, "median": 23.5, "max": 23.5,
                        "runnable": {"min": 25, "median": 25, "max": 25}, "cpus": os.cpu_count()}
            self.assertEqual(run["load"], expected)
            loadavg.write_text("1.00 1.00 1.00 1/900 4321\n")
            self.assertEqual(self.run_harness(self.home / "a")[0]["load"], expected)

    def test_without_proc_loadavg_no_load_is_recorded(self):
        with mock.patch.object(bench, "LOAD_FILE", self.home / "absent"):
            run, records = self.run_harness(self.home / "a")
        self.assertNotIn("load", run)
        self.assertEqual(len(records), 4)

    def test_invalid_worker_counts_are_rejected(self):
        for workers in (0, -1):
            with self.subTest(workers=workers), self.assertRaisesRegex(SystemExit, "workers must be at least 1"):
                self.run_harness(self.home / "a", workers=workers)
        bench.build.assert_not_called()


class ReportTest(unittest.TestCase):
    REF = {"both": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
           "half": {"objsense": "min", "primalbound": "10", "dualbound": "10"},
           "free": {"objsense": "min", "primalbound": "", "dualbound": ""}}

    def report(self, records, **run_fields):
        run = {"solver": "scip", "set": "test", "time_limit": 60, "workers": 1, "host": "h",
               "arms": {a: {"ref": a, "sha": "0" * 10, "opts": {}} for a in ("base", "cand")}, **run_fields}
        with tempfile.TemporaryDirectory() as d:
            Path(d, "run.json").write_text(json.dumps(run))
            Path(d, "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records))
            with mock.patch.object(bench, "reference", return_value=self.REF), redirect_stdout(StringIO()):
                bench.report(d)
            return (json.loads(Path(d, "summary.json").read_text()), Path(d, "report.md").read_text(),
                    Path(d, "instances.csv").read_text())

    @staticmethod
    def rec(name, arm, obj=10.0, status="optimal", wall=1.0, **extra):
        return {"name": name, "arm": arm, "wall": wall, "status": status, "objective": obj, "bound": obj, "nodes": 1,
                **extra}

    def test_an_unpaired_or_unsolved_instance_is_reported_and_stays_out_of_the_comparison(self):
        summary, text, table = self.report(
            [self.rec("both", "base"), self.rec("both", "cand"), self.rec("half", "base")],
            instances=["both", "half", "never"])
        self.assertEqual(summary["names"], 1)
        self.assertEqual(summary["unpaired"], {"half": ["cand"], "never": ["base", "cand"]})
        self.assertIn("2 requested instances lack a result", text)
        self.assertIn("| half | cand |", text)
        self.assertIn(",missing,", next(line for line in table.splitlines() if line.startswith("half,")))

    def test_a_wrong_result_stays_known_when_the_other_arm_is_missing(self):
        summary, text, _ = self.report([self.rec("half", "cand", obj=5.0)], instances=["half"])
        self.assertEqual(summary["wrong"], ["half"])
        self.assertEqual(summary["names"], 0)
        self.assertIn("| half | missing | wrong:", text)

    def test_the_report_shows_run_fairness_and_the_server_load(self):
        records = [self.rec("both", arm, wall=10.0) for arm in ("base", "cand")]
        _, text, _ = self.report(records, load={"samples": 2, "min": 1.0, "median": 1.5, "max": 2.0, "cpus": 4})
        self.assertIn("### Run fairness", text)
        self.assertIn("same search: unknown: 1 instances with an identical search, fewer than 50", text)
        self.assertIn("Server load: 1-minute load average min 1.0, median 1.5, max 2.0 on 4 CPUs, from 2 samples", text)
        self.assertIn("Server load: not recorded", self.report(records)[1])

    def test_the_fairness_of_a_decision_run_leaves_out_the_affected_set(self):
        records = [self.rec(name, arm, wall=10.0) for name in ("both", "half") for arm in ("base", "cand")]
        arms = {"base": {"ref": "base", "sha": "0" * 10, "opts": {}}, "cand": {"ref": "cand", "sha": "1" * 10, "opts": {}}}
        _, text, _ = self.report(records, arms=arms, affected={"name": "x", "instances": ["both"]})
        self.assertIn("same search: unknown: 1 instances with an identical search", text)
        _, text, _ = self.report(records, affected={"name": "x", "instances": ["both"]})  # a self-comparison
        self.assertIn("same search: unknown: candidate over base time on 2 instances", text)

    def test_instances_csv_holds_the_resource_usage_and_leaves_it_empty_for_older_records(self):
        usage = {"user_time": 9.876, "system_time": 0.123, "minor_faults": 4567}
        _, _, table = self.report([self.rec("both", "base", **usage), self.rec("both", "cand")])
        row = next(csv.DictReader(table.splitlines()))
        self.assertEqual((row["base_user_time"], row["base_system_time"], row["base_minor_faults"]),
                         ("9.88", "0.12", "4567"))
        self.assertEqual((row["cand_user_time"], row["cand_system_time"], row["cand_minor_faults"]), ("", "", ""))

    def test_a_report_with_no_paired_instance_says_n_a(self):
        summary, text, _ = self.report([self.rec("both", "base")], instances=["both"])
        self.assertEqual((summary["names"], summary["sgm"]), (0, [None, None]))
        self.assertIn("n/a", text)

    def test_a_report_of_a_run_with_no_records_at_all_is_written(self):
        summary, _, _ = self.report([], instances=["both"])
        self.assertEqual(summary["unpaired"], {"both": ["base", "cand"]})

    def test_the_report_tolerates_a_truncated_last_line(self):
        with tempfile.TemporaryDirectory() as d:
            run = {"solver": "scip", "set": "test", "time_limit": 60, "workers": 1, "host": "h",
                   "arms": {a: {"ref": a, "sha": "0" * 10, "opts": {}} for a in ("base", "cand")}}
            Path(d, "run.json").write_text(json.dumps(run))
            lines = [json.dumps(self.rec("both", arm)) for arm in ("base", "cand")]
            Path(d, "results.jsonl").write_text(lines[0] + "\n" + lines[1] + "\n" + lines[0][:15])
            with mock.patch.object(bench, "reference", return_value=self.REF), redirect_stdout(StringIO()):
                bench.report(d)
            self.assertEqual(json.loads(Path(d, "summary.json").read_text())["names"], 1)

    def test_a_feature_name_that_matches_no_solve_is_reported(self):
        records = [self.rec("both", arm) for arm in ("base", "cand")]
        summary, text, _ = self.report(records, feature="wrong-name")
        self.assertIs(summary["feature_matched"], False)
        self.assertIn("No solve matched the feature name `wrong-name`", text)
        records[1]["plugins"] = {"pathcuts": {"time": 0.1, "calls": 1, "changes": 0}}
        summary, text, _ = self.report(records, feature="pathcuts")
        self.assertIs(summary["feature_matched"], True)
        self.assertNotIn("No solve matched", text)
        self.assertIsNone(self.report(records)[0]["feature_matched"])

    def test_arms_that_finish_with_different_objectives_are_flagged_without_a_reference(self):
        summary, text, _ = self.report([self.rec("free", "base", 5.0), self.rec("free", "cand", 6.0),
                                        self.rec("both", "base"), self.rec("both", "cand", 10.0 + 1e-6)])
        self.assertEqual(summary["disagreements"], ["free"])
        self.assertIn("different objectives", text)

    def test_marker_lines_win_over_plugin_statistics_in_the_feature_columns(self):
        marker = {"features": {"gate": {"applicable": 1, "acted": 1, "seconds": 0.5}},
                  "plugins": {"gate": {"time": 9.0, "calls": 0, "changes": 0}}}
        self.assertEqual(bench.feature_columns(marker, "gate"), (1, 1, 0.5))
        plugin = {"features": {}, "plugins": {"gate": {"time": 2.0, "calls": 3, "changes": 0}}}
        self.assertEqual(bench.feature_columns(plugin, "gate"), (1, None, 2.0))  # zero changes: unknown

    def test_plugin_names_match_as_scip_cuts_them(self):
        rec = {"plugins": {"shared-scalar-cub": {"time": 1.0, "calls": 1, "changes": 4}}}
        self.assertEqual(bench.feature_columns(rec, "shared-scalar-cubic-cuts"), (1, 1, 1.0))

    def test_an_unknown_feature_stays_unknown(self):
        self.assertEqual(bench.feature_columns({"plugins": {"other": {}}, "features": {}}, "gate"), (None, None, None))
        self.assertEqual(bench.feature_columns({"status": "optimal"}, None), (None, None, None))

    def test_the_affected_sections_come_with_a_list(self):
        records = [self.rec("both", "base"), self.rec("both", "cand"), self.rec("half", "base"), self.rec("half", "cand")]
        _, text, _ = self.report(records, affected={"name": "x", "instances": ["both"]})
        self.assertIn("### Affected set A", text)
        self.assertIn("### Outside A", text)
        self.assertNotIn("### Affected set A", self.report(records)[1])


if __name__ == "__main__":
    unittest.main()
