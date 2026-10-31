# One common aggregate: bounded native-model comparison

2026-10-27 UTC. **AUTHOR source/application support only.** This is not a
new theorem, completed model reduction, application promotion or mathematical
review vote. Any new mapping remains candidate 0/2 until complete and checked
by two later independent nonauthors. Only repository sources were used.
Owned path is this file; the common-aggregate author source, accepted notes,
previous audits and all ledgers were left unchanged.

**Finding:** no authentic complete native model was found with all the
requested properties: a genuinely coupled variable-dimensional compact
continuous core, exactly one scalar cross interface, nonnegative bounded
on/off leaves with a Z-matrix leaf quadratic, modular costs and no extra
core–leaf or leaf-resource constraints. The closest inspected portfolio,
regression and resource models fail specific original constraints or signs.
An ordinary scalar latent-variable attractive MRF/profile model is already
a strong submodular-minimization baseline and does not demonstrate the
requested coupled-core increment.

## 1. The exact comparison contract

The parent’s [common-aggregate candidate](../../directions/common-aggregate-core.md)
at the inspected draft hash
`a87ff1a2dd3f7a66181188e1b1aabdbfce55dbf0e207caceb2b50c9294cd1ec9`
uses, on each explicitly enumerated core branch sigma,

`h in B_sigma`, `ell_i z_i<=y_i<=u_i z_i`,
`0<=ell_i<=u_i<infinity`, `z_i in {0,1}`,

and the original jointly convex quadratic

`(1/2)h^T Hh + b_H^T h - (v^T h)(a^T y)`
`  + (1/2)y^T Ry + b_R^T y + constant + d_L^T z`,

with `a>=0`, arbitrary signed v, `R_ij<=0` for i!=j and the complete
joint Hessian PSD. B_sigma may couple h coordinates, but no feasibility
row can involve h and a leaf, and there are no additional leaf budgets,
cardinality constraints or mode predicates. Native core mode enumeration
is paid. Every value query retains the original variables in a rational
convex QP; no scalar profile-piece catalog is input. These details, not
just the words “aggregate” or “rank one”, decide the native fit.

The stated hash binds the draft read for this comparison; it does not
review its proof or freeze another author's ongoing source.

## 2. Actual primary models and decisive mismatches

| Source and literal passage | Authentic model | Why it is not a complete native match; stronger baseline |
| --- | --- | --- |
| [Han–Gómez 2025](../../../literature/papers/han2025-compact-extended-formulations-for-low/fulltext.md), original PDF physical p.24, Eq.(24) | Portfolio risk has K rank-one epigraphs `t_k>=(a_k^T x)^2`, diagonal risk, `0<=x<=z`, **budget `e^T x=1`** and **return `c^T x-h^T z>=b`** | Several risk factors are not one scalar cross interface; budget/return couple the leaves and indicators. Removing them changes the portfolio. Its exact low-rank indicator epigraph/compact conic formulations and perspective MICP are direct stronger baselines where their hypotheses apply |
| [Frangioni–Gentile 2006](../../../literature/papers/frangioni2006-perspective-cuts-for-a-class/fulltext.md), original PDF physical pp.9–10, Eq.(12) | Portfolio with finite buy-in/on-off bounds, budget and return constraints; factor reformulation introduces exposure variables `y=L^T p` | On/off intervals are authentic, but exposure equalities are **physical core–leaf coupling**, not an independent core B_sigma. A factorization is not permission to drop those equalities. Perspective cuts already target the actual model |
| Same source, physical p.7, Eq.(11) | Unit commitment with demand balances `sum_i p_it=d_t`, on/off generation and a schedule set containing minimum up/down restrictions | Exact physical balances and mode schedules are outside the candidate's independent leaf grammar. Replacing a hard balance by a penalty is not an exact model match. The paper supplies perspective branch-and-cut on the preserved model |
| [Atamtürk–Gómez 2022](../../../literature/papers/atamturk2022-supermodularity-and-valid-inequalities-for/fulltext.md), physical pp.3–4, factor decomposition and portfolio motivation | `Q=FF^T+D` risk model, decomposed into rank-one terms plus diagonal perspective terms | Low full-objective rank or rank-one components do not establish the needed split. Same-sign factor loadings give **positive leaf pair coefficients** in `FF^T`, whereas R must have nonpositive off-diagonals. The source’s rank-one hull/separation and low-rank strengthening are established alternatives |
| [Moehle–Gindi–Boyd–Kochenderfer 2023](../../../literature/papers/moehle2023-portfolio-construction-as-linearly-constrained/fulltext.md), physical pp.3–6, model and Eq.(7) | Coupled portfolio with factor covariance, cash/investment restrictions, separable trade/holding/tax terms. Its separable-affine form keeps `y=C^T Xh` and `c+1^T h=1` | The continuous core is not independent of assets: the two equalities are the model, not optional bookkeeping. Several factors and additional nonquadratic/discrete costs also remain. Direct convex relaxation/lower bounds, piecewise-quadratic proximal/envelope methods and mixed-integer formulations are existing baselines; its nonconvex ADMM is a heuristic |
| [Del Pia–Dey–Weismantel 2020](../../../literature/papers/pia2020-subset-selection-in-sparse-matrices/fulltext.md), Eq.(2) physical p.2 and Theorem 1 p.3 | Block-diagonal least-squares design plus a fixed number of arbitrary global columns, unrestricted real selected coefficients/intercept and a support budget | The global-column cross interface is not asserted to have rank one with proportional nonnegative leaf columns. Unrestricted signed coefficients and the support budget are also different native constraints. Its exact structured subset-selection algorithm is a stronger direct baseline on the stated fixed-width/fixed-global-column class |

