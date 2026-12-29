#!/usr/bin/env python3
"""Generate the report's LaTeX tables into report/generated/.

From report/decisions.csv and the runs in report/data/<solver>-<feature>/<run-id>/:
- <topic>-<solver>-results.tex: metrics of the current decision run at 60 s and 600 s;
- <topic>-<solver>-history.tex: one row per ledger row of the topic and solver;
- <topic>-<solver>-affected.tex: A instance by instance, at most 40 rows;
- <topic>-<solver>-meta.tex: pull request, switch, class and gate from the topic's meta.json;
- topic-<topic>.tex: the topic's chapter around its hand-written files, tables and decision;
- topics.tex: the chapters in Parts by mechanism, and the topics not yet classified in a final Part;
- details.tex: the appendix with the gates and details.tex files of topics in the new layout;
- references.bib and bibliography.tex: the topics' references.bib files and references-common.bib merged;
- summary-<solver>.tex: the current decisions;
- summary-topics.tex: the topic overview and the counts of topics by mechanism, contribution and outcome;
- counts.tex: the counts that the report's prose cites as \\Count{name};
- baseline-<solver>.tex: the runs of the solver's baseline rows;
- noise.tex: the measured noise of each solver;
- run-index.tex: every run with its commits, the only table with commit IDs;
- theory-entries.tex, theory-details.tex and theory-bibliography.tex: the chapters, the appendix and the
  bibliography of theory.tex, the document of unmeasured theory, from the entries in report/theory/<name>/;
- final-comparison.tex: the final comparison of each solver's main against its baseline, from the latest run of
  the collection <solver>-final;
- final-solved-over-time.pdf, final-profile.pdf, final-scatter.pdf and final-dual-gap.pdf: its figures, drawn by
  tools/plots.py.

A topic is in the new layout when its folder has contribution.tex. report/README.md has the rules for topics and for
the entries of unmeasured theory.
The tables need the LaTeX packages adjustbox, array, booktabs, longtable and xltabular.
"""
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools import plots  # noqa: E402
from tools.decide import mismatch, repeat_mismatch  # noqa: E402
from tools.metrics import (clear_gain, clear_loss, done, load_noise, noise_at, family, family_text, sgm_ratio, is_paired, latest_decisions, ratio_text, read_list, read_rows, recommend,  # noqa: E402
                           run_options, split_same_limit, time_at_least, value)

SOLVERS = ("scip", "discopt")
SOLVER_NAMES = {"scip": "SCIP", "discopt": "Discopt"}
AFFECTED_ROWS = 40
CURRENT_OUTCOMES = ("on", "off", "not-merged", "fail-correctness")

# The classification of topics (report/README.md), as {value: name shown}. The mechanisms are in Part order.
CONTRIBUTIONS = {"new-result": "New result", "generalization": "Extension", "combination": "New combination",
                 "application": "Known method, new model class", "known-method": "Known method"}
PRIOR_IMPLEMENTATIONS = {"general-solver": "General solver", "specialized-code": "Specialized code",
                         "paper-only": "Paper only", "none-found": "None found"}
# The contributions whose method is published: paper-only needs one of them, and none-found excludes them.
PUBLISHED = ("application", "known-method")
# The meaning of each contribution and prior implementation, for the legend of the topic overview. Methods, section
# "Classification of topics", gives the full definitions.
MEANINGS = {
    "new-result": "a theorem, valid inequality, bound, exact reformulation or algorithm with a proved guarantee "
                  "that our literature search did not find published.",
    "generalization": "the result contains a published result as a special case, for a larger class, under weaker "
                      "assumptions or with a tighter bound, and is proved along the same lines.",
    "combination": "the method joins published pieces and is not published as a whole.",
    "application": "the method is published, but not for this kind of model.",
    "known-method": "the method is published for this kind of model; the topic recognizes it and applies it "
                    "automatically in SCIP or Discopt.",
    "general-solver": "another general MINLP or MIP solver, possibly the baseline of the other solver studied here, "
                      "already applies the method automatically; for closed-source solvers this rests on their "
                      "public documentation.",
    "specialized-code": "no general solver applies it, but specialized code does the same or a closely related job: "
                        "a solver for one problem class, or research code reported in a paper, public or not.",
    "paper-only": "the method is published, but our search found no implementation; papers state it or apply it "
                  "by hand to particular models.",
    "none-found": "our search, on the date the chapter gives, found neither an implementation nor a publication "
                  "of the method.",
}
MECHANISMS = {"reformulation": "Reformulation", "domain-reduction": "Domain reduction",
              "relaxation": "Relaxation strengthening", "cuts": "Cutting planes", "certified-bound": "Certified bound",
              "exact-algorithm": "Specialized exact algorithm", "branching": "Branching and search"}
SCOPES = {"whole-model": "Whole model", "part-of-model": "Part of model"}
STAGES = {"presolve": "presolve", "root": "root", "separation": "separation", "propagation": "propagation",
          "tree": "tree", "separate-solve": "separate solve"}
CLASSIFICATION_TEXT = ("statement", "search_note", "structure")
# Topics by outcome, in chapter order within a Part.
OUTCOME_GROUPS = ("On in all", "On in one", "Off", "Not merged")
# The names of OUTCOME_GROUPS in counts.tex; on-any counts the first two together.
GROUP_KEYS = ("on-all", "on-one", "off", "not-merged")
# The hand-written sections of a topic in the new layout, in chapter order.
NEW_LAYOUT_SECTIONS = (("contribution", "Contribution"), ("priorwork", "Prior work"), ("method", "Method"),
                       ("implementation", "Implementation"))
# The hand-written sections of an entry of unmeasured theory, in chapter order, and the fields of its meta.json.
THEORY_SECTIONS = (("contribution", "Contribution"), ("priorwork", "Prior work"), ("method", "Method"),
                   ("open", "Open question"))
THEORY_FIELDS = ("title", "mechanism")
ENTRY_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
UNCLASSIFIED = "?"
TOPIC_CHARS = 26  # the longest topic name the overview prints on one line
OTHER_TOPICS = "Other topics"  # the Part and the count-table row of topics without a mechanism


class Raw(str):
    """LaTeX that a table cell keeps as it is."""


def tex(value):
    """A value as LaTeX text."""
    if isinstance(value, Raw):
        return value
    text = "--" if value in (None, "") else str(value)
    special = {"\\": r"\textbackslash{}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}", "≥": r"$\geq$"}
    return re.sub(r"[&%$#_{}\\^~≥]", lambda m: special.get(m.group(), "\\" + m.group()), text)


def breakable(value):
    """A name that may break after a hyphen or slash, for narrow table columns."""
    return Raw("\\hspace{0pt}" + re.sub(r"([-/])", r"\1\\allowbreak{}", tex(value))) if value else value


def table(columns, rows, spec=None):
    """A table no wider than the page. Without columns it has no header."""
    head = " & ".join(columns) + " \\\\\n\\midrule\n" if columns else ""
    body = "\n".join(" & ".join(tex(c) for c in row) + " \\\\" for row in rows)
    return ("\\begin{adjustbox}{max width=\\textwidth,center}\n"
            f"\\begin{{tabular}}{{{spec or 'l' * len(columns)}}}\n\\toprule\n{head}{body}\n"
            "\\bottomrule\n\\end{tabular}\n\\end{adjustbox}\n")


def small_long_table(columns, rows, spec=None, column_gap=3):
    """A long table in small type, for many columns."""
    return f"{{\\footnotesize\\setlength{{\\tabcolsep}}{{{column_gap}pt}}\n" + long_table(columns, rows, spec) + "}\n"


def long_table(columns, rows, spec=None):
    head = " & ".join(columns) + " \\\\"
    body = "\n".join(" & ".join(tex(c) for c in row) + " \\\\" for row in rows)
    return (f"\\begin{{longtable}}{{{spec or 'l' * len(columns)}}}\n\\toprule\n{head}\n\\midrule\n\\endhead\n{body}\n"
            "\\bottomrule\n\\end{longtable}\n")


def load_runs(data):
    """{(name, run id): (run.json, rows)} of the run directories under report/data/."""
    runs = {}
    for csv_path in sorted(Path(data).glob("*/*/instances.csv")):
        if csv_path.parent.name.isdigit() and (csv_path.parent / "run.json").exists():
            runs[csv_path.parent.parent.name, csv_path.parent.name] = (
                json.loads((csv_path.parent / "run.json").read_text()), read_rows(csv_path.read_text()))
    return runs


def current_runs(row, runs):
    """The runs of a ledger row that measured its feature, as {time limit: (run ids, run.json, rows)}.

    The row's `runs` column decides. A listed run whose two arms are one commit with the same options
    compares the solver with itself (a self or control run) and measures no feature. When the remaining
    runs measured several candidate commits, those of the row's commit decide, else those of the latest
    run (run IDs grow with time). A default flip or a fix recorded with its own commit thus shows the runs
    it rests on. Without a run of the row's commit, a listed run missing from the data could be the
    latest, so there is no result.
    Runs at one limit combine as `split_same_limit` says, and the run.json is that of the largest.
    It also holds `merged`, the runs combined, largest first, and `repeats`, both as (run id, run.json, rows).
    """
    collected, missing = collected_runs(row, runs)
    listed = [item for item in collected if not self_comparison(item[1])]
    commit = next((run["arms"]["cand"]["sha"] for _, run, _ in listed if run["arms"]["cand"]["sha"].startswith(row["commit"])),
                  None if missing or not listed else max(listed, key=lambda item: int(item[0]))[1]["arms"]["cand"]["sha"])
    by_limit = {}
    for run_id, run, rows in (item for item in listed if item[1]["arms"]["cand"]["sha"] == commit):
        by_limit.setdefault(float(run["time_limit"]), []).append((run_id, run, rows))
    found = {}
    for limit, items in by_limit.items():
        merged, repeats = split_same_limit([rows for _, _, rows in items])
        found[limit] = assemble([items[i] for i in merged], [items[i] for i in repeats])
    return found


