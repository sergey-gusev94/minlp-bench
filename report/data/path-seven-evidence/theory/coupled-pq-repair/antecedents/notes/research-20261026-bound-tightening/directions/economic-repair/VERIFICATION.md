# Targeted verification record

2026-10-26. Author finite checks only. ER0--ER7 and all supporting claims
still require two independent full mathematical/issue reviews. No external
research, downloads, installations, solver calls/imports, child agents,
project-wide verification or CI inspection occurred.

Commands actually run from the repository root:

```bash
python3 -B research-20261026-bound-tightening/directions/economic-repair/check_exact.py
python3 -B research-20261026-bound-tightening/directions/economic-repair/check_retained_rank.py --repo-root /home/sgusev/repo/minlp-notes --output research-20261026-bound-tightening/checks/economic-repair-author/recomputed-rank.json
python3 -B research-20261026-bound-tightening/directions/economic-repair/check_retained_rank.py
sha256sum -c research-20261026-bound-tightening/directions/economic-repair/sources.sha256
```

The first command uses only standard-library exact fractions. It passed:

- 1,680 random-but-deterministic column/basis-coordinate/circuit/coloop
  boundary checks, with ranks independently recomputed after deletion;
- every full native fixture's original rows, source and pool limits,
  ordinary capacity RLT, all old four-plane product fibers and cutoff;
- the nonzero middle-q patch, preserved source totals, terminal moments and
  nonzero economics, and exact root/original objective values;
- 121 rational-grid values of the one-dimensional original lower-bound
  expression, supplementing its general algebraic proof;
- six supporting boundary/chosen-joint-set fixtures: no null direction at
  coloop columns, fiber violation despite moment preservation, source-cap
  violation without the margin point condition, mass-only proposal with
  nonneutral quality passing broad quality ranges but failing a tight
  equality, a nonseparable objective-drift identity, and disjoint-donor joint
  target preservation. The script's final six-fixture count groups the
  source-margin and quality checks under their corresponding cases; it is
  not six independent theorem proofs.

The checker is a finite verifier/prototype, not a production sparse engine
or an independent mathematical review. It does not establish the general
complexity bound by fitting runtimes or test outputs.

An earlier prototype invocation with `--write` first generated
`retained-rank.json` in the assigned direction. The final CLI replaces that
mutation flag with an explicit `--output` path, so frozen reviewers can write
only review-owned scratch. Its explicit-output command recomputes the same
record in `checks/economic-repair-author/recomputed-rank.json`. It parsed exactly five local PQ models with the already retained
exact decoder, verified each local path rectangle, formed actual
terminal-coefficient signatures, replayed their basis coordinates and
rank-after-deletion coloop tests, and recorded all maps/hashes. Output:

```text
pooling_sppa0pq.osil noncoloops=0/62 pool_ranks=7,8,7,6,4,9,3,4,9,5
pooling_sppa5pq.osil noncoloops=0/110 pool_ranks=12,13,10,10,10,14,8,10,9,14
pooling_sppb0pq.osil noncoloops=0/174 pool_ranks=6,10,14,14,11,10,10,8,13,14,11,6,8,11,8,11,9
pooling_sppc0pq.osil noncoloops=0/362 pool_ranks=12,12,14,10,8,12,13,14,10,8,9,8,12,13,12,18,9,7,13,15,13,17,18,13,14,13,10,12,11,12
pooling_adhya2pq.osil noncoloops=0/5 pool_ranks=2,3
```

The default read-only rank command recomputes all assertions and compares the
canonical JSON bytes to the retained file beside the invoked script.
`--repo-root` explicitly supplies retained inputs and the audited reader, so
a frozen checker works at a different directory depth. Its only external
Python dependency is the exact source-hashed
`audit/native-structure-fit/check_structure.py`; no working-directory mutation
or implicit source search occurs. The local `check_exact.py` is loaded beside
the invoked script and must be frozen with it. No current point, McCormick
fiber, slack or objective pair from those five models is acquired or
checked; zero noncoloops is a structural fact, not measured PASS frequency.
The code suppresses bytecode writes and does not import the old Gurobi-
creating pooling modules. Raw source hashes and source-file evidence are
additional to mathematical proof.

Source inspection used targeted `cat`, `sed -n`, `rg -n`, and depth-bounded
named-directory listings. Initial combined searches included nonexistent
`sections/constrained.tex` and `audit/native-structure-fit/check_projection.py`;
subsequent reads used actual `sections/constraints.tex` and the retained
`path_projection` function. No conclusion was based on missing/truncated
output. Some combined reads exceeded output limits and were replaced by
focused relevant passages. This record does not claim every page of each
source was read or that a keyword nonmatch proves absence.

The final source-hash and assigned-file whitespace checks are recorded in
`checks/economic-repair-author/verification.log`. These are targeted local
checks; no CI outcome is inferred. Source-hash drift after handoff requires
investigation, not silent replacement. The mathematical pair must cover the
complete current package, not just the finite-checker output.
