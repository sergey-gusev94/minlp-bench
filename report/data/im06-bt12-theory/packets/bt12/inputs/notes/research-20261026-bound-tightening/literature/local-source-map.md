# Local source map for cost-effective OBBT

Date: 2026-10-26. Scope: repository sources only. No browsing, retrieval,
installation, solver integration, or project-wide verification was performed.
This file is a research handoff, not publication-priority clearance.

The strongest useful comparisons are Gleixner et al. on filtering versus
future dual information, Neumaier–Shcherbina on inexact certificates,
Bemporad–Filippi on certified approximate parametric optimization, and
Shin–Anitescu–Zavala on structural sensitivity. Several attractive proposals
are already developed in the adaptive-OBBT manuscript. The source reading
also identifies a concrete unsafe approximation formula in one retained
safe-screening paper; an exact counterexample and a replacement are below.

## Result status

| Item | Status | Research consequence |
|---|---|---|
| Primal filtering, aggregate filtering, warm-start ordering, reusable Lagrangian variable bounds (LVBs) | Established primary-source results, reread here | These mechanisms and their combination are not new candidates. |
| Protected boxes, expiry cutoffs, pooled cutoff frontiers, uniform residual tails, feasible repair, baseline scheduling | Already developed locally | Use as tools, not proposed contributions. |
| Residual-corrected old duals after McCormick rebuilding, including repeated reuse in a square example | Already in the current paper, beyond the initial October 3 note | A particularly easy duplication trap. |
| Atamtürk–Gómez approximate-residual formula | Counterexample and safe replacement proved below; not independently reviewed | Do not import its stated tolerance correction into an inexact OBBT certificate. This is a source correction, not a new general screening principle. |
| Sparse graph alone implies decaying support sensitivity | False; elementary exact counterexample below | A structural sensitivity project needs quantitative conditioning, not just sparsity. |
| Cost-aware choice among dual certificates; useful sensitivity without a full basis cover | Unresolved research directions | Concrete targets remain after accounting for their closest antecedents. |
| Specialized scheduling and learning references lacking retained full text | Access limitation in this pass | Earlier source-ledger reading is historical evidence, not a newly inspected primary artifact. |

## What was read and how to use the locators

Started with `literature/index.md`,
`paper-adaptive-obbt/evidence/literature-audit.md`, and
`research-20261003-adaptive-obbt/literature/source-ledger.md`. Read the
October 3 closeout and theory notes and the relevant September 22 theory;
then inspected the primary sections listed below. “Read” means those
sections, not a claim to have checked every proof and computational appendix
of the paper. PDF pages are one-based pages of the retained `original.pdf`;
printed pages are specified separately. The `<!-- page N -->` markers in
`fulltext.md` identify the same PDF pages. Extracted Markdown sometimes
omits displayed mathematics; PDF text extraction was used for the critical
screening formula and monomial-error formulas.

### OBBT, filtering, and dual reuse

**S1. Gleixner, Berthold, Müller, Weltge (2017), Three Enhancements for
Optimization-Based Bound Tightening.**
[Full text](../../literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md),
[retained PDF](../../literature/papers/gleixner2017-three-enhancements-for-optimization-based/original.pdf).
Use manuscript pagination, which differs from the published JOGO pagination.

- §1.3, manuscript pp. 3–4 / PDF pp. 5–6: cutoff OBBT, root/tree use,
  repeated rebuilding, and prior selective policies.
- §2.1, Theorem 1 and Remark 2, manuscript pp. 4–5 / PDF pp. 6–7:
  aggregation of dual rows gives an LVB. Optimality supplies tightness;
  validity comes from the multiplier signs and valid rows. Dual degeneracy
  can produce useful LVBs even when no present bound tightens.
- §§2.2–2.3, manuscript pp. 6–8 / PDF pp. 8–10: propagation after domain
  or incumbent changes; an LVB dependency graph; strongly connected
  components, topological ordering, and event-driven candidate propagation.
  Acyclicity already gives one-pass closure for these fixed LVBs.
- §3.2, Algorithm 1 and Remarks 4–5, manuscript pp. 9–10 / PDF pp. 11–12:
  any cutoff-feasible primal point bounds the possible improvement in a
  frozen direction. Aggregate objectives generate points covering several
  bounds. Remark 5 explicitly discusses the conflict between filtering and
  learning nontrivial dual information and uses basis status to handle it.
