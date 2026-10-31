Models with a wide Boolean polynomial can remain expensive even when a small
exact reflection group removes the long interactions. Add a bounded native
presolver that verifies that group, chooses a zero-coordinate section, solves
the section by exact integer window DP, and reconstructs an attaining original
point before submitting an incumbent and a carrier bound.

This branch starts from frozen baseline
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`; reviewed candidate is
`881467871d671a92c080dd09b3836329cf4a0a43`. The default is off. Exact candidate
option: `presolving/reflectionrescue/enabled=TRUE`.

The source contract is deliberately narrow: 25–36 full binary coordinates,
one free unit objective carrier, one unchanged static nonlinear ranged row,
integer degree at most four, natural reach above 16, full reflection dimension
1–3, and an exact section of reach at most 24. Complete original/current
column, row, handler and hidden-owner checks protect the whole-model proof.
All operands are audited before algebraic simplification. Fixed work/array
caps and cooperative stop/deadline checks refuse without a partial bound.
The dense-array payload cap is 160 MiB, not a process RSS promise. The complete
derivation and native contract are in `doc/reflectionrescue.md`.

Local validation:

- `bash /home/sgusev/work/minlp-campaign/reflection-rescue/scip/build.sh` builds
  the final matching SCIP binary and two focused Criterion targets.
- `ctest --test-dir /home/sgusev/work/minlp-campaign/reflection-rescue/scip/build -R '^unittest-presol-reflectionrescue(_core)?$' --output-on-failure`:
  both pass; five native functions/18 variants and three core functions with
  144 exhaustively enumerated small models and resource/stop refusals.
- With the exact candidate option, public NL solves activate and prove
  `reflection-cycle-25=-25`, `autocorr_bern30-23=-30460`, and
  `autocorr_bern35-26=-55288`, each at zero nodes. Independent exact evaluation
  of the returned points passes every original expression/row.
- `python /home/sgusev/work/minlp-campaign/reflection-rescue/scip/local_checks.py`
  records those activations and two baseline/two candidate-off repetitions on
  four cases. All 16 off records match status, objective, bound, nodes and
  every parsed LP iteration category; single threads, one node, nonbinding
  3600-second limit. `point_replay.py` rechecks the saved points.
- Two independent whole-code/mathematics reviews, including GPT gpt-6.1-sol,
  approve the exact candidate. Independent UBSan oracles include 210 models /
  53,064 original masks plus four forced refusals, and a separate review's
  121 core / 22 native comparisons. Both reviews explicitly bind the final
  fixture-only cleanup without relabeling unchanged earlier oracle runs.

Prospective affected subset, defined by complete structural admission before
the decision run: `autocorr_bern25-19`, `autocorr_bern25-25`,
`autocorr_bern30-23`, `autocorr_bern35-18`, `autocorr_bern35-26`,
`sporttournament08`. A full native source census of all 1,609 headers selects
26 possible files, parses all 26 with no reader errors and admits these six
before dense DP. Runtime source/point/stop guards may still cause fallback;
the declaration is not filtered by successful outcomes.

Evidence is under
`/home/sgusev/work/minlp-campaign/reflection-rescue/scip/` (`manifest.json`,
`REPORT.md`, reviews, commands, logs, point replay and census).
Local checks support no timing claim. The protocol full/60-second decision
run and performance decision are pending with the campaign coordinator.
This is a prepared PR description; no PR or publication action has occurred.