def collected_runs(row, runs):
    """The runs a ledger row lists that are in the data, as [(run id, run.json, rows)] in listed order, and
    whether a listed run is missing."""
    collected, missing = [], False
    for run_id in row["runs"].split():
        # Revisions may use a new collection directory while retaining their
        # ledger feature name. Older metadata leaves the solver implicit in
        # the collection prefix; newer metadata records it directly.
        matches = [data for (collection, stored_id), data in runs.items()
                   if stored_id == run_id
                   and data[0].get("solver", collection.split("-", 1)[0]) == row["solver"]]
        if len(matches) > 1:
            raise ValueError(f"duplicate collected run: {row['solver']} {run_id}")
        missing = missing or not matches
        if matches:
            collected.append((run_id, *matches[0]))
    return collected, missing


def self_comparison(run):
    """Whether a run's two arms are one commit with the same options."""
    base, cand = run["arms"].get("base") or {}, run["arms"]["cand"]
    return base.get("sha") == cand["sha"] and (base.get("opts") or {}) == (cand.get("opts") or {})


def assemble(merged, repeats):
    """(run ids, run.json of the largest with `merged` and `repeats`, rows) from lists of (run id, run.json, rows)."""
    return (" ".join(run_id for run_id, _, _ in merged), {**merged[0][1], "merged": merged, "repeats": repeats},
            [r for _, _, rows in merged for r in rows])


def settle(found, result):
    """`found` with the measurement that `judge` gave `result` from: a fairness repeat that passes
    takes the place of a disturbed run.

    A ledger row lists a fairness repeat only because its original was disturbed when decided, so a
    listed repeat that passes is the measurement even when the current noise reference passes the original.
    """
    listing = run_list(found)
    fair = result["fairness"]
    chosen = {f["run"] for f in fair if f["measured"]}
    originals = len([item for tl in found for item in found[tl][1]["merged"]])  # they come first in `listing`
    for i in sorted(chosen & set(range(originals))):
        repeat = next((j for j, f in enumerate(fair) if f["kind"] == "fairness repeat" and f["disturbed"] is False
                       and same_measurement(listing[i], listing[j])), None)
        if repeat is not None:
            chosen = chosen - {i} | {repeat}
    by_limit = {}
    for i, (run_id, run, rows, tl) in enumerate(listing):
        by_limit.setdefault(tl, ([], []))[i not in chosen].append((run_id, run, rows))
    # The largest run comes first, as in `split_same_limit`.
    return {tl: assemble(sorted(measured, key=lambda item: -len(item[2])), rest)
            for tl, (measured, rest) in sorted(by_limit.items())}


def same_measurement(a, b):
    """Whether two entries of `run_list` ran the same instances with the same options at one limit."""
    return (a[3] == b[3] and run_options(a[1]) == run_options(b[1])
            and {r["instance"] for r in a[2]} == {r["instance"] for r in b[2]})


def affected_of(row, sets_dir, runs_found=(), declared=None):
    """The list the topic's meta.json declares, else the one named after the feature under
    sets/affected, else the one a run stored in its run.json."""
    if declared:
        path = Path(sets_dir).parent.parent / declared
        if path.is_file():
            return read_list(path.read_text())
    path = Path(sets_dir) / f"{row['solver']}-{row['name']}.txt"
    if path.exists():
        return read_list(path.read_text())
    return sorted({n for run in runs_found for n in ((run.get("affected") or {}).get("instances") or ())})


def legacy_features(declared):
    """The names a solver's declaration in meta.json gives as legacy_feature, one name or a list, as a set."""
    value = declared.get("legacy_feature") or ()
    return {value} if isinstance(value, str) else set(value)


def affected_on(report_dir, ledger_text, metas, runs, sets_dir, until=None):
    """{solver: the union of the affected lists of the features that the latest ledger decisions turn on in the
    solver}, each list as `affected_of` finds it. With `until`, an ISO date, only decisions dated on or before it
    count, so that a run sees the features that were on when it started. Unlike `current_rows`, which shows one
    decision per topic, this keeps a topic's legacy features while they are on. The topic's declared list belongs to
    its newer feature, so a legacy feature's list is the one named after it."""
    on = {solver: set() for solver in SOLVERS}
    for row in latest_decisions(ledger_text, ("on",), until):
        declared = metas.get(topic_of(row, report_dir), {}).get("solvers", {}).get(row["solver"], {})
        listed = None if row["name"] in legacy_features(declared) else declared.get("affected")
        on[row["solver"]] |= set(affected_of(row, sets_dir, [run for _, run, _ in current_runs(row, runs).values()], listed))
    return on


def declared_class(report_dir, topic, solver, affected):
    """The class in the topic's meta.json, else G with a list and B without."""
    meta = Path(report_dir) / "topics" / topic / "meta.json"
    declared = ((json.loads(meta.read_text()).get("solvers") or {}).get(solver) or {}).get("class") if meta.exists() else None
    if declared:
        if declared not in ("G", "C", "B"):
            sys.exit(f"{meta}: class must be G, C or B, not {declared!r}")
        return declared
    return "G" if affected else "B"


def number(v, digits=3):
    return None if v is None else f"{v:.{digits}f}"


def count_text(n, noun, suffix="s"):
    return f"{n} {noun}{'' if n == 1 else suffix}"


def finished(rows, arm):
    return sum(done(r, arm) for r in rows)


def run_list(found):
    """Every run of `found` as (run id, run.json, rows, time limit): the measured runs, then the repeats."""
    limits = sorted(found)
    return [(run_id, run, rows, tl) for key in ("merged", "repeats") for tl in limits
            for run_id, run, rows in found[tl][1][key]]


def judge(found, affected, solver, noise, feature_class):
    """The recommendation on all limits of the current runs together. Each run is passed on its own,
    so that its fairness is checked on its own rows; the `run` of a fairness entry indexes `run_list`."""
    runs = [(rows, tl, run_options(run)) for _, run, rows, tl in run_list(found)]
    return recommend(runs, affected, feature_class, noise, solver == "scip", feature=found[min(found)][1].get("feature"))


def results_table(found, affected, solver, noise, feature_class):
    """Metric rows with one column per time limit, then the recommendation from all limits together.

    Each column shows its run's metrics alone, so that the limits can be compared. The
    recommendation judges each A instance at the longest limit it ran.
    """
    limits = [tl for tl in (60.0, 600.0) if tl in found]
    measured = [run for tl in limits for _, run, _ in found[tl][1]["merged"]]
    different = mismatch(measured) if limits else []
    different += [key for tl in limits for _, run, _ in found[tl][1]["repeats"] for key in repeat_mismatch(measured[0], run)]
    if different:
        return f"\\noindent The runs differ in {tex(', '.join(different))}, so they are not judged together.\n"
    feature = found[limits[0]][1].get("feature") if limits else None
    deterministic = solver == "scip"
    per_limit = []
    for tl in limits:
        run_id, run, run_rows = found[tl]
        result = recommend([(run_rows, tl)], affected, feature_class, noise, deterministic, feature=feature)
        key = f"{tl:g}"
        a, out = result["affected"].get(key), result["outside"][key]
        paired = [r for r in run_rows if is_paired(r)]
        names = {r["instance"] for r in paired} if feature_class == "B" else set(affected)
        in_a = [r for r in paired if r["instance"] in names]
        on_full = run.get("set") == "full"
        on_a = lambda get: get(a) if a else None  # noqa: E731
        outside_count = lambda name: len(out[name]) if out["instances"] else None  # noqa: E731
        per_limit.append([
            run_id, run.get("workers"),
            finished(paired, "base") if on_full else None, finished(paired, "cand") if on_full else None,
            len(in_a), on_a(lambda _: finished(in_a, "base")), on_a(lambda _: finished(in_a, "cand")),
            on_a(lambda m: m["finished_by_both"]),
            on_a(lambda m: len(m["clear_gains"]["counted"])), on_a(lambda m: family_text(m["gains_by_family"])),
            on_a(lambda m: f"≥ {m['gains_min_seconds']:.1f}" if m["clear_gains"]["counted"] else None),
            on_a(lambda m: len(m["clear_losses"]["counted"])),
            on_a(lambda m: number(m["sgm_finished"])), on_a(lambda m: number(m["seconds_saved"], 2)),
            on_a(lambda m: number(m["node_ratio"])), on_a(lambda m: number(m["lp_ratio"])),
            on_a(lambda m: len(m["better"])), on_a(lambda m: len(m["worse"])), on_a(lambda m: number(m["pdi_ratio"])),
            out["instances"], outside_count("clear_gains"), outside_count("clear_losses"),
            outside_count("better"), outside_count("worse"),
            # the rule uses no identity check for Discopt; a dash also when no instance was compared
            len(out["identity_differs"]) if deterministic and out["identity_compared"] else None,
            number(out["sgm_finished"]), number(out["sgm_all"]) if on_full else None,
            number(result["full"][key]["sgm_all"]) if on_full else None,
            None if out["gate_fraction"] is None else f"{out['gate_fraction']:.3%}",
            len(result["correctness"]["new_wrong"]) + len(result["correctness"]["new_errors"])
            + len(result["correctness"]["disagreements"]),
        ])
    labels = ["Run", "Workers", "Finished on full, base", "Finished on full, candidate",
              "Instances in A", "Finished on A, base", "Finished on A, candidate", "Finished by both on A",
              "Clear gains on A", "Clear gains by family", "Seconds saved on clear gains, at least",
              "Clear losses on A", "SGM ratio on A, finished by both",
              "Seconds saved on A, finished by both", "Node ratio on A", "LP-iteration ratio on A",
              "Materially better on A", "Materially worse on A", "Primal-dual integral ratio on A",
              "Instances outside A", "Clear gains outside A", "Clear losses outside A",
              "Materially better outside A", "Materially worse outside A",
              "Identity differences", "SGM ratio outside A, finished by both",
              "Outside slowdown (unfinished at the limit)", "Full ratio (unfinished at the limit)",
              "Recognition share of solve time", "Correctness problems"]
    rows = [[label] + [col[i] for col in per_limit] for i, label in enumerate(labels)]
    combined = judge(found, affected, solver, noise, feature_class)
    stored = [f"{tl:g} s" for tl in limits if found[tl][1].get("base_reused_from")]
    note = f" The base at {', '.join(stored)} comes from stored results of an earlier run." if stored else ""
    for repeat in combined["repeats"]:
        note += (f" The excluded run at {repeat['time_limit']:g} s covered {count_text(repeat['instances'], 'instance')}, "
                 f"with {count_text(len(repeat['clear_gains']), 'clear gain')} and "
                 f"{count_text(len(repeat['clear_losses']), 'clear loss', 'es')}. "
                 f"Its SGM ratio on instances finished by both arms was {ratio_text(repeat['sgm_finished'])}. "
                 f"On {count_text(len(repeat['class_changes']), 'instance')}, at least one arm changed result class "
                 "between this run and the measurement.")
    pdi = combined["pdi"]
    note += (f" Primal-dual integral ratio on all of A: {ratio_text(pdi['ratio'])} on "
             f"{count_text(pdi['instances'], 'instance')} "
             f"(band {pdi['band']:.3f}).")
    return (table(["Metric"] + [f"{tl:g} s" for tl in limits], rows, "l" + "r" * len(limits))
            + f"\n\\noindent Recommended outcome for class {tex(feature_class)}, from all limits: "
            f"{tex(shown_outcome(combined['recommended']))}.{note}\n")


