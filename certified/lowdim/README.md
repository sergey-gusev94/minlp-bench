The shared proof engine uses binary64 intervals with outward endpoint operations
and header-only Boost rational arithmetic. It assumes IEEE binary64 arithmetic,
round-to-nearest, correctly rounded square root and gradual underflow; it refuses
if the runtime floating-point mode does not meet that contract. Exp and log use
proved series enclosures and do not rely on libm transcendental accuracy.

`ld_minimize` certifies a complete box cover in at most three free coordinates.
Its lower bound concerns the exact real interpretation of the supplied tape.
A native adapter must pay a proved acceptance allowance before publishing a
partial bound. The SCIP adapter instead uses the protocol's exact-optimum
exception, with a stored rational witness, native original-model check, exact
objective transport, incumbent guard and native closure check.

The source elimination producer handles acyclic constant-pivot equalities.
It checks operator domains over the reduced box and decoded bounds at candidate
points. Its reconstructed binary64 point is approximate: it is not an assertion
that an equality-constrained rational witness exists. Ranged definitions refuse.
The phase producer combines independent block bounds and subtracts signed
linking-row allowances. Its caller must prove the supplied acceptance envelope;
a missing envelope refuses. The first native adapters publish neither producer's
partial bounds without those additional proofs. KAN and variable pivots are deferred.

One source is compiled into both solvers. SCIP takes its directory through
`-DLOWDIM_SOURCE=/path/to/minlp-bench/certified/lowdim`; the discopt build recipe
compiles it into the wheel. The benchmark build recipe hashes these source files
and both dependency locks when discopt uses SCIP's Boost headers.

Run the arithmetic and producer checks with:

```
LOWDIM_TEST_BUILD=~/agent-work/minlp/low-dimension-engine-lead-sol/native \
  certified/lowdim/tests/check.sh
```

The initial probe uses a 0.045 s deadline including adapter capture, reserving
0.005 s for return and cleanup. Admitted searches use at most min(4 s, T/15),
320 million primitive units, 65536 frontier cells, and bounded exact work.
Generic boxes receive the initial probe only; exp/sqrt-capable boxes may
unlock the longer action tranche. A partial cover remains private when the native publication contract is absent.

The packed scalar-DAG entry point charges normalization to the same probe. It
balances long sums before certification and preserves the exact-real expression.
Capture time is included in the action ceiling. SCIP reserves 0.005 seconds
for witness publication and closure. Discopt reserves 0.5 seconds
for native verification and publication. The phase producer uses only the
initial min(1 s, T/60) tranche until its native progress premise is established.

Native host capture separately caps 500000 logical work units for visits,
incidences and reserved allocations; SCIP includes bit-sensitive carrier work.
The shared backend probe caps 200000 primitive units within the same wall
ceiling. Discopt refuses hybrid builder arenas and deterministic mode; a
bounded scalar preflight precedes Rust conversion.

Discopt also caps expanded capture at 8192 scalar nodes and 16384 references,
reserves conversion and tape allocations before native calls, and checks a
0.03 s capture deadline within the shared probe. Resource refusal is allowed
even on a mathematically eligible box.
