import csv
import json
import subprocess
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest import mock

from tools import check_repo, dispatch, noise, recount, tables
from tools.metrics import latest_decisions

ROOT = Path(__file__).resolve().parent.parent


def row(name, base_time=10.0, cand_time=10.0, base_class="solved", cand_class="solved", nodes=(1, 1), bounds=(10.0, 10.0)):
    return {"instance": name, "ref_primal": 100.0, "base_class": base_class, "cand_class": cand_class,
            "base_time": base_time, "cand_time": cand_time, "base_nodes": nodes[0], "cand_nodes": nodes[1],
            "base_objective": 10.0, "cand_objective": 10.0, "base_bound": bounds[0], "cand_bound": bounds[1]}


class NoiseTest(unittest.TestCase):
    def test_noise_values_at_one_limit(self):
        rows = [row("a", 9.0, 9.0), row("b", 9.0, 11.0), row("late", 30.0, 58.0),
                row("flip", 50.0, 60.0, "solved", "limit"),
                row("wobbly", nodes=(5, 6)),
                row("moved", 60.0, 60.0, "limit", "limit", bounds=(50.0, 60.0)),
                row("still", 60.0, 60.0, "limit", "limit", bounds=(50.0, 50.0))]
        result = noise.noise_at_limit([rows], 60.0)
        self.assertEqual(result["flaky"], ["flip", "late"])
        self.assertEqual(result["nondeterministic"], ["wobbly"])
        self.assertEqual(result["r"], 0.5)
        self.assertGreater(result["s"], 0)

    def test_known_wrong_needs_a_wrong_result_in_both_arms_of_any_run(self):
        both = row("both", base_class="wrong", cand_class="wrong")
        one = row("one", base_class="solved", cand_class="wrong")
        result = noise.noise_at_limit([[both, one], [row("both"), row("second", base_class="wrong", cand_class="wrong")]], 60.0)
        self.assertEqual(result["known_wrong"], ["both", "second"])

    def test_a_self_comparison_uses_every_identical_search_row_for_fairness(self):
        rows = [{**row("acted", 10.0, 12.0), "cand_feat_acted": 1, "cand_feat_seconds": 1.0}, row("plain", 10.0, 10.0)]
        self.assertEqual(noise.run_fairness(rows), {"instances": 2, "median": 1.1, "p10": 1.02, "p90": 1.18})

    def test_finishing_late_in_both_arms_is_flaky(self):
        self.assertEqual(noise.noise_at_limit([[row("x", 58.0, 57.0), row("y")]], 60.0)["flaky"], ["x"])

    def write_self_comparison(self, d, name, time_limit):
        path = Path(d, name)
        path.mkdir()
        arms = {a: {"sha": "x", "opts": {}} for a in ("base", "cand")}
        (path / "run.json").write_text(json.dumps({"solver": "scip", "time_limit": time_limit, "arms": arms}))
        rows = [row("a", 9.0, 9.0), row("b", 9.0, 11.0)]
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(rows[0]))
            w.writeheader()
            w.writerows(rows)
        return path

    def test_writing_one_limit_keeps_the_others_in_the_file(self):
        with tempfile.TemporaryDirectory() as d:
            short, long = self.write_self_comparison(d, "1", 60), self.write_self_comparison(d, "2", 600)
            out = Path(d, "n.json")
            command = [sys.executable, str(ROOT / "tools/noise.py"), "--out", str(out)]
            subprocess.run(command + [str(short), "--note", "first"], check=True, capture_output=True)
            subprocess.run(command + [str(long)], check=True, capture_output=True)
            document = json.loads(out.read_text())
            self.assertEqual(list(document["limits"]), ["60", "600"])
            self.assertEqual(document["limits"]["60"]["runs"], ["1"])
            fairness = document["limits"]["60"]["fairness"]["1"]
            self.assertEqual(fairness["instances"], 2)  # both rows ran the same search
            self.assertAlmostEqual(fairness["median"], 10 / 9, places=6)
            self.assertEqual(document["note"], "first")
            subprocess.run(command + [str(short)], check=True, capture_output=True)
            self.assertEqual(list(json.loads(out.read_text())["limits"]), ["60", "600"])

    def test_a_noise_file_of_another_solver_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d, "n.json")
            out.write_text(json.dumps({"solver": "discopt", "limits": {}}))
            result = subprocess.run([sys.executable, str(ROOT / "tools/noise.py"), str(self.write_self_comparison(d, "1", 60)),
                                     "--out", str(out)], capture_output=True, text=True)
            self.assertIn("holds noise of discopt", result.stderr)

    def test_a_run_with_different_arms_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            arms = {"base": {"sha": "a", "opts": {}}, "cand": {"sha": "b", "opts": {}}}
            Path(d, "run.json").write_text(json.dumps({"solver": "scip", "time_limit": 60, "arms": arms}))
            Path(d, "instances.csv").write_text("instance\n")
            result = subprocess.run([sys.executable, str(ROOT / "tools/noise.py"), d, "--out", f"{d}/n.json"],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("not a self-comparison", result.stderr)

    def test_the_committed_noise_files_have_the_expected_shape(self):
        for solver in ("scip", "discopt"):
            entry = json.loads((ROOT / f"report/noise/{solver}.json").read_text())["limits"]["60"]
            self.assertLess(0, entry["s"])
            self.assertLessEqual(0, entry["r"])
            self.assertEqual(sorted(entry), ["fairness", "flaky", "known_wrong", "nondeterministic", "r", "runs", "s"])
            self.assertEqual(sorted(entry["fairness"]), entry["runs"])


class DecideCommandTest(unittest.TestCase):
    def write_run(self, d, name, time_limit, rows, **fields):
        path = Path(d, name)
        path.mkdir()
        run = {"solver": "scip", "time_limit": time_limit, "arms": {a: {"sha": "x", "opts": {}} for a in ("base", "cand")},
               **fields}
        (path / "run.json").write_text(json.dumps(run))
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(rows[0]))
            w.writeheader()
            w.writerows(rows)
        return path

    def run_decide(self, *args):
        return subprocess.run([sys.executable, str(ROOT / "tools/decide.py"), *map(str, args)], capture_output=True, text=True)

    def test_json_output_with_the_list_from_run_json_and_a_second_limit(self):
        with tempfile.TemporaryDirectory() as d:
            gain = row("a", 60.0, 20.0, "limit", "solved")
            short = self.write_run(d, "short", 60, [gain, row("b")], affected={"name": "x", "instances": ["a"]})
            long = self.write_run(d, "long", 600, [row("a", 500.0, 300.0)], affected={"name": "x", "instances": ["a"]})
            result = self.run_decide(short, long, "--class", "G", "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            document = json.loads(result.stdout)
            self.assertEqual(sorted(document["affected"]), ["600"])
            self.assertEqual(document["recommended"], "on")  # by the SGM ratio at 600 s
            self.assertIn("Recommended outcome: on", self.run_decide(short, "--class", "G").stdout)

    def test_runs_with_different_declarations_are_refused(self):
        changes = {"cand options": {"arms": {"base": {"sha": "x", "opts": {}}, "cand": {"sha": "x", "opts": {"k": "v"}}}},
                   "base commit": {"arms": {"base": {"sha": "y", "opts": {}}, "cand": {"sha": "x", "opts": {}}}},
                   "feature": {"feature": "gate"},
                   "affected set": {"affected": {"name": "x", "instances": ["a"]}}}
        for label, fields in changes.items():
            with self.subTest(label=label), tempfile.TemporaryDirectory() as d:
                short = self.write_run(d, "short", 60, [row("a")])
                long = self.write_run(d, "long", 600, [row("a")], **fields)
                result = self.run_decide(short, long, "--class", "B")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(label, result.stderr)

    def test_the_integral_report_shows_both_all_of_a_and_per_limit_ratios(self):
        with tempfile.TemporaryDirectory() as d:
            short = self.write_run(d, "short", 60,
                                   [row("a") | {"base_pdi": 9.0, "cand_pdi": 4.0},
                                    row("b") | {"base_pdi": 9.0, "cand_pdi": 9.0}])
            long = self.write_run(d, "long", 600, [row("b") | {"base_pdi": 99.0, "cand_pdi": 24.0}])
            result = self.run_decide(short, long, "--class", "B")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Primal-dual integral ratio on all of A: 0.354 on 2 instances (band 0.010)", result.stdout)
            self.assertIn("Primal-dual integral ratio: 0.500 on 1 instances", result.stdout)
            self.assertIn("Primal-dual integral ratio: 0.250 on 1 instances", result.stdout)

    def test_the_named_feature_reaches_the_rule(self):
        with tempfile.TemporaryDirectory() as d:
            gain = row("a", 60.0, 20.0, "limit", "solved")
            path = self.write_run(d, "run", 60, [gain], feature="wrong-name", affected={"name": "x", "instances": ["a"]})
            result = json.loads(self.run_decide(path, "--class", "G", "--json").stdout)
            self.assertFalse(result["safe"])

    def test_two_runs_at_one_limit_merge_when_they_share_no_instance(self):
        with tempfile.TemporaryDirectory() as d:
            one, two = self.write_run(d, "one", 600, [row("a")]), self.write_run(d, "two", 600, [row("b")])
            document = json.loads(self.run_decide(one, two, "--class", "B", "--json").stdout)
            self.assertEqual(document["full"]["600"]["instances"], 2)
            self.assertEqual(document["repeats"], [])

    def test_a_repeat_with_other_options_is_reported_apart(self):
        arms = {"base": {"sha": "x", "opts": {"seed": "2"}}, "cand": {"sha": "x", "opts": {"seed": "2"}}}
        with tempfile.TemporaryDirectory() as d:
            full = self.write_run(d, "full", 60, [row("a"), row("b")])
            repeat = self.write_run(d, "repeat", 60, [row("a")], arms=arms)
            result = self.run_decide(repeat, full, "--class", "B")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Repeat run at 60 s, not part of the measurement: 1 instances", result.stdout)
            document = json.loads(self.run_decide(repeat, full, "--class", "B", "--json").stdout)
            self.assertEqual(document["full"]["60"]["instances"], 2)

    def test_a_repeat_of_another_commit_is_refused(self):
        arms = {"base": {"sha": "x", "opts": {}}, "cand": {"sha": "y", "opts": {}}}
        with tempfile.TemporaryDirectory() as d:
            full = self.write_run(d, "full", 60, [row("a"), row("b")])
            repeat = self.write_run(d, "repeat", 60, [row("a")], arms=arms)
            self.assertIn("cand commit", self.run_decide(full, repeat, "--class", "B").stderr)

    def test_merged_runs_must_share_their_options(self):
        arms = {"base": {"sha": "x", "opts": {}}, "cand": {"sha": "x", "opts": {"k": "v"}}}
        with tempfile.TemporaryDirectory() as d:
            one, two = self.write_run(d, "one", 600, [row("a")]), self.write_run(d, "two", 600, [row("b")], arms=arms)
            self.assertIn("cand options", self.run_decide(one, two, "--class", "B").stderr)

    def test_the_output_gives_the_step_instances_and_gate_coverage(self):
        with tempfile.TemporaryDirectory() as d:
            gain = row("a", 60.0, 20.0, "limit", "solved")
            near = row("near", 52.0, 60.0, "solved", "limit")
            path = self.write_run(d, "run", 60, [gain, near], affected={"name": "x", "instances": ["a", "near"]})
            output = self.run_decide(path, "--class", "G", "--solver-deterministic").stdout
            self.assertIn("4. Repeat with a different random seed (SCIP) on the instances in question. Instances: near.", output)
            self.assertIn("gate seconds known on 0 of 0", output)

    def test_the_output_has_a_run_fairness_section_with_the_server_load(self):
        with tempfile.TemporaryDirectory() as d:
            rows = [row("a", 60.0, 20.0, "limit", "solved")] + [row(f"s{i}", 10.0, 9.0) for i in range(50)]
            load = {"samples": 3, "min": 20.0, "median": 24.0, "max": 30.5, "cpus": 36,
                    "runnable": {"min": 20, "median": 25, "max": 31}}
            path = self.write_run(d, "run7", 60, rows, affected={"name": "x", "instances": ["a"]}, load=load)
            output = self.run_decide(path, "--class", "G").stdout
            self.assertIn("Recommended outcome: on (class G) (rests on a disturbed run)", output)
            self.assertIn("Next action: repeat the run: disturbed (median 0.900, p10 0.900, p90 0.900)", output)
            self.assertIn("- run7 at 60 s: disturbed: candidate over base time on 50 instances", output)
            self.assertIn("Server load: 1-minute load average min 20.0, median 24.0, max 30.5 on 36 CPUs, from 3 samples; "
                          "runnable processes min 20, median 25, max 31", output)

    def test_an_old_run_takes_missing_fields_from_flags(self):
        with tempfile.TemporaryDirectory() as d:
            path = self.write_run(d, "old", 60, [row("a")])
            (path / "run.json").unlink()
            self.assertIn("--time-limit", self.run_decide(path, "--class", "B").stderr)
            result = self.run_decide(path, "--class", "B", "--time-limit", 60, "--solver", "scip")
            self.assertEqual(result.returncode, 0, result.stderr)


class CheckRepoTest(unittest.TestCase):
    def repo(self, files):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        git = lambda *args: subprocess.run(["git", "-C", d.name, *args], check=True, capture_output=True)
        git("init", "-q")
        for name, size in files.items():
            path = Path(d.name, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "wb") as f:
                f.truncate(size)
        git("add", "-f", ".")
        return d.name

    def test_a_clean_tree_passes(self):
        root = self.repo({"bench.py": 10, "report/main.tex": 10, "report/data/scip-x/123/run.json": 10,
                          "report/data/scip-x/123/report.md": 10, "docs/note.pdf": 10})
        self.assertEqual(check_repo.problems(root), [])

    def test_each_kind_of_problem_is_found(self):
        cases = {"big.bin": "larger than 5 MB", "report/data/scip-x/123/results.jsonl": "not a core run file",
                 "report/data/scip-x/run.json": "not a core run file", "report/data/scip-x/abc/run.json": "not a core run file",
                 "report/main.aux": "build product", "x.log": "build product", "report/main.pdf": "build product",
                 "report/build/a.txt": "build product"}
        for name, message in cases.items():
            with self.subTest(name=name):
                root = self.repo({name: 6 * 1024 * 1024 if name == "big.bin" else 1})
                found = check_repo.problems(root)
                self.assertEqual(len(found), 1, found)
                self.assertIn(message, found[0])

    def test_warn_only_does_not_fail(self):
        with mock.patch.object(check_repo, "problems", return_value=["x: build product"]):
            with mock.patch.object(sys, "argv", ["check_repo.py", "--warn-only"]):
                check_repo.main()
            with mock.patch.object(sys, "argv", ["check_repo.py"]), self.assertRaises(SystemExit):
                check_repo.main()


class DispatchTest(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.queue = Path(d.name, "q/queue.jsonl")
        self.queue.parent.mkdir()
        self.runs = {}
        self.submitted = []
        patch = mock.patch.object(dispatch, "gh", side_effect=self.fake_gh)
        patch.start()
        self.addCleanup(patch.stop)

    def fake_gh(self, *args):
        if args[:2] == ("run", "list"):
            return json.dumps(list(self.runs.values()))
        if args[:2] == ("workflow", "run"):
            self.submitted.append(args)
            run_id = max(self.runs, default=100) + 1
            token = next(a.split("=", 1)[1] for a in args if a.startswith("token="))
            self.runs[run_id] = {"databaseId": run_id, "status": "queued", "conclusion": None,
                                 "event": "workflow_dispatch", "displayTitle": f"Benchmark scip {token}"}
            return ""
        if args[:2] == ("run", "view"):
            return json.dumps({"status": "completed", "conclusion": "success"})
        raise AssertionError(args)

    def entries(self):
        return dispatch.read_queue(self.queue)

    def fill(self, *names):
        dispatch.write_queue(self.queue, [{"id": i + 1, "name": n, "solver": "scip", "candidate": "c", "base": "baseline",
                                           "set": "full", "time_limit": "60", "base_opts": "", "cand_opts": "a=1",
                                           "feature": "", "affected": "scip-x", "status": "pending", "run_id": None}
                                          for i, n in enumerate(names)])

    def tick(self, clock=lambda: 1000.0):
        dispatch.once(self.queue, sleep=lambda _: None, clock=clock)

    def test_one_at_a_time_in_order_with_the_run_id_recorded(self):
        self.fill("a", "b")
        self.tick()
        self.assertEqual([e["status"] for e in self.entries()], ["submitted", "pending"])
        self.assertEqual(self.entries()[0]["run_id"], 101)
        self.tick()
        self.assertEqual(len(self.submitted), 1)
        self.runs[101].update(status="completed", conclusion="success")
        self.tick()
        self.assertEqual([e["status"] for e in self.entries()], ["done", "submitted"])
        self.assertEqual(self.entries()[1]["run_id"], 102)
        self.runs[102].update(status="completed", conclusion="cancelled")
        self.tick()
        self.assertEqual([e["status"] for e in self.entries()], ["done", "failed"])

    def test_a_600_s_self_comparison_waits_until_nothing_else_is_pending(self):
        self.fill("self600", "feature", "self60")
        entries = self.entries()
        entries[0].update(candidate="baseline", time_limit="600", cand_opts="")
        entries[2].update(candidate="baseline")
        dispatch.write_queue(self.queue, entries)
        order = []
        for run_id in (101, 102, 103):
            self.tick()
            order.append(next(e["name"] for e in self.entries() if e["status"] == "submitted"))
            self.runs[run_id].update(status="completed", conclusion="success")
        self.assertEqual(order, ["feature", "self60", "self600"])

    def test_a_600_s_same_commit_switch_comparison_is_an_ordinary_run(self):
        self.fill("switch600", "feature")
        entries = self.entries()
        entries[0].update(candidate="baseline", time_limit="600", base_opts="a=0")
        dispatch.write_queue(self.queue, entries)
        self.tick()
        self.assertEqual(next(e["name"] for e in self.entries() if e["status"] == "submitted"), "switch600")

    def test_submission_passes_set_fields_to_main_and_skips_empty_ones(self):
        self.fill("a")
        self.tick()
        args = self.submitted[0]
        self.assertEqual(args[args.index("--ref") + 1], "main")
        self.assertIn("cand_opts=a=1", args)
        self.assertIn("affected=scip-x", args)
        self.assertFalse(any(a.startswith("feature=") or a.startswith("base_opts=") for a in args))

    def test_a_foreign_active_run_holds_the_queue(self):
        self.fill("a")
        self.runs[90] = {"databaseId": 90, "status": "in_progress", "conclusion": None, "event": "workflow_dispatch",
                         "displayTitle": "Benchmark scip"}
        self.tick()
        self.assertEqual(self.submitted, [])
        self.assertEqual(self.entries()[0]["status"], "pending")

    def test_only_a_marked_cancelled_run_with_no_jobs_can_be_skipped(self):
        self.fill("old", "next")
        entries = self.entries()
        entries[0].update(status="cancelled", unstarted_run_id=90)
        dispatch.write_queue(self.queue, entries)
        run = {"databaseId": 90, "status": "queued", "event": "workflow_dispatch", "displayTitle": "Benchmark"}
        self.runs[90] = run
        self.runs[91] = dict(run, databaseId=91)

        def with_jobs(*args):
            if args[:1] == ("api",):
                self.assertEqual(args[1], f"repos/{dispatch.REPO}/actions/runs/90/jobs?filter=all&per_page=1")
                return json.dumps({"total_count": count})
            return self.fake_gh(*args)

        with mock.patch.object(dispatch, "gh", side_effect=with_jobs):
            count = 0
            self.tick()  # The other queued record is unmarked.
            del self.runs[91]
            run["status"] = "in_progress"
            self.tick()
            run["status"] = "queued"
            run["displayTitle"] = "Benchmark scip q1-abc"
            self.tick()
            run["displayTitle"] = "Benchmark"
            count = 1
            self.tick()
            self.assertEqual(self.submitted, [])
            count = 0
            self.tick()
        self.assertEqual(len(self.submitted), 1)
        self.assertEqual([e["status"] for e in self.entries()], ["cancelled", "submitted"])

    def test_a_held_lock_makes_a_tick_harmless(self):
        self.fill("a")
        held = dispatch.lock(self.queue, wait=False)
        self.addCleanup(held.close)
        self.tick()
        self.assertEqual(self.submitted, [])

    def test_a_run_that_is_slow_to_appear_is_found_at_the_next_tick(self):
        self.fill("a")
        real = self.fake_gh

        def slow(*args):
            result = real(*args)
            if args[:2] == ("workflow", "run"):
                self.hidden = self.runs.pop(101)
            return result
        with mock.patch.object(dispatch, "gh", side_effect=slow):
            self.tick()
        self.assertIsNone(self.entries()[0]["run_id"])
        self.assertEqual(self.entries()[0]["status"], "submitted")
        self.tick()
        self.assertEqual(len(self.submitted), 1)  # no second submission while the first is unaccounted for
        self.runs[101] = self.hidden
        self.tick()
        self.assertEqual(self.entries()[0]["run_id"], 101)

    def test_a_submission_that_never_appears_fails_after_a_while(self):
        self.fill("a")
        real = self.fake_gh

        def lost(*args):
            result = real(*args)
            if args[:2] == ("workflow", "run"):
                self.runs.clear()
            return result
        with mock.patch.object(dispatch, "gh", side_effect=lost):
            self.tick()
        self.tick(clock=lambda: 1000.0 + dispatch.LOST_AFTER + 1)
        self.assertEqual(self.entries()[0]["status"], "failed")

    def submit_error(self, stderr):
        def failing(*args):
            if args[:2] == ("workflow", "run"):
                raise subprocess.CalledProcessError(1, "gh", stderr=stderr)
            return self.fake_gh(*args)
        return mock.patch.object(dispatch, "gh", side_effect=failing)

    def test_a_rejected_submission_fails_the_entry(self):
        self.fill("a")
        with self.submit_error("HTTP 422: Unexpected inputs"):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "failed")

    def test_an_ambiguous_submission_that_reached_github_is_not_submitted_twice(self):
        self.fill("a", "b")
        real = self.fake_gh

        def timing_out(*args):
            result = real(*args)
            if args[:2] == ("workflow", "run"):
                raise subprocess.TimeoutExpired("gh", 120)
            return result
        with mock.patch.object(dispatch, "gh", side_effect=timing_out):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "submitted")
        self.assertIsNone(self.entries()[0]["run_id"])
        self.tick()
        self.assertEqual(len(self.submitted), 1)
        self.assertEqual(self.entries()[0]["run_id"], 101)
        self.assertNotIn("ambiguous", self.entries()[0])
        self.assertEqual(self.entries()[1]["status"], "pending")

    def test_an_ambiguous_submission_that_never_appears_goes_back_to_pending_only_after_the_wait(self):
        self.fill("a")
        with self.submit_error("dial tcp: connection refused"):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "submitted")
        self.tick(clock=lambda: 1000.0 + dispatch.LOST_AFTER - 1)
        self.assertEqual(self.entries()[0]["status"], "submitted")
        self.assertEqual(self.submitted, [])
        with mock.patch.object(dispatch, "submit") as submit:
            self.tick(clock=lambda: 1000.0 + dispatch.LOST_AFTER + 1)
        self.assertEqual(submit.call_count, 1)  # back to pending, then submitted again in the same tick
        first = self.entries()[0]
        self.assertEqual(first["status"], "submitted")

    def test_a_crash_before_gh_answers_is_treated_as_ambiguous(self):
        self.fill("a")
        with mock.patch.object(dispatch, "submit", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.tick()
        entry = self.entries()[0]
        self.assertEqual((entry["status"], entry["ambiguous"]), ("submitted", True))

    def test_each_attempt_gets_a_new_token(self):
        self.fill("a")
        with self.submit_error("dial tcp: connection refused"):
            self.tick()
        token = self.entries()[0]["token"]
        with mock.patch.object(dispatch, "submit"):
            self.tick(clock=lambda: 1000.0 + dispatch.LOST_AFTER + 1)
        self.assertNotEqual(self.entries()[0]["token"], token)

    def test_an_unrelated_dispatch_is_not_claimed(self):
        self.fill("a")
        with mock.patch.object(dispatch, "submit"):  # GitHub accepted it, but its run is not listed yet
            self.tick()
        self.runs[500] = {"databaseId": 500, "status": "completed", "conclusion": "success",
                          "event": "workflow_dispatch", "displayTitle": "Benchmark scip other-token"}
        self.tick()
        self.assertIsNone(self.entries()[0]["run_id"])
        token = self.entries()[0]["token"]
        self.runs[501] = {"databaseId": 501, "status": "queued", "conclusion": None,
                          "event": "workflow_dispatch", "displayTitle": f"Benchmark scip {token}"}
        self.tick()
        self.assertEqual(self.entries()[0]["run_id"], 501)

    def test_a_run_from_before_the_submission_is_not_claimed(self):
        self.fill("a")
        self.runs[50] = {"databaseId": 50, "status": "completed", "conclusion": "success",
                         "event": "workflow_dispatch", "displayTitle": "Benchmark scip"}
        self.tick()
        self.assertEqual(self.entries()[0]["run_id"], 51)

    def test_a_deleted_run_fails_its_entry_and_frees_the_queue(self):
        self.fill("a", "b")
        self.tick()
        del self.runs[101]
        real = self.fake_gh

        def deleted(*args):
            if args[:2] == ("run", "view"):
                raise subprocess.CalledProcessError(1, "gh", stderr="failed to get run: HTTP 404: Not Found")
            return real(*args)
        with mock.patch.object(dispatch, "gh", side_effect=deleted):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "failed")
        self.assertIn("deleted", self.entries()[0]["error"])
        self.assertEqual(self.entries()[1]["status"], "submitted")

    def test_a_network_error_while_viewing_a_run_changes_nothing(self):
        self.fill("a")
        self.tick()
        del self.runs[101]

        def down(*args):
            if args[:2] == ("run", "view"):
                raise subprocess.CalledProcessError(1, "gh", stderr="dial tcp: connection refused")
            return self.fake_gh(*args)
        with mock.patch.object(dispatch, "gh", side_effect=down), self.assertRaises(subprocess.CalledProcessError):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "submitted")

    def test_the_workflow_labels_the_run_with_the_token_and_uses_it_for_nothing_else(self):
        workflow = (ROOT / ".github/workflows/bench.yml").read_text()
        self.assertIn("run-name: Benchmark ${{ inputs.solver }} ${{ inputs.token }}", workflow)
        self.assertEqual(workflow.count("inputs.token"), 1)
        self.assertEqual(workflow.count("TOKEN:"), 1)  # only SOLVER_REPO_TOKEN

    def test_add_refuses_options_that_are_not_key_value(self):
        for field in ("base_opts", "cand_opts"):
            with self.subTest(field=field), self.assertRaisesRegex(SystemExit, "key=value"):
                dispatch.add(self.add_args(**{field: "a=1 novalue"}), self.queue)
        self.assertEqual(self.entries(), [])

    def add_args(self, **kw):
        return Namespace(**{"name": "scip-x", "solver": "scip", "candidate": "feat/x", "base": "baseline", "set": "full",
                            "time_limit": "60", "base_opts": "", "cand_opts": "", "feature": "x", "affected": "scip-x", **kw})

    def test_add_refuses_an_affected_list_not_on_main(self):
        with mock.patch.object(dispatch, "on_main", side_effect=lambda path: "affected" not in path):
            with self.assertRaisesRegex(SystemExit, "sets/affected/scip-x.txt"):
                dispatch.add(self.add_args(), self.queue)
        self.assertEqual(self.entries(), [])

    def test_add_refuses_a_set_name_bench_does_not_accept(self):
        with mock.patch.object(dispatch, "on_main", return_value=True):
            for name in ("investigate/scip-x-step2", "../full", "affected/sub/x"):
                with self.subTest(name=name), self.assertRaisesRegex(SystemExit, "not a name bench.py accepts"):
                    dispatch.add(self.add_args(set=name), self.queue)
        self.assertEqual(self.entries(), [])

    def test_add_checks_an_affected_set_used_as_the_test_set(self):
        seen = []
        with mock.patch.object(dispatch, "on_main", side_effect=lambda path: seen.append(path) or True):
            dispatch.add(self.add_args(set="affected/scip-x", affected="scip-x"), self.queue)
        self.assertIn("sets/affected/scip-x.txt", seen)
        self.assertEqual(self.entries()[0]["id"], 1)
        self.assertEqual(self.entries()[0]["status"], "pending")

    def test_confirmation_reaches_the_workflow_under_its_own_name(self):
        with mock.patch.object(dispatch, "on_main", side_effect=lambda path: (ROOT / path).is_file()):
            dispatch.add(self.add_args(set="confirmation", affected=""), self.queue)
        self.tick()
        self.assertIn("set=confirmation", self.submitted[0])