def change_size(row):
    """How much an instance moved: a changed result first, then the time difference."""
    times = [value(row, arm, "time") for arm in ("base", "cand")]
    return row.get("base_class") != row.get("cand_class"), abs(times[0] - times[1]) if None not in times else 0.0


def affected_table(found, affected):
    """A's instances at the longest limit they ran. Above the cap, the ones that moved most, in name order."""
    if not affected:
        return "\\noindent No affected list is declared for this feature.\n"
    limits = sorted(found, reverse=True)
    paired, names = [], sorted(set(affected))
    for name in names:
        for tl in limits:
            r = next((x for x in found[tl][2] if x["instance"] == name and is_paired(x)), None)
            if r:
                paired.append((tl, r))
                break
    kept = sorted(paired, key=lambda item: change_size(item[1]), reverse=True)[:AFFECTED_ROWS]
    kept = sorted(kept, key=lambda item: item[1]["instance"])
    def time_of(r, arm, tl):
        return f"≥ {time_at_least(r, arm, tl):g}" if r.get(f"{arm}_class") == "limit" else r.get(f"{arm}_time")

    def nodes_of(r, arm):
        nodes = value(r, arm, "nodes")
        return None if nodes is None else f"{nodes:.0f}"

    rows = [[r["instance"], f"{tl:g}"] + [item for arm in ("base", "cand") for item in (
                r.get(f"{arm}_class"), time_of(r, arm, tl), r.get(f"{arm}_gap"), nodes_of(r, arm))]
            for tl, r in kept]
    columns = ["Instance", "Limit", "Base result", "Time", "Gap", "Nodes", "Cand. result", "Time", "Gap", "Nodes"]
    note = (f"\n\\noindent Showing {AFFECTED_ROWS} of {len(paired)} instances: those that changed most.\n"
            if len(paired) > AFFECTED_ROWS else "")
    return small_long_table(columns, rows, "ll" + "lrrr" * 2, column_gap=2) + note


def baseline_dates(ledger):
    """{(solver, commit): the date of the ledger row that made it a baseline}."""
    dates = {}
    for row in ledger:
        if row["kind"] == "baseline":
            dates.setdefault((row["solver"], row["commit"]), row["date"])
    return dates


def measured_base(row, runs):
    """The base commit a ledger row was measured on: the base arm, in run.json, of the runs that measured it
    (`current_runs`). A run whose arms are one commit, the feature's build with the switch off and on, was measured
    on that build, which is a baseline only if its commit is one. The row's baseline column can name a baseline the
    runs did not use, for a decision carried over or a branch with `main` merged into it, so it counts only for a row
    none of whose listed runs is in the data. A row whose collected runs are all self-comparisons (a baseline freeze)
    was measured on their base. None if the runs used different bases, or if collected runs measured something that
    `current_runs` cannot attribute to the row."""
    found = current_runs(row, runs)
    if found:
        measured = [run for _, merged, _ in found.values() for _, run, _ in merged["merged"]]
    else:
        measured = [run for _, run, _ in collected_runs(row, runs)[0]]
        if not measured:
            return row["baseline"]
        if not all(self_comparison(run) for run in measured):
            return None
    bases = {run["arms"]["base"]["sha"] for run in measured}
    return bases.pop() if len(bases) == 1 else None


def history_table(rows, dates, runs):
    """One row per ledger row of the topic and solver, the current decision included. Baselines are named
    by date: commit IDs stay in the run index."""
    if not rows:
        return "\\noindent No decisions yet.\n"
    cells = [[r["date"], dates.get((r["solver"], measured_base(r, runs))), " ".join(r["runs"].split()),
              *(shown_outcome(r.get(key)) for key in ("recommended", "outcome"))] for r in rows]
    return table(["Date", "Baseline of", "Runs", "Recommended", "Final"], cells, "llp{6cm}ll")


def meta_table(topic_meta, solver):
    """The declaration of one solver's feature: a key-value table, as the values are long sentences."""
    m = topic_meta["solvers"][solver]
    rows = [["Feature", m.get("feature")], ["Pull request", f"{solver}-dev #{m.get('pr')}"],
            ["Switch", m.get("cand_opts")], ["Class", m.get("class")], ["Recognition test", m.get("gate")]]
    return table(None, rows, "lp{0.78\\textwidth}")


def solvers_of(topic_meta):
    return [solver for solver in SOLVERS if solver in (topic_meta.get("solvers") or {})]


def new_layout(topic_dir):
    """A topic is in the new layout when it has contribution.tex."""
    return (Path(topic_dir) / "contribution.tex").exists()


def classification_problems(topic_meta):
    """What is wrong with the classification in a topic's meta.json, one line per problem."""
    c = topic_meta.get("classification")
    if c is None:
        return []
    if not isinstance(c, dict):
        return ["classification is not an object"]
    solvers = set(solvers_of(topic_meta))
    allowed = {"contribution": CONTRIBUTIONS, "prior_implementation": PRIOR_IMPLEMENTATIONS, "mechanism": MECHANISMS,
               "mechanism_secondary": MECHANISMS, "scope": SCOPES}
    per_solver = {"stage": STAGES, "written_against": None}
    found = [f"unknown field {key!r}" for key in c
             if key not in (*allowed, *per_solver, *CLASSIFICATION_TEXT, "contribution_secondary", "partial_in_baseline")]
    for key, values in allowed.items():
        if key in c and (not isinstance(c[key], str) or c[key] not in values):
            found.append(f"{key} {c[key]!r} is not one of {', '.join(values)}")
    secondary = c.get("contribution_secondary", [])
    if not isinstance(secondary, list) or any(not isinstance(v, str) or v not in CONTRIBUTIONS or v == c.get("contribution")
                                               for v in secondary):
        found.append("contribution_secondary must list other contribution values")
    if "mechanism_secondary" in c and c["mechanism_secondary"] == c.get("mechanism"):
        found.append("mechanism_secondary repeats the mechanism")
    found += [f"{key} must be text" for key in CLASSIFICATION_TEXT if key in c and not isinstance(c[key], str)]
    partial = c.get("partial_in_baseline", [])
    if (not isinstance(partial, list) or len(set(map(str, partial))) < len(partial)
            or any(s not in solvers for s in partial)):
        found.append("partial_in_baseline must list distinct solvers that the topic declares")
    if (c.get("prior_implementation") or partial) and not str(c.get("search_note") or "").strip():
        found.append("prior_implementation and partial_in_baseline need a search_note: the components, solvers "
                     "or codes, and the search date")
    for key, values in per_solver.items():
        if key not in c:
            continue
        if not isinstance(c[key], dict):
            found.append(f"{key} must map solvers to values")
            continue
        for solver, v in c[key].items():
            if solver not in solvers:
                found.append(f"{key} names {solver!r}, which the topic does not declare")
            elif values is None and not (isinstance(v, str) and re.fullmatch(r"[0-9]+", v)):
                found.append(f"{key} for {solver} must be a run ID")
            elif values is not None and (not isinstance(v, str) or v not in values):
                found.append(f"{key} for {solver} {v!r} is not one of {', '.join(values)}")
    found += prior_problems(c)
    return found


def prior_problems(c):
    """A prior implementation that contradicts the contribution. Only a known method can already run in a general
    solver; a published method is at least in a paper, and an unpublished one is in none."""
    prior, contribution = c.get("prior_implementation"), c.get("contribution")
    if prior is None or contribution is None:
        return []
    if prior == "general-solver" and contribution != "known-method":
        return [f"contribution {contribution} contradicts prior_implementation general-solver, which only known-method has"]
    if prior == "paper-only" and contribution not in PUBLISHED:
        return [f"prior_implementation paper-only needs a published method: contribution {' or '.join(PUBLISHED)}"]
    if prior == "none-found" and contribution in PUBLISHED:
        return [f"contribution {contribution} is a published method, so prior_implementation cannot be none-found"]
    return []


def classified(topic_meta, key, names=None):
    """A classification field as shown, or ? when it is missing."""
    v = (topic_meta.get("classification") or {}).get(key)
    return UNCLASSIFIED if v is None else names[v] if names else v


def per_solver_text(topic_meta, key, names):
    """A per-solver field as "SCIP: x; Discopt: y", with ? for a missing value."""
    values = (topic_meta.get("classification") or {}).get(key) or {}
    if not values:
        return UNCLASSIFIED
    return "; ".join(f"{SOLVER_NAMES[s]}: {names[values[s]] if s in values else UNCLASSIFIED}" for s in solvers_of(topic_meta))


def partial_text(topic_meta):
    """The solvers whose baseline has a partial form: SCIP, Discopt, both or none, or ? when not classified."""
    partial = (topic_meta.get("classification") or {}).get("partial_in_baseline")
    if partial is None:
        return UNCLASSIFIED
    return "both" if set(partial) == set(SOLVERS) else ", ".join(SOLVER_NAMES[s] for s in partial) or "none"


def shown_outcome(value):
    """An outcome as the report writes it: not-merged as two words."""
    return value.replace("not-merged", "not merged") if value else value


def outcome_shown(topic, solver, outcomes):
    """A solver's current outcome as the overview and the chapter box show it."""
    return shown_outcome(outcomes.get((topic, solver), "no decision"))


def outcome_text(topic, topic_meta, outcomes):
    return "; ".join(f"{SOLVER_NAMES[s]}: {outcome_shown(topic, s, outcomes)}" for s in solvers_of(topic_meta))


