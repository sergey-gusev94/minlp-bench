"""The report's chapter structure: the ledger join, the new topic layout, the chapter list, the
bibliography and the prose checks. tests/data/new-layout-topic is a topic in the new layout."""
import csv
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools import check_repo, tables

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
        for text in ("Implementation only, elementary", "SCIP: narrower form in the baseline. SCIP's product detection",
                     "Reformulation", "part of model", "SCIP: presolve", "Decision & SCIP: on",
                     r"presolving/binaryproducts/enabled=TRUE", r"scip-dev \#1"):
            self.assertIn(text, chapter)
        self.assertNotIn("Every product term", chapter)  # the gate is in the appendix

    def test_a_legacy_topic_keeps_the_old_chapter(self):
        generated = self.generate()
        self.assertEqual((generated / "topic-legacy.tex").read_text(), tables.topic_chapter(
            "legacy", json.loads((self.report / "topics/legacy/meta.json").read_text())))
        self.assertNotIn(r"\fbox", (generated / "topic-legacy.tex").read_text())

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
        del meta["classification"]["mechanism"], meta["classification"]["precedent"]
        (self.report / "topics/new-layout-topic/meta.json").write_text(json.dumps(meta))
        chapter = (self.generate() / "topic-new-layout-topic.tex").read_text()
        self.assertIn("Mechanism & ?", chapter)
        self.assertIn("Precedent & ?. SCIP's product", chapter)

    def test_invalid_classification_values_are_reported(self):
        meta = {"solvers": {"scip": {}}, "classification": {
            "contribution": "new", "contribution_secondary": ["bogus"], "mechanism": "cuts",
            "mechanism_secondary": "cuts", "elementary": "no", "precedent": {"discopt": "none-found"},
            "stage": {"scip": "later"}, "written_against": {"scip": "x"}, "extra": 1}}
        problems = "\n".join(tables.classification_problems(meta))
        for text in ("contribution 'new'", "contribution_secondary", "mechanism_secondary repeats", "elementary",
                     "precedent names 'discopt'", "stage for scip 'later'", "written_against for scip", "unknown field 'extra'"):
            self.assertIn(text, problems)
        self.assertEqual(tables.classification_problems(json.loads((FIXTURE / "meta.json").read_text())), [])
        self.topic("bad", "Bad", classification={"scope": "everything"})
        with self.assertRaisesRegex(SystemExit, "scope 'everything'"):
            self.generate()

    def test_a_ledger_row_reaches_the_topic_its_chapter_column_names(self):
        generated = self.generate()
        self.assertNotIn("No decision yet", (generated / "new-layout-topic-scip-results.tex").read_text())
        self.assertIn("new-layout-topic & G & not-merged & on * & -- & -- & 0 & 0 & -- & 6", (generated / "summary-scip.tex").read_text())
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
        self.topic("unlisted", "Unlisted")
        (self.report / "topics/legacy-order.txt").write_text("# comment\nlegacy\n")
        self.ledger(f"d,scip,feature,binary-products,,{'a' * 40},{'b' * 40},6,on,on,topics/new-layout-topic,",
                    f"d,scip,feature,b-off,,{'a' * 40},{'b' * 40},6,off,off,topics/b-off,",
                    f"d,scip,feature,a-off,,{'a' * 40},{'b' * 40},6,off,off,topics/a-off,")
        listing = (self.generate() / "topics.tex").read_text()
        order = re.findall(r"\\part\{([^}]*)\}|topic-([a-z-]+)\}", listing)
        self.assertEqual([part or topic for part, topic in order],
                         ["Reformulation", "new-layout-topic", "a-off", "b-off", "Cutting planes", "cut",
                          "Other topics", "legacy", "unlisted"])
        (self.report / "topics/legacy-order.txt").write_text("gone\n")
        with self.assertRaisesRegex(SystemExit, "gone"):
            self.generate()

    def test_the_summary_tables_classify_and_count_the_topics(self):
        summary = (self.generate() / "summary-topics.tex").read_text()
        self.assertIn("new-layout-topic & Implementation only & SCIP: narrower form in the baseline & Reformulation & "
                      r"part of model & products of a binary and a bounded variable & on & -- & \ref{ch:new-layout-topic}",
                      summary)
        self.assertIn("legacy & ? & ? & ? & ? & ? & no decision & -- &", summary)
        self.assertIn("Reformulation & 0 & 1 & 0 & 0 & 1", summary)
        self.assertIn("? & 0 & 0 & 0 & 1 & 1", summary)
        self.assertIn("All topics & 0 & 1 & 0 & 1 & 2", summary)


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
        self.second_topic(self.glover().replace("  ", "    "))
        merged = (self.generate() / "references.bib").read_text()
        self.assertEqual(merged.count("@article{glover1975improved,"), 1)
        self.assertIn("@article{mccormick1976computability,", merged)
        self.assertIn(r"\bibliography{generated/references}", (self.report / "generated/bibliography.tex").read_text())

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
        with self.assertRaisesRegex(SystemExit, "smith2001book has no doi, eprint or url"):
            self.generate()

    def test_an_uncited_entry_stops_the_build(self):
        self.references().write_text(self.references().read_text() + "\n@misc{scip2025manual, url = {https://scipopt.org}}\n")
        with self.assertRaisesRegex(SystemExit, "scip2025manual is not cited by the topic"):
            self.generate()

    def test_a_citation_without_an_entry_stops_the_build(self):
        path = self.report / "topics/new-layout-topic/method.tex"
        path.write_text(path.read_text() + "See~\\cite[Thm.~2]{glover1975improved, missing2020key}.\n% \\cite{commented2020out}\n")
        with self.assertRaises(SystemExit) as stop:
            self.generate()
        self.assertIn("missing2020key", str(stop.exception))
        self.assertNotIn("commented2020out", str(stop.exception))

    def test_a_key_must_follow_the_naming_rule(self):
        self.second_topic("@misc{SCIP-manual, url = {https://scipopt.org}}\n", r"\cite{SCIP-manual}")
        with self.assertRaisesRegex(SystemExit, "SCIP-manual is not firstauthorYEARfirstword"):
            self.generate()