class RecountTest(unittest.TestCase):
    LEDGER = ("date,solver,kind,name,pr,commit,baseline,runs,outcome,chapter,note\n"
              "d,scip,baseline,scip-baseline,,c,,1,frozen,,\n"
              "d,scip,feature,a,,c1,b,1,off,,\n"
              "d,scip,feature,a,,c2,b,2,on,,\n"
              "d,discopt,feature,gone,,c3,b,3,on,,\n"
              "d,discopt,feature,gone,,c3,b,3,not-merged,,\n")

    def test_the_latest_row_decides_and_is_then_filtered(self):
        rows = latest_decisions(self.LEDGER, ("on", "off"))
        self.assertEqual([(r["solver"], r["name"], r["commit"]) for r in rows], [("scip", "a", "c2")])

    def test_a_later_row_of_any_outcome_replaces_the_decision(self):
        ledger = self.LEDGER + "d,scip,feature,a,,c2,b,2,withdrawn,,\n"
        self.assertEqual(latest_decisions(ledger, ("on", "off")), [])


class RecountTest(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.report, self.lists = Path(d.name, "report"), Path(d.name, "lists")
        self.report.mkdir()
        self.lists.mkdir()

    def write(self, name, run_id, rows, limit=60, sha="a" * 40):
        path = self.report / "data" / name / run_id
        path.mkdir(parents=True)
        (path / "run.json").write_text(json.dumps({"time_limit": limit, "set": "full", "arms": {"base": {"sha": "b" * 40}, "cand": {"sha": sha}}}))
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(rows[0]))
            w.writeheader()
            w.writerows(rows)

    def test_the_latest_run_the_declared_class_and_the_next_action(self):
        (self.report / "decisions.csv").write_text(
            "date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"
            f"d,scip,feature,x,,{'c' * 40},{'b' * 40},5,,off,,\n"
            f"d,scip,feature,x,,{'a' * 40},{'b' * 40},5 6,,off,,\n"
            f"d,scip,feature,gone,,{'a' * 40},{'b' * 40},7,,withdrawn,,\n")
        self.write("scip-x", "5", [row("a")], sha="c" * 40)
        self.write("scip-x", "6", [row("a", 60.0, 20.0, "limit", "solved"), row("b", 10.0, 10.0)])
        (self.lists / "scip-x.txt").write_text("a\n")
        topic = self.report / "topics/x"
        topic.mkdir(parents=True)
        (topic / "meta.json").write_text(json.dumps({"solvers": {"scip": {"class": "C"}}}))
        [output] = recount.recount(self.report, self.lists)
        self.assertEqual((output["feature"], output["run"], output["class"]), ("x", "6", "C"))
        self.assertEqual((output["ledger_outcome"], output["recommended"], output["next_action"]), ("off", "on", "decide now"))
        self.assertEqual(output["gains_by_family"], "a 1")
        self.assertEqual(output["gate_coverage"], "0/1")
        self.assertEqual((output["fairness"], output["fairness_instances"], output["fairness_median"]), ("unknown", "1", "-"))
        self.assertEqual(set(output), set(recount.COLUMNS))


    def test_a_fairness_repeat_that_passes_replaces_a_disturbed_run(self):
        (self.report / "decisions.csv").write_text(
            "date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"
            f"d,scip,feature,x,,{'a' * 40},{'b' * 40},6 7,,off,,\n")
        gain = row("a", 60.0, 20.0, "limit", "solved")
        self.write("scip-x", "6", [gain] + [row(f"s{i}", 10.0, 9.0) for i in range(60)])
        self.write("scip-x", "7", [gain] + [row(f"s{i}", 10.0, 10.0) for i in range(60)])
        (self.lists / "scip-x.txt").write_text("a\n")
        [output] = recount.recount(self.report, self.lists)
        self.assertEqual((output["run"], output["fairness"], output["next_action"]), ("7", "passes", "decide now"))
        self.write("scip-x", "8", [gain] + [row(f"s{i}", 10.0, 9.0) for i in range(60)])
        (self.report / "decisions.csv").write_text(
            "date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"
            f"d,scip,feature,x,,{'a' * 40},{'b' * 40},6 8,,off,,\n")
        [output] = recount.recount(self.report, self.lists)
        self.assertEqual((output["run"], output["fairness"]), ("6", "disturbed"))
        self.assertEqual(output["next_action"], "decide with reconsider note (both runs disturbed)")