- §3.3, Algorithm 2, manuscript pp. 10–11 / PDF pp. 12–13: greedy ordering
  for warm starts. §4.3.1 and Remark 7 explain why LP counts, pivots, and
  elapsed OBBT work differ.

**Consequence:** dependency-based propagation, “zero tightening can still be
valuable,” and basic dual-aware filtering are explicit prior art. A new
dual-selection result must improve on Remark 5, not merely repeat it.

**S2. Gleixner–Weltge (2013), Learning and Propagating Lagrangian Variable
Bounds for Mixed-Integer Nonlinear Programming.**
[Full text](../../literature/papers/gleixner2013-learning-and-propagating-lagrangian-variable/fulltext.md),
[PDF](../../literature/papers/gleixner2013-learning-and-propagating-lagrangian-variable/original.pdf).
§2, Lemma 1 and Remarks 1–2, manuscript pp. 3–4 / PDF pp. 5–6.
This earlier source already derives domain/cutoff-dependent bounds from
dual information and proposes root learning followed by local/global
propagation. It also supplies a no-immediate-tightening example. Do not
date dual reuse only to 2017 or identify it as an October 2026 contribution.

**S3. Belotti et al. (2009), Branching and Bounds Tightening Techniques for
Non-Convex MINLP.**
[Full text](../../literature/papers/belotti2009-branching-and-bounds-tightening-techniques/fulltext.md),
[PDF](../../literature/papers/belotti2009-branching-and-bounds-tightening-techniques/original.pdf).
§4.1, manuscript p. 9 / PDF p. 10, gives root/depth-limited OBBT and
probabilistic use deeper in Couenne. This is a direct older comparator
for claims about selective application in the tree.

**S4. Puranik–Sahinidis (2017), Domain reduction techniques for global NLP
and MINLP optimization.**
[Full text](../../literature/papers/puranik2017-domain-reduction-techniques-for-global/fulltext.md),
[PDF](../../literature/papers/puranik2017-domain-reduction-techniques-for-global/original.pdf).
§7, PDF p. 15, is useful secondary synthesis: adaptive propagation,
learned aggressive probing, depth-dependent application, LVB reuse, and
partial expression-graph propagation all predate this project. It is a
discovery map, not the primary proof source for each cited method.

### Inexact certificates and safe screening

**S5. Neumaier–Shcherbina (2004), Safe bounds in linear and mixed-integer
linear programming.**
[Full text](../../literature/papers/neumaier2004-safe-bounds-in-linear-and/fulltext.md),
[PDF](../../literature/papers/neumaier2004-safe-bounds-in-linear-and/original.pdf).
§3, printed pp. 286–289 / PDF pp. 4–7, equations (3)–(11): approximate
dual multipliers can give rigorous objective bounds after a residual
correction using verified variable bounds and outward arithmetic. The text
also distinguishes verifying a primal point from bounding with a dual
residual and warns about unverified presolve transformations.

For maximization over `Az <= b`, a supplied `lambda >= 0` gives

```
d^T z <= lambda^T b + sup_{l <= z <= u}(d-A^T lambda)^T z.
```

This is weak duality plus box support, not a new inexact-OBBT theorem.
Computing the residual costs a sparse matrix-vector product. Missing or
very large bounds can destroy its usefulness. Certifying only the reduced
LP is insufficient if the reduction itself was not certified.

**S6. Atamtürk–Gómez (2020), Safe Screening Rules for l0-Regression from
Perspective Relaxations.**
[Full text](../../literature/papers/atamturk2020-safe-screening-rules-for-l0/fulltext.md),
[PDF](../../literature/papers/atamturk2020-safe-screening-rules-for-l0/original.pdf).
§3, Propositions 1–2 and Remark 1, PDF p. 3; §3.1, PDF pp. 3–4;
§3.2, PDF pp. 4–5. The source fixes binary support indicators using the
perspective-relaxation value, residual correlations, and an incumbent.
Its exact-proposition mechanism is a lower bound on a forbidden status,
not the primal-witness screening used to skip a continuous OBBT LP.

The linear additional screening pass presumes the correlations and bounds
are supplied; forming `A^T epsilon` generally costs `O(nnz(A))` arithmetic
operations. Optimal relaxation solutions and incumbents are considered
already available in its branch-and-bound setting. They are not universally
free inputs. Remark 1's inexact extension requires the correction below.