def outcome_group(topic, topic_meta, outcomes):
    """The index in OUTCOME_GROUPS: on in every declared solver, on in some, off, and not merged or not decided."""
    values = [outcomes.get((topic, s)) for s in solvers_of(topic_meta)]
    on = values.count("on")
    return 0 if values and on == len(values) else 1 if on else 2 if "off" in values else 3


def glance_box(topic, topic_meta, outcomes):
    """The box at the head of a chapter in the new layout: the classification and the decisions."""
    c = topic_meta.get("classification") or {}
    novelty = classified(topic_meta, "contribution", CONTRIBUTIONS)
    if c.get("contribution_secondary"):
        novelty += "".join("; also " + CONTRIBUTIONS[v].lower() for v in c["contribution_secondary"])
    mechanism = classified(topic_meta, "mechanism", MECHANISMS)
    if c.get("mechanism_secondary"):
        mechanism += "; also " + MECHANISMS[c["mechanism_secondary"]].lower()
    rows = [["Novelty", novelty], ["Closest prior work", classified(topic_meta, "statement")],
            ["Prior implementation", classified(topic_meta, "prior_implementation", PRIOR_IMPLEMENTATIONS)],
            ["Partial in baseline", partial_text(topic_meta)], ["Search notes", classified(topic_meta, "search_note")],
            ["Mechanism", mechanism], ["Scope", classified(topic_meta, "scope", SCOPES)],
            ["Structure", classified(topic_meta, "structure")], ["Stage", per_solver_text(topic_meta, "stage", STAGES)],
            ["Decision", outcome_text(topic, topic_meta, outcomes)]]
    body = "\n".join(f"{tex(label)} & {tex(v)} \\\\" for label, v in rows)
    return ("\\begin{center}\\fbox{\\begin{minipage}{0.95\\textwidth}\\small\n"
            "\\begin{tabularx}{\\linewidth}{@{}>{\\bfseries}l>{\\raggedright\\arraybackslash}X@{}}\n"
            f"{body}\n\\end{{tabularx}}\n\\end{{minipage}}}}\\end{{center}}\n")


def switch_cell(opts):
    """Switch settings as typewriter text, one setting per line, breakable after _ / . and =."""
    if not opts:
        return None
    parts = []
    for setting in str(opts).split():
        text = tex(setting)
        for mark in ("\\_", "/", ".", "="):
            text = text.replace(mark, mark + "\\allowbreak{}")
        parts.append(f"\\texttt{{{text}}}")
    return Raw("\\newline ".join(parts))


def declaration_table(topic_meta):
    """The declaration of a topic's features in the new layout, one column per solver, without the recognition test."""
    solvers = solvers_of(topic_meta)
    declared = [topic_meta["solvers"][s] for s in solvers]
    rows = [["Feature"] + [m.get("feature") for m in declared],
            ["Pull request"] + [f"{s}-dev #{m.get('pr')}" if m.get("pr") else None for s, m in zip(solvers, declared)],
            ["Switch"] + [switch_cell(m.get("cand_opts")) for m in declared],
            ["Protocol class"] + [m.get("class") for m in declared]]
    width = f"{0.8 / len(solvers):.2f}\\textwidth"
    return table([""] + [SOLVER_NAMES[s] for s in solvers], rows,
                 "l" + f">{{\\raggedright\\arraybackslash}}p{{{width}}}" * len(solvers))


def section_inputs(folder, name, sections):
    """The generated heading, label sec:<name>-<file> and \\input of each hand-written section file of
    report/<folder>/<name>/."""
    lines = []
    for file, heading in sections:
        lines += [f"\\section{{{heading}}}", f"\\label{{sec:{name}-{file}}}", f"\\input{{{folder}/{name}/{file}}}"]
        if file == "method":
            lines.append(f"\\verification{{{folder}/{name}/lean}}{{{name}}}")
    return lines


# The first line of a chapter's results section.
RESULTS_GUIDE = ("\\noindent Section~\\ref{sec:methods-reading} explains the rows and columns of the tables below, "
                 "and Section~\\ref{sec:methods-metrics} the metrics.\n")


def topic_chapter(topic, topic_meta, topic_dir=None, outcomes=None):
    """The chapter of a topic. A topic in the new layout gets the box, the generated section headings
    and a reference to its appendix section; the others keep the old structure."""
    solvers = solvers_of(topic_meta)
    lines = [f"\\chapter{{{tex(topic_meta.get('title', topic))}}}", f"\\label{{ch:{topic}}}"]
    if topic_dir is None or not new_layout(topic_dir):
        lines += [f"\\input{{topics/{topic}/method}}", "\\section{Results}", RESULTS_GUIDE]
        for solver in solvers:
            stem = f"generated/{topic}-{solver}"
            lines += [f"\\subsection{{{SOLVER_NAMES[solver]}}}", f"\\input{{{stem}-meta}}",
                      "\\subsubsection*{Results}", f"\\input{{{stem}-results}}",
                      "\\subsubsection*{Affected instances}", f"\\input{{{stem}-affected}}"]
        lines += [f"\\input{{topics/{topic}/decision}}"]
    else:
        lines.append(glance_box(topic, topic_meta, outcomes or {}))
        lines += section_inputs("topics", topic, NEW_LAYOUT_SECTIONS)
        details = "the longer derivations, " if (Path(topic_dir) / "details.tex").exists() else ""
        lines += ["", "\\noindent The table below gives, for each solver, the feature, its pull request, its switch and its "
                  "protocol class (Section~\\ref{sec:methods-classes}). "
                  f"Appendix~\\ref{{app:{topic}}} gives {details}the full recognition test and its cost.", "",
                  "\\medskip", declaration_table(topic_meta), "\\section{Results}", RESULTS_GUIDE]
        for solver in solvers:
            stem = f"generated/{topic}-{solver}"
            lines += [f"\\subsection{{{SOLVER_NAMES[solver]}}}", f"\\input{{{stem}-results}}",
                      "\\subsubsection*{Affected instances}", f"\\input{{{stem}-affected}}"]
        lines += ["\\section{Decision}", f"\\label{{sec:{topic}-decision}}", f"\\input{{topics/{topic}/decision}}"]
    lines.append("\\section{History}")
    for solver in solvers:
        lines += [f"\\subsection*{{{SOLVER_NAMES[solver]}}}", f"\\input{{generated/{topic}-{solver}-history}}"]
    return "\n".join(lines) + "\n"


def details_section(topic, topic_meta, topic_dir):
    """A topic's section of the appendix: its details.tex, if any, then each solver's recognition test and its cost."""
    lines = [f"\\section{{{tex(topic_meta.get('title', topic))}}}", f"\\label{{app:{topic}}}",
             f"This section completes Chapter~\\ref{{ch:{topic}}}.", ""]
    if (Path(topic_dir) / "details.tex").exists():
        lines.append(f"\\input{{topics/{topic}/details}}")
    for solver in solvers_of(topic_meta):
        m = topic_meta["solvers"][solver]
        lines += [f"\\subsection*{{Recognition test in {SOLVER_NAMES[solver]}}}",
                  table(None, [["Recognition test", m.get("gate")], ["Recognition cost", m.get("gate_cost")]], "lp{0.8\\textwidth}")]
    return "\n".join(lines) + "\n"


def read_order(path):
    """Topic names from the legacy order file, one per line; # starts a comment."""
    names = read_list(Path(path).read_text()) if Path(path).exists() else []
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        sys.exit(f"{path}: {', '.join(repeated)} listed more than once")
    return names


def chapter_order(metas, outcomes, legacy):
    """[(Part title, [topic])]: Parts by primary mechanism, ordered by outcome then title within a Part.
    Topics without a mechanism come last, in the legacy order, then by outcome and title."""
    def key(topic):
        return outcome_group(topic, metas[topic], outcomes), metas[topic].get("title", topic).lower(), topic

    unknown = [topic for topic in legacy if topic not in metas]
    if unknown:
        sys.exit(f"report/topics/legacy-order.txt names topics without meta.json: {', '.join(unknown)}")
    mechanism = {topic: (m.get("classification") or {}).get("mechanism") for topic, m in metas.items()}
    parts = [(MECHANISMS[value], sorted((t for t in metas if mechanism[t] == value), key=key)) for value in MECHANISMS]
    parts = [(title, topics) for title, topics in parts if topics]
    rest = [t for t in legacy if mechanism[t] is None] + sorted((t for t in metas if mechanism[t] is None and t not in legacy), key=key)
    if rest:
        parts.append((OTHER_TOPICS if parts else "Topics", rest))
    return parts


def chapter_list(parts):
    lines = ["% Generated by tools/tables.py from the topics' meta.json and report/topics/legacy-order.txt."]
    for title, topics in parts:
        lines += [f"\\part{{{title}}}"] + [f"\\input{{generated/topic-{topic}}}" for topic in topics]
    return "\n".join(lines) + "\n"


def theory_entries(report_dir, topics):
    """{name: meta.json} of the entries of unmeasured theory, one per folder of report/theory/; exits on a
    problem. An entry may not share its name with a topic, because both documents use the labels ch:<name>."""
    folders = sorted(p for p in (Path(report_dir) / "theory").glob("*") if p.is_dir())
    entries, problems = {}, []
    for folder in folders:
        name, where = folder.name, f"report/theory/{folder.name}"
        if not (folder / "meta.json").exists():
            problems.append(f"{where}: no meta.json")
            continue
        meta = entries[name] = json.loads((folder / "meta.json").read_text())
        if name in topics:
            problems.append(f"{where}: report/topics/ has a topic of the same name")
        if not ENTRY_NAME.fullmatch(name):
            problems.append(f"{where}: the name is not lowercase words joined by hyphens")
        if sorted(meta) != sorted(THEORY_FIELDS) or not isinstance(meta["title"], str):
            problems.append(f"{where}/meta.json: needs exactly the fields {' and '.join(THEORY_FIELDS)}")
        elif meta["mechanism"] not in MECHANISMS:
            problems.append(f"{where}/meta.json: mechanism {meta['mechanism']} is not one of {', '.join(MECHANISMS)}")
        problems += [f"{where}: no {file}.tex" for file, _ in THEORY_SECTIONS if not (folder / f"{file}.tex").exists()]
    if problems:
        sys.exit("\n".join(problems))
    return entries


