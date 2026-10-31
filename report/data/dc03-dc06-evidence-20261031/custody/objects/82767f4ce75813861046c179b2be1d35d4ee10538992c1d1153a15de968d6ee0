# Native application fit of the affine-block, lattice-slope and guarded results

2026-10-27 UTC. **AUTHOR APPLICATION AUDIT, not independent mathematical
review.** Any new mapping or quantitative deduction below remains
**CANDIDATE until two later non-author checks**. Only current repository
sources were used. This audit owns this file and
[`checks/continuation_native_applicability/`](../checks/continuation_native_applicability/README.md).

No new full industrial-model guarantee or convincing solver advantage was
established. The clearest authentic fit is a scalar Lagrangian pricing
subproblem in integer optimal control, where an existing resource DP is
already a strong baseline. A small published chiller block has the right
guarded-LP structure, but its numerical reconstruction remains incomplete.
Native heat-exchanger conservation rows do not make the full nonlinear
model an affine-block instance.

The useful consequence is research selection: retain these as precise
subproblem contracts, and seek an authentic application for the new
cancellation/range mechanism before calling it a practical advance.

## 1. Accepted theorem versions actually used

I read current STATUS and all three parent bindings, then checked the live
source hashes. Historical candidate headers inside frozen author notes are
not their current review status.

| Accepted source | Bound current hash prefix | Contract that controls this audit |
| --- | --- | --- |
| [Affine conservation blocks](../directions/affine-feasible-decomposition.md), A1–A4 | `c7cc955f` | Explicit polynomial objective; continuous affine equalities and coordinate bounds; independent integer intervals; bounded connected equality-block size d; bounded original optimal coordinate projections and original quadratic growth for its running-time guarantee. Other nonlinear feasibility rows are excluded. |
| [Lattice-slope recourse](../directions/lattice-slope-recourse.md), LS1–LS13 | `33c93619` | Explicit finite recourse states and local predicates, independent of the master parameter; paid bag width and integer aggregate slope range; original recourse witnesses; verified Taylor error; charged convex masters. Its catalog is meaningful separately from its global minimization corollary. |
| [Guarded recourse strata](../directions/guarded-recourse-strata.md), G1–G16 and G-F | `4383ef7b` | Independent explicit guarded alternatives, finite continuous label costs on closed affine guards, original feasible completions, all sign faces and convex closure masters. Production is output-sensitive and XP in combined rank. Basis production is charged; full rational private output needs its own rational completion contract. |

The bindings are [affine](../checks/continuation_parent/affine-bindings.json),
[lattice](../checks/continuation_parent/lattice-bindings.json) and
[guarded](../checks/continuation_parent/guarded-bindings.json). Each records
two original full reports and the current amendment chain. This audit
adds no proof-review credit to those theorems and cannot transfer their
acceptance to a new application mapping.

## 2. Authentic fit: integer-control capacity pricing, with an existing DP baseline

**Primary source.** Severitt–Manns, *Efficient Solution of Discrete
Subproblems Arising in Integer Optimal Control with Total Variation
Regularization*, [local original text](../../literature/papers/severitt2023-efficient-solution-of-discrete-subproblems/fulltext.md).
I read the literal equations directly in the PDF: physical p.4, TR-IP and
Assumption 1; pp.7–8, Propositions 7–8 and Section 3.5; pp.10–12,
Lagrangian pricing, Algorithm 2, Proposition 14 and Lemma 15; pp.15–17,
the application alphabets and discretizations. Bounded PDF extracts are
preserved in the owned evidence directory.

The original discrete trust-region problem is

\[
 \min_d\;\sum_{i=1}^N c_i d_i+
            \alpha\sum_{i=1}^{N-1}|x_{i+1}+d_{i+1}-x_i-d_i|,
 \quad x_i+d_i\in\Xi,\quad\sum_i\gamma_i|d_i|\le\Delta.       \tag{NA1}
\]