**S7. Hoffman (1952), On Approximate Solutions of Systems of Linear
Inequalities.**
[Full text](../../literature/papers/hoffman1952-on-approximate-solutions-of-systems/fulltext.md),
[PDF](../../literature/papers/hoffman1952-on-approximate-solutions-of-systems/original.pdf).
Main theorem, §2, printed p. 263 / PDF p. 1; estimates in §3, printed
p. 264 / PDF p. 2. For a consistent fixed linear system, residual controls
distance to feasibility with a system-dependent constant. The source
explicitly says its general constant estimates require substantial
computation. Existence of a constant does not provide a cheap useful one,
and it does not automatically keep a repair inside a changing OBBT box.

### Parametric optimization and sensitivity

**S8. Bemporad–Filippi (2006), An Algorithm for Approximate Multiparametric
Convex Programming.**
[Full text](../../literature/papers/bemporad2006-an-algorithm-for-approximate-multiparametric/fulltext.md),
[PDF](../../literature/papers/bemporad2006-an-algorithm-for-approximate-multiparametric/original.pdf).
§2 / PDF pp. 3–4 assumes joint convexity in decision and parameter
variables and affine equalities. §3, Proposition 3.1 / printed pp. 92–93,
PDF pp. 6–7, proves feasibility and value upper bounds by interpolation
of solutions at simplex vertices. Proposition 3.2 / printed pp. 93–94,
PDF pp. 7–8, obtains value subgradients from KKT data. These are strong
antecedents for “interpolate cached primal/dual solutions to certify an
unsolved parameter.” Rebuilt McCormick rows involve parameter-variable
products and parameter products; the required joint convexity is not
automatic. No complexity claim from this source is imported here.

**S9. Murty (1980), Computational complexity of parametric linear
programming.**
[Full text](../../literature/papers/murty1980-computational-complexity-of-parametric-linear/fulltext.md),
[PDF](../../literature/papers/murty1980-computational-complexity-of-parametric-linear/original.pdf).
§5 theorem, printed pp. 215–218 / PDF pp. 3–6, and Corollaries 1–2,
printed p. 218 / PDF p. 6. A family with `n` constraints and `2n` variables
has `2^n` distinct value intervals. The final paragraph extends the
phenomenon to a bounded parameter interval by scaling. This is an
output-size obstruction to complete parametric enumeration, not proof
that querying one new parameter is exponentially hard. Exact region-cover
construction must be charged separately from checking a supplied region.

**S10. Katz–Pistikopoulos (2020), A partial multiparametric optimization
strategy to improve the computational performance of model predictive
control.**
[Full text](../../literature/papers/katz2020-a-partial-multiparametric-optimization-strategy/fulltext.md),
[PDF](../../literature/papers/katz2020-a-partial-multiparametric-optimization-strategy/original.pdf).
§§3.1–3.2 / PDF p. 3 and §§4.1–4.2 / PDF pp. 4–5: partial critical-region
storage, sample-based discovery, and initialization of active-set traversal
from a cached representative. A partial cache need not cover the parameter
domain; it supplies hot starts rather than an all-future sensitivity proof.
Cache construction, representative selection, and lookup have costs.

**S11. Arnström–Axehill (2024), A High-Performant Multi-Parametric Quadratic
Programming Solver.**
[Full text](../../literature/papers/arnstrom2024-a-high-performant-multi-parametric/fulltext.md),
[PDF](../../literature/papers/arnstrom2024-a-high-performant-multi-parametric/original.pdf).
§II and §III, especially Theorem 1, Remark 5, Algorithm 1 and Corollary 1,
PDF pp. 2–4: active-set exploration via combinatorial connectedness,
including degenerate situations. Remark 5 explicitly requires
lower-dimensional regions for connectedness. This blocks an argument that
checking only full-dimensional cells automatically covers relevant switches.
Its strictly convex QP setting is not a theorem about all OBBT LP families.

**S12. Shin–Anitescu–Zavala (2022), Exponential Decay of Sensitivity in
Graph-Structured Nonlinear Programs.**
[Full text](../../literature/papers/shin2022-exponential-decay-of-sensitivity-in/fulltext.md),
[PDF](../../literature/papers/shin2022-exponential-decay-of-sensitivity-in/original.pdf).
The retained preprint numbers results differently from another version
mentioned in the local tree audit: use Theorem **4.5**, not “Theorem 13,”
for this artifact. Theorem 3.6 / PDF pp. 6–8 treats graph-banded inverse
blocks. Assumptions 4.1–4.2 / PDF p. 8 require smoothness, SSOSC and LICQ;
Theorem 4.5 / PDF pp. 12–13 yields local nodewise decay. §5.1,
Assumptions 5.1–5.3 and Lemmas 5.4–5.6 / PDF pp. 14–16 expose the
uniform conditioning premises.

