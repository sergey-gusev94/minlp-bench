# Independent whole-feature review: SCIP concave cardinality

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Candidate: `dda08aca5abdcdc59a718176babdf4b84dbf26ed`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Verdict: **APPROVE for the protocol decision run**. No unresolved blocker.
I authored neither implementation nor mathematical derivation. This is a
whole proof/code review, not approval inferred from test counts.

## Whole mathematical proof

The normalized objective is `F=C+a'x-(u'x)^2/D`, with `D>0`, over the
complete Boolean count interval `L<=sum x<=U`. For every real r,
`-r^2/D=min_lambda(D*lambda^2/4-lambda*r)`, with equality at `2*r/D`.
The finite Boolean minimum commutes with the parameter minimum. At any
fixed parameter and fixed allowed count, the inner objective selects the
smallest affine scores `a_i-lambda*u_i`.

Completeness includes optimal parameters exactly at ties. If `x*` is any
global optimizer, its selected set minimizes the linear scores at its own
count and parameter `2*u'x*/D`; otherwise a cheaper linear choice would
give a strictly cheaper original objective after minimizing the parameter.
Every tied minimizing choice at that parameter satisfies `F(y)<=F(x*)`,
hence equality by global optimality. Either adjacent interval provides an
optimal candidate at that count. Persistent identical lines can retain a
stable internal order because both their unary cost and resource weight
coincide. Signed, repeated and zero weights, count zero/n and nonunique
optima are covered. The theorem proves an attaining point, not uniqueness.

The initial order ascending `(u,a,index)` is the negative-unbounded interval.
All unequal-slope crossings `(a_i-a_j)/(u_i-u_j)` are sorted by exact
cross-products, including ties. Crossing graph components are exact tied
score blocks; the implementation verifies heights and contiguity. Sorting
each block by descending u gives the order to the event's right. All
simultaneous components change before candidates are compared. Persistent
identical lines sharing a crossing with another slope are connected into
the same block.

Reordering a block leaves the unary/resource prefix total unchanged after
its end. Only interior prefixes therefore need reevaluation; all other
candidate values were already considered. All initial allowed prefixes
and all changed allowed prefixes cover every ordering interval. The first
sweep records the best event/count; replay up to that exact event constructs
one witness. The source polynomial is then evaluated independently against
the rank-one numerator. A partial or interrupted sweep supplies no authority.

The optional chord certificate is also complete. Sorting u and scanning
allowed counts gives the actual feasible extrema l,h. Concavity implies
`-r^2>=-(l+h)*r+l*h` on `[l,h]`, with residual `(r-l)*(h-r)>=0`.
The affine expression
`C*D+l*h+sum(a_i*D-(l+h)*u_i)*x_i` is a lower bound on `D*F` and is
minimized by sorted score prefixes. A minimizing witness at l or h attains
that bound. Opposite weight tie orders give the smallest/largest attainable
resource at each count among affine minimizers and therefore find an
endpoint attainer whenever one exists. This includes l=h. Without such a
witness, the complete kinetic fallback remains necessary.

## Exact native recognition and arithmetic

Reviewed every changed file against the frozen baseline: original parser,
cardinality intersection, source factor/recomposition, chord, sweep/replay,
point verification, source/live ownership, native publication, tests, header,
default registration, CMake and legacy Makefile object registration.

Native scope is deliberately narrower than rational Discopt scope. The
source uses integer literals, at most 70 explicit Boolean coordinates and
32 full uniformly unit positive/negative count rows. Exact ceil/floor
intersection gives the allowed integer interval. One free nominally
continuous objective carrier has coefficient one and no implied-integrality
annotation; the nonlinear row is an epigraph for minimization or hypograph
for maximization. Integer native linear coordinate objective costs are added
to the complete normalized objective. The raw row polynomial is retained
separately so this addition does not corrupt source/live comparison.
Original objective offsets remain with SCIP.

Every operand is parsed before applying zero coefficients or exponents.
Unsupported domains, division, fractional/higher powers, foreign variables
and excessive degree decline. Sparse term parsing accepts factored affine
squares and expanded forms; diagonal squares remain distinct during rank
recognition. With Hessian coefficients `H_ii=2*q_ii`, `H_ij=q_ij`, a negative
pivot chooses `u_i=H_pi`, `D=-2*H_pp`. Every exact equality
`H_ij*H_pp=u_i*u_j` is checked, including absent coefficients. It follows
that `q_ii=-u_i^2/D` and `q_ij=-2*u_i*u_j/D`. This proves the entire
quadratic form rather than a fitted or square-folded surrogate.