def theory_document(report_dir, entries):
    """(chapters, appendix) of theory.tex: one Part per mechanism in the order of MECHANISMS, and within a Part
    one chapter per entry, ordered by title; then an appendix section per entry with details.tex."""
    order = [(MECHANISMS[value], sorted((n for n, m in entries.items() if m["mechanism"] == value),
                                        key=lambda n: (entries[n]["title"].lower(), n))) for value in MECHANISMS]
    order = [(title, names) for title, names in order if names]
    chapters = ["% Generated by tools/tables.py from report/theory/<name>/meta.json."]
    for part, names in order:
        chapters.append(f"\\part{{{part}}}")
        for name in names:
            chapters += [f"\\chapter{{{tex(entries[name]['title'])}}}", f"\\label{{ch:{name}}}",
                         *section_inputs("theory", name, THEORY_SECTIONS)]
    detailed = [n for _, names in order for n in names if (Path(report_dir) / "theory" / n / "details.tex").exists()]
    appendix = ["\\chapter{Proofs and derivations}"] if detailed else []
    for name in detailed:
        appendix += [f"\\section{{{tex(entries[name]['title'])}}}", f"\\label{{app:{name}}}",
                     f"This section completes Chapter~\\ref{{ch:{name}}}.", "", f"\\input{{theory/{name}/details}}"]
    return "\n".join(chapters) + "\n", "\n".join(appendix) + "\n" if appendix else ""


def topic_summary(parts, metas, outcomes):
    """The topic overview with its legend, and the counts of topics by mechanism or contribution and outcome."""
    # Two-line headers keep the label columns no wider than their values.
    columns = ["Topic", "Novelty", *(f"\\begin{{tabular}}[b]{{@{{}}l@{{}}}}{a}\\\\{b}\\end{{tabular}}"
                                     for a, b in (("Prior", "implementation"), ("Partial in", "baseline"))),
               "Acts on", "SCIP", "Discopt", "Ch."]
    lines, counts = [], {"mechanism": {}, "contribution": {}}
    for title, topics in parts:
        lines.append(("\\addlinespace[4pt]\n" if lines else "")
                     + f"\\multicolumn{{{len(columns)}}}{{@{{}}l}}{{\\textbf{{\\textit{{{tex(title)}}}}}}} \\\\*")
        for topic in topics:
            m = metas[topic]
            outcome = [outcome_shown(topic, s, outcomes) if s in solvers_of(m) else None for s in SOLVERS]
            row = [topic, classified(m, "contribution", CONTRIBUTIONS),
                   classified(m, "prior_implementation", PRIOR_IMPLEMENTATIONS), partial_text(m),
                   classified(m, "scope", SCOPES), *outcome, Raw(f"\\ref{{ch:{topic}}}")]
            lines.append(" & ".join(tex(c) for c in row) + " \\\\[2pt]")
            for key, names in (("mechanism", MECHANISMS), ("contribution", CONTRIBUTIONS)):
                counts[key].setdefault(classified(m, key, names), [0] * len(OUTCOME_GROUPS))[outcome_group(topic, m, outcomes)] += 1
    text = "\\raggedright\\arraybackslash\\hspace{0pt}"  # \hspace{0pt} lets TeX hyphenate a cell's first word
    # The topic column fits every name of at most TOPIC_CHARS characters on one line; longer names break at a hyphen.
    names = "\\\\".join(tex(t) for _, topics in parts for t in topics if len(t) <= TOPIC_CHARS) or "Topic"
    spec = (f"@{{}}>{{{text}}}p{{\\topicwidth}}>{{{text}}}X"
            + "@{\\hspace{6pt}}l" * 5 + "@{\\hspace{6pt}}r@{}")
    overview = (f"\\newlength{{\\topicwidth}}\n{{\\scriptsize\\setlength{{\\tabcolsep}}{{3pt}}\\settowidth{{\\topicwidth}}{{\\begin{{tabular}}{{@{{}}l@{{}}}}{names}\\end{{tabular}}}}\n"
                f"\\begin{{xltabular}}{{\\textwidth}}{{{spec}}}\n\\toprule\n{' & '.join(columns)} \\\\\n\\midrule\n"
                "\\endhead\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{xltabular}}\n")

    scopes = " or ".join(f"\\textit{{{name}}}" for name in SCOPES.values())
    legend = [("Novelty", [(f"\\textit{{{tex(name)}}}", MEANINGS[v]) for v, name in CONTRIBUTIONS.items()]),
              ("Prior implementation", [(f"\\textit{{{tex(name)}}}", MEANINGS[v])
                                        for v, name in PRIOR_IMPLEMENTATIONS.items()]),
              ("Partial in baseline", [("\\textit{SCIP}, \\textit{Discopt}, \\textit{both} or \\textit{none}",
                                        "the solvers whose baseline already has the capability in a narrower or weaker "
                                        "form.")]),
              ("Acts on", [(scopes, "whether the feature works on the whole model or only on a part of it, such as a "
                                    "block of rows or a set of variables.")])]
    legend = ("{\\small\\setlength{\\parindent}{0pt}\\setlength{\\parskip}{0pt}\n"
              + "\\smallskip\n".join(f"\\textbf{{{heading}}}\\par\n"
                                     + "".join(f"\\hangindent=1.5em {name}: {tex(meaning)}\\par\n" for name, meaning in items)
                                     for heading, items in legend)
              + "}\n")

    def count_table(heading, names, counts, unclassified):
        rows = [[unclassified if name == UNCLASSIFIED else name] + counts[name] + [sum(counts[name])]
                for name in [*names.values(), UNCLASSIFIED] if name in counts]
        rows.append(["All topics"] + [sum(c[i] for c in counts.values()) for i in range(len(OUTCOME_GROUPS))]
                    + [sum(map(sum, counts.values()))])
        return table([heading] + list(OUTCOME_GROUPS) + ["Total"], rows, "l" + "r" * (len(OUTCOME_GROUPS) + 1))

    def float_table(caption, label, body):
        return f"\\begin{{table}}[htbp]\n\\centering\n\\caption{{{caption}}}\n\\label{{{label}}}\n{body}\\end{{table}}\n"

    return ("\\section{Topics}\n\\label{sec:summary-topics}\n"
            "The first table classifies each topic as Section~\\ref{sec:classification} defines, with one block of rows "
            "for each primary mechanism, in the order of the Parts. \\emph{Novelty} says what is new compared with the "
            "literature, and \\emph{Prior implementation} whether other software already runs the method. "
            "\\emph{Partial in baseline} names the solvers whose baseline already has a narrower or weaker form. "
            "\\emph{Acts on} is the scope. "
            "The legend below gives the meaning of each label. "
            "The columns SCIP and Discopt give the current outcome in each solver, and Ch.\\ the chapter. "
            "The box at the head of each chapter also gives the recognized structure and the stage of the solve. "
            "A question mark marks a field not yet classified, \\emph{no decision} a solver not yet decided, "
            "and a dash a solver the topic does not declare. The chapters follow the same order within each Part.\n\n\\medskip\n" + legend + "\\medskip\n" + overview + "\n\\medskip\n"
            "Table~\\ref{tab:summary-mechanisms} counts the topics by primary mechanism and outcome. A topic is \\emph{on in all} when "
            "it declares at least one solver and is on in each, and \\emph{on in one} when it is on in one of two. It is "
            "\\emph{off} when it is on in no solver and off in at least one. The remaining topics count as \\emph{not merged}: "
            "those not merged, those that failed a correctness check and those not yet decided. Table~\\ref{tab:summary-contributions} counts "
            "the topics by novelty and outcome in the same way.\n\n"
            + float_table("Topics by primary mechanism and outcome. A topic is on in all when it is on in every solver "
                          "it declares, and on in one when it is on in one of two.", "tab:summary-mechanisms",
                          count_table("Mechanism", MECHANISMS, counts["mechanism"], OTHER_TOPICS))
            + float_table("Topics by novelty, as the topic table gives it, and outcome.",
                          "tab:summary-contributions",
                          count_table("Novelty", CONTRIBUTIONS, counts["contribution"], "Not classified")))


def topics_on(ledger, report_dir, metas, solver, until=None):
    """The topics on in the solver by the current decisions, as `current_rows` finds them, among the ledger rows dated
    on or before `until` (all, without it)."""
    text = io.StringIO()
    writer = csv.DictWriter(text, fieldnames=list(ledger[0]) if ledger else ["kind"])
    writer.writeheader()
    writer.writerows(row for row in ledger if until is None or row["date"] <= until)
    return {topic for (topic, s), row in current_rows(report_dir, text.getvalue(), metas).items()
            if s == solver and row["outcome"] == "on"}