This is the most relevant primary source for obtaining structured
sensitivity without enumerating every active set. It does not itself
construct a verified OBBT-invariant neighborhood, a cheap conditioning
certificate, or a strict contraction matrix for an LP support map. Linear
objectives have zero Hessian; SSOSC must actually be checked and is not
available merely by invoking NLP sensitivity. Regularization would require
a quantified support bias and control of deteriorating constants.

### Relaxation error, iteration limits, and later computational studies

**S13. Adams–Gupte–Xu (2018), Error bounds for monomial convexification in
polynomial optimization.**
[Full text](../../literature/papers/adams2018-error-bounds-for-monomial-convexification/fulltext.md),
[PDF](../../literature/papers/adams2018-error-bounds-for-monomial-convexification/original.pdf).
§1.1, Theorems 1.1–1.4 and Corollaries 1.1–1.3 / retained PDF pp. 4–6;
§2, Observations 2.1–2.2 / PDF pp. 6–7. The source already converts
monomial envelope errors to coefficient-weighted polynomial objective-gap
bounds. It distinguishes general monomials on subsets of `[0,1]^n`,
constant-ratio boxes, and symmetric boxes. Scaling is allowed; translating
a monomial generally changes the polynomial basis and coefficients.
Thus coefficient-weighted error scores are an established starting point.
Their reduction need not equal the improvement of a coupled LP optimum.

**S14. Scott–Stuber–Barton (2011), Generalized McCormick relaxations.**
[Full text](../../literature/papers/scott2011-generalized-mccormick-relaxations/fulltext.md),
[PDF](../../literature/papers/scott2011-generalized-mccormick-relaxations/original.pdf).
§3.3, Definition 11, Lemmas 4–5, Theorem 4 / printed pp. 577–580,
PDF pp. 9–12: partition monotonicity for the stated standard construction.
Definition 9 Step 6 clips factor relaxations to interval bounds; this
premise is already emphasized in the local audit and September theory.
Monotonicity cannot be silently transferred to a different unclipped,
cut-strengthened, or solver-generated family.

**S15. Caprara–Locatelli (2010), Global optimization problems and domain
reduction strategies.**
[Full text](../../literature/papers/caprara2010-global-optimization-problems-and-domain/fulltext.md),
[PDF](../../literature/papers/caprara2010-global-optimization-problems-and-domain/original.pdf).
§§4–5, Assumptions 2–4 and Theorem 1 / printed pp. 130–131, PDF pp. 8–9:
conditional equivalence of iterated standard reduction and nonlinear
removal. §7, Assumption 6 and Proposition 1 / printed pp. 134–136,
PDF pp. 12–14: cyclic monotone reductions and order-independent limits.
The equivalence has explicit continuity and estimator-gap hypotheses;
it is not a universal finite-convergence claim for arbitrary relaxations.

**S16. Caprara–Locatelli–Monaci (2016), Theoretical and computational
results about optimality-based domain reductions.**
[Full text](../../literature/papers/caprara2016-theoretical-and-computational-results-about/fulltext.md),
[PDF](../../literature/papers/caprara2016-theoretical-and-computational-results-about/original.pdf).
§2 / printed pp. 515–517, PDF pp. 3–5: nested repeated reduction.
§3, Assumption 1, Lemmas 1–2, Theorem 1 / printed pp. 518–521,
PDF pp. 6–9: a Lipschitz objective depending on only two variables,
separately concave and monotone, where the appropriate repeated reduction reaches the
sublevel hull or improves the incumbent. §3.1 / printed pp. 522–523,
PDF pp. 10–11: failures after enlarging the class. Stalling is old;
a new obstruction needs additional structure or a different conclusion.

**S17. Gómez-Casares et al., Impact of domain reduction techniques in
polynomial optimization: A computational study, retained version in the
`casares2024` package.**
[Full text](../../literature/papers/casares2024-impact-of-domain-reduction-techniques/fulltext.md),
[PDF](../../literature/papers/casares2024-impact-of-domain-reduction-techniques/original.pdf).
§3.2 / PDF pp. 7–9 compares propagation of OBBT-derived and node-derived
dual rows, including cutoff updates. It explains why extending propagation
at every node can cost more than it saves. §4.1 / PDF pp. 11–12 describes
instance-level configuration selection and out-of-bag evaluation. The
legacy directory year is not the date of every version discussed by the
October audit. Dynamic per-direction certified selection is a different
question, but merely learning a configuration is established.

