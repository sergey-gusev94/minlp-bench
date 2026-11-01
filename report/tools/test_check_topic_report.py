"""Regression checks for the report's bounded TeX include-graph reader."""
from collections import Counter
from pathlib import Path
import unittest

from check_topic_report import include_graph


class IncludeGraphTests(unittest.TestCase):
    def graph(self, files):
        # These paths are virtual: the callback supplies every source byte.
        report = Path(__file__).resolve().parent / "fixtures" / "include_graph" / "report"
        read = lambda path: files[path.removeprefix("report/")].encode()
        return include_graph(report, "main.tex", read)

    def wrap(self, prefix, body="body", compound=False):
        saved = r"\begingroup\let\L\label"
        if compound:
            saved += (r"\let\T\hypertarget"
                      rf"\renewcommand{{\label}}[1]{{\T{{{prefix}#1}}{{}}\L{{{prefix}#1}}}}"
                      r"\renewcommand{\hypertarget}[2]{#2}")
        else:
            saved += rf"\renewcommand{{\label}}[1]{{\L{{{prefix}#1}}}}"
        return saved + rf"\input{{{body}}}\endgroup"

    def pdf(self, options="pages=1", title="Evidence", label="x"):
        record = "addtotoc={1,section,1,{" + title + "}," + label + "}"
        return r"\includepdf[" + (options + "," if options else "") + record + "]{original.pdf}"

    def test_namespace_scope_and_restoration(self):
        files = {"main.tex": self.wrap("a:") + self.wrap("b:") + r"\input{body}",
                 "body.tex": r"\label{x}"}
        self.assertEqual(self.graph(files)["labels"], Counter({"a:x": 1, "b:x": 1, "x": 1}))

    def test_repeated_input_in_one_namespace_exposes_duplicate(self):
        with self.assertRaisesRegex(AssertionError, "duplicate labels"):
            self.graph({"main.tex": self.wrap("a:") * 2, "body.tex": r"\label{x}"})

    def test_saved_alias_rebinding_is_rejected(self):
        declaration = r"\renewcommand{\label}[1]{\L{a:#1}}"
        for assignment in (r"\let\L\ref", r"\def\L#1{ignored}"):
            for body in (assignment + declaration, declaration + assignment):
                with self.subTest(assignment=assignment, body=body):
                    with self.assertRaisesRegex(AssertionError, "namespace alias rebound"):
                        self.graph({"main.tex": r"\begingroup\let\L\label" + body
                                    + r"\label{x}\endgroup"})

    def test_inherited_alias_rebinding_is_rejected(self):
        with self.assertRaisesRegex(AssertionError, "inherited namespace alias rebound"):
            self.graph({"main.tex": self.wrap("a:"),
                        "body.tex": r"\begingroup\let\L\label\label{x}\endgroup"})

    def test_alias_lifetime_and_brace_scope_are_bounded(self):
        cases = (
            (r"\begingroup\begingroup\let\L\label\endgroup"
             r"\renewcommand{\label}[1]{\L{n:#1}}\label{x}\endgroup",
             "unsupported namespace alias"),
            (r"\begingroup\let\L\label\relax{"
             r"\renewcommand{\label}[1]{\L{n:#1}}\label{x}}\endgroup",
             "unsupported brace namespace scope"),
        )
        for source, diagnostic in cases:
            with self.subTest(source=source), self.assertRaisesRegex(AssertionError, diagnostic):
                self.graph({"main.tex": source})

    def test_distinct_nested_aliases_preserve_prefix_composition(self):
        files = {"main.tex": self.wrap("a:"),
                 "body.tex": (r"\begingroup\let\M\label"
                              r"\renewcommand{\label}[1]{\M{b:#1}}\label{x}\endgroup")}
        self.assertEqual(self.graph(files)["labels"], Counter({"a:b:x": 1}))

    def test_eqref_composes_its_prefix_with_current_ref(self):
        wrapper = (r"\begingroup\let\R\ref\let\E\eqref"
                   r"\renewcommand{\ref}[1]{\R{a:#1}}"
                   r"\renewcommand{\eqref}[1]{\E{b:#1}}")
        valid = wrapper + r"\label{a:b:x}\eqref{x}\endgroup"
        self.assertEqual(self.graph({"main.tex": valid})["references"], {"a:b:x"})
        with self.assertRaisesRegex(AssertionError, "undefined labels"):
            self.graph({"main.tex": wrapper + r"\label{b:x}\eqref{x}\endgroup"})

    def test_bracketed_comma_title_and_literal_survey_label(self):
        source = self.pdf(title="survey, Evidence [frozen]", label="survey") + r"\ref{survey}"
        self.assertEqual(self.graph({"main.tex": source})["labels"], Counter({"survey": 1}))
        with self.assertRaisesRegex(AssertionError, "duplicate labels"):
            self.graph({"main.tex": source + r"\label{survey}"})

    def test_only_complete_top_level_import_record_emits(self):
        hidden = (r"\includepdf[other={addtotoc={1,section,1,{Hidden},x}}]"
                  r"{original.pdf}\ref{x}")
        with self.assertRaisesRegex(AssertionError, "undefined labels"):
            self.graph({"main.tex": hidden})
        malformed = self.pdf().replace("},x}", "},x} trailing")
        with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF label record"):
            self.graph({"main.tex": malformed})

    def test_imported_record_requires_proved_first_page_selection(self):
        for options in ("", "pages=1", "pages=-", "pages={1}", "pages={-}"):
            with self.subTest(options=options):
                self.assertEqual(self.graph({"main.tex": self.pdf(options)})["labels"],
                                 Counter({"x": 1}))
        for options in ("pages=2", "pages=1-2", "pages={1,2}", "pages=last"):
            with self.subTest(options=options):
                with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF page selection"):
                    self.graph({"main.tex": self.pdf(options)})
        with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF page selection"):
            self.graph({"main.tex": self.pdf().replace("addtotoc={1,", "addtotoc={2,")})

    def test_survey_variants_cannot_invent_imported_labels(self):
        for key in ("survey", "survey-nolink"):
            for value in ("", "=true", "=false", "={false}"):
                with self.subTest(key=key, value=value):
                    with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF label options"):
                        self.graph({"main.tex": self.pdf("pages=1," + key + value) + r"\ref{x}"})

    def test_known_literal_options_preserve_label_output(self):
        options = (
            "scale=1", "noautoscale=true", "fitpaper=false", "offset=0 0",
            "link=true", "linktodoc=true", "linkname=original-evidence",
            "linkfilename={data/original-evidence.pdf}", "pagecommand={}",
            r"pagecommand={\thispagestyle{empty}}",
            r"pagecommand={\thispagestyle{plain}}",
        )
        for option in options:
            with self.subTest(option=option):
                self.assertEqual(self.graph({"main.tex": self.pdf("pages=1," + option)})["labels"],
                                 Counter({"x": 1}))

    def test_unproved_literal_options_and_macros_are_rejected(self):
        for option in ("nup=2x2", "unknown=true", "scale=2", "fitpaper=true"):
            with self.subTest(option=option):
                with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF label options"):
                    self.graph({"main.tex": self.pdf("pages=1," + option)})
        with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF options"):
            self.graph({"main.tex": self.pdf(r"pages=1,pagecommand={\unknown}")})

    def test_global_pdf_options_are_rejected_across_inputs(self):
        for setter in (r"\includepdfset{survey}", r"\includepdfset{}",
                       r"\setkeys{pdfpages}{survey=false}"):
            files = {"main.tex": r"\input{settings}" + self.pdf() + r"\ref{x}",
                     "settings.tex": setter}
            with self.subTest(setter=setter):
                with self.assertRaisesRegex(AssertionError, "unsupported imported-PDF global options"):
                    self.graph(files)

    def test_imported_labels_share_inherited_compound_target_emission(self):
        files = {"main.tex": self.wrap("n:", compound=True),
                 "body.tex": r"\input{leaf}", "leaf.tex": self.pdf()}
        self.assertEqual(self.graph(files)["labels"], Counter({"n:x": 1}))
        files["main.tex"] += r"\hypertarget{n:x}{}"
        with self.assertRaisesRegex(AssertionError, "duplicate hypertargets"):
            self.graph(files)

    def test_ordinary_and_imported_label_duplicates_are_not_hidden(self):
        with self.assertRaisesRegex(AssertionError, "duplicate labels"):
            self.graph({"main.tex": self.pdf("pages=1,scale=1") + r"\label{x}"})

    def test_graph_keeps_raw_sources_counts_and_input_errors(self):
        files = {"main.tex": r"\input{body}", "body.tex": r"\label{x}\ref{x}"}
        result = self.graph(files)
        self.assertEqual(result["texts"][result["visited"][1]], files["body.tex"])
        self.assertEqual(result["counts"][result["visited"][1]], 1)
        with self.assertRaises(KeyError):
            self.graph({"main.tex": r"\input{missing}"})
        with self.assertRaisesRegex(AssertionError, "include cycle"):
            self.graph({"main.tex": r"\input{main}"})


    def test_empty_label_wrapper_suppresses_ordinary_and_imported_labels(self):
        files = {"main.tex": (r"\label{before}\begingroup\renewcommand{\label}[1]{}"
                              r"\input{body}\endgroup\label{after}"),
                 "body.tex": r"\label{x}" + self.pdf()}
        self.assertEqual(self.graph(files)["labels"], Counter({"before": 1, "after": 1}))

    def test_disabled_label_does_not_emit_inherited_compound_targets(self):
        files = {"main.tex": self.wrap("n:", compound=True) + r"\hypertarget{n:x}{}",
                 "body.tex": (r"\begingroup\renewcommand{\label}[1]{}"
                              r"\input{leaf}\endgroup"),
                 "leaf.tex": r"\label{x}" + self.pdf()}
        self.assertEqual(self.graph(files)["labels"], Counter())

    def test_disabled_label_scope_restores_inherited_prefix_and_target(self):
        files = {"main.tex": self.wrap("n:", compound=True),
                 "body.tex": (r"\begingroup\renewcommand{\label}[1]{}"
                              r"\input{hidden}\endgroup\input{visible}"),
                 "hidden.tex": r"\label{x}" + self.pdf(),
                 "visible.tex": r"\label{x}" + self.pdf(label="y")}
        self.assertEqual(self.graph(files)["labels"], Counter({"n:x": 1, "n:y": 1}))
        files["main.tex"] += r"\hypertarget{n:y}{}"
        with self.assertRaisesRegex(AssertionError, "duplicate hypertargets"):
            self.graph(files)

    def test_suppressed_label_does_not_resolve_a_reference(self):
        with self.assertRaisesRegex(AssertionError, "undefined labels"):
            self.graph({"main.tex": (r"\begingroup\renewcommand{\label}[1]{}"
                                     r"\label{x}\ref{x}\endgroup")})


    def test_global_empty_label_definitions_are_rejected(self):
        for prefix in (r"\global\def", r"\global\long\def"):
            for imported in (False, True):
                tail = (self.pdf() if imported else r"\label{x}") + r"\ref{x}"
                definition = r"\begingroup" + prefix + r"\label#1{}\endgroup"
                with self.subTest(prefix=prefix, imported=imported):
                    with self.assertRaisesRegex(AssertionError, "unsupported global namespace assignment"):
                        self.graph({"main.tex": r"\input{settings}" + tail,
                                    "settings.tex": definition})
                    local = definition.replace(r"\global", "")
                    self.assertEqual(self.graph({"main.tex": r"\input{settings}" + tail,
                                                 "settings.tex": local})["labels"],
                                     Counter({"x": 1}))

    def test_globaldefs_state_is_rejected_before_nested_navigation(self):
        files = {"main.tex": (r"\input{settings}\begingroup\def\label#1{}"
                              r"\endgroup\label{x}\ref{x}"),
                 "settings.tex": r"\globaldefs=1"}
        with self.assertRaisesRegex(AssertionError, "unsupported global namespace assignment"):
            self.graph(files)
        files["settings.tex"] = ""
        self.assertEqual(self.graph(files)["labels"], Counter({"x": 1}))


    def test_digit_adjacent_globaldefs_assignments_are_rejected(self):
        for value in ("1", "123", "0"):
            setter = r"\globaldefs" + value + r"\relax"
            for imported in (False, True):
                tail = (self.pdf() if imported else r"\label{x}") + r"\ref{x}"
                body = r"\begingroup\def\label#1{}\endgroup" + tail
                for nested in (False, True):
                    files = ({"main.tex": r"\input{settings}" + body, "settings.tex": setter}
                             if nested else {"main.tex": setter + body})
                    with self.subTest(value=value, imported=imported, nested=nested):
                        with self.assertRaisesRegex(AssertionError, "unsupported global namespace assignment"):
                            self.graph(files)
                        local = {path: text.replace(setter, "") for path, text in files.items()}
                        self.assertEqual(self.graph(local)["labels"], Counter({"x": 1}))


if __name__ == "__main__":
    unittest.main()
