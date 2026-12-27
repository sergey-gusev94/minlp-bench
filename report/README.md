# Report

The report shows the current state of the campaign. [../PROTOCOL.md](../PROTOCOL.md), section 8, gives the
rules for what it contains; this file gives the rules for writing it.

Run `make report` in this directory. It builds three PDFs in `build/`. Supplement A
(`main.pdf`) presents the measured methods. Supplement B (`theory.pdf`) covers the
unmeasured theory. Supplement C (`verification.pdf`) gives the scope and source of the
Lean proofs for A and B. Keep the build products out of git.

The build needs Python with matplotlib, `latexmk`, BibTeX and a TeX distribution with
`adjustbox`, `natbib`, `needspace`, `xltabular` and `xr`. It checks the bibliography,
classification, references and proof catalogue. Follow the [Lean instructions](../formal/README.md)
to check the proofs themselves.

- **Generated:** the tables and chapter lists in `generated/` come from `tools/tables.py`, which reads `decisions.csv`, `data/`,
  `noise/`, `topics/`, `theory/`, `references-common.bib` and `../sets/affected/`. This includes the list of chapters
  (`generated/topics.tex`), the bibliography, the appendix of implementation details and the figures of the
  final comparison, which `tools/plots.py` draws with matplotlib. Never edit these files or type a table by hand.
  After A and B compile, `tools/proof_index.py` reads their labels, the chapter notes and
  the Lean sources to write `generated/verification.tex` and the chapter and result
  counts in `generated/verification-counts.tex`.
- **Written:** `main.tex`, `theory.tex`, `verification.tex`, `preamble.tex`, `chapters/`,
  `references-common.bib` (references cited by the chapters in `chapters/`), the topic files below and the
  entries of unmeasured theory.
- **Run data:** `data/<solver>-<feature>/<run-id>/` holds the four core files of each run, and nothing else.
- **Solutions:** `solutions/` holds curated `zero_fp` or `minlplib` MINLPLib-named `.sol` + `.meta.json` witness files copied by `tools/collect.py --solutions`.

Chapters are rewritten to their final state and never appended to. History goes in the ledger and the
generated history tables, not in prose.

The writing standard is the paper-writing skill (`~/.claude/skills/paper-writing/SKILL.md` with
`references/prose.md` and `references/math-and-experiments.md`). Read all three before writing or reviewing
a chapter.

## Lean verification

Both measured and unmeasured chapters have a `lean.tex` next to `method.tex`.
The shared numerical safety section uses `chapters/numerical-safety-lean.tex`.
Write one `\leanoverview{...}` to summarize what Lean establishes. The overview
appears at the end of Method and links to the chapter in Supplement C.

For each theorem, proposition, lemma or corollary, in the order it occurs in
`method.tex` and then `details.tex`, add one entry for Supplement C. For example,

```tex
\leanclaim{label-in-the-chapter}{\leanref{Module}{declaration}}{What the proof establishes.}
```

An unnumbered derivation can have a separate entry in C. Use
`\leanextra{Short heading}{\leanref{Module}{declaration}}{What the proof establishes.}`
for that entry. The count of numbered statements excludes these entries.

Give the filename in `formal/Minlp/` without its extension and the name exactly
as written after `theorem` or `lemma`. Separate multiple references with commas.
State material hypotheses, changes of argument and any conclusions that remain
in the written proof. If no declaration applies, leave the second argument empty
and explain the gap. The build checks the order and labels and looks up each
declaration by source line. After building the [Lean library](../formal/README.md),
run `python3 ../tools/proof_index.py --check-lean` from this directory to flag any
such gaps and check the linked declarations against the compiled theorems.
A mathematical review is still needed to compare
the statements. Update the [topic index](../formal/README.md) when a proof changes.

## Files of a topic

A topic is in the **new layout** when `topics/<topic>/contribution.tex` exists. The generator keeps the old
layout for the others (`method.tex`, `lean.tex`, `meta.json` and `decision.tex`, which has its own `\section{Decision}`),
so both build while chapters migrate.