**S18. González-Díaz et al. (2025), Bound tightening in lifted
formulations: (sub)solver-dependent impact on performance in RLT-based
algorithms.**
[Full text](../../literature/papers/diaz2025-bound-tightening-in-lifted-formulations/fulltext.md),
[PDF](../../literature/papers/diaz2025-bound-tightening-in-lifted-formulations/original.pdf).
§§2.2–2.3 / PDF pp. 5–7 and Theorem 1 / PDF p. 7 state redundancy
of explicit lifted monomial bounds for the specified complete bound-factor
RLT relaxation with nonnegative original bounds. §5.2 / PDF pp. 18–19
investigates node counts and LP effort. This is especially pertinent when
proposing extra bounds on lifted variables: their mathematical redundancy
and their computational effects are different issues. The full long proof
of Theorem 1 was not audited here.

**S19. Jalilian–Kocuk, Improved Rank-One-Based Relaxations and Bound
Tightening Techniques for the Pooling Problem, package publication year
2026.**
[Full text](../../literature/papers/jalilian2026-improved-rank-one-based-relaxations/fulltext.md),
[PDF](../../literature/papers/jalilian2026-improved-rank-one-based-relaxations/original.pdf).
§4.3.1 / retained manuscript pp. 20–21 minimizes/maximizes arc flows and
source/pool/terminal flow sums with an objective-value interval.
§4.3.2 and Algorithm 1 / pp. 21–23 replace expensive OBBT on large
time-indexed mining models by structural supply/demand bounds. Aggregate
directions and the principle of replacing OBBT with structural propagation
are therefore concrete primary-source precedents.

**S20. Zhou–Liu–Du (2025), Global optimization for large-scale water
network synthesis based on dynamic partition and adaptive bound tightening.**
[Full text](../../literature/papers/zhou2025-global-optimization-for-large-scale/fulltext.md),
[PDF](../../literature/papers/zhou2025-global-optimization-for-large-scale/original.pdf).
§3, ABT discussion / PDF pp. 7–8 and algorithm / pp. 8–9:
candidate subdomains are excluded if a valid lower bound exceeds the
incumbent; a feasible relaxed subproblem point below that threshold can
terminate a failed exclusion attempt. Ranking uses partition intervals
and relaxation deviations, and some flow variables are deliberately skipped.
This is an application-specific precursor to selective, inexact tightening
based on downstream formulation size. It is not a theorem giving universal
OBBT runtime savings.

## Local duplication boundary

These are the closest local mathematical sources, including developments
that are stronger than the original October 3 ledger suggests:

| Proposed idea | Closest existing local locator | What remains to do |
|---|---|---|
| Frozen-round primal improvement ceilings | `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2; S1 §3.2 | Lower-cost supply and validation of useful witnesses under a stated cost model. |
| All-future primal certificates and objective ceilings | Same note, R3–R4; `paper-adaptive-obbt/sections/certificates.tex`, `thm:protected`; `sections/cutoff.tex`, `prop:face-threshold`, `prop:box-threshold`, `prop:frontier` | A substantive cheap construction or a stronger meaningful validity class. |
| Uniform residual-tail certificates | Same note, R5; `paper-adaptive-obbt/sections/residual.tex`, `thm:residual`, `prop:least-majorant`, `cor:witness-residual` | Automatically produce useful uniform constants without paying for complete parametric enumeration. |
| Cutoff multiplier reuse and exact no-change intervals | `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, §§2–4; `paper-adaptive-obbt/sections/constraints.tex`, `prop:dual-envelope-con`, `prop:bracket-con`, `prop:threshold-con` | A zero old multiplier is not a skip certificate outside its verified interval. |
| Reuse old duals after rebuilding | `paper-adaptive-obbt/sections/constraints.tex`, `prop:corrected-dual-con`, lines 474–521 | Already includes the box-residual correction and a no-new-LP square iteration converging to the exact limit. General reuse alone is not new. |
| Changing matrices, basis derivatives, active switches | Same file, `prop:rebuilt-basis-con`, `thm:cover-con`, `prop:coverage-con`; `appendices/parametric-proofs.tex` | The expensive missing object is a useful complete certificate, not the derivative formula. |
| Nonlinear feasible repair | October 3 constrained note, §7; paper `thm:repair-con` | A broad automatically verified model class, with useful constants and neighborhood control. |
| Contraction, sharp versus quadratic growth, cutoff floors, gap bounds | `research-20260922/iterated-obbt/theory.md`, §§2–5; `proofs-12-11.md`, Parts A–B; paper `sections/local-rates.tex`, `cor:local-gap` | Beyond generic width contraction or an `O(epsilon)` root-gap consequence. Exact Jacobi rates must not be claimed for sequential updates. |
| Budget ledgers, rescue, interleaving | `research-20261003-adaptive-obbt/theory/effort-allocation.md`; paper `sections/effort.tex`, `appendices/scheduling.tex` | A justified connection to downstream search behavior, not another generic budget theorem. |
| Graph decay versus growing shells | `research-20261002/prior-art/tree-sensitivity-audit.md`, “Classical sensitivity”; S12 | Summing decay over graph shells is already discussed locally. OBBT-specific verifiable regularity is the missing step. |