The bounded signed-128-bit arithmetic is sound. Each source/intermediate
term and accumulated coefficient has magnitude at most `2^40`; hence
`|u_i|,|H_ij|<=2^41` and `D<=2^42`. With n<=70, linear prefix sums are
below `2^47`, slope prefixes below `2^48`, and objective numerators below
`2^97`. Rank products, event/height cross-products and their differences
fit well inside signed 128-bit range. The stored prefix sums and event
numerators/positive denominators also fit int64. Comparators do not use
floating event values. A compiler without native 128-bit support registers
the same default-off parameter and declines.

Parsing/revisits, copies, products, rank tests and kernel work are charged
against 200,000 units, with depth 64, term-vector cap 8192 and stop/time
polls every 64 units. Shared DAGs may be revisited, but their work is
bounded before any publication. The 0.1-second solving-clock allowance
and fixed-size sorting are cooperative limits, not hard wall-time guarantees.
Failure or interruption declines to ordinary SCIP without a partial proof.

## Source authority and publication

All original coordinates must map to direct LOOSE live variables with the
same exact full domain, explicit discrete type, objective coefficient after
sense normalization, and unchanged local/global bounds. Every original row
must be checked/enforced/global/nonmodifiable, with a mapped live counterpart
also active, enabled and nondeleted. Count sides, orientation, complete unit
variable sets and fresh exact nonlinear coefficients must match. Generic
live expression changes cannot retain stale original proof authority.

The callback refuses pricing, Benders, reoptimization/disallowed strong dual
reductions, native cliques, extra active/inactive owners, VLB/VUBs,
implications, original/global/local holes and locally changed domains.
`SCIPgetNFixedVars` includes AGGREGATED/MULTAGGR owners; the complete-model
gate therefore excludes bounded inactive owners even when their defining
rows have been removed. Both original and live coefficient ownership are
required, rather than mere constraint-table membership or a point check.

Unknown NeedsConsFALSE owners and active counting are refused. All admitted
constraint objects belong to the built-in linear/nonlinear handlers; foreign
NeedsConsTRUE handlers own none. Handler names are unique and SCIP exposes
no public setter replacing fundamental feasibility callbacks. Under this
static plugin contract, there is no admitted arbitrary custom checker that
can rewrite the model between the authority audit and fixing. I found no
concrete need to add repeated source recapture solely for that excluded hook.

The original/full-live witness is checked with a carrier value evaluated
by SCIP's ordinary expression machinery. Only the proven optimizing binary
coordinates are fixed. The carrier, objective evaluation and dual bounds
remain ordinary SCIP work; the feature neither stores an incumbent nor
publishes an independently rounded objective bound. Its strong-dual gate
correctly permits retaining one optimum while discarding others. Off by
default, it returns after reading its switch without model inspection.

## Independent checks on the exact final candidate

Independently ran the standard CTest entry:

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-concave-cardinality \
 -R '^unittest-presol-concavecardinality$' --output-on-failure
```

**25 committed cases passed**, covering random exhaustive kernel checks,
simultaneous events, identical/signed/zero slopes, source min/max forms,
native unary costs, count endpoints, source/domain/ownership refusals,
hidden stores, static handlers/counting and bounded DAG work.

Wrote `independent-sol-cases.c` outside the solver tree. It adds **180
complete source-model comparisons** with independently generated original
unary/resource vectors and direct Boolean enumeration: signed/tied/zero
weights, fractional count bounds, minimization/maximization, factored/expanded
quadratics and split native/polynomial unary costs. Both combined chord/sweep
and forced complete sweep are checked against that independent oracle.
Ten full solves check a nonzero `13.5` original objective offset in primal
and dual values. Another public-API case leaves an unchecked/unenforced
original nonlinear row and disabled mapped live row in the tables and
verifies zero feature fixings.

Recompiled the exact final source and these cases against the full
assertion-enabled Debug baseline library with UBSan. All **27 cases passed**,
with no sanitizer or API-stage failure. Evidence:
`independent-sol-cases.c`, `independent-sol-debug.log`. All API return codes
are Criterion assertions. The independently checked rational Python sweep
also passed 420 exhaustive kernel and eight larger full-sort oracle cases;
these support the common theorem, without replacing native integer transport.

Inspected six actual constructed NL activations using the exact native switch:
three chord and three kinetic cases, including n=70, each with correct
objectives `-1`, `+1`, `-1`, `-3`, `-41427`, `-35000483` and zero nodes.
The repeated four-instance baseline/off qualification has identical status,
objective, bound, nodes and printed LP iterations across all four arms under
one-thread/nonbinding-time node limits. The official source census has
135 metadata-eligible models and zero exact matches. Constructed activation
does not establish an official-library speed benefit; local times make no
performance claim.

Worktree clean at the exact candidate. Production SHA-256:
`5507d41aa69011bb09a66c02500ec7dbf7e363c5ec7d068f043c3fda569a3529`.
Documentation SHA-256:
`ed4607900961282509dac0a778f0654557ba215e438e6e2d6e029bc411d17084`.
No production source or remote state was changed by this reviewer. The
protocol's server correctness gate and measured decision remain required.
