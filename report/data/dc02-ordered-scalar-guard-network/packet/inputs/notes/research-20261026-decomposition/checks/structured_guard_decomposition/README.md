# Author evidence for structured guarded decomposition

[The source note](../../directions/structured-guard-decomposition.md) remains
candidate mathematics, with zero of two required independent non-author full
reviews at this author handoff. Parent input, the supporting source scouts,
the network derivation and the lattice derivation are all author work.

The mathematical source is frozen at SHA-256
`4b67842015b64223d378135bfb66a0c66f7bab21f85d9ab68660eb89a20cfb4e`.
The main diagnostic is frozen at SHA-256
`98636d648f05aac0fa9905c0bd0349222bf9aacab630891d75c82b815b290e70`.

The candidate's substantive construction is the complete scalar guard and
comparison compiler, including point faces; the network compatibility
compiler into an explicit ideal domain; and the exact original-model
greedy/QP/flow certificate. Partial minimization, convex QP, submodular
minimization and strong oracle-LP dual extraction are established mechanisms.
The note charges their actual bit work and does not claim a new general SFM
or graph-cut algorithm.

The author read repository and literature instructions, the topic README
and status, and the actual predecessor passages listed in
[source-manifest.json](source-manifest.json). Supporting scouts located
classical overlap and inspected relevant primary text; the coordinating
author directly inspected the passages used for the theorem's dependencies.
The manifest preserves initial and final file hashes, inspected scope and
actual drift. It does not claim that every source was read in full or copied.

The main author actually ran:

```sh
python3 research-20261026-decomposition/checks/structured_guard_decomposition/check_exact.py
```

The initial invocation stopped at a fixture tuple syntax error before any
mathematical check ran. The fixture declaration was simplified, and the
same command then passed, exit 0. The successful run wrote
[results.json](results.json), binding the final note and program hashes.
It checked four mixed discrete/continuous fixtures, with exact rational
arithmetic:

- 39 compiled states and 88 selected-label checks on their closures;
- 135 scalar grid/stratum availability and cheapest-cost checks;
- 114 closure-QP queries, of which 71 were feasible;
- 2,419 feasible-state value submodularity inequalities;
- 34 original complete label tuples, independently confirming all four
  compiled global optimal values;
- the exact interior activation optimizer \((3/2,3/2)\), value \(1/4\),
  the point-only optimum \(-3/4\), overlapping affine menus, an empty label,
  and a singular-Hessian equality-constrained core.

The tiny QP reference enumerates active sets and checks rational KKT
conditions. Full label tuples and state pairs are also enumerated only as
finite diagnostics. None is the theorem's polynomial production algorithm.
This check does not implement ellipsoid optimization or the full SFM
certificate producer.

Two supporting authors separately ran and froze reproducible diagnostics:

```sh
python3 research-20261026-decomposition/checks/structured_guard_decomposition/support_network/check_exact.py
python3 research-20261026-decomposition/checks/structured_guard_decomposition/support_lattice/check_exact.py
```

These were their commands, not additional parent reruns. Their full command
records, program bindings and finite evidence limits are in
[support_network/README.md](support_network/README.md) and
[support_lattice/README.md](support_lattice/README.md). Network evidence covers
184 systems, 9,691 threshold checks, 4,360 explicit witnesses, 274,720 lattice
checks and 307,289 Boolean/SCC checks. Lattice evidence covers 76 small-poset
presentations, 9,594 greedy lower bounds, 6,552 coarea/max-greedy checks and
1,090 modular-closure networks. The supporting
[lattice proof](support_lattice/proof.md) is part of the author mathematical
handoff and must receive the integrated theorem's two later reviews. Its
recovery counterexample explains why a modular-closure minimizer must not
be substituted for an actual minimum-QP state.

The final targeted file validation checks note/program/result bindings,
supporting artifact hashes, local links and code fences, cited primary-text
page markers, and final predecessor identities. Its actual result is in
[validation.json](validation.json). This is an artifact check, not another
mathematical review or a universal proof.

No solver implementation, project-wide verification, CI status/log inspection,
network access, prior-source edit, shared-ledger edit, commit or publication
was performed. All owned author artifacts freeze after final handoff.
