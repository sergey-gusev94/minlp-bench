# Independent review: SCIP binary aliases

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Candidate: `ada5977a9a83b4dfdf7958ef98eda272444d1eee`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Verdict: **approve for the protocol decision run**. No blocking finding remains.
This exact corrected SHA supersedes the withdrawn `7a9e750b` approval; that
receipt is retained as `review-gpt-6.1-sol-withdrawn-7a9e750b.md`.
I authored neither the implementation nor its derivation. I supplied three
independent regression cases after reviewing the implementation.

## Whole mathematical review

For an affine binary equality `a_s x_s + sum a_i x_i = b`, the remaining
activity lies between `L=sum min(0,a_i)` and `U=sum max(0,a_i)`. A sum attains
either endpoint only when every nonzero term attains its corresponding
endpoint: each term's distance from its own minimum is nonnegative and their
sum must be zero. If the selector targets `b,b-a_s` are exactly `L,U` in
either order and `L<U`, every participating nonzero coordinate equals the
selector or its complement. Coefficient sign and the target order determine
the orientation. Zero coefficients give no identity. The magnitude gate is
only necessary; exact target alignment is essential. These identities hold
at every feasible point, so other restrictions and objectives do not
invalidate them.

For `F=c+sum a_i x_i+sum q_ij x_i x_j` and `s_i=2x_i-1`, expansion gives
`4F=K+sum H_i s_i+sum q_ij s_i s_j`, where `H_i=2a_i+sum_j q_ij`.
Holding other spins fixed, the coefficient of `s_i` is
`H_i+sum_j q_ij s_j`. If `|H_i|>sum_j |q_ij|`, every minimizer has
`s_i=-sign(H_i)`. If `|q_ij|>|H_i|+sum_{k!=j}|q_ik|`, every minimizer has
`s_i=-sign(q_ij)s_j`. A violating assignment has a strictly improving
single-coordinate flip. Equality proves neither strict conclusion.

The flip requires a full binary cube. With one free continuous carrier `w`
and row `p(x)+a*w` at an equality or correctly oriented finite side, the
best carrier for each binary assignment converts the current minimized
objective to `(-c_w/a)*p(x)+sum c_i*x_i`, plus a constant. The implementation
uses the actual transformed objective, so maximization sign conversion and
direct binary costs are included. A finite carrier bound or another
restriction can invalidate the flip and must decline.

Fixing `s_i=t` adds `t*q_ik` to neighboring fields. Substituting
`s_i=t*s_j` adds `t*H_i` to `H_j` and `t*q_ik` to `q_jk`; the selected bond
becomes a constant. These are exact identities. Inductively every original
minimizer obeys every generated proposal. This remains true if SCIP declines
to publish an earlier proposal: later proposals are still properties of all
original minimizers. Aliases use unit equality/complement coefficients,
and SCIP owns aggregation, retained constraints and solution reconstruction.
No independent global bound is published.

## Arithmetic and implementation review

Reviewed every changed file, including CMake and legacy Makefile C++ object
registration, exported C linkage and default plugin registration. The switch
defaults off and its disabled callback returns before model inspection.

Endpoint coefficients, duplicate combination, activities and selector
targets must have singleton intervals before exact comparisons establish
the identity. This avoids tolerance-based constant alignment. For domination,
all extraction, carrier normalization and contraction use enclosing SCIP
intervals. A field uses its lower absolute bound against an upper bound on
incident absolute edges. A bond subtracts the exact chosen upper-bound
summand from an enclosing total and adds an upper field magnitude. Its
upper endpoint remains an upper bound on all other interactions. Thus a
successful strict comparison is valid for the exact binary64 source data.
Signs are selected only after an interval is separated from zero. Lost
correlation can reduce activation but cannot prove a false strict bound.
Multiplication by two for direct objective terms is exact binary scaling;
overflow and interval uncertainty decline.

Original and current expression syntax are both audited before publication.
Every child is visited under zero products and zero powers. Partial-domain
operators, unsupported handlers and excessive degree decline. Binary powers
collapse only within the binary capture; continuous carrier squares and
carrier products decline. The current source, current sides, current bounds
and current objective drive the proof; the original model is only an eager
syntax/domain guard. Consequently a weakened current row is not silently
replaced by its stronger original version.

The native fixing/aggregation equations match the spin conventions exactly.
Strict objective reductions require `SCIPallowStrongDualReds`, which also
disables them during reoptimization in this baseline. Endpoint aliases are
feasibility implications and do not depend on the objective. Active pricing,
active Benders, exact mode, disabled aggregation and stopped entry decline.
All recognition and substitution finish before any proposal is published.
Expression depth, polynomial size, variable count and work caps give bounded
recognition; this is a work cap, not a one-second deadline.

## Findings and resolutions

1. `SCIPvarIsBinary` also admits implied-integral continuous variables. This
   is insufficient authority for identities claimed at every feasible point.
   I requested explicit BINARY/INTEGER types and exact full bounds, plus a
   weak-implied continuous refusal test. Both are present in the final SHA.
2. Both source routes lacked explicit active/enabled/nondeleted row checks.
   I requested those checks and a disabled transformed source regression.
   Both source routes now enforce them and the regression passes.