| File | Content | Heading |
|---|---|---|
| `meta.json` | pull request, switch, protocol class, gate and gate cost per solver, plus the classification below | none |
| `contribution.tex` | Contribution section body | generated `\section{Contribution}` |
| `priorwork.tex` | Prior work section body | generated `\section{Prior work}` |
| `method.tex` | Method section body | generated `\section{Method}` |
| `lean.tex` | Verification summary and one entry per numbered result | end of Method and catalogue in Supplement C |
| `implementation.tex` | Implementation section body | generated `\section{Implementation}` |
| `decision.tex` | Decision section body; decision heads stay `\decisionfor` | generated `\section{Decision}` |
| `details.tex` | optional: long derivations, tolerance allowances, rounding lemmas, routine proofs; moved verbatim when moved | generated appendix `\section{<title>}` |
| `references.bib` | the topic's cited entries only | none |

The files of a topic in the new layout begin without their own `\section`, and contain none; the prose
checks below enforce this. They may use `\subsection` and below.

A chapter in the new layout has this order, generated by `tools/tables.py`:

0. a box with the classification and the current decision per solver;
1. Contribution;
2. Prior work;
3. Method, including the Lean verification summary and link to Supplement C;
4. Implementation, followed by the generated declaration table (feature, pull request, switch and protocol
   class per solver) and a reference to the topic's appendix section;
5. Results (generated tables);
6. Decision (`decision.tex`);
7. History (generated).

To move a topic to the new layout, split `method.tex` into the four section files, move long material to
`details.tex`, and remove the `\section{Decision}` line from `decision.tex`, keeping one `\decisionfor` head
per declared solver. Labels that other text refers to, such as the labels of theorems and equations, move with
their text unchanged. The generator labels the chapter `ch:<topic>`, its sections `sec:<topic>-<file>` (for
example `sec:ratio-objectives-method`) and its appendix section `app:<topic>`. Further files of the topic are
included with report-relative paths and no extension, for example `\input{topics/<topic>/proof}` or
`\includegraphics{topics/<topic>/figure}`; every `.tex` file in the folder is held to the checks below.

The appendix chapter "Implementation details" has one section per topic in the new layout, with its
`details.tex`, if any, and each solver's full gate and gate cost from `meta.json`.

## Section contents and length guides

Lengths are guides toward brevity, not caps. Go longer when the content needs it; never drop a condition
that decides correctness.

- **Contribution** (aim 100–250 words). The structure, why an ordinary solve is weak on it, the central claim
  with its conditions, the main measured result with numbers, and one sentence on what differs from the
  closest prior work. If the search found no source for the central result, say so here in one narrow
  sentence: "To the best of our knowledge, [exact property] for [exact class] has not been [published /
  implemented in a general MINLP solver]." Use the phrase once per claim, and base it only on what the
  literature search found.
- **Prior work** (aim short; length follows the number of relevant works). Cite every work the topic builds
  on or is close to. There is no fixed number: if the topic combines ten published ideas, cite all ten and say
  which part comes from where. Compare directly with the closest works: what each did and how this topic
  differs. Group by idea when there are many. State which parts are standard and which are new. State what
  SCIP, Discopt and other solvers already do for this structure, and any earlier computational tests. Mention
  related campaign topics in at most one sentence with `\ref`.
- **Method** (as long as correctness needs). Final-form mathematics: model class, assumptions, results,
  algorithm, complexity. Intuition or a small example before the general case. Standard results are stated
  and cited, not re-proved; new or nonstandard results keep full proofs. Distinguish exact optimum, valid
  bound, feasible point and inconclusive attempt.
- **Implementation** (aim 100–300 words per solver). Where each solver uses it, recognition in mathematical
  terms, the gate in one or two sentences, safeguards and work limits that affect results, behaviour on
  refusal or interruption, solver differences. Point to the appendix for the full derivations. Refer to the
  common Methods section on numerical safety instead of repeating it.
- **Decision** (aim 150–500 words per solver). Organized by finding: finding, evidence, meaning. Why there
  was no gain, or when to switch an `off` feature on. Adverse results, the comparator used, controls that
  explain a result, and zero-activation findings stay. Limitations are discussed once, here.
