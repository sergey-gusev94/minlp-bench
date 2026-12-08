"""The report's chapter structure: the ledger join, the new topic layout, the chapter list, the
bibliography and the prose checks. tests/data/new-layout-topic is a topic in the new layout."""
import csv
import json
import math
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools import check_repo, tables
from tools.metrics import latest_decisions

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = ROOT / "tests/data/new-layout-topic"
LEDGER = "date,solver,kind,name,pr,commit,baseline,runs,recommended,outcome,chapter,note\n"


def run_row(name):
    return {"instance": name, "ref_primal": 100.0, "base_class": "solved", "cand_class": "solved", "base_time": 10.0,
            "cand_time": 5.0, "base_nodes": 1, "cand_nodes": 1, "base_objective": 10.0, "cand_objective": 10.0,
            "base_bound": 10.0, "cand_bound": 10.0}


class ReportCase(unittest.TestCase):
    """A report with the fixture topic, measured in SCIP as feature binary-products, and a legacy topic."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.report, self.lists = Path(d.name, "report"), Path(d.name, "lists")
        self.lists.mkdir()
        shutil.copytree(FIXTURE, self.report / "topics/new-layout-topic")
        self.topic("legacy", "A legacy topic")
        self.ledger(f"d,scip,feature,binary-products,,{'a' * 40},{'b' * 40},6,on,on,topics/new-layout-topic,")
        path = self.report / "data/scip-binary-products/6"
        path.mkdir(parents=True)
        arms = {"base": {"sha": "b" * 40, "opts": {}}, "cand": {"sha": "a" * 40, "opts": {}}}
        (path / "run.json").write_text(json.dumps({"time_limit": 60, "set": "full", "arms": arms}))
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(run_row("a")))
            w.writeheader()
            w.writerows([run_row("a"), run_row("b")])

    def topic(self, topic, title, solvers=("scip",), classification=None):
        path = self.report / "topics" / topic
        path.mkdir(parents=True)
        meta = {"title": title, "solvers": {s: {"feature": topic, "class": "G", "gate": "g"} for s in solvers}}
        if classification:
            meta["classification"] = classification
        (path / "meta.json").write_text(json.dumps(meta))
        return path

    def ledger(self, *rows):
        (self.report / "decisions.csv").write_text(LEDGER + "\n".join(rows) + "\n")

    def generate(self):
        tables.generate(self.report, self.lists)
        return self.report / "generated"


class ChapterTest(ReportCase):
    def test_a_new_layout_chapter_has_the_box_and_the_sections_in_order(self):
        chapter = (self.generate() / "topic-new-layout-topic.tex").read_text()
        order = [r"\fbox", r"\section{Contribution}", r"\input{topics/new-layout-topic/contribution}",
                 r"\section{Prior work}", r"\section{Method}", r"\section{Implementation}",
                 r"\input{topics/new-layout-topic/implementation}", r"\ref{app:new-layout-topic}", "Protocol class",
                 r"\section{Results}", r"\input{generated/new-layout-topic-scip-results}", r"\section{Decision}",
                 r"\input{topics/new-layout-topic/decision}", r"\section{History}"]
        positions = [chapter.find(text) for text in order]
        self.assertNotIn(-1, positions, dict(zip(order, positions)))
        self.assertEqual(positions, sorted(positions))
        for text in ("Novelty & Known method", "Prior implementation & General solver", "Partial in baseline & SCIP",
                     "Search notes & SCIP's product detection",
                     "Reformulation", "Part of model", "SCIP: presolve", "Decision & SCIP: on",
                     r"\texttt{presolving/\allowbreak{}binaryproducts/\allowbreak{}enabled=\allowbreak{}TRUE}", r"scip-dev \#1"):
            self.assertIn(text, chapter)
        self.assertNotIn("Every product term", chapter)  # the gate is in the appendix

    def test_a_legacy_topic_keeps_the_old_chapter(self):
        chapter = (self.generate() / "topic-legacy.tex").read_text()
        self.assertEqual(chapter.splitlines(), [
            r"\chapter{A legacy topic}", r"\label{ch:legacy}", r"\input{topics/legacy/method}", r"\section{Results}",
            r"\noindent Section~\ref{sec:methods-reading} explains the rows and columns of the tables below, "
            r"and Section~\ref{sec:methods-metrics} the metrics.", "",
            r"\subsection{SCIP}", r"\input{generated/legacy-scip-meta}", r"\subsubsection*{Results}",
            r"\input{generated/legacy-scip-results}", r"\subsubsection*{Affected instances}",
            r"\input{generated/legacy-scip-affected}", r"\input{topics/legacy/decision}", r"\section{History}",
            r"\subsection*{SCIP}", r"\input{generated/legacy-scip-history}"])

    def test_a_new_layout_topic_needs_its_section_files_and_a_solver(self):
        (self.report / "topics/new-layout-topic/priorwork.tex").unlink()
        with self.assertRaisesRegex(SystemExit, "needs priorwork.tex"):
            self.generate()

    def test_the_affected_table_shows_each_arm_s_result_and_whole_node_counts(self):
        row = {**run_row("a"), "cand_class": "limit", "cand_time": 61.0, "cand_gap": 0.5,
               "base_nodes": "257151.0", "cand_nodes": "300839.0"}
        text = tables.affected_table({60.0: ("6", {}, [row])}, ["a"])
        self.assertIn("Base result & Time & Gap & Nodes & Cand. result", text)
        self.assertIn(r"a & 60 & solved & 10.0 & -- & 257151 & limit & $\geq$ 60 & 0.5 & 300839 \\", text)

    def test_the_appendix_holds_the_details_and_the_gate_of_new_layout_topics_only(self):
        details = (self.generate() / "details.tex").read_text()
        self.assertIn(r"\chapter{Implementation details}", details)
        self.assertIn(r"\label{app:new-layout-topic}", details)
        self.assertIn(r"\input{topics/new-layout-topic/details}", details)
        self.assertIn("Every product term", details)
        self.assertIn("One pass over the product terms.", details)
        self.assertNotIn("legacy", details)
        shutil.rmtree(self.report / "topics/new-layout-topic")
        self.ledger()
        self.assertEqual((self.generate() / "details.tex").read_text(), "")

    def test_missing_classification_fields_show_question_marks(self):
        meta = json.loads((self.report / "topics/new-layout-topic/meta.json").read_text())
        del meta["classification"]["mechanism"], meta["classification"]["partial_in_baseline"]
        (self.report / "topics/new-layout-topic/meta.json").write_text(json.dumps(meta))
        chapter = (self.generate() / "topic-new-layout-topic.tex").read_text()
        self.assertIn("Mechanism & ?", chapter)
        self.assertIn("Partial in baseline & ?", chapter)

    def test_invalid_classification_values_are_reported(self):
        meta = {"solvers": {"scip": {}}, "classification": {
            "contribution": "new", "contribution_secondary": ["bogus"], "mechanism": "cuts",
            "mechanism_secondary": "cuts", "prior_implementation": "nowhere", "partial_in_baseline": ["discopt"],
            "stage": {"scip": "later"}, "written_against": {"scip": "\u00b2"}, "extra": 1}}
        problems = "\n".join(tables.classification_problems(meta))
        for text in ("contribution 'new'", "prior_implementation 'nowhere'", "need a search_note", "contribution_secondary",
                     "mechanism_secondary repeats", "partial_in_baseline must list", "stage for scip 'later'", "written_against for scip", "unknown field 'extra'"):
            self.assertIn(text, problems)
        self.assertEqual(tables.classification_problems(json.loads((FIXTURE / "meta.json").read_text())), [])
        two = {"scip": {}, "discopt": {}}
        for contribution, prior, problem in (
                ("known-method", "general-solver", None),
                ("combination", "general-solver", "combination contradicts"),
                ("application", "paper-only", None),
                ("new-result", "paper-only", "paper-only needs"),
                ("generalization", "none-found", None),
                ("known-method", "none-found", "cannot be none-found"),
                ("new-result", "specialized-code", None)):
            found = tables.classification_problems({"solvers": two, "classification": {
                "contribution": contribution, "prior_implementation": prior, "partial_in_baseline": ["scip", "discopt"],
                "search_note": "x"}})
            self.assertEqual(found, [found[0]] if problem else [], (contribution, prior))
            if problem:
                self.assertIn(problem, found[0])
        self.topic("bad", "Bad", classification={"scope": "everything"})
        with self.assertRaisesRegex(SystemExit, "scope 'everything'"):
            self.generate()

    def test_the_removed_elementary_flag_is_rejected(self):
        self.topic("flagged", "Flagged", classification={"contribution": "new-result", "elementary": True})
        with self.assertRaisesRegex(SystemExit, "flagged/meta.json: unknown field 'elementary'"):
            self.generate()

    def test_a_ledger_row_reaches_the_topic_its_chapter_column_names(self):
        generated = self.generate()
        self.assertNotIn("No decision yet", (generated / "new-layout-topic-scip-results.tex").read_text())
        self.assertIn("new-layout-topic & G & not merged & on * & -- & -- & 0 & 0 & -- & 6", (generated / "summary-scip.tex").read_text())
        self.assertFalse((generated / "binary-products-scip-results.tex").exists())

    def test_two_current_features_in_one_topic_and_solver_stop_the_build(self):
        self.ledger(f"d,scip,feature,binary-products,,{'a' * 40},{'b' * 40},6,on,on,topics/new-layout-topic,",
                    f"d,scip,feature,other,,{'a' * 40},{'b' * 40},7,on,on,topics/new-layout-topic.tex,")
        with self.assertRaisesRegex(SystemExit, "both have a current decision in new-layout-topic"):
            self.generate()

    def test_parts_follow_the_mechanism_then_outcome_and_title_and_legacy_topics_come_last(self):
        reformulation = {"mechanism": "reformulation"}
        self.topic("b-off", "B", classification=reformulation)
        self.topic("a-off", "A", classification=reformulation)
        self.topic("cut", "Cut", classification={"mechanism": "cuts"})
        self.topic("c-one", "C one", solvers=("scip", "discopt"), classification=reformulation)
        self.topic("z-alone", "Z alone", classification=reformulation)
        self.topic("unlisted", "Unlisted")
        (self.report / "topics/legacy-order.txt").write_text("# comment\nlegacy\n")
        self.ledger(f"d,scip,feature,binary-products,,{'a' * 40},{'b' * 40},6,on,on,topics/new-layout-topic,",
                    f"d,scip,feature,b-off,,{'a' * 40},{'b' * 40},6,off,off,topics/b-off,",
                    f"d,scip,feature,a-off,,{'a' * 40},{'b' * 40},6,off,off,topics/a-off,",
                    f"d,scip,feature,c-one,,{'a' * 40},{'b' * 40},6,on,on,topics/c-one,",
                    f"d,discopt,feature,c-one,,{'a' * 40},{'b' * 40},6,off,off,topics/c-one,",
                    f"d,scip,feature,z-alone,,{'a' * 40},{'b' * 40},6,on,on,topics/z-alone,")
        listing = (self.generate() / "topics.tex").read_text()
        order = re.findall(r"\\part\{([^}]*)\}|topic-([a-z-]+)\}", listing)
        self.assertEqual([part or topic for part, topic in order],
                         ["Reformulation", "new-layout-topic", "z-alone", "c-one", "a-off", "b-off", "Cutting planes", "cut",
                          "Other topics", "legacy", "unlisted"])
        for text in ("gone\n", "legacy\nlegacy\n"):
            (self.report / "topics/legacy-order.txt").write_text(text)
            with self.assertRaisesRegex(SystemExit, text.split()[0]):
                self.generate()

    def test_the_summary_tables_classify_and_count_the_topics(self):
        two = ("scip", "discopt")
        self.topic("same", "Same", two, {"prior_implementation": "specialized-code", "partial_in_baseline": [],
                                         "search_note": "x"})
        self.topic("mixed", "Mixed", two, {"prior_implementation": "none-found",
                                           "partial_in_baseline": ["discopt", "scip"], "search_note": "x"})
        summary = (self.generate() / "summary-topics.tex").read_text()
        self.assertIn(r"\textbf{\textit{Reformulation}}} \\*" + "\nnew-layout-topic & Known method & General solver & SCIP & "
                      r"Part of model & on & -- & \ref{ch:new-layout-topic}", summary)
        self.assertIn("same & ? & Specialized code & none & ?", summary)
        self.assertIn("mixed & ? & None found & both & ?", summary)
        self.assertIn("legacy & ? & ? & ? & ? & no decision & -- &", summary)
        self.assertIn(r"\textit{None found}: our search", summary)
        self.assertIn("Reformulation & 1 & 0 & 0 & 0 & 1", summary)
        self.assertIn("Other topics & 0 & 0 & 0 & 3 & 3", summary)
        self.assertIn("All topics & 1 & 0 & 0 & 3 & 4", summary)
        self.assertIn("Known method & 1 & 0 & 0 & 0 & 1", summary)
        self.assertIn("Not classified & 0 & 0 & 0 & 3 & 3", summary)

    def test_the_counts_for_the_prose_come_from_the_topics_the_ledger_and_the_runs(self):
        # On the affected set {a, c, d, e}: at 60 s, c is a clear gain (the base stops at the limit) and e a clear
        # loss; d also ran at 600 s, where it is judged and is again a clear gain. Outside it, b is a clear loss.
        (self.lists / "scip-binary-products.txt").write_text("a\nc\nd\ne\n")
        limit = {"base_class": "limit", "base_time": 60.0}
        lost = {"cand_class": "limit", "cand_time": 60.0}
        rows = {6: [run_row("a"), {**run_row("b"), **lost}, {**run_row("c"), **limit}, {**run_row("d"), **limit},
                    {**run_row("e"), **lost}],
                7: [{**run_row("d"), "base_class": "limit", "base_time": 600.0, "cand_time": 100.0}]}
        for run_id, run_rows in rows.items():
            path = self.report / f"data/scip-binary-products/{run_id}"
            path.mkdir(parents=True, exist_ok=True)
            arms = {"base": {"sha": "b" * 40, "opts": {}}, "cand": {"sha": "a" * 40, "opts": {}}}
            (path / "run.json").write_text(json.dumps({"time_limit": 60 if run_id == 6 else 600, "set": "full", "arms": arms}))
            with open(path / "instances.csv", "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=sorted(run_row("a")))
                w.writeheader()
                w.writerows(run_rows)
        self.ledger(f"d,scip,feature,binary-products,,{'a' * 40},{'b' * 40},6 7,on,on,topics/new-layout-topic,")
        self.topic("cut", "Cut", classification={"mechanism": "cuts", "contribution": "new-result"})
        counts = dict(re.findall(r"\\csname count:(\S+)\\endcsname\{([^}]*)\}", (self.generate() / "counts.tex").read_text()))
        expected = {"topics": "3", "topics:on-all": "1", "topics:not-merged": "2", "topics:on-any": "1",
                    "topics:reformulation:on-any": "1", "topics:known-method": "1", "topics:new-result": "1",
                    "topics:cuts:on-any": "0", "topics:branching": "0", "decisions": "1", "decisions:scip:on": "1",
                    "decisions:discopt": "0", "decisions:stored-base": "0", "decisions:600s": "1", "runs": "2",
                    "gains:scip": "2", "gain-families:scip": "2", "gains:scip:reformulation": "2", "gains:scip:cuts": "0",
                    "gains:scip:known-method": "2", "gains:scip:new-result": "0",
                    "losses:scip": "1", "losses-outside:scip": "1", "decisions:other-base": "1", "decisions:measured": "1",
                    "slowdown-known:on": "1"}
        self.assertEqual({k: counts.get(k) for k in expected}, expected)

    def test_the_counts_split_decisions_by_base_and_date_the_combined_checks(self):
        # Baseline b, then c, and d, which is no baseline. The combined check started on 2026-10-15: w is decided on
        # that day and counts as on at the check, y is on at the check and not merged later, z is on only later.
        b, c, d = "b" * 40, "c" * 40, "d" * 40
        for topic in ("cut", "w", "y", "z", "v"):
            self.topic(topic, topic.upper())
        # A decision is counted by the base commit of its runs; w's row names baseline c, but its run used b.
        for run_id, topic, base in (("10", "cut", c), ("11", "w", b), ("12", "y", c), ("13", "z", d)):
            run = self.report / f"data/scip-{topic}/{run_id}"
            run.mkdir(parents=True)
            (run / "run.json").write_text(json.dumps({"time_limit": 60, "set": "full", "arms": {
                "base": {"sha": base, "opts": {}}, "cand": {"sha": "e" * 40, "opts": {}}}}))
            (run / "instances.csv").write_text((self.report / "data/scip-binary-products/6/instances.csv").read_text())
        self.ledger(f"2026-10-01,scip,baseline,scip-baseline,,{b},,1,,frozen,chapters/baselines.tex,",
                    f"2026-10-02,scip,feature,y,,{'e' * 40},{b},,on,on,topics/y,",
                    f"2026-10-05,scip,feature,binary-products,,{'a' * 40},{b},6,on,on,topics/new-layout-topic,",
                    f"2026-10-10,scip,baseline,scip-baseline,,{c},{b},2,,moved,chapters/baselines.tex,",
                    f"2026-10-12,scip,feature,cut,,{'e' * 40},{c},10,not-merged,not-merged,topics/cut,",
                    f"2026-10-15,scip,feature,w,,{'e' * 40},{c},11,on,on,topics/w,",
                    f"2026-10-16,scip,feature,y,,{'e' * 40},{c},12,not-merged,not-merged,topics/y,",
                    f"2026-10-20,scip,feature,z,,{'f' * 40},{d},13,on,on,topics/z,",
                    f"2026-10-21,scip,feature,v,,{'f' * 40},{c},,not-merged,not-merged,topics/v,")
        path = self.report / "data/scip-main/9"
        path.mkdir(parents=True)
        arms = {"base": {"sha": b, "opts": {}}, "cand": {"sha": d, "opts": {}}}
        (path / "run.json").write_text(json.dumps({"time_limit": 60, "set": "full", "arms": arms,
                                                   "started": "2026-10-15T08:00:00"}))
        (path / "instances.csv").write_text((self.report / "data/scip-binary-products/6/instances.csv").read_text())
        counts = dict(re.findall(r"\\csname count:(\S+)\\endcsname\{([^}]*)\}", (self.generate() / "counts.tex").read_text()))
        expected = {"decisions:scip:base:earlier-baseline": "2", "decisions:scip:base:earlier-baseline:on": "2",
                    "decisions:scip:base:current-baseline": "2", "decisions:scip:base:current-baseline:not-merged": "2",
                    "decisions:scip:base:other": "1", "decisions:scip:baseline:bbbbbbbb:on": "2",
                    "decisions:scip:baseline:cccccccc": "2", "decisions:other-base": "1", "decisions:scip:on": "3",
                    "decisions:scip:base:no-run": "1",
                    "main:9:topics-on": "3", "main:9:topics-on-since": "1", "main:9:topics-off-since": "1"}
        self.assertEqual({k: counts.get(k) for k in expected}, expected)

    def test_the_final_comparison_uses_the_latest_run_counts_unfinished_instances_at_the_limit_and_the_summary(self):
        # a: both finish, 10 s and 5 s; b: only main finishes; c: both stop at the 600 s limit, recorded later, and
        # count at the limit; w: wrong in both arms; l: only main finishes, too late for a clear gain. An older
        # run of the collection is ignored.
        rows = [{**run_row("a")}, {**run_row("b"), "base_class": "limit", "base_time": 600.0},
                {**run_row("c"), "base_class": "limit", "cand_class": "limit", "base_time": 605.0, "cand_time": 612.0},
                {**run_row("w"), "base_class": "wrong", "cand_class": "wrong"},
                {**run_row("l"), "base_class": "limit", "base_time": 600.0, "cand_time": 590.0}]
        limits = {"instances": 1, "with_reference": 1, "incumbents": [1, 1], "final_gap": [0.5, 0.25], "primal_gap": [0.1, 0.1],
                  "dual_gap": [0.4, 0.2], "incumbent_change": {"better": 0, "worse": 0}, "bound_change": {"better": 1, "worse": 0}}
        summary = {"classes": {"solved": [1, 2], "unverified": [0, 0], "limit": [2, 1], "wrong": [1, 1], "error": [0, 0]},
                   "gained": ["b", "l"], "lost": [], "limits": limits}
        for run_id, run_rows in ((8, rows[:1]), (9, rows)):
            path = self.report / f"data/scip-final/{run_id}"
            path.mkdir(parents=True)
            arms = {"base": {"sha": "b" * 40, "opts": {}}, "cand": {"sha": "c" * 40, "opts": {}}}
            (path / "run.json").write_text(json.dumps({"time_limit": 600, "shift": 10, "set": "full", "arms": arms,
                                                           "started": "2026-10-15T08:00:00"}))
            (path / "summary.json").write_text(json.dumps(summary))
            with open(path / "instances.csv", "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=sorted(run_row("a")))
                w.writeheader()
                w.writerows(run_rows)
        generated = self.generate()
        counts = dict(re.findall(r"\\csname count:(final:\S+)\\endcsname\{([^}]*)\}", (generated / "counts.tex").read_text()))
        ratio = lambda pairs: f"{math.exp(sum(math.log((c + 10) / (b + 10)) for b, c in pairs) / len(pairs)):.3f}"  # noqa: E731
        expected = {"final:scip:finished:base": "1", "final:scip:finished:main": "2", "final:scip:only-main": "2",
                    "final:scip:only-base": "0", "final:scip:both": "1", "final:scip:sgm-both": "0.750",
                    "final:scip:sgm-all": ratio([(10, 5), (600, 5), (600, 600), (600, 600), (600, 590)]),
                    "final:scip:limit-both": "1", "final:scip:bound-better": "1", "final:scip:dual-gap:main": "0.200",
                    "final:scip:limit-reference": "1", "final:scip:new-unverified": "0", "final:scip:clear-gain": "1",
                    "final:scip:clear-gain:only-main": "1", "final:scip:clear-loss": "0"}
        self.assertEqual({k: counts.get(k) for k in expected}, expected)
        self.assertNotIn("final:discopt:", " ".join(counts))
        table = (generated / "final-comparison.tex").read_text()
        self.assertIn(r"\multicolumn{2}{c}{SCIP}", table)
        self.assertIn("Finished by this configuration only & 0 & 2", table)
        self.assertNotIn("External primal check", table)

    def test_final_comparison_renders_external_primal_check_rows_when_present(self):
        rows = [{**run_row("a")}]
        limits = {"instances": 0, "with_reference": 0, "incumbents": [0, 0], "final_gap": [0.0, 0.0],
                  "primal_gap": [0.0, 0.0], "dual_gap": [0.0, 0.0],
                  "incumbent_change": {"better": 0, "worse": 0}, "bound_change": {"better": 0, "worse": 0}}
        summary = {"classes": {"solved": [1, 1], "unverified": [0, 0], "limit": [0, 0], "wrong": [0, 0], "error": [0, 0]},
                   "gained": [], "lost": [], "limits": limits,
                   "primal_check": {"zero_fp": [1, 1], "minlplib": [0, 0], "solver": [0, 0], "marginal": [0, 0],
                                    "fail": [0, 0], "missing": [0, 0], "no_incumbent": [0, 0],
                                    "unsupported": [0, 0], "check_error": [0, 0]}}
        path = self.report / "data/scip-final/10"
        path.mkdir(parents=True)
        arms = {"base": {"sha": "b" * 40, "opts": {}}, "cand": {"sha": "c" * 40, "opts": {}}}
        (path / "run.json").write_text(json.dumps({"time_limit": 600, "shift": 10, "set": "full", "arms": arms,
                                                   "started": "2026-12-06T08:00:00"}))
        (path / "summary.json").write_text(json.dumps(summary))
        with open(path / "instances.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=sorted(run_row("a")))
            w.writeheader()
            w.writerows(rows)
        generated = self.generate()
        counts = dict(re.findall(r"\\csname count:(final:\S+)\\endcsname\{([^}]*)\}", (generated / "counts.tex").read_text()))
        self.assertEqual(counts.get("final:scip:primal:passed:main"), "1")
        self.assertEqual(counts.get("final:scip:primal:fail:main"), "0")
        table = (generated / "final-comparison.tex").read_text()
        self.assertIn("External primal check, passed & 1 & 1", table)


class BibliographyTest(ReportCase):
    def references(self):
        return self.report / "topics/new-layout-topic/references.bib"

    def second_topic(self, entry, cites=r"\cite{glover1975improved}"):
        path = self.topic("second", "Second")
        (path / "method.tex").write_text(f"Text {cites}.\n")
        (path / "references.bib").write_text(entry)

    def glover(self, doi="10.1287/mnsc.22.4.455"):
        text = self.references().read_text()
        entry = text[text.index("@article{glover"):text.index("@article{mccormick")]
        return entry.replace("10.1287/mnsc.22.4.455", doi)

    def test_topic_files_merge_and_identical_duplicates_appear_once(self):
        self.second_topic(self.glover().replace("  ", "    ").replace(" = {", "={").replace("{1975}", '"1975"'))
        merged = (self.generate() / "references.bib").read_text()
        self.assertEqual(merged.count("@article{glover1975improved,"), 1)
        self.assertIn("@article{mccormick1976computability,", merged)
        self.assertIn(r"\bibliography{generated/references}", (self.report / "generated/bibliography.tex").read_text())

    def test_an_arxiv_only_entry_is_accepted_and_urldate_becomes_lastchecked(self):
        self.second_topic("@misc{smith2001book, title = {T}, eprint = {2101.00001},\n}\n"
                          "@misc{smith2002page, title = {P}, url = {https://example.org}, urldate = {2026-11-17}}\n",
                          r"\cite{smith2001book,smith2002page}")
        merged = (self.generate() / "references.bib").read_text()
        self.assertNotIn("url = {https://arxiv.org/abs/2101.00001}", merged)
        self.assertIn("lastchecked = {2026-11-17}", merged)

    def test_without_references_there_is_no_bibliography(self):
        shutil.rmtree(self.report / "topics/new-layout-topic")
        self.ledger()
        self.assertEqual((self.generate() / "bibliography.tex").read_text(), "")

    def test_a_conflicting_duplicate_stops_the_build(self):
        self.second_topic(self.glover("10.1287/other"))
        with self.assertRaisesRegex(SystemExit, "glover1975improved differs"):
            self.generate()

    def test_an_entry_without_an_identifier_stops_the_build(self):
        self.second_topic("@book{smith2001book, title = {T}, author = {Smith, A.}, year = {2001}}\n",
                          r"\citet{smith2001book}")
        with self.assertRaisesRegex(SystemExit, "smith2001book has no doi or url"):
            self.generate()

    def test_an_empty_identifier_stops_the_build(self):
        self.second_topic(self.glover("").replace("Management Science", "Notes, doi = x"))
        with self.assertRaisesRegex(SystemExit, "glover1975improved has no doi"):
            self.generate()

    def test_a_quoted_value_with_braces_keeps_the_fields_after_it(self):
        self.second_topic('@misc{smith2001book, title = "An {\\"O}ptimizer, {A}", url = {https://a.org}}\n',
                          r"\cite{smith2001book}")
        self.assertIn("smith2001book", (self.generate() / "references.bib").read_text())

    def test_a_bare_value_differs_from_a_braced_one(self):
        self.second_topic(self.glover().replace("year = {1975}", "year = 1975 ").replace("pages = {455--460}", "pages = 455"))
        with self.assertRaisesRegex(SystemExit, "glover1975improved differs"):
            self.generate()

    def test_string_macros_and_parentheses_stop_the_build(self):
        for text in ('@string{ms = "Management Science"}\n', "@misc(smith2001book, url = {https://a.org})\n",
                     '@misc{smith2001book, url = "https://" # "a.org"}\n'):
            with self.subTest(text=text):
                shutil.rmtree(self.report / "topics/second", ignore_errors=True)
                self.second_topic(text, r"\cite{smith2001book}")
                with self.assertRaisesRegex(SystemExit, "with braces, and without @string|joins a value with #"):
                    self.generate()

    def test_an_uncited_entry_stops_the_build(self):
        self.references().write_text(self.references().read_text() + "\n@misc{scip2025manual, url = {https://scipopt.org}}\n")
        with self.assertRaisesRegex(SystemExit, "scip2025manual is not cited by its folder"):
            self.generate()

    def test_a_citation_without_an_entry_stops_the_build(self):
        path = self.report / "topics/new-layout-topic/method.tex"
        path.write_text(path.read_text() + "See~\\Citet[Thm.~2]{glover1975improved, missing2020key}.\n% \\cite{commented2020out}\n")
        with self.assertRaises(SystemExit) as stop:
            self.generate()
        self.assertIn("missing2020key", str(stop.exception))
        self.assertNotIn("commented2020out", str(stop.exception))

    def test_a_key_must_follow_the_naming_rule(self):
        self.second_topic("@misc{SCIP-manual, url = {https://scipopt.org}}\n", r"\cite{SCIP-manual}")
        with self.assertRaisesRegex(SystemExit, "SCIP-manual is not firstauthorYEARfirstword"):
            self.generate()


class TheoryTest(ReportCase):
    """The document of unmeasured theory, from the entries in report/theory/<name>/."""

    def entry(self, name, title, mechanism="cuts", **files):
        path = self.report / "theory" / name
        path.mkdir(parents=True)
        (path / "meta.json").write_text(json.dumps({"title": title, "mechanism": mechanism}))
        for file, _ in tables.THEORY_SECTIONS:
            (path / f"{file}.tex").write_text("Text.\n")
        for file, text in files.items():
            (path / file).write_text(text)
        return path

    def test_entries_are_found_and_ordered_by_mechanism_then_title(self):
        self.entry("zeta-cuts", "A cut")
        self.entry("alpha-cuts", "B cut")
        self.entry("hull", "Z hull", "relaxation", **{"details.tex": "Proof.\n"})
        out = self.generate()
        chapters = (out / "theory-entries.tex").read_text()
        order = [r"\part{Relaxation strengthening}", r"\chapter{Z hull}", r"\label{ch:hull}", r"\part{Cutting planes}",
                 r"\chapter{A cut}", r"\label{ch:zeta-cuts}", r"\section{Contribution}", r"\label{sec:zeta-cuts-contribution}",
                 r"\input{theory/zeta-cuts/contribution}", r"\section{Prior work}", r"\section{Method}",
                 r"\section{Open question}", r"\input{theory/zeta-cuts/open}", r"\chapter{B cut}"]
        position = 0
        for text in order:
            position = chapters.find(text, position)
            self.assertNotEqual(position, -1, f"{text} is missing or out of order")
        details = (out / "theory-details.tex").read_text()
        self.assertIn(r"\label{app:hull}", details)
        self.assertIn(r"\input{theory/hull/details}", details)
        self.assertNotIn("cuts", details)
        self.assertNotIn("theory", (out / "topics.tex").read_text())

    def test_without_entries_the_document_has_no_parts_appendix_or_bibliography(self):
        out = self.generate()
        self.assertNotIn(r"\part", (out / "theory-entries.tex").read_text())
        self.assertEqual((out / "theory-details.tex").read_text(), "")
        self.assertEqual((out / "theory-bibliography.tex").read_text(), "")

    def test_an_entry_named_like_a_topic_stops_the_build(self):
        self.entry("legacy", "A cut")
        with self.assertRaisesRegex(SystemExit, "report/theory/legacy: report/topics/ has a topic of the same name"):
            self.generate()

    def test_a_malformed_entry_stops_the_build(self):
        cases = {"no meta.json": lambda p: (p / "meta.json").unlink(),
                 "no open.tex": lambda p: (p / "open.tex").unlink(),
                 "exactly the fields title and mechanism": lambda p: (p / "meta.json").write_text('{"title": "A"}'),
                 "mechanism heuristics": lambda p: (p / "meta.json").write_text('{"title": "A", "mechanism": "heuristics"}')}
        for message, damage in cases.items():
            with self.subTest(message=message):
                shutil.rmtree(self.report / "theory", ignore_errors=True)
                damage(self.entry("a-cut", "A cut"))
                with self.assertRaisesRegex(SystemExit, message):
                    self.generate()

    def test_entry_citations_join_the_checked_bibliography(self):
        glover = (FIXTURE / "references.bib").read_text().split("@article{mccormick")[0]
        self.entry("a-cut", "A cut", **{"priorwork.tex": r"See \cite{glover1975improved}." + "\n", "references.bib": glover})
        out = self.generate()
        self.assertIn(r"\bibliography{generated/references}", (out / "theory-bibliography.tex").read_text())
        self.assertEqual((out / "references.bib").read_text().count("@article{glover1975improved,"), 1)
        (self.report / "theory/a-cut/priorwork.tex").write_text("No citation.\n")
        with self.assertRaisesRegex(SystemExit, "glover1975improved is not cited by its folder"):
            self.generate()


class ProseCheckTest(unittest.TestCase):
    def repo(self, topic_files, folder="report/topics"):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        for name, text in topic_files.items():
            path = Path(d.name, folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        subprocess.run(["git", "-C", d.name, "init", "-q"], check=True)
        subprocess.run(["git", "-C", d.name, "add", "-f", "."], check=True)
        return d.name

    def test_the_fixture_passes(self):
        files = {f"new/{path.name}": path.read_text() for path in FIXTURE.iterdir()}
        self.assertEqual(check_repo.problems(self.repo(files)), [])

    def test_each_pattern_is_found_in_a_new_layout_topic_only(self):
        cases = {"run at 1a2b3c4d5e": "commit-like", r"see PR \#12": "pull request", "github.com/x/y/pull/3": "pull request",
                 r"in \texttt{tools/tables.py}": "file path", "Phase 2 measures": "phase number",
                 "fast---and exact": "em dash", "fast\u2014and exact": "em dash",
                 "This is a new topic.": "about the project", "The first version used": "about the project",
                 "It does not\nclaim more.": "about the project", r"see PR~\#12": "pull request",
                r"\section {Decision}": "section heading", r"\section[D]{Decision}": "section heading", r"\section{Decision}": "section heading"}
        for text, message in cases.items():
            with self.subTest(text=text):
                found = check_repo.problems(self.repo({"new/contribution.tex": "x\n", "new/method.tex": f"{text}\n",
                                                       "old/method.tex": f"{text}\n"}))
                self.assertEqual(len(found), 1, found)
                self.assertIn("report/topics/new/method.tex:1:", found[0])
                self.assertIn(message, found[0])

    def test_files_in_subfolders_of_a_new_layout_topic_are_checked(self):
        found = check_repo.problems(self.repo({"new/contribution.tex": "x\n", "new/sections/proof.tex": "\\section{Proof}\n"}))
        self.assertEqual(len(found), 1, found)
        self.assertIn("report/topics/new/sections/proof.tex:1:", found[0])

    def test_every_tex_file_of_a_theory_entry_is_checked(self):
        found = check_repo.problems(self.repo({"a-cut/method.tex": "fast---and exact\n", "a-cut/meta.json": "{}"},
                                              "report/theory"))
        self.assertEqual(found, ["report/theory/a-cut/method.tex:1: an em dash"])

    def test_the_classification_text_is_checked(self):
        meta = json.loads((FIXTURE / "meta.json").read_text())
        meta["classification"]["search_note"] = "On 30% of instances; added in PR #4."
        found = check_repo.problems(self.repo({"new/contribution.tex": "x\n", "new/meta.json": json.dumps(meta),
                                               "old/meta.json": json.dumps(meta)}))
        self.assertEqual(len(found), 1, found)
        self.assertIn("report/topics/new/meta.json, search_note", found[0])

    def test_plain_numbers_comments_and_dashes_in_ranges_pass(self):
        text = ("In 1609 instances, 10--20 s, and 1234567 nodes, on 2026-11-17. % Phase 2, 1a2b3c4d5e\n"
                "A line break\\\\% Phase 2\n50\\% of \\url{https://scipopt.org/doc/a.html}\n"
                "\\includegraphics*[width=5cm]{figures/a.pdf} \\url{https://a.org/x%20y.html} \\subsection{S}\n")
        self.assertEqual(check_repo.problems(self.repo({"new/contribution.tex": text})), [])


class CurrentReportTest(unittest.TestCase):
    """The report in this repository."""

    def setUp(self):
        self.report = ROOT / "report"
        self.metas = {p.parent.name: json.loads(p.read_text()) for p in self.report.glob("topics/*/meta.json")}
        self.current = tables.current_rows(self.report, (self.report / "decisions.csv").read_text(), self.metas)

    def test_every_topic_with_meta_json_has_a_chapter(self):
        outcomes = {key: row["outcome"] for key, row in self.current.items()}
        legacy = tables.read_order(self.report / "topics/legacy-order.txt")
        listed = [t for _, topics in tables.chapter_order(self.metas, outcomes, legacy) for t in topics]
        self.assertEqual(sorted(listed), sorted(self.metas))

    def test_every_current_decision_reaches_its_chapter(self):
        ledger = (self.report / "decisions.csv").read_text()
        for row in latest_decisions(ledger, tables.CURRENT_OUTCOMES):
            topic, solver = tables.topic_of(row, self.report), row["solver"]
            if row["outcome"] == "not-merged" and topic not in self.metas:
                continue  # older not-merged rows have no chapter
            with self.subTest(topic=topic, solver=solver):
                declared = self.metas.get(topic, {}).get("solvers", {}).get(solver, {})
                if row["name"] in tables.legacy_features(declared):
                    # Explicit extensions display the new decision and retain
                    # the inherited route's separate decision in history.
                    self.assertEqual(self.current[topic, solver]["name"], declared["feature"])
                    continue
                self.assertEqual(self.current[topic, solver], row)
                self.assertIn(topic, self.metas)
                if row["chapter"]:
                    self.assertEqual(f"topics/{topic}", row["chapter"].removesuffix(".tex").rstrip("/"))
                self.assertIn(solver, self.metas[topic]["solvers"])
                heads = re.findall(r"\\decisionfor\{([^}]*)\}\{[^}]*\}\{([^}]*)\}",
                                   (self.report / "topics" / topic / "decision.tex").read_text())
                self.assertTrue(any(name == tables.SOLVER_NAMES[solver] and decision.startswith(tables.shown_outcome(row["outcome"]))
                                    for name, decision in heads), heads)

    def test_every_classification_is_valid(self):
        for topic, meta in self.metas.items():
            with self.subTest(topic=topic):
                self.assertEqual(tables.classification_problems(meta), [])


if __name__ == "__main__":
    unittest.main()


class SwitchCellTest(unittest.TestCase):
    def test_settings_wrap_and_escape_underscores_once(self):
        cell = tables.switch_cell("DISCOPT_FOO=1 presolving/x/enabled=TRUE")
        self.assertEqual(cell, r"\texttt{DISCOPT\_\allowbreak{}FOO=\allowbreak{}1}\newline "
                               r"\texttt{presolving/\allowbreak{}x/\allowbreak{}enabled=\allowbreak{}TRUE}")
        self.assertIsNone(tables.switch_cell(""))