The October 3 `CLOSEOUT.md` explicitly leaves cheap native-information
certificates, automatic useful sensitivity/repair constants, and a connection
to search cost open. Its adaptive arm used fewer auxiliary LPs without
demonstrating total speedup; additional screening and callback work mattered.
The older September theory's observed-ratio stopping suggestion must be read
with the later paper's history counterexamples and uniformity requirements.

## A source correction with an exact counterexample

S6, Remark 1, PDF p. 3, defines
`delta_i=(A_i^T epsilon*)^2`, `delta_bar_i=(A_i^T epsilon_bar)^2`
and assumes `||epsilon*-epsilon_bar||_2^2 <= tau`. Its displayed identity
equates `delta_i-delta_bar_i` with
`(A_i^T(epsilon*-epsilon_bar))^2`, then bounds it by `||A_i||_2^2 tau`.
The identity drops a cross term.

This can cause a wrong fixing, rather than just a loose estimate. Use the
scalar perspective-regularized problem with `A=1`, `y=2`, `gamma=mu=1`:

```
min (2-x)^2 + x^2/z + z,       0 <= z <= 1,
```

with the usual closed perspective convention at `z=0`.
For `|x|<=1`, minimizing `x^2/z+z` over `z` gives `2|x|`;
for `|x|>=1`, it gives `x^2+1`. On `0<=x<=1` the total is
`3+(x-1)^2`, on `x>=1` it is `3+2(x-1)^2`, and on `x<=0`
it is at least `4`. Thus the relaxation optimum is `(x,z)=(1,1)`,
with value `L=3` and residual `epsilon*=1`. In the integer problem,
`z=0` forces `x=0` and value `4`, whereas `z=1,x=1` gives `U=3`.
The unique optimal indicator is `z=1`.

Take the approximate feasible point `x_bar=3/2,z_bar=1`, hence
`epsilon_bar=1/2` and `tau=1/4`. Then

```
delta-delta_bar = 1-1/4 = 3/4 > 1/4 = ||A||^2 tau.
```

Even with the exact relaxation value supplied, the proposed corrected
zero-fixing test becomes

```
L+mu-gamma*delta_bar = 15/4 > 13/4 = U+gamma*||A||^2*tau,
```

and fixes the wrong indicator. This addresses the retained artifact and
its stated assumptions; no claim is made about other versions or subsequent
corrections. The exact Propositions 1–2 are not refuted by this example.

**Safe replacement.** Put `q_i=A_i^T epsilon_bar` and supply a verified
`a_i>=0` with `a_i^2 >= ||A_i||_2^2 tau`. Cauchy–Schwarz gives
`|A_i^T epsilon*-q_i|<=a_i`. Therefore

```
delta_lo_i = max(0, |q_i|-a_i)^2 <= delta_i
           <= (|q_i|+a_i)^2 = delta_hi_i.
```

If `L <= zeta_CR` is certified, Proposition 1 safely implies `z_i=0`
when `L+mu-gamma*delta_hi_i > U`, and safely implies `z_i=1`
when `L-mu+gamma*delta_lo_i > U`. Indeed, each left-hand side is no
larger than the corresponding exact-proposition expression. A strict
inequality therefore implies the exact fixing condition. This proves the
replacement. In the example the interval is `[0,1]` and the wrong fixing
is rejected. Cardinality screening also needs safe bounds on the relevant
order statistics; simply keeping the old ordering is unjustified.