- **Why the solvers differ** (aim 60–150 words). Required when the topic's current outcomes differ between the
  solvers or the topic declares one solver (PROTOCOL.md, section 5, *When the solvers differ*). One paragraph of
  `decision.tex`, headed `\paragraph{Why the solvers differ}`, after the per-solver parts and before *Open
  extensions*. It states the cause with the available numbers from both solvers that show it, and whether it is
  a property of the solvers, an implementation limitation left after the fix rounds (with its measured effect) or not
  established; if not established, it names the measurement that would settle it. It then says when the method
  can help and when it may not, as properties of the model and the solver (time the baseline leaves to save,
  what the solver already does, tolerances, the effect on the search), not as a list of instance names. For a
  topic with one solver, it gives the reason from data for leaving the other out (PROTOCOL.md, section 4). Only
  if the available data cannot show whether a reason holds does it call the reason not established, naming the
  measurement that would settle it. It calls a comparison across solvers an estimate. It refers to the
  per-solver findings instead of repeating them.
- **Open extensions** (optional, aim 40–120 words). The last paragraph of `decision.tex`, headed
  `\paragraph{Open extensions}`, after the per-solver parts. It names results that could improve the measured
  feature but are not implemented: parts of the chapter's own mathematics that the implementation leaves out,
  with a reference to where the chapter proves them, and results outside the chapter, stated as open and not
  proved in this report unless a cited source proves them. Each item says which limitation of the Decision it
  addresses. No plans, schedules, predicted gains, ratings, notes paths or idea codes. Refer to an entry of the
  unmeasured-theory document by its title. Omit the paragraph when there is nothing to name.

**Leaves the report** (git and pull requests keep it): implementation plans, test lists, local-check
accounts, review accounts, forecasts made before a decision, file paths, function names, commit IDs, pull
request numbers in prose, "this is a new topic" paragraphs, statements of what is not claimed, project history
(first version, revised, fixed, earlier). Switch names and pull request links appear only in the generated
tables.

**Information-loss rule.** Before deleting anything, the writer inventories every theorem, lemma, labelled
equation, number and stated condition of the old chapter, and records where each went (new section,
appendix) or why it was dropped (process or repository detail, duplicate, superseded). The inventory goes in
the pull request description, not in the report.

## Classification in `meta.json`

```json
"classification": {
  "contribution": "new-result | generalization | combination | application | known-method",
  "contribution_secondary": ["..."],
  "statement": "One sentence: the closest prior work and the exact difference.",
  "prior_implementation": "general-solver | specialized-code | paper-only | none-found",
  "partial_in_baseline": ["scip", "discopt"],
  "search_note": "Names: which components, solvers or codes; the search date.",
  "mechanism": "reformulation | domain-reduction | relaxation | cuts | certified-bound | exact-algorithm | branching",
  "mechanism_secondary": "optional, one of the same values",
  "scope": "whole-model | part-of-model",
  "structure": "short phrase naming the recognized structure",
  "stage": {"scip": "presolve | root | separation | propagation | tree | separate-solve", "discopt": "..."},
  "written_against": {"scip": "<run id>", "discopt": "<run id>"}
}
```

Per-solver keys, and the entries of `partial_in_baseline`, appear only for solvers the topic declares;
`partial_in_baseline` is `[]` when neither baseline has a partial form. `statement`, `search_note` and `structure`
are plain text: the generator escapes them, so they hold no LaTeX commands or mathematics. A missing field is shown as `?`; omit a field
whose search or decision is not finished. The build fails on an unknown field or value. The names shown in
the report come from `tools/tables.py`, and Methods, section "Classification of topics", defines them for
the reader. The topic table in the Introduction heads the contribution column *Novelty*, shows the other
three fields as *Prior implementation*, *Partial in baseline* and *Acts on*, and groups its rows by mechanism.
Its legend takes one-line meanings from `MEANINGS` in `tools/tables.py`; keep them in line with Methods. Scope
is shown as Whole model or Part of model.

### Contribution: what is new compared with the literature (one primary label)

| Label | Shown as | Rule |
|---|---|---|
| `new-result` | New result | A theorem, valid inequality, bound, exact reformulation, or algorithm with a proved guarantee that the search did not find published, even if built from known tools |
| `generalization` | Extension | A published result is a special case of ours (larger class, weaker assumptions, tighter bound), proved along the same lines |
| `combination` | New combination | Each piece is published; the combined method is not |
| `application` | Known method, new model class | The method is published, but not for this kind of model |
| `known-method` | Known method | The method is published for this kind of model; the topic recognizes and applies it automatically. `prior_implementation` says whether another general solver already does |

