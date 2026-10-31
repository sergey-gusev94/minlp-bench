# Binary aliases: structural publication scope

Revised source: `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a`, clean, with
33 passing committed contracts and completed local qualification. Renewed
whole-code/mathematical reviews, including GPT gpt-6.1-sol, are recorded in
separate exact-SHA receipts. The original candidate
`ada5977a9a83b4dfdf7958ef98eda272444d1eee` and run `40574992593` remain USED
initial evidence. The revised candidate is UNMEASURED by a protocol decision
run; no ON recommendation follows from local qualification. The default stays
FALSE and the PR must remain unmerged. This document is external to the shared
campaign report.

## Model and native authority

The plugin publishes binary fixings, equalities and complements through SCIP's
native fixing/aggregation APIs. It publishes no independent objective bound.
SCIP owns the retained native model and reconstruction for the reductions it
actually performs. All recognition finishes before any publication.

The endpoint route uses an active, enabled, nondeleted, checked, enforced,
global, nonmodifiable current linear equality. Its participating variables
must be explicitly binary or integer with global bounds exactly [0,1]. Extra
variables, objectives and polynomial constraints are allowed because this
route proves a property of every feasible point.

The objective route requires one active, enabled, nondeleted, checked,
enforced, global, nonmodifiable current nonlinear row and a free continuous
objective carrier w. All other current coordinates have the full [0,1] binary
cube. Write that row as p(x)+a*w, with a nonzero carrier coefficient a and a
nonzero live objective coefficient c_w. A finite equality, or a correctly
oriented one-sided epigraph/hypograph, lets each binary assignment attain its
best carrier value. Its minimized objective is

    F(x) = (-c_w/a)*p(x) + sum_i c_i*x_i + constant.

The live transformed objective already includes minimization/maximization
conversion. Direct binary objective coefficients are included. The carrier
has infinite bounds in native model semantics and no implied-integrality
annotation. Its native metadata is checked alongside the binaries.

One visible row is insufficient to establish a full cube. The objective route
refuses inactive fixed/aggregated/multiaggregated/negated variable owners,
native cliques, implication records, variable lower/upper bounds,
original/global/local domain holes, local/global box differences, unknown
constraint handlers that can operate without constraint objects, and active
solution counting. These can encode restrictions outside the row array. It
also requires strong-dual permission. The separate endpoint identities do not
need a full cube or strong-dual authority.

Both retained original and current nonlinear syntax must be supported
polynomial syntax. Children are inspected even under a zero coefficient or
power, so unsupported domains cannot disappear through cancellation. Values,
variables, sums/products and supported nonnegative integer powers are admitted;
logs, division and fractional/negative powers decline. Alias syntax has degree
at most three; the objective capture must reduce to a quadratic binary
expansion. Active pricing/Benders, exact-solving mode, unavailable interval
rounding control, disabled aggregation and stopped solves decline where
applicable. The existing limits remain 2049 current variables, 60000 captured
monomials, recursion depth 128 and four million charged operations.

The revision changes only endpoint eligibility and the publication list. It
does not add a new copy/depth restriction. Ordinary plugin and parameter copies
can still enable the feature in auxiliary SCIP instances. Main-model
recognition therefore does not establish global absence of copied work.

## Endpoint theorem and the arity restriction

For distinct participating binary coordinates, consider

    a_s*x_s + sum_(i != s) a_i*x_i = b.

Define L=sum_(i != s) min(0,a_i) and U=sum_(i != s) max(0,a_i). Suppose L<U
and the two selector targets b and b-a_s are precisely L and U in some order.
For target L, each positive-coefficient term must attain zero and each
negative-coefficient term must attain its coefficient. Otherwise its
nonnegative distance from its minimum makes the sum exceed L. Target U forces
the opposite choices by the same argument. Each nonzero non-selector
coordinate therefore equals x_s or 1-x_s. This holds at every feasible point
of the equality and remains true with arbitrary additional constraints.

The necessary gate 2*abs(a_s)=sum_i abs(a_i), including the selector, does not
replace exact constant alignment. Duplicate-variable coefficients are first
combined with enclosing arithmetic. The endpoint proof requires singleton
coefficient/activity intervals and exact target equality; uncertain arithmetic
is a refusal.

The revised endpoint route requires at least three distinct nonzero combined
coefficients. A stored zero coefficient does not count. This leaves a direct
two-variable equality/complement to ordinary native linear aggregation and
limits this specialized rule to a selector forcing at least two other
coordinates together. It is a scope choice, not a claim that native linear
aggregation always occurs at a particular time or that every such early
aggregation has zero value. It neither changes the theorem nor selects model
names, coefficient thresholds or measured winners.

The old recognizer returns after its first eligible row. Its one returned
pair on pooling_ct2 does not prove that no later row has three eligible
participants. The revised source can scan beyond a skipped pair; its actual
output must be checked rather than inferred from the old first-row trace.

## Strict objective identities