Here Xi is an explicit finite integer alphabet, x is a supplied old
control in Xi^N, gamma_i are positive integers, Delta is an integer and
alpha>=0. The source permits real c and alpha. An exact bit-certificate
application therefore additionally requires their supplied values to be
encoded rationals; floating approximations to an unrepresented exact
gradient do not certify that gradient. The result below concerns this
discrete trust-region model, not global optimization of the underlying
heat PDE or signal-reconstruction problem.

**Candidate pricing mapping NA-P.** The printed full-alphabet Lagrangian
subproblem is equation `(dagger_lambda)`, p.12:

\[
 \min_{z\in\Xi^N}\left\{
 \sum_i c_i(z_i-x_i)+\alpha\sum_i|z_{i+1}-z_i|
       +\lambda\left(\sum_i\gamma_i|z_i-x_i|-\Delta\right)
                          \right\},\qquad\lambda\ge0.       \tag{NA2}
\]

It matches the **LS-B catalog contract** exactly, under the rational-input
qualification. Recourse variables z_i have K=|Xi| states. Unary intercepts
are c_i(z_i-x_i), pair intercepts are alpha|z_{i+1}-z_i|, and unary
integer slopes are gamma_i|z_i-x_i|. Adjacent-variable bags give p=2 for this literal full-menu formulation.
The source's graph-based pricing has a distinct retained-menu convention
described below; the two must not be equated at arbitrary trust radii.
The common term is -lambda Delta. Every catalog backpointer is a native
alphabet-valued control for (NA2).

The slope dimension is one, its exact minimum is zero, and its actual
global range is

\[
 R=\sum_i\gamma_i\max\{|\min\Xi-x_i|,|\max\Xi-x_i|\}.       \tag{NA3}
\]

Independence permits choosing each endpoint separately, so (NA3) is the
actual maximum, not just an upper bound.

**The graph pricing retains local caps.** Physical p.6 defines layer
`L_i` only for states with `gamma_i |z_i-x_i|<=Delta`. Section 3.4,
physical p.8, explicitly constructs `G_c` with fully connected successive
layers over those retained node choices. Thus its pricing uses menus
`Xi_i^Delta={z in Xi:gamma_i |z-x_i|<=Delta}`. It does not use the
full menus of printed (NA2) when these caps remove states. No pairwise
capacity restriction is added: the paper expressly uses full interlayer
connectivity, rather than inheriting only the original resource-state
arcs. The global sum budget is still dualized.

LS-B also represents this locally restricted pricing exactly: retain
`Xi_i^Delta` as the explicit native menu. Its slope minimum is zero and
its actual range is
`R_Delta=sum_i gamma_i max_(z in Xi_i^Delta) |z-x_i|<=R`.
Each old value `x_i` remains in its menu. Both pricing conventions give
valid lower relaxations of (NA1); the restricted one can be stronger.
The original-budget-feasibility qualification below applies to both.

All slopes are already nonnegative. Consequently this application does **not** demonstrate the
new benefit of Bellman reweighting under large local cancellations.
Taylor error is zero because (NA2) is affine in lambda. The source's
Lemma 15 supplies the compact search interval
`[0, max_i|c_i|+2 alpha]` for its scalar dual procedure.

**The feasibility boundary is material.** A pricing witness can violate
the original move budget. The catalog lower envelope, minus lambda Delta,
is a valid Lagrangian lower bound for (NA1); it is not an original-feasible
control certificate. The source's Proposition 14 gives exactness when a
pricing optimum saturates the budget. In general a duality gap may
remain. No repair of that gap is supplied by LS-B.

The source optimizes the dual by **maximizing** a concave lower envelope.
The LS global convex-master corollary minimizes over a master region;
that minimization result must not be cited as the dual-maximization
algorithm here. The catalog itself is valid for either downstream use.

**Stronger and closest baselines.** The source already solves (NA1) as a
resource-constrained shortest path with `O(N Delta |Xi|^2)` arithmetic
work. Ordinary layered DP prices full (NA2), while the source's explicit
`G_c` uses its locally restricted menus. Rational bit costs remain paid.
An ordinary integer-resource profile computes the minimum intercept for
each resource total; it is the same catalog construction needed in this
unsigned path case. At a fixed lambda, scalar shortest-path DP avoids
building the whole profile. The new theorem establishes no speedup over
either baseline here.

