"""CLI regressions for current decisions in an append-only campaign master."""

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("decision_impact_table.py")


def record(feature, advice, ratio, *, historical=False):
    return {
        "feature": feature,
        "solver": "scip" if feature.startswith("scip-") else "discopt",
        "display_name": feature,
        "chapter_label": "ch:" + feature,
        "accepted_recommendation": advice,
        "recommendation_status": "historical a767" if historical else "current AB5",
        "affected_aggregate_meaningful": True,
        "affected": {"instances": 55, "sgm_ratio": ratio},
        "full": {"gained": [], "lost": [], "borderline_flips": [],
                 "sgm_ratio": ratio},
    }


class CurrentDecisionCLITests(unittest.TestCase):
    def render(self, records, document="main"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            master = root / "master.json"
            mapping = root / "topics.json"
            output = root / "impact.tex"
            master.write_text(json.dumps(records))
            before = master.read_bytes()
            mapping.write_text(json.dumps({"topics": [
                {"document": "main", "features": [{"id": "scip-boolean-lowreach"}]},
                {"document": "heuristics", "features": [{"id": "discopt-functional-repair"}]},
                {"document": "engineering", "features": [{"id": "discopt-highs-node-lp-v2"}]},
            ]}))
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(master), "--topic-map", str(mapping),
                 "--document", document, "--out", str(output)],
                capture_output=True, text=True,
            )
            self.assertEqual(master.read_bytes(), before)
            return result, output.read_text() if output.exists() else None

    def test_current_epoch_replaces_historical_row_without_changing_master(self):
        old = record("scip-boolean-lowreach", "on", 0.952351, historical=True)
        current = record("scip-boolean-lowreach", "on", 0.953302)
        archive = record("discopt-functional-repair", "off", 1.004)
        result, text = self.render([old, archive, current])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(text.count(r"\hyperref[ch:scip-boolean-lowreach]"), 1)
        self.assertIn("0.953302", text)
        self.assertNotIn("0.952351", text)
        self.assertNotIn("historical on", text)
        self.assertNotIn("discopt-functional-repair", text)

    def test_latest_disposition_is_not_restricted_to_on_off(self):
        old = record("scip-boolean-lowreach", "on", 0.95)
        latest = copy.deepcopy(old)
        latest["accepted_recommendation"] = "not-merged"
        result, text = self.render([old, latest])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(text.count(r"\hyperref[ch:scip-boolean-lowreach]"), 1)
        self.assertIn("not-merged", text)

    def test_archive_scope_and_unknown_feature_guard_remain(self):
        main = record("scip-boolean-lowreach", "on", 0.95)
        archive = record("discopt-functional-repair", "off", 1.004)
        result, text = self.render([main, archive], "heuristics")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("discopt-functional-repair", text)
        self.assertNotIn("scip-boolean-lowreach", text)
        unknown = record("unknown-feature", "off", 1)
        result, text = self.render([main, unknown])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing from the document map", result.stderr)
        self.assertIsNone(text)

    def test_engineering_archive_keeps_advice_without_entering_main(self):
        main = record("scip-boolean-lowreach", "on", 0.95)
        engineering = record("discopt-highs-node-lp-v2", "on", 0.999818)
        engineering["slowdown_tradeoff_accepted"] = True
        result, text = self.render([main, engineering], "engineering")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("discopt-highs-node-lp-v2", text)
        self.assertIn("0.999818", text)
        self.assertIn("explained material slowdown", text)
        self.assertNotIn("scip-boolean-lowreach", text)
        result, text = self.render([main, engineering])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("discopt-highs-node-lp-v2", text)
        self.assertNotIn("explained material slowdown", text)


if __name__ == "__main__":
    unittest.main()