def report_counts(parts, metas, outcomes, decisions, runs, ledger, report_dir):
    """{name: value} of the counts that the report's prose cites as \\Count{name}.

    topics[:<mechanism or contribution value>][:<group>]: topics, by GROUP_KEYS or on-any (on in at least one solver).
    decisions[:<solver>][:<outcome>]: current decisions by final outcome; decisions:measured, those with run data;
    decisions:differs, those whose final
    outcome differs from the recommendation; decisions:stored-base[:on] and decisions:48-workers[:on], those whose
    measured runs compare with a stored base or ran with 48 workers; decisions:other-base[:on], those whose base is
    not a baseline of the ledger; decisions:600s, those with a run at 600 s;
    decisions:recommended-fail-correctness.
    gains:<solver> and gain-families:<solver>: the instances, and their families, that at least one feature with
    final outcome gains clearly on its affected set, each feature measured alone against its base, and each instance
    judged at the longest time limit at which it ran, as the recommendation judges it;
    gains:<solver>:<mechanism or contribution value>, those that a feature of the topics with that primary mechanism
    or primary contribution gains.
    losses:<solver> and losses-outside:<solver>: the same for clear losses on the affected set and outside it.
    slowdown-known:on, the decisions on features that are on whose outside slowdown is known, and slowdown-max:on,
    the largest of these slowdowns to three decimals.
    decisions:<solver>:base:<kind>[:<outcome>]: decisions by their base, kind current-baseline (the solver's latest
    baseline in the ledger), earlier-baseline, other or no-run (no run data); decisions:<solver>:baseline:<commit>[:<outcome>]: those
    measured on the solver's baseline whose commit starts with these eight characters.
    main:<run id>:topics-on, for each run of the collection <solver>-main: the topics on in the run's solver by the
    decisions dated on or before the day the run started; main:<run id>:topics-on-since: the topics on now that were
    not on then; main:<run id>:topics-off-since: the topics on then that are not on now.
    runs and runs:48-workers: the runs in the report's data.
    `decisions` holds one dict per current decision: solver, mechanism, contribution, baseline (the base commit), final, recommended
    (None without run data), stored,
    workers (a set), limits (the time limits of its runs), slowdown (the outside slowdown or None),
    and gains, losses and losses_outside (instance names)."""
    # Every name is defined, with zero if nothing counts, so that the prose can cite it.
    groups = (*GROUP_KEYS, "on-any")
    counts = {name: 0 for prefix in ["topics", *(f"topics:{v}" for v in [*MECHANISMS, *CONTRIBUTIONS])]
              for name in [prefix, *(f"{prefix}:{g}" for g in groups)]}
    counts |= {f"decisions{solver}{outcome}": 0 for solver in ("", *(f":{s}" for s in SOLVERS))
               for outcome in ("", *(f":{o}" for o in CURRENT_OUTCOMES))}
    counts |= {f"decisions:{name}": 0 for name in ("measured", "differs", "recommended-fail-correctness", "stored-base",
                                                    "stored-base:on", "48-workers", "48-workers:on", "600s",
                                                    "other-base", "other-base:on")}

    dates = baseline_dates(ledger)
    current = {row["solver"]: row["commit"] for row in ledger if row["kind"] == "baseline"}
    kinds = ("current-baseline", "earlier-baseline", "other", "no-run")
    counts |= {f"decisions:{s}:{key}{outcome}": 0 for s in SOLVERS
               for key in [*(f"base:{k}" for k in kinds), *(f"baseline:{commit[:8]}" for solver, commit in dates if solver == s)]
               for outcome in ("", *(f":{o}" for o in CURRENT_OUTCOMES))}

    def add(name, n=1):
        counts[name] += n

    for _, topics in parts:
        for topic in topics:
            m = metas[topic]
            c, group = m.get("classification") or {}, GROUP_KEYS[outcome_group(topic, m, outcomes)]
            for prefix in ["topics"] + [f"topics:{c[key]}" for key in ("mechanism", "contribution") if c.get(key)]:
                for name in (prefix, f"{prefix}:{group}") + ((f"{prefix}:on-any",) if group in ("on-all", "on-one") else ()):
                    add(name)
    for solver in SOLVERS:
        on = [d for d in decisions if d["solver"] == solver and d["final"] == "on"]
        gains = {n for d in on for n in d["gains"]}
        counts[f"gains:{solver}"], counts[f"gain-families:{solver}"] = len(gains), len({family(n) for n in gains})
        counts[f"losses:{solver}"] = len({n for d in on for n in d["losses"]})
        counts[f"losses-outside:{solver}"] = len({n for d in on for n in d["losses_outside"]})
        for key, values in (("mechanism", MECHANISMS), ("contribution", CONTRIBUTIONS)):
            for value in values:
                counts[f"gains:{solver}:{value}"] = len({n for d in on if d[key] == value for n in d["gains"]})
    for d in decisions:
        for name in ("decisions", f"decisions:{d['final']}", f"decisions:{d['solver']}", f"decisions:{d['solver']}:{d['final']}"):
            add(name)
        add("decisions:measured", d["recommended"] is not None)
        add("decisions:differs", d["recommended"] is not None and d["recommended"] != d["final"])
        add("decisions:recommended-fail-correctness", d["recommended"] == "fail-correctness")
        add("decisions:600s", 600.0 in d["limits"])
        date = dates.get((d["solver"], d["baseline"])) if d["limits"] else None
        kind = ("no-run" if not d["limits"] else "other" if date is None
                else "current-baseline" if d["baseline"] == current.get(d["solver"]) else "earlier-baseline")
        keys = [f"base:{kind}"]
        for key in keys + ([f"baseline:{d['baseline'][:8]}"] if date else []):
            add(f"decisions:{d['solver']}:{key}")
            add(f"decisions:{d['solver']}:{key}:{d['final']}")
        for flag, name in ((d["stored"], "stored-base"), (48 in d["workers"], "48-workers"), (kind == "other", "other-base")):
            add(f"decisions:{name}", bool(flag))
            add(f"decisions:{name}:on", bool(flag) and d["final"] == "on")
    slowdowns = [d["slowdown"] for d in decisions if d["final"] == "on" and d["slowdown"] is not None]
    counts["slowdown-known:on"] = len(slowdowns)
    counts["slowdown-max:on"] = f"{max(slowdowns):.3f}" if slowdowns else "--"
    for solver in SOLVERS:
        now = topics_on(ledger, report_dir, metas, solver)
        for (collection, run_id), (run, _) in runs.items():
            if collection == f"{solver}-main" and run.get("started"):
                then = topics_on(ledger, report_dir, metas, solver, run["started"][:10])
                counts[f"main:{run_id}:topics-on"], counts[f"main:{run_id}:topics-on-since"] = len(then), len(now - then)
                counts[f"main:{run_id}:topics-off-since"] = len(then - now)
    counts["runs"] = len(runs)
    counts["runs:48-workers"] = sum(run.get("workers") == 48 for run, _ in runs.values())
    return counts


FINAL_CLASSES = (("solved", "Solved"), ("unverified", "Unverified"), ("limit", "At the limit"), ("wrong", "Wrong"),
                 ("error", "Error"))
PRIMAL_TIERS = (("zero_fp", "zero\\_fp"), ("minlplib", "minlplib"), ("solver", "solver"),
                ("marginal", "marginal"), ("fail", "fail"), ("missing", "missing"),
                ("no_incumbent", "no incumbent"))


def final_runs(runs):
    """[(solver, run id, run.json, rows)] of the latest run of each collection <solver>-final."""
    found = []
    for solver in SOLVERS:
        latest = sorted((int(run_id), run, rows) for (collection, run_id), (run, rows) in runs.items()
                        if collection == f"{solver}-final")
        found += [(solver, *latest[-1])] if latest else []
    return found


def final_comparison(report_dir, runs, affected):
    """The table of the final comparisons of main against the baseline, and their counts for the prose.

    For each solver the latest run of the collection <solver>-final counts. Its summary.json gives the classes,
    the instances finished by one arm only and the statistics of the instances that both arms stop at the limit,
    as the harness reports them; its rows give the shifted-geometric-mean ratios. The counts are
    final:<solver>:<name>: <class>:base and <class>:main for each class of FINAL_CLASSES, finished:base and
    finished:main, only-main and only-base, clear-gain and clear-loss (clear gains and clear losses of main, as
    `metrics.clear_gain` and `metrics.clear_loss` define them, on instances not on the flaky list of the baseline's
    self-comparisons at that limit), clear-gain:only-main (the clear gains that the baseline does not finish), new-unverified (unverified in main and not in the baseline), sgm-all and
    sgm-both (ratios of main to the baseline, to three decimals), both (instances that both arms finish),
    limit-both, limit-reference (those of them with a reference feasible value), incumbent-better,
    incumbent-worse, bound-better and bound-worse (main against the baseline on those), and dual-gap:base and
    dual-gap:main (mean dual gaps to the reference, to three decimals), plus primal:<tier>:{base,main} and
    primal:passed:{base,main} when summary.json records external primal-check counts, and the counts of
    plots.figure_counts and plots.group_counts, the latter with the solver's affected set from `affected`,
    {solver: instance names}."""
    counts, solvers = {}, []
    for solver, run_id, run, rows in final_runs(runs):
        summary = json.loads((Path(report_dir) / "data" / f"{solver}-final" / str(run_id) / "summary.json").read_text())
        limit, shift = float(run["time_limit"]), float(run["shift"])
        flaky = set(noise_at(load_noise(Path(report_dir) / "noise" / f"{solver}.json"), limit)["flaky"])
        time = lambda r, arm: value(r, arm, "time") if done(r, arm) else limit  # noqa: E731
        both = [r for r in rows if done(r, "base") and done(r, "cand")]
        classes, lim = summary["classes"], summary["limits"]
        primal = summary.get("primal_check")
        arms = ("base", "main")
        c = {f"{name}:{arm}": classes[name][i] for name, _ in FINAL_CLASSES for i, arm in enumerate(arms)}
        c |= {f"finished:{arm}": classes["solved"][i] + classes["unverified"][i] for i, arm in enumerate(arms)}
        c |= {f"dual-gap:{arm}": f"{lim['dual_gap'][i]:.3f}" for i, arm in enumerate(arms)}
        c |= {"only-main": len(summary["gained"]), "only-base": len(summary["lost"]),
              "clear-gain": sum(clear_gain(r, limit) and r["instance"] not in flaky for r in rows),
              "clear-gain:only-main": sum(clear_gain(r, limit) and not done(r, "base") and r["instance"] not in flaky for r in rows),
              "clear-loss": sum(clear_loss(r, limit) and r["instance"] not in flaky for r in rows),
              "new-unverified": sum(r["cand_class"] == "unverified" and r["base_class"] != "unverified" for r in rows),
              "sgm-all": f"{sgm_ratio([(time(r, 'base'), time(r, 'cand')) for r in rows], shift):.3f}",
              "sgm-both": f"{sgm_ratio([(value(r, 'base', 'time'), value(r, 'cand', 'time')) for r in both], shift):.3f}",
              "both": len(both), "limit-both": lim["instances"], "limit-reference": lim["with_reference"],
              "incumbent-better": lim["incumbent_change"]["better"], "incumbent-worse": lim["incumbent_change"]["worse"],
              "bound-better": lim["bound_change"]["better"], "bound-worse": lim["bound_change"]["worse"]}
        if primal:
            for tier in ("zero_fp", "minlplib", "solver", "marginal", "fail", "missing",
                         "no_incumbent", "unsupported", "check_error"):
                vals = primal.get(tier, [0, 0])
                for i, arm in enumerate(arms):
                    c[f"primal:{tier}:{arm}"] = vals[i]
            for i, arm in enumerate(arms):
                c[f"primal:passed:{arm}"] = sum(primal.get(t, [0, 0])[i] for t in ("zero_fp", "minlplib", "solver"))
        c |= plots.figure_counts(rows) | plots.group_counts(rows, affected[solver])
        counts |= {f"final:{solver}:{k}": v for k, v in c.items()}
        solvers.append((solver, c, lim, primal))
    if not solvers:
        return "", counts

    def cells(base, main):  # one cell per arm of each solver
        return [x for _, c, lim, _ in solvers for x in (base(c, lim), main(c, lim))]

    def both_arms(key):
        return cells(lambda c, _: c[f"{key}:base"], lambda c, _: c[f"{key}:main"])

    def gaps(key):
        return cells(lambda _, lim: f"{lim[key][0]:.3f}", lambda _, lim: f"{lim[key][1]:.3f}")

    def change(key):
        return cells(lambda c, _: None, lambda c, _: f"{c[key + '-better']} / {c[key + '-worse']}")

    indent = Raw("\\quad ")
    rows = ([[label, *both_arms(name)] for name, label in FINAL_CLASSES]
            + [["Finished by this configuration only", *cells(lambda c, _: c["only-base"], lambda c, _: c["only-main"])],
               ["SGM time ratio, all instances", *cells(lambda c, _: None, lambda c, _: c["sgm-all"])],
               ["Finished by both", *cells(lambda c, _: c["both"], lambda c, _: None)],
               ["SGM time ratio, finished by both", *cells(lambda c, _: None, lambda c, _: c["sgm-both"])],
               ["Stopped at the limit by both", *cells(lambda c, _: c["limit-both"], lambda c, _: None)],
               [Raw(indent + "with an incumbent"), *cells(lambda _, lim: lim["incumbents"][0], lambda _, lim: lim["incumbents"][1])],
               [Raw(indent + "mean final gap"), *gaps("final_gap")],
               [Raw(indent + "mean primal gap to reference"), *gaps("primal_gap")],
               [Raw(indent + "mean dual gap to reference"), *gaps("dual_gap")],
               [Raw(indent + "incumbent better / worse in main"), *change("incumbent")],
               [Raw(indent + "bound better / worse in main"), *change("bound")]])
    if all(p for *_, p in solvers):
        rows += ([["External primal check, passed", *both_arms("primal:passed")]]
                 + [[Raw(indent + label), *both_arms(f"primal:{tier}")] for tier, label in PRIMAL_TIERS])
    head = (" & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{SOLVER_NAMES[s]}}}" for s, _, _, _ in solvers) + " \\\\\n"
            + "".join(f"\\cmidrule(lr){{{2 + 2 * i}-{3 + 2 * i}}}" for i in range(len(solvers))) + "\n")
    body = table(["", *["Baseline", "Main"] * len(solvers)], rows, "l" + "rr" * len(solvers))
    return body.replace("\\toprule\n", "\\toprule\n" + head, 1), counts