The numerical regime also warns against the full profile. For the
paper's stated initial iterate x=0 and uniform gamma=1:

| Actual source application | Alphabet | R | Initial trust radius |
| --- | --- | --- | --- |
| Steady heat control, Sections 5.1/5.3 | `{-2,...,23}` | `23N` | `N/8` |
| Signal reconstruction, Sections 5.2/5.3 | `{-5,...,5}` | `5N` | `N/8` |

Thus the full scalar slope profile has range 184 or 40 times the initial
budget range, respectively. For these initial data the local graph caps
are inactive when `N>=184` in heat control and `N>=40` in signal
reconstruction. All tabulated source sizes `N=512,...,8192` meet those
conditions, so the same initial ranges apply to `G_c` there. At smaller
or subsequently halved radii the retained menus and `R_Delta` must be
recomputed; full-menu (NA3) must not be substituted for that graph range. These are **candidate arithmetic deductions
from source parameters**, not measured runtimes. Coefficients c change
between outer iterations, as source Remark 3 states, so a profile cannot
be assumed reusable across all reported subproblems. A partial profile
reused across shrinking trust radii is an ordinary DP baseline to retain.

One can preserve the full budget by adding native integer prefix-resource
states and local transition predicates. That is an exact finite-state
description of (NA1), but its menus grow with Delta and the resulting
method is the source's existing resource DP. Deleting the budget or
pretending the resource counter has constant size would misstate the fit.

**Verdict.** Authentic complete pricing contract; no new full-model
guarantee or distinctive practical advantage established. This is useful
as a baseline and as a test against overclaiming signed-range benefits.

## 3. Authentic small guarded class: the published three-chiller MILP block

**Primary source.** Baader–Bardow–Dahmen, *Simultaneous mixed-integer
dynamic scheduling of processes and their energy systems*,
[local primary text](../../literature/papers/baader2022-simultaneous-mixedinteger-dynamic-scheduling-of/fulltext.md).
The source itself calls its CSTR case illustrative rather than a real
industrial case. The following is about the published **piecewise-affine
energy-system surrogate**, not the nonlinear plant equations.

Literal facts read from the original PDF are:

- Physical p.8, equation (10): an on/off binary imposes
  `z_i Q_i_min <= Q_i <= z_i Q_i_max`. Physical pp.9–10, Table 2 and
  its preceding text, give 20% minimum part load and nominal powers
  `4.8, 2.3, 1.5 MJ/h`.
- Physical p.14, equations (30)–(32):
  `Q_i=y_i1+y_i2`,
  `P_i=P_i_min z_i+m_i1 y_i1+m_i2 y_i2`,
  and `sum_i Q_i=Q_cool` for the three chillers. The two affine
  segments meet at 70% part load. The text says their input-power
  relation is convex and uses continuous segment variables, not extra
  segment-choice binaries.
- Physical p.31, SI p.1: discrete and continuous finite elements are
  both 15 minutes, with three collocation points. The on/off decision
  is shared within its discrete interval. Treating three collocation
  points as independent on/off decisions would change the native model.
- Physical p.32, SI p.2, equation (S5): a 10% active-capacity safety
  constraint accompanies the cooling balance. It must be retained when
  forming a block's availability.

**Candidate structural mapping NA-G.** Take one 15-minute energy interval,
including its shared three on/off binaries and all three collocation
demand arguments. Its master argument is the vector of those cooling
demands; all three are continuous. The cluster is the **entire chiller
bank in that interval**, not each chiller independently, since their
outputs share the exact cooling balance. There are eight on/off modes.
Fixing a mode leaves bounded continuous, affine-RHS LP recourse for the
piecewise-affine energy model. Its native minimum-output, maximum-output,
segment bounds, balance and safety rows must all remain.

