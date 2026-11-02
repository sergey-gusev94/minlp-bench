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

    def test_finishing_late_in_both_arms_is_flaky(self):
        self.assertEqual(noise.noise_at_limit([[row("x", 58.0, 57.0), row("y")]], 60.0)["flaky"], ["x"])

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
            self.assertEqual(sorted(entry), ["flaky", "nondeterministic", "r", "runs", "s"])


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
            long = self.write_run(d, "long", 600, [row("a", 500.0, 300.0)])
            result = self.run_decide(short, long, "--class", "G", "--json")
            self.assertEqual(result.returncode, 0, result.stderr)
            document = json.loads(result.stdout)
            self.assertEqual(sorted(document["affected"]), ["600"])
            self.assertEqual(document["outcome"], "on")  # by the SGM ratio at 600 s
            self.assertIn("Default outcome: on", self.run_decide(short, "--class", "G").stdout)

    def test_two_runs_at_one_limit_are_refused(self):
        with tempfile.TemporaryDirectory() as d:
            one, two = (self.write_run(d, n, 60, [row("a")]) for n in ("one", "two"))
            result = self.run_decide(one, two, "--class", "B")
            self.assertIn("several runs at one time limit", result.stderr)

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
            self.runs[run_id] = {"databaseId": run_id, "status": "queued", "conclusion": None, "event": "workflow_dispatch"}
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
        self.runs[90] = {"databaseId": 90, "status": "in_progress", "conclusion": None, "event": "workflow_dispatch"}
        self.tick()
        self.assertEqual(self.submitted, [])
        self.assertEqual(self.entries()[0]["status"], "pending")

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

    def test_a_transient_failure_keeps_the_entry_pending(self):
        self.fill("a")
        with self.submit_error("dial tcp: connection refused"):
            self.tick()
        self.assertEqual(self.entries()[0]["status"], "pending")

    def add_args(self, **kw):
        return Namespace(**{"name": "scip-x", "solver": "scip", "candidate": "feat/x", "base": "baseline", "set": "full",
                            "time_limit": "60", "base_opts": "", "cand_opts": "", "feature": "x", "affected": "scip-x", **kw})

    def test_add_refuses_an_affected_list_not_on_main(self):
        with mock.patch.object(dispatch, "on_main", side_effect=lambda path: "affected" not in path):
            with self.assertRaisesRegex(SystemExit, "sets/affected/scip-x.txt"):
                dispatch.add(self.add_args(), self.queue)
        self.assertEqual(self.entries(), [])

    def test_add_checks_an_affected_set_used_as_the_test_set(self):
        seen = []
        with mock.patch.object(dispatch, "on_main", side_effect=lambda path: seen.append(path) or True):
            dispatch.add(self.add_args(set="affected/scip-x", affected="scip-x"), self.queue)
        self.assertIn("sets/affected/scip-x.txt", seen)
        self.assertEqual(self.entries()[0]["id"], 1)
        self.assertEqual(self.entries()[0]["status"], "pending")


class RecountTest(unittest.TestCase):
    LEDGER = ("date,solver,kind,name,pr,commit,baseline,runs,outcome,chapter,note\n"
              "d,scip,baseline,scip-baseline,,c,,1,frozen,,\n"
              "d,scip,feature,a,,c1,b,1,off,,\n"
              "d,scip,feature,a,,c2,b,2,on,,\n"
              "d,discopt,feature,gone,,c3,b,3,on,,\n"
              "d,discopt,feature,gone,,c3,b,3,not-merged,,\n")

    def test_the_latest_on_or_off_row_per_feature_without_not_merged_ones(self):
        rows = recount.latest_decisions(self.LEDGER)
        self.assertEqual([(r["solver"], r["name"], r["commit"]) for r in rows], [("scip", "a", "c2")])

    def test_the_list_of_the_measured_commit_comes_first(self):
        top = "report/data/scip-a/declaration/affected.txt"
        other = "report/data/scip-a/declaration/aaa/affected.txt"
        own = "report/data/scip-a/declaration/bbb/affected.txt"
        self.assertEqual(recount.pick_affected([top, other, own], "bbb"), own)
        self.assertEqual(recount.pick_affected([other, top], "ccc"), top)
        self.assertEqual(recount.pick_affected([other], "ccc"), other)
        self.assertIsNone(recount.pick_affected([], "ccc"))

    def test_a_feature_without_a_list_counts_as_class_b(self):
        rows = [row("a", 60.0, 20.0, "limit", "solved")]
        output = recount.recount_row({"solver": "scip", "name": "x", "outcome": "off"}, rows, 60.0, None, None)
        self.assertEqual((output["class_assumption"], output["affected_size"]), ("B", 0))


class TablesTest(unittest.TestCase):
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
                w.writerow(["d", "scip", "feature", "boolean-lowreach", "", "1" * 40, base, "5", "off", "", ""])
                w.writerow(["d", "scip", "feature", "boolean-lowreach", "", sha, base, "6 7", "on", "", ""])
                w.writerow(["d", "scip", "feature", "no-data", "", sha, base, "8", "off", "", ""])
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
            self.assertIn("bbbbbbbb", (out / "boolean-exact-scip-history.tex").read_text())
            self.assertIn("No run data", (out / "no-data-scip-results.tex").read_text())
            self.assertIn("no-data", (out / "summary-scip.tex").read_text())
            self.assertIn("aaaaaaaa", (out / "run-index.tex").read_text())
            self.assertTrue((out / "summary-discopt.tex").exists())


class WorkerTest(unittest.TestCase):
    def test_the_record_holds_what_the_result_reports(self):
        fake = '''
class Result:
    status = "feasible"; objective = 3.0; bound = 2.0; node_count = 7; root_bound = 1.5
    solver_stats = {"lp/iters": 42.0, "gap_criterion": "absolute"}
class Model:
    def solve(self, **kw):
        assert kw == {"time_limit": 5.0, "threads": 1}  # no callback may change the solve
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