The source descriptions above retain every important constraint. In
particular, a valid factor-auxiliary *extended formulation* generally adds
core–leaf equalities. It is not the product domain required here. Eliminating
the auxiliaries restores the full original covariance rather than proving
the leaf sign condition. A clever different exact reparameterization could
be investigated, but this audit proves none and assumes none for free.

## 3. The total-mismatch sign trap

For model bookkeeping, write t=v^T h. A squared **total** resource mismatch

`(kappa/2) (t-sum_i a_i y_i)^2`, `kappa>0`, `a>=0`,

contains the required negative scalar cross term, but also
`(kappa/2)(sum_i a_i y_i)^2`. Its leaf Hessian contribution is
`kappa a a^T`, with positive off-diagonal entries whenever two participating
a_i are positive. Thus the cross term alone is insufficient to verify the
candidate. The **complete** R, including all other original terms, must
pass its sign test. Extra exact cancellations could matter, but must be
shown from the actual model, not presumed.

Replacing this total square by `sum_i (kappa/2)(t-a_i y_i)^2` deletes those
leaf interactions and changes the t² coefficient. Those independent
residuals are a different objective. No source below is interpreted that
way. Likewise, adding a finite quadratic penalty for an original resource
equality does not preserve the original feasible set or exact optimum.
This paragraph is an elementary coefficient audit, not a new theorem or
an authenticated resource application.

## 4. Scalar-profile and SFM predecessors remain stronger simple baselines

- [Gómez–Han 2025](../../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/fulltext.md),
  Proposition 1/Section 2.2, physical pp.5–7, and Lemma 1/Theorems 1–2,
  pp.12–15, already uses submodularity, indicator-domain lattices,
  Topkis marginalization and SFM. An ordinary scalar latent variable with
  an explicit convex unary profile and attractive leaf couplings belongs
  to that established comparison. Renaming it a continuous core is not
  evidence of an authentic new coupled subsystem.
- The same paper's actual time-series outlier model, physical pp.30–32,
  Eqs.(22),(25),(26), retains a coupled Stieltjes state system. Its
  elimination yields `D-D(P+D)^(-1)D` and then SFM. This is concrete
  original-variable elimination/QP/SFM precedent. The original diagonal
  observation coupling is generally a **multi-coordinate interface**,
  not the requested one scalar. The source's Stieltjes assumptions and
  own exact method must be retained; a general non-Z coupled core is not
  supplied as a native application there.
- [Cominetti–Mascarenhas–Silva 2014](../../../literature/papers/cominetti2014-a-newton-s-method-for/fulltext.md),
  physical pp.2–3, minimizes positive-diagonal convex quadratic cost on
  a box subject to one resource equality. Its scalar dual map has at
  most 2n breakpoints; it solves a fixed-load point problem. This is a
  strong existing resource solver, but its core cost is separable.