With the complete rational LP data, G-F would enumerate and charge all
its bases, producing closed affine guards, exact affine costs and rational
chiller completions. The combined guard/comparison rank is at most three
for this interval's three demand arguments. This is a small authentic
class with E=0 and no growth/finite-projection promise. It is **not yet
a certified numerical mapping of a reconstructed source instance**:
I did not recover every segment-variable bound and slope coefficient from
the inspected local equations into an independently checked LP artifact.
The source's general statement that all variables have bounds is not a
substitute for those literal values.

There is an additional source ambiguity to preserve. In the actual PDF,
(S5) prints `sum_i z_i Q_CC,1_max`, with subscript 1, whereas its prose
describes total active chiller capacity, which would use subscript i.
The saved [page image](../checks/continuation_native_applicability/primary-extracts/baader-si-s5.png)
confirms the printed 1; this is not an extraction guess. Using Table 2,
the two readings give different capacity limits for most on/off patterns.
This audit does not silently repair the equation or claim which reading
the authors' implementation used. Both readings are affine once modes
are fixed, but a numerical original-model certificate needs that choice
settled from authoritative model data.

**Baselines and limits.** At one fixed demand vector, eight small LP
solves already give the exact chiller-bank optimum. This direct enumeration
is a stronger simple baseline than constructing an arrangement for one
query. With fixed on/off modes the continuous extensive form is already
an LP. An offline guarded catalog may serve repeated demand queries,
but no query count, runtime advantage or amortization result is established.

Combining all intervals into the full process schedule reintroduces
production/transition binaries, minimum production times, coupled dynamic
states and shared decisions. If all interval demands are retained in one
common master, their combined rank grows with the horizon. Convexity of
the full master is not implied by the energy block. The distillation
case also has one-hour minimum up/down restrictions for energy units;
those cannot be omitted or assigned independent per-interval menus.

Finally, physical pp.9 and 14 distinguish the nonlinear CSTR balance
and nonlinear COP model from the optimized linear surrogate. G-F for
the surrogate does not certify the nonlinear simulation plant or the
uncontrolled energy-demand prediction error. Applying the analytic
Taylor version to those optimized nonlinear branch values would require
new smoothness/remainder and global completion certificates.

**Verdict.** A promising small native **surrogate recourse class**, with
a clear finite-menu/basis contract and strong elementary baselines.
Numeric completeness and any full scheduling guarantee remain unproved.

## 4. Negative full-model screen: native heat-exchanger conservation splits

Native model [heatexch_gen1.gms](../../research-20260922/scouting/brainstorm2-app-probes/heatexch_gen1.gms)
declares 101 continuous variables and 12 binaries. Its literal row e33
(line 109) is `-x53-x55=-10`; positivity declarations and upper bounds
at lines 320 and 322 give `0<=x53,x55<=10`. Rows e33–e40 contain eight
genuine two-coordinate split-conservation blocks.

These rows alone fit the affine *geometry*. They do not establish theorem
A for the native problem:

- The graph of all original affine **equality** rows among e1–e40 already has
  a 24-coordinate component `{x13,...,x36}`, in addition to the eight
  two-coordinate blocks. The targeted source-graph check retains the
  original equality rows, as A1 requires. Rows e17–e28 are `=G=`
  inequalities and are excluded from that equality graph.
- Row e41 (line 125) is `-x53*(x13-x69)+x25=0`, and e57 (line 157)
  is `-(x53*x69+x55*x71)+10*x14=0`. These are nonlinear feasibility
  equalities, not polynomial objective factors on an affine domain.
- Row e65 (line 173) contains a logarithmic mean expression; e73
  (line 189) and later rows contain rational expressions. Rows e89
  (line 221) and e101 (line 245) retain binary/continuous activation
  and ordering inequalities. The native binaries are not independent
  integer intervals under these rows.
- No original finite optimal-projection or growth certificate was found
  in this bounded inspection. The existence of a small split does not
  supply either promise or a moderate numerical condition parameter.

