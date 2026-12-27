"""Keep the proof catalogue aligned with the chapters and Lean declarations."""
import json
import tempfile
import unittest
from pathlib import Path

from tools import proof_index as index


class CatalogueTest(unittest.TestCase):
    def test_all_chapters_reference_public_theorems(self):
        root = Path(__file__).resolve().parents[1]
        source = index.declarations(root / "formal/Minlp")
        safety = root / "report/chapters/numerical-safety.tex"
        labels = dict.fromkeys(index.statements(safety), ("2.1", "theorem.2.1"))
        labels["sec:numerical-safety"] = ("2.9", "section.2.9")
        index.chapter(safety, labels, source)
        for volume in ("topics", "theory"):
            for meta in (root / "report" / volume).glob("*/meta.json"):
                with self.subTest(topic=meta.parent.name):
                    folder = meta.parent
                    labels = dict.fromkeys(index.statements(folder), ("1.1", "theorem.1.1"))
                    labels["ch:" + folder.name] = ("1", "chapter.1")
                    index.chapter(folder, labels, source)


class ChapterTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.topic = self.root / "report/topics/cuts"
        self.topic.mkdir(parents=True)
        (self.topic / "meta.json").write_text(json.dumps({"title": "Cuts & bounds"}))
        (self.topic / "method.tex").write_text(
            r"% \begin{lemma}\label{deleted}\end{lemma}" "\n"
            r"\begin{theorem}\label{valid} ...\end{theorem}")
        (self.topic / "details.tex").write_text(r"\begin{lemma}\label{cost} ...\end{lemma}")
        self.proof = self.topic / "lean.tex"
        self.entry = (r"\leanoverview{Lean checks validity.}" "\n"
                      r"\leanclaim{valid}{\leanref{Cuts}{Cut.lower_bound}}{Every feasible point satisfies the cut.}" "\n"
                      r"\leanclaim{cost}{}{The operation count is in the text.}")
        self.proof.write_text(self.entry)
        self.lean = self.root / "formal/Minlp"
        self.lean.mkdir(parents=True)
        (self.lean / "Cuts.lean").write_text("private theorem hidden ...\n"
                                             "theorem Cut.lower_bound ...\n")

    def test_links_to_named_destinations_including_appendix_and_source_line(self):
        build = self.root / "report/build"
        build.mkdir()
        (self.root / "report/generated").mkdir()
        shared = self.root / "report/chapters"
        shared.mkdir()
        (shared / "numerical-safety.tex").write_text(r"\begin{lemma}\label{safe} ...\end{lemma}")
        (shared / "numerical-safety-lean.tex").write_text(
            r"\leanoverview{Rounding.}\leanclaim{safe}{}{Assumption.}" "\n"
            r"\leanextra{Storing cuts}{\leanref{Cuts}{Cut.lower_bound}}{Adjustment.}")
        (build / "theory.aux").write_text("")
        (build / "main.aux").write_text(
            r"\newlabel{sec:numerical-safety}{{2.9}{58}{Safety}{section.2.9}{}}" "\n"
            r"\newlabel{safe}{{2.3}{59}{}{theorem.2.3}{}}" "\n"
            r"\newlabel{ch:cuts}{{7}{81}{Cuts}{chapter.7}{}}" "\n"
            r"\newlabel{valid}{{7.2}{83}{Bound on $x_{i}$}{theorem.7.2}{}}" "\n"
            r"\newlabel{cost}{{A.9}{302}{}{lemma.A.9}{}}")
        index.generate(self.root)
        counts = (self.root / "report/generated/verification-counts.tex").read_text()
        self.assertIn(r"\newcommand{\safetyResults}{1}", counts)
        self.assertIn(r"\newcommand{\topicCountA}{1}", counts)
        self.assertIn(r"\newcommand{\resultCountA}{2}", counts)
        self.assertIn(r"\newcommand{\resultCountB}{0}", counts)
        catalogue = (self.root / "report/generated/verification.tex").read_text()
        self.assertIn(r"\sourcelink{theorem.2.3}{Lemma~2.3}", catalogue)
        self.assertIn(r"\proofchapter{cuts}{7}{chapter.7}{Cuts \& bounds}", catalogue)
        self.assertIn(r"\sourcelink{theorem.7.2}{Theorem~7.2}", catalogue)
        self.assertIn(r"\leanextra{Storing cuts}{\proofsource{Cuts}{2}", catalogue)
        self.assertIn(r"\proofsource{Cuts}{2}", catalogue.split(r"\proofchapter{cuts}")[1])
        self.assertIn(r"\sourcelink{lemma.A.9}{Lemma~A.9}", catalogue)
        self.assertIn("The operation count is in the text.", catalogue)
        self.assertNotIn("deleted", catalogue)

    def test_missing_or_repeated_claim_and_invalid_reference_stop_generation(self):
        source = index.declarations(self.lean)
        lines = self.entry.splitlines()
        for change in [lines[:-1], lines + [lines[-1]]]:
            self.proof.write_text("\n".join(change))
            with self.assertRaisesRegex(ValueError, "claims in order"):
                index.chapter(self.topic, {}, source)
        for bad in ("hidden", "moved", ""):
            self.proof.write_text(self.entry.replace("Cut.lower_bound", bad))
            with self.assertRaisesRegex(ValueError, "unique declaration|malformed Lean reference"):
                index.chapter(self.topic, {"ch:cuts": ("7", "chapter.7")}, source)

    def test_coverage_requires_a_compiled_public_theorem_at_the_linked_line(self):
        source = index.declarations(self.lean)
        record = "Minlp.Cuts\t2\tMinlp.Example.Cut.lower_bound"
        with self.assertRaisesRegex(ValueError, "no theorem link for cost"):
            index.check_links([self.proof], source, record)
        self.proof.write_text(self.entry.replace("{cost}{}", r"{cost}{\leanref{Cuts}{Cut.lower_bound}}"))
        self.assertEqual(index.check_links([self.proof], source, record), 1)
        for bad in (record.replace("\t2\t", "\t3\t"), record.replace("Cut.", "Other.")):
            with self.assertRaisesRegex(ValueError, "public theorem"):
                index.check_links([self.proof], source, bad)
