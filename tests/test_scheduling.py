import argparse
import hashlib
import json
import socket
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

import bench


class LaunchTest(unittest.TestCase):
    def test_solver_launches_are_unpinned_unless_a_cpu_is_requested(self):
        for solver in ("discopt", "scip"):
            for cpu in (None, 0):
                with self.subTest(solver=solver, cpu=cpu), tempfile.TemporaryDirectory() as d:
                    run = {"solver": solver, "time_limit": 60, "memory_mb": 16000,
                           "dir": d, "scip_deps": "/deps",
                           "arms": {"cand": {"build": "/build", "opts": {}}}}
                    with mock.patch.object(bench.subprocess, "Popen") as launch:
                        launch.return_value.wait.return_value = 0
                        rec = bench.solve({"name": "case", "arm": "cand"}, cpu, run)
                    cmd = launch.call_args.args[0]
                    executable = "/build/venv/bin/python" if solver == "discopt" else "/build/build/bin/scip"
                    if cpu is None:
                        self.assertEqual(cmd[0], executable)
                    else:
                        self.assertEqual(cmd[:4], ["taskset", "-c", "0", executable])
                    self.assertEqual(rec["cpu"], cpu)
                    env = launch.call_args.kwargs["env"]
                    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
                        self.assertEqual(env[key], "1")

    def test_cli_keeps_48_workers_and_defaults_to_automatic_placement(self):
        argv = ["bench.py", "run", "--solver", "scip", "--cand", "candidate", "--set", "smoke"]
        with mock.patch("sys.argv", argv), mock.patch.object(bench, "run_bench") as run:
            bench.main()
        args = run.call_args.args[0]
        self.assertEqual(args.workers, 48)
        self.assertIsNone(args.cpus)


class PlacementCacheTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        data = self.home / "minlplib"
        (data / "nl").mkdir(parents=True)
        (data / "nl/case.nl").touch()
        self.run_count = 0

        def solve(task, cpu, run):
            return {**task, "cpu": cpu, "wall": 0.0, "status": "optimal"}

        replacements = {
            "HOME": self.home, "DATA": data,
            "load_set": mock.Mock(return_value=["case"]),
            "resolve": mock.Mock(return_value="a" * 40),
            "recipe": mock.Mock(return_value="recipe"),
            "build": mock.Mock(return_value=Path("/build")),
            "git": mock.Mock(return_value="harness-commit"),
            "solve": mock.Mock(side_effect=solve), "report": mock.Mock(),
        }
        patch = mock.patch.multiple(bench, **replacements)
        patch.start()
        self.addCleanup(patch.stop)

    def run_harness(self, cpus=None, workers=2, out=None):
        # Only the queue, metadata and cache use real code. No solver or build is launched.
        out = out or self.home / f"run-{self.run_count}"
        self.run_count += 1
        args = argparse.Namespace(solver="scip", set="test", base="baseline", cand="candidate",
                                  time_limit=60, memory_mb=16000, workers=workers, cpus=cpus,
                                  base_opt=[], cand_opt=[], fresh_base=False, out=str(out))
        with redirect_stdout(StringIO()):
            bench.run_bench(args)
        records = [json.loads(line) for line in (out / "results.jsonl").read_text().splitlines()]
        return json.loads((out / "run.json").read_text()), records

    def test_automatic_and_distinct_pinning_lists_have_separate_baselines(self):
        automatic, records = self.run_harness()
        self.assertIsNone(automatic["cpus"])
        self.assertIsNone(automatic["base_reused_from"])
        self.assertEqual(len(records), 2)
        self.assertTrue(all(rec["cpu"] is None for rec in records))

        repeated, _ = self.run_harness()
        self.assertEqual(repeated["base_reused_from"]["run"], automatic["dir"])

        pinned, _ = self.run_harness("0-1")
        self.assertEqual(pinned["cpus"], [0, 1])
        self.assertIsNone(pinned["base_reused_from"])

        equivalent, _ = self.run_harness("0,1,2")
        self.assertEqual(equivalent["cpus"], [0, 1])
        self.assertEqual(equivalent["base_reused_from"]["run"], pinned["dir"])

        different, _ = self.run_harness("2-3")
        self.assertIsNone(different["base_reused_from"])

    def test_baselines_without_a_placement_key_are_not_reused(self):
        key = {"solver": "scip", "sha": "a" * 40, "recipe": "recipe", "opts": {},
               "instances": ["case"], "time_limit": 60, "workers": 2, "memory_mb": 16000,
               "host": socket.gethostname(), "parse": bench.SCIP_PARSE}
        digest = hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:16]
        stored = self.home / "baselines/scip" / digest
        stored.mkdir(parents=True)
        (stored / "results.jsonl").write_text("")
        (stored / "source.json").write_text(json.dumps({"run": "old-pinned-run", "measured": "old"}))

        run, _ = self.run_harness()
        self.assertIsNone(run["base_reused_from"])

    def test_invalid_worker_counts_or_short_pinning_lists_are_rejected(self):
        for workers, cpus, message in ((0, None, "workers must be at least 1"),
                                       (-1, None, "workers must be at least 1"),
                                       (2, "0", "CPU list has 1 entries for 2 workers")):
            with self.subTest(workers=workers, cpus=cpus), self.assertRaises(SystemExit) as error:
                self.run_harness(cpus, workers)
            self.assertEqual(str(error.exception), message)
        bench.build.assert_not_called()

    def test_resume_preserves_records_and_rejects_changed_placement_or_workers(self):
        run, records = self.run_harness()
        out = Path(run["dir"])
        bench.solve.reset_mock()
        self.run_harness(out=out)
        bench.solve.assert_not_called()

        before = (out / "run.json").read_bytes()
        for cpus, workers in (("0-1", 2), (None, 1)):
            with self.subTest(cpus=cpus, workers=workers), self.assertRaisesRegex(
                    SystemExit, "workers or CPU placement differ"):
                self.run_harness(cpus, workers, out)
            self.assertEqual((out / "run.json").read_bytes(), before)
        self.assertEqual([json.loads(line) for line in (out / "results.jsonl").read_text().splitlines()], records)
        bench.solve.assert_not_called()


if __name__ == "__main__":
    unittest.main()