- [Bayón et al. 2010](../../../literature/papers/bayon2010-a-quasi-linear-algorithm-for/fulltext.md),
  physical pp.1–4, explicitly interprets the infimal-convolution profile
  as joint production cost and computes the **whole** fixed-sum profile
  for strictly convex separable quadratics on finite intervals in stated
  `O(N log N)` arithmetic complexity. Therefore a separable production
  profile is not evidence that a genuinely coupled core is newly solved.
- The manuscript's [mixed residual recourse](../../../paper-decomposition-aware/sections/recourse-mixed.tex)
  and its [appendix](../../../paper-decomposition-aware/sections/appendix-recourse-cuts.tex)
  already composes exact convex-QP values, submodular partial minimization,
  original completion and greedy lower certificates. The candidate's
  specific original coupled-core grammar and complete paid oracle/replay
  contract must be assessed separately, rather than claiming QP-plus-SFM
  or scalar-envelope reasoning as a new principle.

The thermal-equivalence lead [Bayón 2005 metadata](../../../literature/papers/bayon2005-new-developments-on-equivalent-thermal/paper.md)
is explicitly **unread**, with no verified primary fulltext. It is not
used to assert an actual model or application fit. Its absent fulltext is
a source limitation, not evidence of novelty. The older discontinuous
knapsack metadata is likewise not a substitute for a primary formulation.

## 5. Actual data limits and decision

The inspected computational models do not supply an authentic certified
one-interface split with all candidate assumptions:

- Han–Gómez's source portfolio tests use 200/500 assets and 5/10/20 factors.
  These are several-factor generated formulation benchmarks, retaining
  budgets/returns, not a dataset verifying the candidate's one scalar
  product-domain split. Their linked data were not fetched.
- Atamtürk–Gómez's portfolio experiments use generated factor covariances
  and conic/rank-one formulations. The reported models certify no
  nonpositive leaf block for a genuinely coupled independent core.
- Moehle's tax-aware portfolio experiment has actual monthly backtest
  structure and many risk factors, but its original cash/exposure
  equalities and trading/tax constraints survive. Its practical success
  is not evidence of the candidate's special interface.
- Gómez–Han's outlier experiment uses CBLIB instances with n=100,200,500
  and already solves them through the displayed Schur/SFM construction.
  It does not supply the requested arbitrary-signed one-interface core.
- No numerical instance was reconstructed or solved here. A model class
  description does not certify compact rational bounds, the full PSD
  matrix, `a>=0`, every `R_ij<=0`, core mode coverage or original
  completion for an actual candidate instance.

**Do not promote a native application from this scan.** The formal class
may be mathematically useful, but an authentic coupled-core interpretation
has not been established by the inspected sources. If a future primary
model does have one exchange quantity, it must retain its exact original
cost, all core/leaf constraints and mode semantics before comparison with
existing scalar-profile, SFM, direct convex-QP and MICP methods. No new
mathematical direction or forced application is proposed here.

## 6. Targeted work and source binding

Metadata preceded primary selection. Literal PDF equations were checked
for the portfolio/budget models and quadratic-knapsack primitive; named
fulltext passages supplied the other comparisons. The read-only supporting
scout inspected Frangioni, Han–Gómez, Atamtürk–Gómez and allocation sources;
that work is author input, not independent review. A guessed Bayón-2005
fulltext path did not exist, consistent with its unread metadata; no
substantive claim relies on it. Only targeted reads and a Markdown link/
source-hash check were performed. No network, solver experiment, CI or
project-wide verification occurred.

| Main primary PDF | SHA256 |
| --- | --- |
| Han–Gómez 2025 | `1e8b13a974fa21a9bb2f292400bd421f6c21056905bcefa0872279da7da2b810` |
| Atamtürk–Gómez 2022 | `9dc31b8c3e41657f187fab363fc34524313b42ad698b8f36f9618180b13f254d` |
| Frangioni–Gentile 2006 | `c95c55a5783a14ca1abdcdeb74442d8dbbb6aa0e03c0bfa61c16fd4d76cfd619` |
| Moehle et al. 2023 | `5f5d924ad00de71c1b14d49d3ebe797460dee51de13bad73f4bb674fbd3124a5` |
| Gómez–Han 2025 | `abe5af790cb1dea6b6acedb0b1959a9230f120ed24b9723fd1bfbf496a2d80ec` |

This scout is frozen after final handoff. No application mapping or source
comparison here has been promoted to an accepted mathematical result.