def counts_tex(counts):
    return ("% Generated by tools/tables.py: the counts that the prose cites as \\Count{name}.\n"
            + "".join(f"\\expandafter\\def\\csname count:{name}\\endcsname{{{value}}}\n" for name, value in sorted(counts.items())))


BIB_ENTRY = re.compile(r"@\s*(\w+)\s*([{(])")
BIB_KEY = re.compile(r"[a-z]+[0-9]{4}[a-z0-9]+")
CITE = re.compile(r"\\(?:[Cc]ite[a-zA-Z]*|nocite)\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]*)\}")


def strip_comments(text):
    """LaTeX text without its comments: a % ends a line's text unless an odd number of backslashes precede it."""
    return "\n".join(re.match(r"(?:[^\\%]|\\.)*", line).group() for line in text.splitlines())


def bib_fields(path, key, body):
    """{field name: (whether the value is a bare word or number, value without its braces or quotes, spaces
    collapsed)} of an entry's text after the key. Exits on a value joined with #, which the checks cannot read."""
    parts, depth, quoted, start = [], 0, False, 0
    for i, char in enumerate(body + ","):
        if char == '"' and depth == 0:
            quoted = not quoted
        depth += {"{": 1, "}": -1}.get(char, 0)
        if char == "#" and depth == 0 and not quoted:
            sys.exit(f"{path}: {key} joins a value with #; write the value in full")
        if char == "," and depth == 0 and not quoted:
            parts.append(body[start:i])
            start = i + 1
    fields = {}
    for part in filter(str.strip, parts):
        name, _, value = part.partition("=")
        value = value.strip()
        delimited = value[:1] + value[-1:] in ("{}", '""')
        fields[name.strip().lower()] = (not delimited, " ".join((value[1:-1] if delimited else value).split()))
    return fields


def bib_entries(path):
    """{key: (entry text with spaces collapsed, entry type, fields as bib_fields gives them)} of a .bib file.
    Text outside entries is ignored. An entry with urldate also gets lastchecked, the field unsrturl prints as
    the access date; unsrturl prints an arXiv eprint as a link itself."""
    text, entries, pos = Path(path).read_text(), {}, 0
    while match := BIB_ENTRY.search(text, pos):
        kind = match.group(1).lower()
        if match.group(2) == "(" or kind in ("string", "preamble"):
            sys.exit(f"{path}: write @{match.group(1)} entries with braces, and without @string or @preamble")
        depth, end = 1, match.end()
        while depth:
            if end == len(text):
                sys.exit(f"{path}: unbalanced braces in the entry at offset {match.start()}")
            depth += {"{": 1, "}": -1}.get(text[end], 0)
            end += 1
        pos = end
        if kind == "comment":
            continue
        key, _, body = text[match.end():end - 1].partition(",")
        key = key.strip()
        if key in entries:
            sys.exit(f"{path}: key {key} appears twice")
        fields = bib_fields(path, key, body)
        value = {name: v for name, (_, v) in fields.items()}
        if value.get("urldate") and "lastchecked" not in fields:
            body = body.rstrip().rstrip(",") + f", lastchecked = {{{value['urldate']}}}"
        entries[key] = (" ".join(f"@{kind}{{{key},{body}}}".split()), kind, fields)
    return entries


def citations(path):
    """The keys a .tex file cites, outside comments."""
    text = strip_comments(Path(path).read_text())
    return {key.strip() for group in CITE.findall(text) for key in group.split(",") if key.strip()}


def bibliography(report_dir, folders):
    """The merged bibliography of both documents as .bib text, after the checks of report/README.md; exits on a
    problem. The folders are those of the topics and of the entries of unmeasured theory; each may have a
    references.bib, whose entries its own .tex files must cite."""
    report_dir = Path(report_dir)
    sources = [report_dir / "references-common.bib"] + [Path(folder) / "references.bib" for folder in folders]
    merged, problems = {}, []
    for path in sources:
        if not path.exists():
            continue
        entries = bib_entries(path)
        for key, (entry, kind, fields) in entries.items():
            if key in merged and merged[key][1] != (kind, fields):
                problems.append(f"{path}: {key} differs from the entry in {merged[key][2]}")
            merged.setdefault(key, (entry, (kind, fields), path))
            if not BIB_KEY.fullmatch(key):
                problems.append(f"{path}: key {key} is not firstauthorYEARfirstword in lowercase ASCII")
            if not any(fields.get(name, (False, ""))[1] for name in ("doi", "url", "eprint")):
                problems.append(f"{path}: {key} has no doi or url, and no arXiv eprint")
            problems += [f"{path}: {key} has an empty {name}" for name in ("doi", "eprint", "url")
                         if name in fields and not fields[name][1]]
        if path != sources[0]:
            cited = set().union(*(citations(tex_path) for tex_path in path.parent.rglob("*.tex")))
            problems += [f"{path}: {key} is not cited by its folder's .tex files" for key in sorted(set(entries) - cited)]
    for tex_path in sorted([*report_dir.glob("chapters/*.tex"), *(p for folder in folders for p in Path(folder).rglob("*.tex"))]):
        problems += [f"{tex_path}: \\cite{{{key}}} is in no references.bib" for key in sorted(citations(tex_path) - set(merged))]
    if problems:
        sys.exit("\n".join(problems))
    return "".join(f"{entry}\n\n" for entry, _, _ in merged.values())


def baseline_table(solver, ledger, data):
    """One row per run of the solver's baseline rows, from its summary.json."""
    rows = []
    for row in ledger:
        if row["kind"] != "baseline" or row["solver"] != solver:
            continue
        for run_id in row["runs"].split():
            matches = list(Path(data).glob(f"*/{run_id}/summary.json"))
            if not matches:
                continue
            if len(matches) != 1:
                raise ValueError(f"baseline run {run_id} appears in multiple data folders")
            run_dir = matches[0].parent
            summary = json.loads((run_dir / "summary.json").read_text())
            run = json.loads((run_dir / "run.json").read_text())
            arms = run["arms"]
            classes = summary["classes"]
            both = lambda *names: tuple(sum(classes[n][i] for n in names) for i in (0, 1))  # noqa: E731
            sgm = summary.get("sgm") or [None, None]
            rows.append([row["date"], row["outcome"], "self" if arms["base"]["sha"] == arms["cand"]["sha"] else "old vs new",
                         run_id, f"{run['time_limit']:g} s", run.get("workers"), "/".join(map(str, both("solved", "unverified"))),
                         "/".join(map(str, both("limit"))), "/".join(map(str, both("wrong"))), "/".join(map(str, both("error"))),
                         len(summary.get("gained") or []), len(summary.get("lost") or []),
                         f"{sgm[1] / sgm[0]:.3f}" if sgm[0] else None])
    return table(["Date", "Event", "Compared", "Run", "Limit", "Workers", "Finished", "At limit", "Wrong", "Errors", "Gained", "Lost",
                  "SGM ratio"], rows, "lllllrrrrrrrr")


def noise_table(report_dir):
    """The noise values of every solver and limit, then the flaky instances by name."""
    rows, lists = [], []
    for solver in SOLVERS:
        path = Path(report_dir) / "noise" / f"{solver}.json"
        if path.exists():
            for limit, v in json.loads(path.read_text())["limits"].items():
                rows.append([SOLVER_NAMES[solver], f"{limit} s", len(v["runs"]), f"{v['s']:.4f}", f"{v['r']:.4f}",
                             len(v["flaky"]), len(v["nondeterministic"])])
                lists.append(f"\\noindent\\textbf{{{SOLVER_NAMES[solver]}, {limit} s, flaky:}} {tex(', '.join(v['flaky']) or 'none')}.\n")
    return (table(["Solver", "Limit", "Runs", "$s$", "$r$", "Flaky", "Not reproducible"], rows, "llrrrrr") + "\n"
            + "\n".join(lists))