An initial minimizer below means a minimizer of the admitted captured
current cube objective at the start of internal analysis. It does not mean
every optimum of the original NL model: earlier native presolve may already
have removed some original optima. The feature must preserve an optimum of
the current native problem. This differs from endpoint identities, which hold
at every feasible point of their admitted current equality.

Write that minimized quadratic as

    F(x)=c+sum_i a_i*x_i+sum_(i<j) q_ij*x_i*x_j.

Let s_i=2*x_i-1 and extend q symmetrically. Then

    4F=K+sum_i H_i*s_i+sum_(i<j) q_ij*s_i*s_j,
    H_i=2*a_i+sum_(j != i) q_ij.

Fixing every spin except i, its nonconstant term is
s_i*(H_i+sum_j q_ij*s_j). Two strict tests follow:

1. If abs(H_i)>sum_j abs(q_ij), the bracket always has the sign of H_i.
   Every minimizer has s_i=-sign(H_i).
2. If abs(q_ij)>abs(H_i)+sum_(k != i,j) abs(q_ik), the bracket always has
   the sign of q_ij*s_j. Every minimizer has s_i=-sign(q_ij)*s_j.

If a spin violates the indicated identity, flipping it decreases 4F by twice
the strictly positive magnitude of its contribution. Thus the conclusions
hold at every minimizer, not merely at one convenient optimum. Equality in a
test proves nothing and is refused.

For a proved fixing s_i=t, substitute by adding t*q_ik to each remaining
field H_k. For a proved bond s_i=t*s_j, add t*H_i to H_j and t*q_ik to q_jk
for k different from i,j. The q_ij term becomes constant. This exact algebra
preserves the minimum and maps every initial minimizer to a minimizer of the reduced
problem. Repeating the tests on that problem yields a chain of identities.

All capture and substitution coefficients are outward SCIP intervals. A
certificate compares a lower absolute bound on the dominating field/bond with
an upper bound on every competitor. Outward addition/subtraction encloses the
competing sum even when the tested edge's exact upper bound is removed from
the total. An accepted interval inequality therefore implies its strict exact
coefficient inequality. Lost correlations can prevent proof but cannot make a
false strict certificate pass.

## Publishing a subsequence of the proof chain

The revised graph analysis, greedy selection, arithmetic, work charges and
internal substitutions stay unchanged. Once an identity has been proved:

- A field fixing is always eligible for publication.
- A bond is appended to the publication list only if the eliminated vertex's
  current stored adjacency has size other than one.
- In either case the complete original internal substitution still executes.

This is a literal stored-adjacency test at the selected step, before erasing
that vertex. The map retains exact-zero and uncertain interval edges, so
stored size is not exact graph degree or a computed 2-core. In particular, the
rule does not claim that a suppressed leaf has exactly zero field. A leaf's
substitution can transfer a nonzero field to its target. No extra zero test,
coefficient threshold, order search or pruning rule is introduced.

Here is the joint proof needed when a suppressed internal identity supports a
later published one. Let R_1,...,R_m be the complete internal chain. Inductively
assume every initial minimizer obeys R_1,...,R_(k-1). Substituting those
identities sends each initial minimizer to a minimizer of the reduced graph:
a better reduced point could be expanded using those same identities to give
a better initial point. The strict test at step k holds for every reduced
minimizer, so each initial minimizer also obeys R_k. The base case is the
single-spin proof above. Thus every initial minimizer satisfies the entire
chain simultaneously, including all suppressed identities.

Let P be the published subsequence. Restricting the current native model by P keeps
every initial minimizer and cannot introduce a point with a lower objective.
It therefore preserves the current optimum. This proof does not require an
omitted identity to be installed in SCIP. Its variable remains a live variable
in the current native model and needs no native reconstruction entry. Each later
published identity is already a statement about initial native variable coordinates.
SCIP reconstructs only identities it actually aggregates. The same argument
continues to hold if SCIP declines an earlier proposed aggregation: later
identities remain necessary for every initial minimizer. No publication is
needed for an internal proof lemma.

## Regression construction: an unpublished lemma enables publication

Use four binary coordinates and minimize

    F = 7*x0 + 3*x1 + 4*x2
        - 8*x0*x1 - 6*x1*x2 + 2*x1*x3 + 2*x2*x3.

The exact spin data are H=(6,-6,4,4), with edges
q01=-8, q12=-6, q13=2 and q23=2. Initially no field dominates. Vertex 0 has
one edge and 8>6, so it proves s0=s1. The revised publication list omits that
leaf bond, but the internal substitution changes H1 from -6 to 0.

Vertex 1 now has two stored edges and 6>0+2 proves s1=s2, which is published.
Before the leaf substitution its test failed (6 is not greater than 6+8+2),
while vertex 2's reverse test tied (6=4+2). Vertex 3's field test also ties
(4=2+2). Thus a version that simply skips the internal leaf step would fail
to derive this output. After substituting s1=s2, the remaining edge q23 is 4
and H2=H3=4; both endpoints' field and bond tests tie, so analysis stops.
Exactly one relation, x1=x2, should be published, without a field fixing.