Decision questions, in order:

1. Is the central statement published, as stated or in a stronger form? Then `known-method`, or `application` when
   it was published only for another kind of model.
2. If not: is a published result a special case of ours, proved the same way? Then `generalization`.
3. If not: is our statement published results chained directly? Then `combination`.
4. Otherwise `new-result`.

Classify by the result that produces the measured effect. Recognition and numerical-safety work alone never
makes a topic `new-result`. The merge outcome never affects the label. A topic whose search is not finished
shows `?` (omit the field).

### Prior implementation (one per topic) and partial in baseline (per solver)

| `prior_implementation` | Shown as | Meaning |
|---|---|---|
| `general-solver` | General solver | Another general MINLP or MIP solver, including the other studied solver's baseline, applies the method automatically (name it; closed solvers only from public documentation, phrased "documented in") |
| `specialized-code` | Specialized code | No general solver does, but specialized code does the same or a closely related job: a solver for one problem class, or research code reported in a paper, public or not (name it) |
| `paper-only` | Paper only | The method is published, but no implementation was found; papers state it or apply it by hand to particular models |
| `none-found` | None found | Neither an implementation nor a publication of the method was found |

`general-solver` needs `known-method`. `paper-only` needs a published method (`known-method` or
`application`), and `none-found` excludes them. When another solver has only a related component, name it in
`search_note` and choose the value for the method itself. The build fails on a violation.

`partial_in_baseline` lists the declared solvers whose baseline already has the capability in a narrower or
weaker form (name the component in `search_note`). It is independent of `prior_implementation`.

### Mechanism (one primary, at most one secondary)

| Value | Shown as | Meaning |
|---|---|---|
| `reformulation` | Reformulation | Replaces variables, rows or the model by an equivalent form, with solution recovery |
| `domain-reduction` | Domain reduction | Fixes variables, tightens bounds or aggregates, keeping the representation |
| `relaxation` | Relaxation strengthening | Builds a tighter convex relaxation once (envelopes, hulls, convexity detection, conic forms) |
| `cuts` | Cutting planes | Separates valid inequalities during the search |
| `certified-bound` | Certified bound | A separate procedure publishes a proved bound or proves infeasibility |
| `exact-algorithm` | Specialized exact algorithm | Recognizes a class and solves the model or a block by dynamic programming, flow, enumeration or decomposition |
| `branching` | Branching and search | Changes the split or the node order |

Classify by what the solver receives. A routine that can return a proved optimum is `exact-algorithm`; one
that can only return a bound is `certified-bound`, even if it searches internally.

## Chapter list

`generated/topics.tex` lists every topic folder with `meta.json`. Topics with a mechanism form one Part per
primary mechanism, in the order of the table above. Within a Part, topics are ordered by outcome (on in every
solver the topic declares, on in one of two, off, not merged or not yet decided), then by title. Topics without a mechanism follow in
a final Part, in the order of `topics/legacy-order.txt`, then any others by outcome and title. A topic
leaves that Part when its `meta.json` gets a mechanism. Nothing else sets the order.

A ledger row reaches the topic whose folder its `chapter` column names; without one, the topic named like
the feature.

The Introduction ends with generated tables: a topic overview (topic, novelty, prior implementation, partial in
baseline, scope, outcome per solver, chapter, with rows grouped by mechanism) and the counts of topics by mechanism or contribution and
outcome. Numbers in the prose that come from the ledger or the runs are written as `\Count{name}`;
`report_counts` in `tools/tables.py` lists the names and writes them to `generated/counts.tex`, and an
unknown name stops the build.

## Citations

- Each topic has its own `references.bib`. The generator merges the topics' files and
  `references-common.bib` into `generated/references.bib`. Identical duplicate keys are merged; conflicting
  duplicates fail the build. Cite with `\cite`; the style is numeric (`natbib` with `unsrturl`, which prints `url` and `doi` and needs no author-year labels), and the
  bibliography comes before the appendices.
