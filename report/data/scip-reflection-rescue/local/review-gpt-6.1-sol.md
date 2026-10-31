# Independent SCIP code and mathematics review

Reviewed candidate: `881467871d671a92c080dd09b3836329cf4a0a43`.
Independent oracle/UBSan production revision: `4b778bf61fdbf0774eebdb59f5e3a78815767229`.
Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Initial review candidate: `4bc756631bd9d3b90ecb4a63548d749ad5aed43c`.
Reviewer: the independent reviewer assigned to the GPT gpt-6.1-sol slot.

Code-review verdict: approve the corrected frozen candidate. I found no
unresolved correctness or resource-contract defect. This is code-review
approval only, and authorizes no server run, publication, PR, merge or default
change. The initial revision is not the approved revision.

The final successor changes only the retained-unadded regression fixture's
cleanup. After all refusal assertions finish, it adds the retained redundant
row to SCIP before releasing it, allowing ordinary nonlinear teardown to drop
its events. SCIPaddCons explicitly supports the PRESOLVED stage. I read this
complete delta and the author's passing debug-fixture log, then independently
reran both canonical CTest targets on the matching final 881467871d build.
All production, kernel and documentation blobs are byte-identical to the
independently tested 4b778bf revision; those oracle/UBSan executions are retained
without claiming they were rerun on a test-only successor.

I read the campaign PROTOCOL.md, supplied global AGENTS instructions, the whole
feature diff against the frozen baseline, all new source and tests, build and
default-plugin registration, doc/reflectionrescue.md and the external theory.md.
I reviewed the whole initial implementation and the complete corrective delta.
I did not modify feature code, copy an older implementation into it, run a
server/full benchmark, or take a publication action.

The exact Fourier derivation is valid. Expanding Boolean monomials into
characters and scaling by 16 gives integer coefficients. The nonzero character
supports define exactly the full reflection stabilizer. Low-pivot elimination
and reverse back-substitution produce its nullspace; all returned vectors are
checked against the original nonzero character equations. Full-rank coordinate
projection gives one zero-pivot representative per orbit. The implementation
enumerates every allowed pivot tuple and constructs the section by exact zero
substitution and order-preserving compression. Its reach is recomputed from
the section. No unknown constrained feasible set is replaced by an orbit
section.

The window recurrence is complete. Each monomial is charged at its largest
coordinate; the retained suffix contains every past coordinate still needed
by a future monomial. Both predecessors and both new-bit values are covered.
The packed traceback reverses exactly those transitions, with a valid fixed
tie rule. The final original-polynomial replay checks the lifted witness.

The strict source absolute mass below 2^30 bounds every zeta partial sum and
every compatible charged past/new transition, so int32 arithmetic is safe.
Those transitions combine disjoint source terms. Walsh arithmetic is bounded
by sixteen times the source mass and fits int64. Source expansion separately
checks additions and products below 2^50 before they occur, with bounded
integer literal admission; the mask shifts stay below bit 37. I checked the
zero-retained/small internal dimensions, traceback shifts, work forecasts,
integer casts and allocation sizes. The dense forecast covers all three cost
vectors and packed traceback, and conservatively reserves an additional byte
per state that the native implementation does not need. It correctly describes
DP payload rather than total process RSS.

Source extraction audits every child before zero factors, cancellation or zero
powers erase it. It refuses unsupported functions and noninteger literals,
uses Boolean idempotence only for verified binary columns, and rejects
nonlinear carrier products. Depth, work, fanout, cache records, proposal work,
DP work, plugin inventory and dense payload have finite caps. Stop checks are
cooperative; one bounded in-flight transform block is not preempted.

For the sole ranged row p(x)+a*z in [L,U], the transformed unit objective
direction d chooses L when d*a is positive, otherwise U. The normalized
polynomial is d*a*(side-p(x)), and z=d*minimum reconstructs the attaining
carrier. Both a and d are exactly +/-1. This establishes a valid carrier bound
for every original assignment. The original range contains the chosen side,
and the attaining carrier must also lie inside its current box. SCIP retains
the objective offset; no offset is silently included in the carrier value.

I checked original-to-live identity, distinct loose variable ownership, full
binary domains, objective coefficients, holes, implications, variable bounds,
fixed/aggregated stores, cliques, pricing/Benders/reoptimization, row flags and
original/current polynomial and side identity. The corrected candidate also
checks every handler's complete and checked arrays: the owner handler contains
exactly the captured live row, while every other handler contains none. This
closes the retained-unadded-owner gap raised by the other reviewer. I inspected
the public getter contracts and implemented a separate legal retained-owner
challenge. Standard rowless/event plugin inventories are bounded; unsupported
custom semantics decline.

SCIPvarIsActive itself requires probindex>=0 in both the function and optimized
macro, and SCIP refuses deleting a direct transformed original counterpart.
Together with distinct mappings and equal counts, this closes current variable
inventory membership without duplicating that native invariant.

Publication follows a complete proof and recapture, then current and original
native point checks, another recapture, incumbent submission, and a final
recapture before the proved carrier bound is tightened. No binary is fixed.
A refusal before submission changes nothing. Cancellation after submission can
leave the checked incumbent, while withholding the bound; the revised document
states that distinction accurately. A default-off callback returns immediately
after reading its switch.

Executed on the final clean SHA:

```
LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib:/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2/lib \
  ctest --test-dir /home/sgusev/work/minlp-campaign/reflection-rescue/scip/build \
  -R '^unittest-presol-reflectionrescue(_core)?$' --output-on-failure
```

Both targets passed. The committed suites cover 18 native model cases and
144 small original-assignment oracle models plus explicit refusal contracts.
The environment prints a libcurl version-information notice from ctest; both
tests execute and pass.

On clean production revision 4b778bf, I independently built and ran the adjacent review-sol-core.cpp and
review-sol-native.cpp with UBSan and -fno-sanitize-recover=all. The latter
compiles the reviewed producer itself and links the final native library.
review-sol-run.py asserts the exact clean source SHA before and after each build
and run, checks a unique corrected-source marker, and the native executable
asserts the loaded library's SCIP git hash. The saved JSON includes commands,
the candidate SHA, and both producer/header SHA256 hashes.

All 121 independent core comparisons passed: 116 full original truth-table
cases across one through three reflection dimensions, with complete stabilizer
enumeration and bijective pivot projections, plus signed arithmetic, work,
memory and interruption refusals. All 22 independent native comparisons
passed: 16 complete publication cases covering every carrier cost sign,
objective sense, row coefficient sign, declared binary/integer coordinates and
a fractional objective offset; six refusal cases cover unchecked rows,
restricted bits, unsupported power, zero-hidden log, log under a zero power,
and a retained unadded transformed nonlinear owner outside the global array.
Every fixture checks native memory is released.

I inspected the author's saved actual-NL activation and repeated off-check
commands/results. They record exact-option activation on the real wider target
with -55288, matching primal/dual values and zero nodes, and matching disabled
status/objective/bound/node/LP-iteration records. Those are author evidence,
not additional independently executed benchmark runs. The structural census is
an admission check with dense work disabled, not an optimization sweep or
gain-based subset selection.

Required wider qualification, the second independent review and the separately
authorized protocol decision remain distinct obligations. These local checks
establish no speed claim and do not authorize release or default activation.