The replacement is elementary interval propagation, not a claimed new
general theorem. A useful OBBT extension must additionally establish its
residual radius cheaply. Rational `a_i` avoids exact square roots; verifying
its squared inequality is sufficient. Arithmetic operation counts must
include correlations and verification, and rational bit lengths must be
tracked separately.

For the replacement's explicit cost contract, suppose `A`, the approximate
residual, `tau`, `L`, `U`, `gamma`, `mu`, and the candidate rational radii
are supplied exactly. Computing correlations and squared column norms,
verifying the radii, and testing all indicators takes
`O(nnz(A)+n)` rational arithmetic operations. With reduced fractions, their
bit lengths and total bit cost are polynomial in the combined input
encoding length. This is not a unit-cost bit bound or a bound on producing
the residual radius, relaxation bound, or incumbent. Those inputs require
their own verification and cost analysis.

## Nontrivial opportunities and failed routes

**1. Select dual information for future states, including screened
directions.** S1 Remark 5 is the closest primary antecedent; the current
paper's corrected-dual proposition is the closest local bound. A concrete
question is whether existing tableau or factorization data can identify a
dual certificate whose propagation is provably useful on a declared set
of likely descendant/cutoff states, within less charged work than a fresh
support solve. A minimax or weighted optimization over the dual-optimal
face is an ordinary auxiliary optimization problem, not a result by itself.
It may cost as much as the OBBT it replaces. The valuable theorem would
identify a testable structural class and prove a nontrivial comparison of
certificate quality and construction/validation cost. It must count
degeneracy handling, storage, and later propagation, not just saved LPs.

**2. Construct useful sparse sensitivity certificates without a complete
basis cover.** S12 provides the most substantive possible input; the paper's
`thm:cover-con` supplies the existing output contract. Target a declared
graph-structured relaxation class with rationally checkable block
conditioning and a verified invariant parameter region. Prove bounds for
the signed support values actually used by OBBT, including active switches,
then bound the cost and size of producing a usable comparison matrix.
Merely inserting a known matrix into `(I-M)^(-1)` duplicates existing work.
Regularized support problems are a possible route only if regularization
bias, conditioning loss as regularization decreases, and inexact-solve
error are jointly controlled.

Sparsity alone fails even for a uniquely optimized LP. On a path use
`0<=x_i<=1`, equalities `x_i=x_{i+1}`, the endpoint constraint `x_n<=t`,
and objective `max x_1`, with `0<t<1`. The equalities force every coordinate
to be equal; maximizing gives the unique point `x_i=t`. Changing the far
endpoint parameter by `Delta` changes the first support by exactly `Delta`
at every path length. No constants `C<infinity`, `0<rho<1`, independent
of path length, can bound this by `C*rho^(n-1)*|Delta|`: divide by
`|Delta|` and let `n` grow. This does not contradict S12; its uniform
conditioning premises are absent. It identifies a necessary safeguard for
this proposed direction, not a publication-priority claim.

**3. Tie inexact stopping to a certified downstream objective measure.**
S5 already supplies valid interrupted-solve bounds; S6 supplies status
screening from relaxation data; S13 supplies objective-weighted envelope
errors; S20 already terminates tightening attempts before optimality.
The remaining question is stronger: for a specified relaxation class,
certify the marginal loss from stopping a coordinate solve or omitting a
rebuild, in an objective-gap or formulation-size measure, at a lower total
cost than obtaining the omitted information. Width-product sums alone
provide only a surrogate. Coupling constraints, dual degeneracy, and
interactions among selected directions must appear in the theorem.

**Routes rejected by the comparison:**

- Rebranding feasible-point filtering as safe screening; S1 has the exact
  frozen-round statement already, while S6 screens a different object.
- Treating old dual multipliers as valid for rebuilt rows without checking
  the changed matrix or paying a residual correction.
- Claiming that interpolation of cached solutions is new, or applying S8
  where joint convexity in decision and parameter variables fails.
- Using a partial region cache as a complete all-future certificate, or
  ignoring lower-dimensional switching regions. S9–S11 expose the gaps.
- Inferring useful contraction from a sparse graph or a fitted local rate.
- Replacing a gap theorem by coefficient-weighted width scores, or equating
  redundant lifted bounds with guaranteed faster solution.