- Keys: `firstauthorYEARfirstword`, lowercase ASCII (e.g. `dechter1999bucket`). Reuse a key already used by
  another topic when it is the same work, with an identical entry.
- The style (`unsrturl`) prints `doi`, `url` and an arXiv `eprint` as links. The generator copies `urldate` into
  `lastchecked`, the field the style prints as the access date.
- The build rejects `@string` and `@preamble` entries and values joined with `#`. Write each value in full, in
  braces or quotes.
- Every entry is copied from the DOI record (Crossref), the publisher, arXiv, or the literature knowledge
  base's generated `~/repo/minlp-notes/literature/references.bib`, never typed from memory, and carries
  `doi`, `eprint` or `url`. Solver documentation and source code are `@manual` or `@misc` with `url` and
  `urldate`.
- Each citation supports a statement the source makes. Writers record, for each entry, the statement it
  supports and the section or theorem of the source, in the pull request description.
- The literature knowledge base is read-only for this work. Do not ingest or update it.
- Build checks: every `\cite` key resolves; every entry has an identifier; every key follows the naming rule;
  no entry in a topic's file is uncited by that topic; undefined citations fail the build.

## Prose checks

`tools/check_repo.py` fails a topic in the new layout or an entry of unmeasured theory whose `.tex` files, or the text fields
of whose classification, contain, outside comments: hexadecimal commit-like strings of 7 or more characters, `PR #` or `pull/`, file paths with a slash
and an extension, `Phase` followed by a digit, em dashes, or the phrases "this is a new topic", "first
version" and "does not claim", or a `\section` heading. The arguments of `\url`, `\href`, `\includegraphics`, `\input` and `\include` are exempt. Topics in
the old layout are not checked. The check reads files known to git, so stage new files before running it.

## Unmeasured theory

`theory.tex` builds `build/theory.pdf`, a separate document of new solver theory that the campaign has not
measured. It has the class, preamble and theorem environments of the report
(`preamble.tex`), a hand-written opening chapter, one Part per mechanism with one chapter per entry, a
bibliography and an appendix for long proofs. It builds with no entries.

**What goes in.** An entry presents a new result from the research notes, re-derived in the entry: a theorem,
valid inequality, bound, exact reformulation or algorithm, with its proof, that the literature search did not
find published. Published methods that SCIP and Discopt do not use yet, and open problems without a result,
stay out. Nothing in an entry is measured.

**Lifecycle.** When an idea becomes a measured topic, the pull request that creates `topics/<topic>/` deletes
`theory/<name>/` and the references to its labels from other entries. The topic chapter takes over the
mathematics. The build fails while both exist under the same name.

### Files of an entry

Each entry lives only in its own folder, `theory/<name>/`, and its pull request adds or changes files only
there. `<name>` is lowercase words and digits joined by hyphens (for example `pair-cuts`) and differs from every
folder in `topics/`. The generator finds the folders itself; there is no list to edit.

| File | Content | Heading |
|---|---|---|
| `meta.json` | `{"title": "...", "mechanism": "..."}`, exactly these two fields | none |
| `contribution.tex` | Contribution section body | generated `\section{Contribution}` |
| `priorwork.tex` | Prior work section body | generated `\section{Prior work}` |
| `method.tex` | Method section body | generated `\section{Method}` |
| `lean.tex` | Verification summary and one entry per numbered result | end of Method and catalogue in Supplement C |
| `open.tex` | Open question section body | generated `\section{Open question}` |
| `details.tex` | optional: long proofs and derivations | generated appendix `\section{<title>}` |
| `references.bib` | the entry's cited entries only | none |

- `title` is plain text in sentence case, like the titles of topics. The generator escapes it, so it holds no
  LaTeX commands or mathematics.
- `mechanism` is one value of the mechanism table above (`reformulation`, `domain-reduction`, `relaxation`,
  `cuts`, `certified-bound`, `exact-algorithm`, `branching`), chosen by what a solver would receive. It sets the
  entry's Part. The Parts follow the order of that table, and the entries in a Part are ordered by title.
- The files begin without their own `\section` and contain none; they may use `\subsection` and below. Further
  files are included with report-relative paths and no extension, for example `\input{theory/<name>/proof}` or
  `\includegraphics{theory/<name>/figure}`. Every `.tex` file in the folder is held to the prose checks above.