class TablesTest(unittest.TestCase):
    def test_baseline_rows_include_epoch_and_move_run_folders(self):
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory)
            ledger = []
            cases = [("scip-baseline", "1001", "frozen", "old", "old"),
                     ("scip-baseline-epoch3", "2002", "frozen", "new", "new"),
                     ("scip-baseline-move-epoch2", "3003", "moved", "old", "new")]
            for folder, run_id, outcome, base, candidate in cases:
                run_dir = data / folder / run_id
                run_dir.mkdir(parents=True)
                (run_dir / "run.json").write_text(json.dumps({
                    "arms": {"base": {"sha": base}, "cand": {"sha": candidate}},
                    "time_limit": 60, "workers": 24}))
                (run_dir / "summary.json").write_text(json.dumps({
                    "classes": {"solved": [1, 1], "unverified": [0, 0],
                                "limit": [0, 0], "wrong": [0, 0], "error": [0, 0]},
                    "sgm": [1.0, 1.0]}))
                ledger.append({"kind": "baseline", "solver": "scip", "date": "2026-11-14",
                               "outcome": outcome, "runs": run_id})
            result = tables.baseline_table("scip", ledger, data)
            self.assertIn("frozen & self & 1001 & 60 s", result)
            self.assertIn("frozen & self & 2002 & 60 s", result)
            self.assertIn("moved & old vs new & 3003 & 60 s", result)

    def test_tables_for_every_topic_with_the_scip_names_and_a_cap(self):
        with tempfile.TemporaryDirectory() as d:
            report, lists = Path(d, "report"), Path(d, "lists")
            lists.mkdir()
            report.mkdir()
            sha, base = "a" * 40, "b" * 40
            names = [f"inst_{i}" for i in range(45)]
            (lists / "scip-boolean-lowreach.txt").write_text("\n".join(names) + "\n")
            fields = ["date", "solver", "kind", "name", "pr", "commit", "baseline", "runs", "outcome", "chapter", "note"]
            with open(report / "decisions.csv", "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(fields)
                w.writerow(["d", "scip", "feature", "boolean-lowreach", "", "1" * 40, base, "5", "off", "topics/boolean-exact.tex", ""])
                w.writerow(["d", "scip", "feature", "boolean-lowreach", "", sha, base, "6 7", "on", "topics/boolean-exact", ""])
                w.writerow(["d", "scip", "feature", "no-data", "", sha, base, "8", "off", "", ""])
            (report / "topics/boolean-exact").mkdir(parents=True)
            (report / "topics/boolean-exact/meta.json").write_text(json.dumps({"solvers": {"scip": {"class": "G"}}}))
            for run_id, limit in (("6", 60), ("7", 600)):
                path = report / "data/scip-boolean-lowreach" / run_id
                path.mkdir(parents=True)
                arms = {"base": {"sha": base}, "cand": {"sha": sha}}
                (path / "run.json").write_text(json.dumps({"time_limit": limit, "set": "full", "arms": arms}))
                rows = [row(n) for n in names]
                with open(path / "instances.csv", "w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=sorted(rows[0]))
                    w.writeheader()
                    w.writerows(rows)
            tables.generate(report, lists)
            out = report / "generated"
            results = (out / "boolean-exact-scip-results.tex").read_text()
            self.assertIn("60 s", results)
            self.assertIn("600 s", results)
            affected = (out / "boolean-exact-scip-affected.tex").read_text()
            self.assertIn("Showing 40 of 45", affected)
            self.assertIn(r"inst\_0", affected)
            self.assertNotIn(r"inst\_9", affected)  # names sort as text, so inst_5 to inst_9 are cut
            history = (out / "boolean-exact-scip-history.tex").read_text()
            self.assertIn(" 5 ", history)
            self.assertIn("6 7", history)  # the current decision is part of the history
            self.assertNotIn("bbbbbbbb", history)  # commit IDs stay in the run index
            self.assertIn("No run data", (out / "no-data-scip-results.tex").read_text())
            self.assertIn("no-data", (out / "summary-scip.tex").read_text())
            self.assertIn("aaaaaaaa", (out / "run-index.tex").read_text())
            self.assertTrue((out / "summary-discopt.tex").exists())


class TableDecisionTest(unittest.TestCase):
    """The class and outcome in the results table, from a 60 s and a 600 s run of one feature."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.report, self.lists = self.root / "report", self.root / "lists"
        self.report.mkdir()
        self.lists.mkdir()

    def write_run(self, run_id, limit, rows, opts=None, name="scip-x"):
        path = self.report / "data" / name / run_id
        path.mkdir(parents=True)
        arms = {"base": {"sha": "b" * 40, "opts": {}}, "cand": {"sha": "a" * 40, "opts": opts or {}}}
        (path / "run.json").write_text(json.dumps({"time_limit": limit, "set": "full", "arms": arms}))
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(rows[0]))
            w.writeheader()
            w.writerows(rows)

    def ledger(self, *rows):
        fields = "date,solver,kind,name,pr,commit,baseline,runs,outcome,chapter,note"
        (self.report / "decisions.csv").write_text(fields + "\n" + "\n".join(rows) + "\n")

    def row(self, runs="6 7", outcome="off", name="x", chapter=""):
        return f"d,scip,feature,{name},,{'a' * 40},{'b' * 40},{runs},{outcome},{chapter},"

    def results(self, topic="x"):
        tables.generate(self.report, self.lists)
        return (self.report / "generated" / f"{topic}-scip-results.tex").read_text()

    def meta(self, cls, topic="x"):
        path = self.report / "topics" / topic
        path.mkdir(parents=True)
        (path / "meta.json").write_text(json.dumps({"solvers": {"scip": {"class": cls}}}))

    def test_a_separate_extension_switch_replaces_the_chapter_tables_not_its_history(self):
        self.meta("C", topic="boolean-exact")
        meta = self.report / "topics/boolean-exact/meta.json"
        declaration = json.loads(meta.read_text())
        declaration["solvers"]["scip"].update(feature="boolean-levels", legacy_feature="boolean-lowreach")
        meta.write_text(json.dumps(declaration))
        (self.lists / "scip-boolean-lowreach.txt").write_text("old\n")
        (self.lists / "scip-boolean-levels.txt").write_text("new\n")
        self.ledger(self.row("6", "on", "boolean-lowreach", "topics/boolean-exact"),
                    self.row("7", "on", "boolean-levels", "topics/boolean-exact"))
        self.write_run("6", 60, [row("old")], name="scip-boolean-lowreach")
        self.write_run("7", 60, [row("new")], name="scip-boolean-levels")
        tables.generate(self.report, self.lists)
        generated = self.report / "generated"
        affected = (generated / "boolean-exact-scip-affected.tex").read_text()
        self.assertIn("new", affected)
        self.assertNotIn("old", affected)
        self.assertEqual((generated / "summary-scip.tex").read_text().count("boolean-exact"), 1)
        self.assertIn(" 6 ", (generated / "boolean-exact-scip-history.tex").read_text())

    def test_an_extension_of_two_legacy_routes_replaces_both_in_the_chapter_tables(self):
        self.meta("G", topic="allocation")
        meta = self.report / "topics/allocation/meta.json"
        declaration = json.loads(meta.read_text())
        declaration["solvers"]["scip"].update(feature="newest", legacy_feature=["oldest", "older"])
        meta.write_text(json.dumps(declaration))
        for name in ("oldest", "older", "newest"):
            (self.lists / f"scip-{name}.txt").write_text(f"{name}-model\n")
        self.ledger(self.row("6", "on", "oldest", "topics/allocation"), self.row("7", "off", "older", "topics/allocation"),
                    self.row("8", "on", "newest", "topics/allocation"))
        for run, name in (("6", "oldest"), ("7", "older"), ("8", "newest")):
            self.write_run(run, 60, [row(f"{name}-model")], name=f"scip-{name}")
        tables.generate(self.report, self.lists)
        generated = self.report / "generated"
        affected = (generated / "allocation-scip-affected.tex").read_text()
        self.assertIn("newest-model", affected)
        self.assertNotIn("older-model", affected)
        self.assertEqual((generated / "summary-scip.tex").read_text().count("allocation"), 1)
        history = (generated / "allocation-scip-history.tex").read_text()
        self.assertTrue(all(f" {run} " in history for run in "678"), history)

    def test_the_summary_names_the_current_run_and_not_a_later_control(self):
        self.ledger(self.row("6 9"))
        self.write_run("6", 60, [row("a")])
        self.write_run("9", 60, [row("a")], name="scip-baseline-control")
        tables.generate(self.report, self.lists)
        summary = (self.report / "generated/summary-scip.tex").read_text()
        self.assertIn("& 6 \\\\", summary)
        self.assertNotIn("& 9 \\\\", summary)

    def test_an_old_file_without_the_newer_columns_shows_dashes(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a", 20.0, 10.0)])  # no LP iterations, integral or activity
        self.assertRegex(self.results(), r"LP-iteration ratio on A & -- ")

    def test_a_stored_base_is_stated_below_the_results(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        path = self.report / "data/scip-x/6/run.json"
        path.write_text(json.dumps({**json.loads(path.read_text()), "base_reused_from": {"run": "r"}}))
        self.assertIn("stored results", self.results())

    def test_a_large_set_keeps_the_instances_that_changed_most(self):
        names = [f"inst_{i:02}" for i in range(45)]
        (self.lists / "scip-x.txt").write_text("\n".join(names) + "\n")
        self.ledger(self.row("6"))
        rows = [row(n) for n in names[:-2]] + [row(names[-2], 10.0, 30.0), row(names[-1], 60.0, 10.0, "limit", "solved")]
        self.write_run("6", 60, rows)
        tables.generate(self.report, self.lists)
        affected = (self.report / "generated/x-scip-affected.tex").read_text()
        self.assertIn(r"inst\_43", affected)
        self.assertIn(r"inst\_44", affected)
        self.assertIn("Showing 40 of 45", affected)

    def test_an_empty_list_gives_a_sentence_and_not_an_empty_table(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        tables.generate(self.report, self.lists)
        affected = (self.report / "generated/x-scip-affected.tex").read_text()
        self.assertIn("No affected list", affected)
        self.assertNotIn("tabular", affected)

    def test_a_topic_gets_a_chapter_and_a_declaration_table(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        path = self.report / "topics/x"
        path.mkdir(parents=True)
        declared = {"feature": "x", "pr": 7, "cand_opts": "A_B=1", "class": "G", "gate": "x^2 and a~b"}
        (path / "meta.json").write_text(json.dumps({"title": "A title", "solvers": {"scip": declared}}))
        tables.generate(self.report, self.lists)
        chapter = (self.report / "generated/topic-x.tex").read_text()
        for text in (r"\chapter{A title}", r"\input{topics/x/method}", r"\input{generated/x-scip-results}", r"\input{topics/x/decision}"):
            self.assertIn(text, chapter)
        self.assertNotIn("Discopt", chapter)
        meta = (self.report / "generated/x-scip-meta.tex").read_text()
        self.assertIn(r"scip-dev \#7", meta)
        self.assertIn(r"A\_B=1", meta)
        self.assertIn(r"x\textasciicircum{}2 and a\textasciitilde{}b", meta)

    def test_a_solver_declared_before_its_first_decision_gets_placeholders(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        path = self.report / "topics/x"
        path.mkdir(parents=True)
        declared = {"feature": "x", "class": "G"}
        (path / "meta.json").write_text(json.dumps({"solvers": {"scip": declared, "discopt": declared}}))
        tables.generate(self.report, self.lists)
        generated = self.report / "generated"
        self.assertIn("No decision yet", (generated / "x-discopt-results.tex").read_text())
        self.assertIn("No decision yet", (generated / "x-discopt-affected.tex").read_text())
        self.assertTrue((generated / "x-discopt-history.tex").exists())
        self.assertNotIn("No decision yet", (generated / "x-scip-results.tex").read_text())

    def test_baseline_runs_are_tabulated_and_history_names_baselines_by_date(self):
        fields = "d2,scip,baseline,scip-baseline,,{},,{},{},,"
        self.ledger(fields.format("b" * 40, "5", "frozen"), self.row("6", "off"), self.row("7", "on"))
        self.write_run("6", 60, [row("a")])
        self.write_run("7", 60, [row("a")])
        self.write_run("5", 60, [row("a")], name="scip-baseline")
        classes = {"solved": [10, 9], "unverified": [1, 1], "limit": [3, 4], "wrong": [0, 0], "error": [0, 0]}
        (self.report / "data/scip-baseline/5/summary.json").write_text(json.dumps(
            {"classes": classes, "sgm": [2.0, 3.0], "gained": [], "lost": ["a"]}))
        tables.generate(self.report, self.lists)
        table = (self.report / "generated/baseline-scip.tex").read_text()
        self.assertIn("11/10", table)
        self.assertIn("1.500", table)
        history = (self.report / "generated/x-scip-history.tex").read_text()
        self.assertIn("d & d2 & 6 & -- & off", history)

    def test_the_noise_table_lists_values_and_flaky_instances(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        (self.report / "noise").mkdir()
        (self.report / "noise/scip.json").write_text(json.dumps({"limits": {"60": {
            "runs": ["1"], "s": 0.5, "r": 0.25, "flaky": ["f_1"], "nondeterministic": []}}}))
        tables.generate(self.report, self.lists)
        noise = (self.report / "generated/noise.tex").read_text()
        self.assertIn("0.5000", noise)
        self.assertIn(r"f\_1", noise)

    def test_an_empty_a_shows_dashes_and_the_counts_on_full_and_outside(self):
        (self.report / "noise").mkdir()
        (self.report / "noise/scip.json").write_text(json.dumps({"limits": {"60": {
            "runs": ["1"], "s": 0.0, "r": 0.0, "flaky": [], "nondeterministic": []}}}))
        self.meta("G")
        self.ledger(self.row("6"))
        rows = [row("gain", 60.0, 5.0, "limit", "solved"), row("loss", 5.0, 60.0, "solved", "limit"), row("same"),
                row("better", 60.0, 60.0, "limit", "limit", bounds=(50.0, 90.0)),
                row("worse", 60.0, 60.0, "limit", "limit", bounds=(90.0, 50.0))]
        self.write_run("6", 60, rows)
        results = self.results()
        for label in ("Finished on A, base", "Clear gains on A", "Clear losses on A", "SGM ratio on A, finished by both",
                      "Materially better on A"):
            self.assertIn(f"{label} & -- ", results)
        for label, count in (("Instances in A", 0), ("Finished on full, base", 2), ("Finished on full, candidate", 2),
                             ("Clear gains outside A", 1), ("Clear losses outside A", 1),
                             ("Materially better outside A", 1), ("Materially worse outside A", 1)):
            self.assertIn(f"{label} & {count} ", results)
        summary = (self.report / "generated/summary-scip.tex").read_text()
        self.assertIn("Clear\\\\gains\\\\on A", summary)
        self.assertIn("-- & -- & 1 & 1 &", summary)

    def test_the_counts_on_a_stay_apart_from_those_outside(self):
        (self.lists / "scip-x.txt").write_text("a\n")
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a", 60.0, 5.0, "limit", "solved"), row("b", 60.0, 5.0, "limit", "solved")])
        results = self.results()
        self.assertIn("Clear gains on A & 1 ", results)
        self.assertIn("Clear gains outside A & 1 ", results)
        self.assertIn("Finished on A, base & 0 ", results)

    def test_discopt_has_no_identity_count(self):
        self.ledger(f"d,discopt,feature,x,,{'a' * 40},{'b' * 40},6,off,,")
        self.write_run("6", 60, [row("a", nodes=(1, 2))], name="discopt-x")
        tables.generate(self.report, self.lists)
        results = (self.report / "generated/x-discopt-results.tex").read_text()
        self.assertIn("Identity differences & -- ", results)

    def test_the_class_comes_from_meta_json(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a", 60.0, 20.0, "limit", "solved"), row("b", 10.0, 10.0)])
        (self.lists / "scip-x.txt").write_text("a\n")
        self.meta("C")
        self.assertIn("class C", self.results())

    def test_an_invalid_class_in_meta_json_stops_the_build(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        self.meta("Z")
        with self.assertRaisesRegex(SystemExit, "class"):
            tables.generate(self.report, self.lists)

    def test_without_either_the_list_decides(self):
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a")])
        self.assertIn("class B", self.results())
        (self.lists / "scip-x.txt").write_text("a\n")
        self.assertIn("class G", self.results())

    def test_the_outcome_comes_from_all_limits_together(self):
        # At 60 s alone there is no benefit. At 600 s the instance speeds up clearly.
        self.ledger(self.row())
        self.write_run("6", 60, [r | {"base_pdi": 60.0, "cand_pdi": 60.0}
                                  for r in [row("a", 60.0, 60.0, "limit", "limit"), row("b")]])
        self.write_run("7", 600, [row("a", 500.0, 300.0) | {"base_pdi": 499.0, "cand_pdi": 249.0}])
        (self.lists / "scip-x.txt").write_text("a\nb\n")
        text = self.results()
        self.assertIn("from all limits: on.", text)
        self.assertEqual(text.count("Recommended outcome"), 1)
        self.assertIn("Primal-dual integral ratio on A & 1.000 & 0.500", text)
        self.assertIn("Primal-dual integral ratio on all of A: 0.707 on 2 instances (band 0.010)", text)

    def test_runs_with_different_options_are_not_judged_together(self):
        self.ledger(self.row())
        self.write_run("6", 60, [row("a")])
        self.write_run("7", 600, [row("a")], opts={"k": "v"})
        self.assertIn("not judged together", self.results())

    def test_a_not_merged_row_without_a_chapter_stays_out_of_the_summary(self):
        self.ledger(self.row("6"), self.row("6", "not-merged"), self.row("8", name="kept"))
        self.write_run("6", 60, [row("a")])
        tables.generate(self.report, self.lists)
        summary = (self.report / "generated/summary-scip.tex").read_text()
        self.assertNotIn(" x ", summary.replace("\\", " "))
        self.assertIn("kept", summary)
        self.assertFalse((self.report / "generated/x-scip-results.tex").exists())

    def test_a_not_merged_row_with_a_chapter_is_shown(self):
        self.meta("G")
        (self.lists / "scip-x.txt").write_text("a\n")
        self.ledger(self.row("6", "not-merged"))
        self.write_run("6", 60, [row("a")])
        self.assertIn("not merged", self.results())
        self.assertIn("not merged", (self.report / "generated/summary-scip.tex").read_text())

    def test_the_summary_shows_recommended_and_final_and_stars_a_difference(self):
        (self.lists / "scip-x.txt").write_text("a\n")
        self.ledger(self.row("6", "off"))
        self.write_run("6", 60, [row("a", 60.0, 20.0, "limit", "solved"), row("b")])
        tables.generate(self.report, self.lists)
        summary = (self.report / "generated/summary-scip.tex").read_text()
        self.assertIn(r"\shortstack{Recom-\\mended} & Final", summary)
        self.assertIn("on & off * &", summary)
        self.ledger(self.row("6", "on"))
        tables.generate(self.report, self.lists)
        self.assertIn("on & on &", (self.report / "generated/summary-scip.tex").read_text())

    def test_an_early_base_stop_shows_its_observed_time_as_the_minimum(self):
        (self.lists / "scip-x.txt").write_text("a\n")
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("a", 39.73, 0.73, "limit", "solved"), row("b")])
        results = self.results()
        self.assertIn(r"Seconds saved on clear gains, at least & $\geq$ 39.0 ", results)
        self.assertIn(r"limit & $\geq$ 39.73 & ", (self.report / "generated/x-scip-affected.tex").read_text())

    def test_runs_at_one_limit_combine_and_a_repeat_is_noted(self):
        (self.lists / "scip-x.txt").write_text("a\n")
        self.ledger(self.row("5 6 7 8"))
        self.write_run("5", 60, [row("a", 60.0, 20.0, "limit", "solved"), row("b")])
        self.write_run("6", 60, [row("a", 60.0, 60.0, "limit", "limit")], opts={"seed": "2"})
        self.write_run("7", 600, [row("a")])
        self.write_run("8", 600, [row("b")])
        results = self.results()
        self.assertIn("The excluded run at 60 s covered 1 instance,", results)
        self.assertIn("On 1 instance, at least one arm changed result class", results)
        self.assertIn("Run & 5 & 7 8 ", results)
        self.assertIn("Instances outside A & 1 & 1 ", results)

    def test_excluded_run_counts_class_changes_between_runs_once_per_instance(self):
        # The arms agree within each run. Both change class on a and b between runs.
        self.ledger(self.row())
        self.write_run("6", 60, [row(name, 60.0, 60.0, "limit", "limit") for name in ("a", "b", "c")])
        self.write_run("7", 60, [row("a", 30.0, 10.0), row("b", 10.0, 30.0),
                                  row("c", 60.0, 60.0, "limit", "limit")], opts={"seed": "2"})
        results = self.results()
        self.assertIn("The excluded run at 60 s covered 3 instances, with 1 clear gain and 1 clear loss.", results)
        self.assertIn("Its SGM ratio on instances finished by both arms was 1.000.", results)
        self.assertIn("On 2 instances, at least one arm changed result class between this run and the measurement.", results)

    def test_merged_runs_with_other_options_are_not_judged_together(self):
        self.ledger(self.row("5 6"))
        self.write_run("5", 600, [row("a")])
        self.write_run("6", 600, [row("b")], opts={"k": "v"})
        self.assertIn("not judged together", self.results())

    def test_capped_gains_are_shown_as_a_minimum(self):
        (self.lists / "scip-x.txt").write_text("tln2\ntln4\n")
        self.ledger(self.row("6"))
        self.write_run("6", 60, [row("tln2", 60.0, 20.0, "limit", "solved"), row("tln4", 60.0, 25.0, "limit", "solved"), row("b")])
        results = self.results()
        self.assertIn(r"Seconds saved on clear gains, at least & $\geq$ 75.0 ", results)
        self.assertIn("Clear gains by family & tln 2 ", results)
        self.assertIn("Outside slowdown (unfinished at the limit) & 1.000 ", results)
        self.assertIn("Full ratio (unfinished at the limit) & ", results)
        self.assertIn(r"limit & $\geq$ 60 & ", (self.report / "generated/x-scip-affected.tex").read_text())

    def test_the_history_table_dates_a_row_by_the_base_in_its_run_json(self):
        # The base comes from the runs' metadata, not from the row's baseline column, which can name a baseline
        # the runs did not use: a decision carried over, or a feature built on main and run with its switch off and on.
        dates = {("scip", "old"): "2026-10-31", ("scip", "new"): "2026-11-14"}

        def run(base, opts=None, cand="f"):
            return ({"time_limit": 60, "arms": {"base": {"sha": base, "opts": opts or {}}, "cand": {"sha": cand, "opts": {"k": "1"}}}}, [])

        def self_run(sha):
            return ({"time_limit": 60, "arms": {"base": {"sha": sha}, "cand": {"sha": sha}}}, [])

        runs = {("scip-x", "4"): self_run("new"), ("scip-x", "10"): self_run("old"),
                ("scip-x", "5"): run("old"), ("scip-x", "6"): run("f", {"k": "0"}), ("scip-x", "7"): run("main"),
                ("scip-x", "8"): run("new"), ("scip-x", "11"): run("old", cand="g")}
        rows = [{"date": d, "solver": "scip", "commit": "f", "baseline": "new", "runs": ids, "recommended": "on", "outcome": "on"}
                for d, ids in (("d", "5"), ("e", "9"), ("f", "6"), ("g", "7"), ("h", "4 8"), ("i", "4 6"),
                               ("j", "10 9"), ("k", "11 9"), ("l", "5 8"))]
        text = tables.history_table(rows, dates, runs)
        self.assertIn("d & 2026-10-31 & 5 & on & on", text)
        self.assertIn("e & 2026-11-14 & 9 & on & on", text)  # no listed run collected: the row's baseline column
        self.assertIn("j & 2026-10-31 & 10 9 & on & on", text)  # only a self-comparison collected: its base
        # A collected run that measured another commit, beside a missing one: the data do not say which run
        # measured the row, so the baseline column, which they may contradict, does not count either.
        self.assertIn("k & -- & 11 9 & on & on", text)
        self.assertIn("l & -- & 5 8 & on & on", text)  # measured on two bases
        self.assertIn("f & -- & 6 & on & on", text)  # the feature's build, switch off and on, is not a baseline
        self.assertIn("g & -- & 7 & on & on", text)  # a base that is not a baseline
        self.assertIn("h & 2026-11-14 & 4 8 & on & on", text)
        self.assertIn("i & -- & 4 6 & on & on", text)  # a listed self-comparison measures no feature

    def test_the_history_table_reads_the_recommended_column_and_old_rows_without_it(self):
        self.ledger(self.row("5"), self.row("6"))
        self.write_run("6", 60, [row("a")])
        (self.report / "decisions.csv").write_text(
            "date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"
            f"d,scip,feature,x,,{'c' * 40},{'b' * 40},5,not-merged,off,,\n"
            f"d,scip,feature,x,,{'a' * 40},{'b' * 40},6,on,on,,\n")
        tables.generate(self.report, self.lists)
        self.assertIn("5 & not merged & off", (self.report / "generated/x-scip-history.tex").read_text())

    def test_a_current_fail_correctness_row_is_shown(self):
        self.ledger(self.row("6", "fail-correctness"))
        tables.generate(self.report, self.lists)
        self.assertIn("fail-correctness", (self.report / "generated/summary-scip.tex").read_text())


class WorkerTest(unittest.TestCase):
    def test_the_record_holds_what_the_result_reports(self):
        fake = '''
class Result:
    status = "feasible"; objective = 3.0; bound = 2.0; node_count = 7; root_bound = 1.5
    solver_stats = {"lp/iters": 42.0, "gap_criterion": "absolute"}
class Model:
    def solve(self, **kw):
        assert kw == {"time_limit": 5.0, "threads": 1}  # no callback may change the solve
        import os
        assert os.environ["DISCOPT_FEATURE_MARKERS"] == "1"  # the harness reads the marker lines
        return Result()
def from_nl(path):
    return Model()
'''
        with tempfile.TemporaryDirectory() as d:
            package = Path(d, "discopt")
            package.mkdir()
            (package / "__init__.py").write_text("__version__ = 'test'\n")
            (package / "modeling.py").write_text(fake)
            out = Path(d, "out.json")
            subprocess.run([sys.executable, str(ROOT / "solvers/discopt_worker.py"), "m.nl", "5", str(out)], check=True,
                           env={"PYTHONPATH": d, "PATH": "/usr/bin:/bin"})
            record = json.loads(out.read_text())
        self.assertEqual((record["lp_iterations"], record["root_bound"], record["pdi"]), (42.0, 1.5, None))
        self.assertEqual(record["status"], "feasible")


if __name__ == "__main__":
    unittest.main()


class AffectedListTest(unittest.TestCase):
    def test_declared_list_wins_over_the_feature_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            sets = Path(tmp) / "sets" / "affected"
            sets.mkdir(parents=True)
            (sets / "discopt-levels.txt").write_text("a\nb\n")
            (sets / "discopt-levels-main.txt").write_text("a\nb\nc\n")
            row = {"solver": "discopt", "name": "levels"}
            self.assertEqual(tables.affected_of(row, sets), ["a", "b"])
            self.assertEqual(tables.affected_of(row, sets, declared="sets/affected/discopt-levels-main.txt"), ["a", "b", "c"])
            self.assertEqual(tables.affected_of(row, sets, declared="sets/affected/missing.txt"), ["a", "b"])

    def test_the_final_split_unions_the_lists_of_the_features_on_now(self):
        with tempfile.TemporaryDirectory() as tmp:
            sets = Path(tmp) / "sets" / "affected"
            sets.mkdir(parents=True)
            for name, names in (("scip-x", "a"), ("scip-y", "b"), ("scip-new", "e"), ("scip-new-main", "c"),
                                ("scip-old", "d"), ("scip-w", "f"), ("discopt-y", "g")):
                (sets / f"{name}.txt").write_text(names + "\n")
            report = Path(tmp) / "report"
            (report / "topics/t").mkdir(parents=True)
            metas = {"t": {"solvers": {"scip": {"feature": "new", "legacy_feature": "old",
                                                "affected": "sets/affected/scip-new-main.txt"}}}}
            (report / "topics/t/meta.json").write_text(json.dumps(metas["t"]))
            # x was on and is now off, w is off and y is not merged in Discopt. Topic t keeps both its new feature,
            # whose declared list wins over its name, and its legacy feature, with the list named after it. Feature v
            # has no list file, so its decision run's stored list counts.
            runs = {("scip-v", "9"): ({"time_limit": 60, "arms": {"base": {"sha": "b" * 40}, "cand": {"sha": "c" * 40}},
                                       "affected": {"instances": ["h"]}}, [{"instance": "h"}])}
            ledger = ("date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"
                      + "".join(f"2026-11-23,{solver},feature,{name},,c,b,{'9' if name == 'v' else ''},,{outcome},{chapter},\n" for solver, name, outcome, chapter in (
                          ("scip", "x", "on", ""), ("scip", "y", "on", ""), ("scip", "v", "on", ""), ("scip", "old", "on", "topics/t"),
                          ("scip", "new", "on", "topics/t"), ("scip", "w", "off", ""), ("scip", "x", "off", ""),
                          ("discopt", "y", "not-merged", ""))))
            self.assertEqual(tables.affected_on(report, ledger, metas, runs, sets), {"scip": {"b", "c", "d", "h"},
                                                                                   "discopt": set()})
            # w is turned on the next day: a run that started before that does not count its list.
            ledger += "2026-11-24,scip,feature,w,,c,b,,,on,,\n"
            self.assertEqual(tables.affected_on(report, ledger, metas, runs, sets)["scip"], {"b", "c", "d", "f", "h"})
            self.assertEqual(tables.affected_on(report, ledger, metas, runs, sets, "2026-11-23")["scip"], {"b", "c", "d", "h"})