- Calling a budget ledger, bandit reward, or reduced LP count a solver
  speedup guarantee.

**Strongest next direction:** first seek a restricted, automatically
checkable structural sensitivity result under explicit block regularity,
with support-error tolerances and certificate-production cost in its
statement. This addresses the actual missing premise in the existing
remaining-benefit theorem and uses a substantive primary result rather than
another generic contraction argument. In parallel as a research option,
dual-certificate selection has an unusually clear practical motivation,
but its cheapness must be proved against S1's existing basis-aware method.
Neither direction is established by this inventory.

## Access limits and verification record

The October audit and October 3 ledger report historical full-text readings
of Borrelli–Bemporad–Morari (2003), Hendel–Miltenberger–Witzig (2018/2019),
Chmiela et al. (2023 scheduling), Hay et al. (2012 metareasoning), Cengil
et al. (2025 learned OBBT), Badilla et al. (2024), and Pineda–Morales (2025).
No retained primary full-text artifact for these was located in the bounded
literature/package scan. Their exact historical locators are in
`research-20261003-adaptive-obbt/literature/source-ledger.md`, sections
“Tightening and computational tradeoffs,” “Mathematical foundations,” and
“Computation selection.” In particular, the recorded scheduling locators
are Hendel §§2–3, Chmiela §§3–4/Algorithm 1, and Hay Definitions 1–3 and
Theorems 4–10. These are **not newly verified primary-text readings** here.
The full local S3/S4 texts independently verify that selective/adaptive
domain-reduction scheduling is old; they do not replace the missing
specialized scheduling proofs.

`literature/papers/bompadre2012-convergence-rate-of-mccormick-relaxations/paper.md`
still declares `access: none`, `fulltext: none`, `status: unread`.
The audit similarly records missing direct Najman–Mitsos 2016 and
Robinson 1973 texts. Their detailed contents cannot be excluded by this
local-only comparison. The pinned SCIP/Coramin source behavior is recorded
in the prior ledger, but was not newly checked against source code here.

Targeted commands actually run, from the repository root:

- `cat AGENTS.md research-20261026-bound-tightening/AGENTS.md research-20261026-bound-tightening/PROGRAM.md` — read scope and verification rules.
- `rg -n -i 'bound.tight|obbt|filtering|screening|parametric|sensitivity|relaxation error|submodular|coordinate descent|lagrangian' literature/index.md` — identified indexed source families.
- Bounded `rg --files literature/papers -g 'fulltext.md' -g 'original.pdf' -g 'paper.md'` with name filters; `sed -n` on the cited primary sections and local theory files — located and read retained artifacts. Initial broad file inventories produced excessive output; subsequent scans were restricted to named source directories and excluded archived/check/review trees.
- `pdftotext -layout -f 3 -l 5 literature/papers/atamturk2020-safe-screening-rules-for-l0/original.pdf -` — verified the actual displayed screening/error formulas.
- `pdftotext -layout -f 4 -l 5 literature/papers/adams2018-error-bounds-for-monomial-convexification/original.pdf -` — inspected the monomial and objective-gap formulas.
- Inline `python` locator script tracking `<!-- page N -->` markers — resolved PDF page numbers separately from printed pagination.
- Inline `python` link check over this file — all 40 local Markdown links resolved. Targeted `rg` checks matched the manuscript theorem labels; the feasible-repair locator was corrected to `thm:repair-con`.
- The following exact arithmetic check — **passed**:

```bash
python - <<'PY'
from fractions import Fraction as F
residual, approximate = F(1), F(1, 2)
tau = (residual-approximate)**2
delta, delta_bar = residual**2, approximate**2
L, upper, gamma, mu = F(3), F(3), F(1), F(1)
assert delta-delta_bar == F(3,4) > tau
assert L+mu-gamma*delta_bar > upper+gamma*tau
assert (F(2)-F(1))**2+F(1)**2+F(1) == 3
assert F(2)**2 == 4
radius=F(1,2)
lo=max(F(0),abs(approximate)-radius)**2
hi=(abs(approximate)+radius)**2
assert lo <= delta <= hi
assert not L+mu-gamma*hi > upper
print('PASS: squared-correlation claim fails (3/4 > 1/4); proposed tolerance fixes the wrong binary; interval replacement rejects the fixing.')
PY
```

The algebraic arguments above prove the counterexamples and replacement;
the arithmetic check only verifies their selected rational values. No
solver timing, project-wide checks, or CI inspection was performed.