- The generator labels the chapter `ch:<name>`, its sections `sec:<name>-contribution`, `sec:<name>-priorwork`,
  `sec:<name>-method` and `sec:<name>-open`, and its appendix section `app:<name>`. Every label the entry defines
  itself contains its name, for example `thm:<name>-bound` or `eq:<name>-cut`, so that entries written in
  parallel cannot collide.
- An entry may refer to any label of the campaign report, for example `Chapter~\ref{ch:<topic>}` or
  `Section~\ref{sec:<topic>-method}`, and the reference links into `main.pdf`. Name the document in the
  sentence ("Chapter~\ref{ch:boolean-exact} of the campaign report"), because the numbers are those of the
  other document. The campaign report cannot refer to entries.
- The citation rules of section *Citations* apply. All `references.bib` files of topics and entries are
  merged into one checked bibliography, so a key used elsewhere must have an identical entry; the document
  prints only what it cites.
- The theorem environments are those of the report: `theorem`, `lemma`, `proposition`, `corollary`,
  `definition` and `remark`, numbered by chapter.

The build fails on a folder without `meta.json`, a missing section file, other fields in `meta.json`, an
unknown mechanism, a name that is not lowercase words joined by hyphens, a name used by a topic, a
`references.bib` entry that the entry does not cite, a cited key that is in no `references.bib`, and on an
undefined citation or reference or a multiply defined label in either document. `make report` builds both
documents; `theory.tex` reads the labels of `build/main.aux`, so `main.tex` is built first. There is no
command that builds only `theory.tex`.

### Sections of an entry and length guides

Lengths are guides toward brevity, not caps; never drop a condition that decides correctness. The writing
standard is the same as for chapters.

- **Contribution** (aim 100–200 words). The structure; why an ordinary solve is weak on it; the central claim
  with its conditions; and one sentence on what differs from the closest prior work. If the literature search
  found no source for the central result, say so in one narrow sentence: "To the best of our knowledge, [exact
  property] for [exact class] has not been published." Use the phrase once per claim, and only when the search
  backs it.
- **Prior work** (length follows the number of relevant works). Cite every work the entry builds on or is close
  to, compare directly with the closest works (what each did and how the entry differs), and state which parts
  are standard and which are new. State what SCIP, Discopt and other solvers already do for this structure.
  Mention related campaign topics in at most one sentence with `\ref`.
- **Method** (as long as correctness needs). The model class and assumptions, the exact statement as a theorem,
  proposition or algorithm with its guarantee, a small example when it helps, and the proof, or a citation for a
  standard result. Distinguish exact optimum, valid bound, feasible point and inconclusive attempt. A proof longer
  than about a page goes to `details.tex`, and the Method says so with `Appendix~\ref{app:<name>}`.
- **Open question** (aim 80–150 words). What a measurement would need to show, as questions about the models
  and the solvers: the reach of the structure (whether it occurs in MINLPLib models after presolve, with every
  row and variable it needs); the remaining solver work (whether SCIP or Discopt still spend time or leave a gap
  there); the existing solver strength (whether they already obtain the same consequence by cheaper means); and
  the cost of recognition (whether recognizing the structure and computing safely cost less than they could
  save).

**Not in an entry:** sections or text on implementation, results, decisions or history; ratings, scores and
priorities; predicted gains or speedups; implementation plans; numbers from prototypes in the notes; paths or
file names in the notes or elsewhere; the notes' idea codes; and process narrative (how the idea was found,
revised or reviewed). The list *Leaves the report* above applies as well.

## Reviews of chapter pull requests

Each chapter pull request gets one Opus and one Sol reviewer (pilot chapters and code pull requests: two of
each), with these lenses split between them:

- information loss against the old chapter (the pull request's inventory is the checklist);
- citations: open each cited source, check that it supports the sentence and that the bibliographic data
  matches the record (no new novelty searches);
- blind classification: classify before reading the writer's labels, then compare;
- prose and structure against the writing skill and this file;
- correctness of mathematics that was rewritten (not of text moved verbatim).

The writer fixes the findings; a short delta re-check by the same reviewers follows substantive fixes.