def topic_of(row, report_dir):
    """The topic of a ledger row: the folder its chapter column names, when that folder has meta.json,
    else the feature name."""
    match = re.fullmatch(r"topics/([^/]+?)(?:\.tex)?/?", row.get("chapter") or "")
    if match and (Path(report_dir) / "topics" / match.group(1) / "meta.json").exists():
        return match.group(1)
    return row["name"]


def current_rows(report_dir, ledger_text, metas):
    """{(topic, solver): the latest ledger row} for the current decisions the report shows. Older not-merged
    rows whose topic has no folder are out of the report's scope and have no chapter."""
    found = {}
    for row in latest_decisions(ledger_text, CURRENT_OUTCOMES):
        topic = topic_of(row, report_dir)
        if row["outcome"] == "not-merged" and topic not in metas:
            continue
        if (topic, row["solver"]) in found:
            declared = metas.get(topic, {}).get("solvers", {}).get(row["solver"], {})
            names = {found[topic, row["solver"]]["name"], row["name"]}
            # An explicitly declared extension supersedes its inherited routes
            # in the chapter tables; all decisions stay in the ledger/history.
            legacy = legacy_features(declared)
            if legacy and names <= {declared.get("feature"), *legacy}:
                if row["name"] == declared["feature"]:
                    found[topic, row["solver"]] = row
                continue
            sys.exit(f"decisions.csv: {row['solver']} features {found[topic, row['solver']]['name']} and {row['name']} "
                     f"both have a current decision in {topic}")
        found[topic, row["solver"]] = row
    return found


def generate(report_dir, sets_dir):
    report_dir = Path(report_dir)
    out = report_dir / "generated"
    out.mkdir(parents=True, exist_ok=True)
    runs = load_runs(report_dir / "data")
    ledger_text = (report_dir / "decisions.csv").read_text()
    ledger = list(csv.DictReader(ledger_text.splitlines()))
    dates = baseline_dates(ledger)
    metas = {path.parent.name: json.loads(path.read_text()) for path in sorted((report_dir / "topics").glob("*/meta.json"))}
    problems = [f"report/topics/{topic}/meta.json: {line}" for topic, m in metas.items() for line in classification_problems(m)]
    for topic, m in metas.items():
        topic_dir = report_dir / "topics" / topic
        if new_layout(topic_dir):
            problems += [f"report/topics/{topic}: the new layout needs {name}.tex" for name in [*(name for name, _ in NEW_LAYOUT_SECTIONS), "decision"]
                         if not (topic_dir / f"{name}.tex").exists()]
            problems += [f"report/topics/{topic}/meta.json: the new layout needs a declared solver"] if not solvers_of(m) else []
    if problems:
        sys.exit("\n".join(problems))
    current = current_rows(report_dir, ledger_text, metas)
    outcomes = {key: row["outcome"] for key, row in current.items()}
    decisions = []
    for solver in SOLVERS:
        summary = []
        for (topic, s), row in sorted(current.items()):
            if s != solver:
                continue
            noise_path = report_dir / "noise" / f"{s}.json"
            noise = json.loads(noise_path.read_text()) if noise_path.exists() else None
            found = current_runs(row, runs)
            declared = metas.get(topic, {}).get("solvers", {}).get(s, {}).get("affected")
            affected = affected_of(row, sets_dir, [run for _, run, _ in found.values()], declared)
            stem = out / f"{topic}-{s}"
            if found:
                feature_class = declared_class(report_dir, topic, s, affected)
                found = settle(found, judge(found, affected, s, noise, feature_class))
                Path(f"{stem}-results.tex").write_text(results_table(found, affected, s, noise, feature_class))
                Path(f"{stem}-affected.tex").write_text(affected_table(found, affected))
                result = judge(found, affected, s, noise, feature_class)
                outside = result["outside"].values()
                final = row["outcome"] + (" *" if row["outcome"] != result["recommended"] else "")
                measured = [run for tl in found for _, run, _ in found[tl][1]["merged"]]
                c = metas.get(topic, {}).get("classification") or {}
                decisions.append({"solver": s, "mechanism": c.get("mechanism"), "contribution": c.get("contribution"),
                                  "final": row["outcome"], "recommended": result["recommended"],
                                  "stored": any(run.get("base_reused_from") for run in measured),
                                  "workers": {run.get("workers") for run in measured}, "limits": set(found),
                                  "baseline": measured_base(row, runs),
                                  "slowdown": result["cost"]["outside_slowdown"],
                                  "gains": {n for m in result["affected"].values() for n in m["clear_gains"]["counted"]},
                                  "losses": {n for m in result["affected"].values() for n in m["clear_losses"]["counted"]},
                                  "losses_outside": {n for m in result["outside"].values() for n in m["clear_losses"]}})
                summary.append([topic, feature_class, shown_outcome(result["recommended"]), shown_outcome(final),
                                result["totals"]["clear_gains"] if result["affected"] else None,
                                result["totals"]["clear_losses"] if result["affected"] else None,
                                *((sum(len(m[key]) for m in outside) if any(m["instances"] for m in outside) else None)
                                  for key in ("clear_gains", "clear_losses")),
                                dates.get((s, measured_base(row, runs))), found[max(found)][0]])
            else:
                text = "\\noindent No run data for the current decision.\n"
                Path(f"{stem}-results.tex").write_text(text)
                Path(f"{stem}-affected.tex").write_text(text)
                summary.append([topic, None, None, shown_outcome(row["outcome"]), None, None, None, None, None, None])
                decisions.append({"solver": s, "mechanism": None, "contribution": None, "final": row["outcome"], "recommended": None, "stored": False,
                                  "workers": set(), "limits": set(), "baseline": measured_base(row, runs), "slowdown": None,
                                  "gains": (), "losses": (), "losses_outside": ()})
            topic_rows = [r for r in ledger if r["solver"] == s and topic_of(r, report_dir) == topic]
            Path(f"{stem}-history.tex").write_text(history_table(topic_rows, dates, runs))
        (out / f"summary-{solver}.tex").write_text(small_long_table(
            ["Topic", "\\shortstack{Protocol\\\\class}", "\\shortstack{Recom-\\\\mended}", "Final"]
            + [f"\\shortstack{{Clear\\\\{kind}\\\\{where}}}" for where in ("on A", "outside A") for kind in ("gains", "losses")]
            + ["\\shortstack{Baseline\\\\of}", "Run"],
            summary, "@{}>{\\raggedright\\arraybackslash}p{2.2cm}cllrrrrl>{\\raggedright\\arraybackslash}p{1.8cm}@{}", column_gap=2)
            + "\n\\noindent A star marks a final decision that differs from the recommendation.\n")
        (out / f"baseline-{solver}.tex").write_text(baseline_table(solver, ledger, report_dir / "data"))
    for topic, topic_meta in metas.items():
        topic_dir = report_dir / "topics" / topic
        (out / f"topic-{topic}.tex").write_text(topic_chapter(topic, topic_meta, topic_dir, outcomes))
        for solver in topic_meta.get("solvers") or {}:
            stem = out / f"{topic}-{solver}"
            (out / f"{topic}-{solver}-meta.tex").write_text(meta_table(topic_meta, solver))
            if (topic, solver) not in outcomes:  # declared before its first decision
                for part in ("results", "affected"):
                    Path(f"{stem}-{part}.tex").write_text("\\noindent No decision yet.\n")
                Path(f"{stem}-history.tex").write_text(history_table([], dates, runs))
    parts = chapter_order(metas, outcomes, read_order(report_dir / "topics" / "legacy-order.txt"))
    (out / "topics.tex").write_text(chapter_list(parts))
    (out / "summary-topics.tex").write_text(topic_summary(parts, metas, outcomes))
    # Each final run counts the features that were on by the decisions recorded up to the day it started.
    affected = {s: affected_on(report_dir, ledger_text, metas, runs, sets_dir, run["started"][:10])[s]
                for s, _, run, _ in final_runs(runs)}
    final_table, final_counts = final_comparison(report_dir, runs, affected)
    (out / "final-comparison.tex").write_text(final_table)
    plots.final_figures(out, [(SOLVER_NAMES[s], float(run["time_limit"]), rows, affected[s])
                              for s, _, run, rows in final_runs(runs)])
    (out / "counts.tex").write_text(counts_tex(report_counts(parts, metas, outcomes, decisions, runs, ledger, report_dir)
                                               | final_counts))
    in_new_layout = [t for _, topics in parts for t in topics if new_layout(report_dir / "topics" / t)]
    (out / "details.tex").write_text(
        "\\chapter{Implementation details}\n\\label{ch:details}\n\n"
        + "\n".join(details_section(t, metas[t], report_dir / "topics" / t) for t in in_new_layout) if in_new_layout else "")
    entries = theory_entries(report_dir, metas)
    references = bibliography(report_dir, [report_dir / "topics" / t for t in metas] + [report_dir / "theory" / n for n in entries])
    (out / "references.bib").write_text(references)
    cite = "\\bibliographystyle{unsrturl}\n\\bibliography{generated/references}\n"
    (out / "bibliography.tex").write_text(cite if references else "")
    theory_cites = any(citations(p) for n in entries for p in (report_dir / "theory" / n).rglob("*.tex"))
    (out / "theory-bibliography.tex").write_text(cite if theory_cites else "")
    chapters, appendix = theory_document(report_dir, entries)
    (out / "theory-entries.tex").write_text(chapters)
    (out / "theory-details.tex").write_text(appendix)
    (out / "noise.tex").write_text(noise_table(report_dir))
    index = []
    for (name, run_id), (run, _) in sorted(runs.items(), key=lambda item: item[0][1]):
        arms = run.get("arms") or {}
        index.append([run_id, breakable(name), breakable(run.get("set")), f"{run.get('time_limit'):g}", run.get("workers"),
                      "stored" if run.get("base_reused_from") else "same run",
                      (arms.get("base") or {}).get("sha", "")[:8], (arms.get("cand") or {}).get("sha", "")[:8]])
    (out / "run-index.tex").write_text(small_long_table(
        ["Run", "Name", "Set", "Limit (s)", "Workers", "Base from", "Base", "Candidate"], index,
        "l" + ">{\\raggedright\\arraybackslash}p{2.8cm}" * 2 + "rrlll"))


if __name__ == "__main__":
    generate(ROOT / "report", ROOT / "sets/affected")
