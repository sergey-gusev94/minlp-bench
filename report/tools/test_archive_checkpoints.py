"""Archive checkpoint contracts, using small owned files and immutable-byte mocks."""
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import check_topic_report as checker
import measured_extension as extension

OLD = extension.HISTORICAL_COMMIT
NEW = extension.ENGINEERING_ARCHIVE_COMMIT


class ArchiveCheckpointTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="archive-checkpoint-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        common = {
            "report/heuristics.tex": br"\input{heuristic-body}",
            "report/heuristic-body.tex": b"Historical heuristic body\n",
            "report/heuristics.pdf": b"historical heuristic PDF bytes\n",
            "report/archive-old.tex": b"Historical engineering body\n",
        }
        self.frozen = {}
        for commit in (OLD, NEW):
            for name, data in common.items():
                self.frozen[commit, name] = data
        self.frozen[OLD, "report/engineering.tex"] = br"\input{archive-old}"
        self.frozen[OLD, "report/engineering.pdf"] = b"historical engineering PDF bytes\n"
        self.frozen[NEW, "report/engineering.tex"] = br"\input{archive-old}\input{z-new}"
        self.frozen[NEW, "report/engineering.pdf"] = b"reviewed current engineering PDF bytes\n"
        self.frozen[NEW, "report/z-new.tex"] = b"Reviewed engineering addition\n"
        self.frozen[NEW, "report/unreachable.tex"] = b"Existing but unapproved reachable addition\n"
        for (commit, name), data in self.frozen.items():
            if commit == NEW:
                self.put(name, data)
        self.calls = []
        self.git = patch.object(extension, "git_bytes", self.read_frozen)
        self.git.start()
        self.addCleanup(self.git.stop)
        self.campaign = {
            "root": self.root, "mapping": {"topics": [], "solver_feature_count": 0},
            "new_topics": [], "accepted_receipts": {}, "matrix": [], "ledger": [], "pending": [],
        }

    def put(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def read_frozen(self, root, name, commit=OLD):
        self.assertEqual(root, self.root)
        self.calls.append((name, commit))
        if (commit, name) not in self.frozen:
            raise subprocess.CalledProcessError(128, ["git", "show", commit + ":" + name])
        return self.frozen[commit, name]

    def graphs(self):
        return {
            "main": {"visited": []},
            **{name: checker.include_graph(self.root / "report", name + ".tex")
               for name in ("heuristics", "engineering")},
        }

    def check(self, graphs=None):
        return extension.check_graphs(
            self.campaign, self.graphs() if graphs is None else graphs,
            archive_checkpoints={"heuristics": OLD, "engineering": NEW},
        )

    def test_current_checkpoint_is_explicit_for_each_document(self):
        self.check()
        self.assertTrue(self.calls)
        self.assertTrue(all(commit == OLD for name, commit in self.calls if "heuristic" in name))
        self.assertTrue(all(commit == NEW for name, commit in self.calls if "heuristic" not in name))

    def test_historical_default_and_explicit_context_stay_equivalent(self):
        for name in ("report/engineering.tex", "report/engineering.pdf"):
            self.put(name, self.frozen[OLD, name])
        graphs = self.graphs()
        default = extension.check_graphs(self.campaign, graphs)
        explicit = extension.check_graphs(
            self.campaign, graphs, archive_checkpoints={"heuristics": OLD, "engineering": OLD})
        self.assertEqual(default, explicit)
        self.assertTrue(all(commit == OLD for _, commit in self.calls))

    def test_measurement_counts_do_not_select_an_archive_epoch(self):
        self.campaign.update(extension_measurements=999, successor_events=999)
        with self.assertRaises((ValueError, subprocess.CalledProcessError)):
            extension.check_graphs(self.campaign, self.graphs())
        self.check()

    def test_incomplete_unapproved_or_dynamic_contexts_fail_before_git(self):
        graphs = self.graphs()
        for context in ({}, {"engineering": NEW}, {"heuristics": OLD},
                        {"heuristics": OLD, "engineering": NEW, "main": OLD},
                        {"heuristics": NEW, "engineering": NEW},
                        {"heuristics": OLD, "engineering": "HEAD"},
                        {"heuristics": OLD, "engineering": "0" * 40}, [], "HEAD"):
            with self.subTest(context=context):
                self.calls.clear()
                with self.assertRaisesRegex(ValueError, "unapproved archive checkpoints"):
                    extension.check_graphs(self.campaign, graphs, archive_checkpoints=context)
                self.assertEqual(self.calls, [])

    def test_document_graph_set_is_complete(self):
        graphs = self.graphs()
        del graphs["engineering"]
        with self.assertRaisesRegex(ValueError, "complete document graphs"):
            self.check(graphs)

    def test_modified_historical_and_new_leaves_are_rejected(self):
        for name in ("report/archive-old.tex", "report/z-new.tex"):
            with self.subTest(name=name):
                self.put(name, self.frozen[NEW, name] + b"Changed\n")
                with self.assertRaisesRegex(ValueError, "immutable archive"):
                    self.check()
                self.put(name, self.frozen[NEW, name])

    def test_deleted_reachable_leaf_is_rejected(self):
        for name in ("report/archive-old.tex", "report/z-new.tex"):
            with self.subTest(name=name):
                (self.root / name).unlink()
                with self.assertRaisesRegex(AssertionError, "missing input"):
                    self.check()
                self.put(name, self.frozen[NEW, name])

    def test_hidden_deletion_cannot_change_an_exact_parent(self):
        self.put("report/engineering.tex", br"\input{z-new}")
        (self.root / "report/archive-old.tex").unlink()
        with self.assertRaisesRegex(ValueError, "immutable archive: report/engineering.tex"):
            self.check()

    def test_new_reachable_input_requires_an_approved_parent(self):
        self.put("report/engineering.tex", self.frozen[NEW, "report/engineering.tex"]
                 + br"\input{unreachable}")
        with self.assertRaisesRegex(ValueError, "immutable archive: report/engineering.tex"):
            self.check()

    def test_root_is_checked_even_when_not_in_supplied_visited(self):
        graphs = self.graphs()
        path = self.root / "report/engineering.tex"
        graphs["engineering"]["visited"].remove(path)
        self.put("report/engineering.tex", self.frozen[NEW, "report/engineering.tex"] + b"\n% changed\n")
        with self.assertRaisesRegex(ValueError, "immutable archive: report/engineering.tex"):
            self.check(graphs)

    def test_modified_or_missing_pdfs_are_rejected(self):
        for document in ("heuristics", "engineering"):
            name = "report/" + document + ".pdf"
            commit = OLD if document == "heuristics" else NEW
            with self.subTest(document=document):
                self.put(name, b"Changed PDF bytes")
                with self.assertRaisesRegex(ValueError, "immutable archive"):
                    self.check()
                (self.root / name).unlink()
                with self.assertRaises(FileNotFoundError):
                    self.check()
                self.put(name, self.frozen[commit, name])

    def test_missing_approved_git_object_is_not_swallowed(self):
        failure = subprocess.CalledProcessError(128, ["git", "show", NEW])
        with patch.object(extension, "git_bytes", side_effect=failure):
            with self.assertRaises(subprocess.CalledProcessError) as seen:
                self.check()
        self.assertIs(seen.exception, failure)

    def test_missing_reachable_git_blob_is_not_skipped(self):
        name = "report/missing-from-checkpoint.tex"
        self.put(name, b"Unapproved source fixture\n")
        graphs = self.graphs()
        graphs["engineering"]["visited"].append(self.root / name)
        with self.assertRaises(subprocess.CalledProcessError):
            self.check(graphs)

    def test_cli_supplies_current_source_owned_checkpoint_mapping(self):
        args = ["check_topic_report", "--report", str(self.root / "report")]
        with patch.object(checker, "check", return_value={"fixture": True}) as check:
            with patch("sys.argv", args), patch("sys.stdout"):
                checker.main()
        self.assertEqual(check.call_args.args[0], self.root / "report")
        self.assertEqual(check.call_args.kwargs,
                         {"archive_checkpoints": {"heuristics": OLD, "engineering": NEW}})


if __name__ == "__main__":
    unittest.main()