3. The second reviewer demonstrated a hidden-cube wrong reduction: a legal
   transformed clique can prohibit the simultaneously selected bits while
   leaving one explicit carrier row and full scalar bounds. Objective flips
   must also refuse native cliques, implications, variable bounds and global
   holes. The final objective route checks the global clique count, each
   binary's implications and clique memberships, and every variable's
   global holes and lower/upper variable bounds. Focused clique and carrier
   implication refusal regressions pass. Endpoint identities remain valid
   under such additional restrictions.
4. Per-row work charges were missing from linear-row scans, allowing many
   short rows to bypass the stated work budget. I requested charges before
   inspecting each current/original row. They are now present.

Also inspected the final refusal when SCIP interval rounding control is
unavailable. This makes the arithmetic enclosure assumption explicit.
I reviewed the complete corrective diff from the initial SHA and verified
the worktree clean at the final SHA above.

A subsequent owner-contract review superseded the earlier approval of
`d9dcaac1`. Unknown NeedsConsFALSE handlers can own feasibility restrictions
outside the explicit constraint array, even with proper model locks. The
old dominance route could publish objective fixings violating such a
restriction. Active countsols also requires preserving feasible solutions,
independently of the ordinary strong-dual setting. The corrected SHA admits
only the standard known implicit handlers on the dominance route and
explicitly refuses active counting. The standard integral/fixed-variable
handlers enforce the already checked scalar domains; components adds no
new feasibility restriction; Benders and exact-solving modes are separately
excluded by existing guards. The inactive countsols checker adds no
restriction. Endpoint identities remain valid under arbitrary additional
feasibility restrictions and correctly retain their separate route.

Reviewed the implicit-owner delta from `d9dcaac1`: only the new implicit-owner
gate and its two focused public-API regressions change behavior. The hidden
handler test installs and removes proper model locks, establishes that the
full native point check rejects `(0,0)`, and solves the corrected model to
the exact expected optimum **6** with zero feature reductions. The counting
test explicitly demonstrates that strong dual reductions are otherwise
allowed while the feature declines. Both pass.

A further confirmed counterexample superseded the `7a9e750b` approval. A
legal earlier presolver can multiaggregate an original bounded variable
`z=x0+x1`, `z in [0,1]`, then delete the redundant defining row. The active
variables and one explicit carrier row appear to form a cube, with empty
clique/VLB/VUB stores, but the standard fixedvar handler retains the bound
`x0+x1<=1`. The old dominance route fixed both bits to one, excluding the
true optimum `-6`. Thus knowing the active problem alone was insufficient.
The original failing source/log are `review-bounded-extra.c` and
`review-bounded-extra.log`.

Reviewed the complete production correction from `7a9e750b` to `f70526f0`,
and the test-only final delta to the exact SHA above. The dominance route
now refuses any nonzero `SCIPgetNFixedVars`. I independently checked that
this API includes AGGREGATED, MULTAGGR and NEGATED owners as well as constant
FIXED variables (`prob.c`'s variable-status transition inserts all of them).
It also audits original holes, global/local holes, local/global bound
agreement, all-variable implication/clique/VLB/VUB stores, and requires a
genuinely continuous carrier with no implied-integrality type. Getter
preconditions are valid on the active continuous carrier; empty stores
return zero. The original-variable scan is dimension- and work-bounded.
Endpoint feasibility identities correctly retain their separate route.

The committed earlier-presolver regression now refuses the bounded inactive
owner and solves to `-6` with zero feature reductions. Its equivalent dyadic
scaling `z=.25*x0+.25*x1`, `z in [0,.25]`, avoids an unrelated baseline Debug
fixedvar large-violation assertion while preserving exactly `x0+x1<=1`.
The implied-integral carrier regression also declines and solves correctly.
I additionally reran the original unscaled admission probe against the final
library: it confirms MULTAGGR status, four active variables, one explicit
row, zero cliques/VLB/VUBs, and **zero alias reductions**. Output is preserved
in `review-bounded-extra-fixed.log`. This probe checks admission; the
committed scaled case supplies the complete-solve check.

## Validation

Independently reran the original 17-case target, then the final **28-case**
target after all corrections:

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases \
  -R '^unittest-presol-binaryaliases$' --output-on-failure
```

All passed. I supplied three independent cases checking 64 exhaustive
three-bit models with signed and
scaled carriers, minimization/maximization, equality/one-sided rows, dyadic
coefficients, direct binary objective costs, nonzero row sides and original
objective offsets; weakened live endpoint rows; and two-sided carrier
refusal. The author incorporated those cases into the final committed suite.

I also compiled and ran `independent-review-cases.c` outside the candidate
tree against the exact final library. It includes the 28 committed cases
plus 64 additional exhaustive three-bit models with non-dyadic coefficients
and carrier normalization `(+/-0.1)/(+/-3)`, exercising enclosing arithmetic
when the result is not a singleton binary64 value. All **29 Criterion cases
passed**, covering **176 exhaustive quadratic models** in total. Final output
is archived as `independent-review-cases.log`. All test API calls use
`scip_test.h` return-code assertions and the calls use legal API stages.

Inspected the author's local commands, activation and deterministic off-check
records. Four off-check instances repeat each build twice with identical
status, objective, bound, nodes and LP iterations. Three real quadratic
targets activate, and two complete Chimera solves reproduce reference
objective 24.3 with long native aggregation chains. These establish local
activation and correctness evidence, with no timing claim.

The server correctness gate, full-set side effects and performance decision
remain required by PROTOCOL.md after review approval.