Here K=18 in 4F. The internal substitutions give
4F=4+4*s2+4*s3+4*s2*s3=4*(1+s2)*(1+s3). Its minimum is zero, attained
by x=(0,0,0,0), (0,0,0,1), or (1,1,1,0). The native complete-model
regression can verify that optimum, one optional aggregation, zero optional
field fixings, and no optional publication of x0=x1. The field at vertex 3
prevents a reverse pendant reduction after the nonleaf bond. The final
committed regression covers this construction; source/test execution belongs
to the implementation author.

## Retained initial evidence and counterfactual limit

Initial run 40574992593 used ada5977, baseline a767087e, full at 60 seconds,
48 workers and the exact default-off feature option. It remains USED. Full
solved count fell 796 to 794; the three clear gains were maxcut-01/maxcut-02
and ising2_5, and the three clear losses were MIS-01/MIS-02 and pooling_ct2.
Two additional crude-oil completion losses were borderline. The MIS candidates
also had worse incumbents and much wider bounds, so the negative result must
not be reduced to minor recognition overhead or discarded from the report.
Five wrong and seven error classes were inherited unchanged. The initial
numerical default was OFF; the revised implementation is not measured by that
run.

The single authorized fixed-six read/transform recognition probe calls actual
ada5977 proof functions without applying identities, presolving or solving.
It returned 1037, 1081 and 263 bonds for the three gain cases. Every selected
stored degree there was at least two. MIS-01/MIS-02 returned 61/37 bonds, each
at stored degree one, all s_i=s_2031, with no new stored target edges. Thus the
publication-only bond filter would leave that exact captured greedy proof
chain and its arithmetic unchanged, retain all those gain-case proposals,
and suppress all those MIS bond outputs. These are recognition
counterfactuals at those captured states, not native publication traces,
revised activation, speed observations or a guarantee about later/copy states.
The probe did not record selected field values, so no constant-only claim is
made about the MIS leaves.

For pooling_ct2, the first returned endpoint identity came from the literal
row lc386: b355+b361=1. The arity rule excludes that pair. The old trace
alone did not exclude later eligible rows; the final one-node scope control
now records zero feature reductions on this source. That is a bounded native
observation, not a proof of inactivity in all later/copy states. The gains and
losses motivated one compact
scope revision; they do not prove a timing cause. The code still performs
pendant analysis internally, so it does not claim removal of that recognition
cost. It deliberately gives up native pendant reductions that may help other
models. Copied-instance work and other whole-solve interactions remain
possible.

## Final local qualification and decision status

The final source is `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a`. Source and test
SHA256 are respectively
`1c46c9b7cbe20a0df40a9d09f171bb240fe7224b6353f69af68c7ea64ea7056d` and
`974665672578d29b076153a12199dd56b30ddd7fd79c7c8fd93b22a577bc28a6`.
All 33 committed contracts pass. They include the retained mathematical,
source/owner/adversarial checks, effective endpoint arity, an unpublished leaf
enabling a later nonleaf bond, and an unpublished leaf enabling later field
fixings. Independent review additionally records six changed contracts passing
against the full assertion-enabled Debug library, and 128 five-bit models:
4096 assignments, 144 minimizers of the captured current objectives and 133
published proposals, all valid. The complete renewed reviews and their exact
bindings are separate receipts; the theory author is not an independent
reviewer of this feature.

`qualification-summary.json` and `local-results.json` bind the final local
checks. With the exact option `presolving/binaryaliases/enabled=TRUE`, native
statistics record 1037, 1081, 263, 1007 and 1042 aggregations respectively on
maxcut-01, maxcut-02, ising2_5, Chimera Ising-01 and Chimera Ising-02, all with
zero feature fixings. These one-node maximization runs have valid-direction
partial bounds; they are activation/qualification evidence, not completed
speed or recovery results. The three one-node scope controls MIS-01, MIS-02
and pooling_ct2 each record zero feature fixings and aggregations.

The deterministic OFF check covers nvs04, gear, autocorr_bern20-03 and nvs09,
with two baseline and two feature-OFF solves per case: all 16 records agree
exactly in status, objective, bound, nodes and all printed LP calls,
iterations and zero-iteration-call columns. Both thread settings are one,
the node limit is one, and the 1000-second time limit does not bind. The
single-thread OPENBLAS/OMP/MKL/BLIS environment is retained in the evidence.
No local timing claim is made. These completed checks qualify the revised
source locally; initial ada approvals and runs remain historical evidence.

The 57-name original structural declaration remains the conservative cohort,
including newly skipped cases; no outcome-driven cohort removal is made. The
revised scope and frozen affected list must be recorded before the authorized
decision measurement. No revised server run, ON decision, new baseline,
integration or merge is claimed. Any subsequent protocol run must be reported
alongside the USED initial run, retaining every clear/borderline loss and
quality change.