An isolated affine-priced split is solved by `x55=10-x53` and one endpoint
comparison. That direct elimination is the appropriate baseline. Fixing
other variables or dualizing omitted rows changes the problem into a
conditional/pricing subproblem and does not certify original feasibility.
The logarithmic/rational terms still require a separate evaluator or
reformulation contract; they cannot simply be called explicit polynomial
data. No useful full-model theorem-A mapping was established.

The same warning applies to the native stochastic unit-commitment model
in [Yang–Yang, Section 5.2, model (44), physical p.38](../../literature/papers/yang2025-globally-converging-algorithm-for-multistage/fulltext.md).
Generation is continuous, not an integer alphabet. Startup, minimum
up/down, ramps, DC flows and exact nodal balances all remain. A formal
guarded representation can make each generator's complete scenario-tree
binary schedule a label and retain all continuous variables in a convex
master. Its menus may be exponential and its guard rank grows with the
retained generation coordinates; compact angle/epigraph bounds also
need justification. That representation does not supply a useful
small-parameter application. Dualizing nodal balance gives a lower
relaxation, not original feasible schedules. Direct extensive MILP,
the source's decomposition methods and qualified per-generator hull
results such as [Pan–Guan](../../literature/papers/pan2017-convex-hulls-for-the-unit/fulltext.md),
Sections 1–3, must remain baselines; its special full-ramp hull premises
must not be generalized to arbitrary ramp parameters.

## 5. Consequence for the next research choice

The three new engines currently have different practical gaps:

1. For affine blocks, find an original model whose **complete** feasible
   domain has bounded connected continuous conservation blocks and whose
   objective has a defensible original growth/projection certificate.
   Merely extracting mass-balance rows from a nonlinear process model is
   insufficient; a priced two-variable split is too elementary to justify
   the machinery.
2. For lattice catalogs, locate a native finite-state application with
   useful small **actual signed aggregate range** and no stronger scalar
   elimination or standard unsigned resource-DP explanation. Neither the
   inspected integer-control resource nor continuous unit dispatch
   supplies that evidence.
3. For guarded recourse, a complete small energy-bank LP artifact with
   original segment/safety data would make a concrete next validation
   target. It should be compared first with direct eight-mode LP
   enumeration and ordinary parametric LP, and only then with a larger
   coupled scheduling master. The unresolved gain is reuse and coupling,
   not correctness of a fixed three-binary LP solve.

These are research-selection findings, not impossibility claims or an
exhaustive repository survey. No new mapping here should be promoted
without the two scoped non-author checks required by the user.

## 6. Evidence and command record

[source-manifest.json](../checks/continuation_native_applicability/source-manifest.json)
records accepted-source/binding hashes, native-model bytes, original-PDF
hashes and bounded read locators. The owned snapshots and PDF extracts
preserve what was inspected; they do not constitute independent reviews
of the full papers. Two read-only helpers checked the native heat-exchanger
and unit-commitment equations, respectively. I reread the consequential
native rows and Yang p.38 and independently inspected the Baader and
Severitt equations and their PDF passages.

Targeted commands used `cat`, bounded `sed -n`, `rg --files` and `rg -n`
for the named sources; `pdftotext -layout` for the recorded physical
pages; and `pdftoppm` plus local image inspection for Baader SI (S5).
One exploratory `pdftotext` invocation mistakenly targeted a Markdown
fulltext and failed; no conclusion relies on that failed extraction.
The actual PDF extracts used here succeeded.

The owned source-check command validates current accepted hashes, native
affine-row component counts, Table 2/S5 capacity arithmetic and the
source-derived full and locally capped integer-control resource ranges.
The historical author checker scanned all first forty GMS rows, including
inequalities; its component count happened to agree. The current checker
explicitly selects the 28 `=E=` rows and excludes the twelve `=G=` rows.
Original author bytes and results remain preserved in the parent repair
checkpoint rather than relabeled as an equality-only historical run.
Its outputs are finite
source/arithmetic checks, not empirical performance or proof review.
No complete model was solved, no new solver was implemented, and no
project-wide verification or CI inspection was performed.