class ProseCheckTest(unittest.TestCase):
    def repo(self, topic_files):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        for name, text in topic_files.items():
            path = Path(d.name, "report/topics", name)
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
                 "It does not claim more.": "about the project"}
        for text, message in cases.items():
            with self.subTest(text=text):
                found = check_repo.problems(self.repo({"new/contribution.tex": "x\n", "new/method.tex": f"{text}\n",
                                                       "old/method.tex": f"{text}\n"}))
                self.assertEqual(len(found), 1, found)
                self.assertIn("report/topics/new/method.tex:1:", found[0])
                self.assertIn(message, found[0])

    def test_plain_numbers_comments_and_dashes_in_ranges_pass(self):
        text = "In 1609 instances, 10--20 s, and 1234567 nodes, on 2026-11-17. % Phase 2, 1a2b3c4d5e\n"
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
        for (topic, solver), row in self.current.items():
            with self.subTest(topic=topic, solver=solver):
                self.assertIn(topic, self.metas)
                self.assertEqual(f"topics/{topic}", row["chapter"].removesuffix(".tex").rstrip("/"))
                self.assertIn(solver, self.metas[topic]["solvers"])
                heads = re.findall(r"\\decisionfor\{([^}]*)\}\{[^}]*\}\{([^}]*)\}",
                                   (self.report / "topics" / topic / "decision.tex").read_text())
                self.assertTrue(any(name == tables.SOLVER_NAMES[solver] and decision.startswith(row["outcome"])
                                    for name, decision in heads), heads)

    def test_every_classification_is_valid(self):
        for topic, meta in self.metas.items():
            with self.subTest(topic=topic):
                self.assertEqual(tables.classification_problems(meta), [])


if __name__ == "__main__":
    unittest.main()
