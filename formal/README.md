# Lean proofs for the MINLP supplements

This library checks mathematical claims about families of optimization problems.
For example, [the book-cut theorem](Minlp/BandForms.lean) works for **every**
strictly increasing positive quadruple of thresholds. [The pricing proof](Minlp/BandPricing.lean)
then minimizes over scales for a fixed embedding. No benchmark solutions are inputs
to either theorem.

## Coverage

[Supplement C](https://sergey-gusev94.github.io/minlp-bench/supplement-c.pdf)
connects the mathematical statements in Supplements A and B to Lean declarations.
It covers all 56 measured topics and 27 unmeasured theory chapters. Its
[catalogue](../report/verification.tex) gives the scope of each proof, including
any hypothesis or part of the written argument that a user of the result
must check separately.

The counts below include theorems, propositions, lemmas and corollaries
from the topic chapters and their appendices. The rows for Supplement A
use the primary contribution label in each topic’s `meta.json`.

| Collection and contribution | Chapters | Numbered results |
| --- | ---: | ---: |
| A · New results | 12 | 48 |
| A · Generalizations | 4 | 14 |
| A · Combinations | 11 | 52 |
| A · Applications to new model classes | 3 | 5 |
| A · Known methods | 26 | 102 |
| B · Theory | 27 | 61 |
| **Total** | **83** | **282** |

In addition, the [numerical safety section](../report/chapters/numerical-safety.tex)
of Supplement A has 11 shared lemmas. The [verification notes](../report/chapters/numerical-safety-lean.tex)
identify the error and rounding assumptions each one uses.

The [measured decisions](../report/decisions.csv) include 43 topics
[merged](../PROTOCOL.md#6-merging) into at least one solver. Of these, 40
were enabled by default in at least one solver and three were available
only behind a switch. The proofs also cover mathematical results from
all 13 measured topics that neither solver adopted.

Among those 43, the primary labels identify ten new results, one generalization,
nine combinations and three applications. Of the 20 classified primarily as
known methods, three also carry a new-result label. These are the
[network delivery bound](Minlp/MixingNetwork.lean), the
[tighter radial Hessian bound](Minlp/Matern.lean) and the
[projection of a lifted row](Minlp/OneHotRLT.lean).
The [pedigree reformulation](Minlp/Pedigree.lean), classified primarily as
a combination, also carries a new-result label. Counting both primary and
secondary labels, 14 of the 43 include a new result.
Including generalizations and combinations brings the count to 30,
and including applications to new model classes brings it to 34. The
remaining nine carry only the known-method label. These labels report the
authors’ assessments. Lean verifies the mathematics. Priority is a separate
question.

Across all 56 measured topics, 17 have a primary or secondary new-result label.
All 17 are covered. In particular, the
[four-cycle proof](Minlp/EnergyCycle.lean) covers a secondary contribution
in the finite energy chapter. The [matching proof](Minlp/MatchingCertificate.lean)
covers an application to a new model class. Both chapters have the primary
label “known method”.

### What a proof covers

A catalogue entry can link to several proofs. For example, exactness of a
search, the number of calls it makes and the bit lengths of its inputs
are separate results. An operation count has a cost model. The
[bordered matrix proof](Minlp/BorderedZWork.lean) bounds schoolbook work
on rationals given indexed data. The
[activation proof](Minlp/ActivationWorkEncoding.lean) also bounds the size
of its certificates, but a time bound for invoking a linear or convex
quadratic programming algorithm still needs the stated external cost
hypothesis. The [linking proof](Minlp/LinkingWorkPolynomial.lean) makes
such assumptions for operations on algebraic numbers of bounded degree.

The proofs address mathematical models and algorithms. For example,
a theorem starting from residual bounds establishes what follows from
those bounds. Applying it requires checking that the solver computes
valid bounds in the first place. The library does not certify solver
binaries, benchmark results or the novelty of the methods.

### Error bounds and their limits

For [pedigree selection](../report/topics/pedigree-grid/method.tex), the measured
feature uses the sum of absolute rounding errors in two comparisons. The
[directional bound](Minlp/PedigreeGrid.lean) splits that sum into the most
the residual can increase and the most it can decrease from the witness.
The first rules out a better grid index. The second bounds the possible
gap in the original objective. [Sharpness](Minlp/ProvenPedigreeGrid.lean)
shows why a minimum grid index alone cannot certify minimum stored cost.

For [finite energy covers](../report/topics/finite-energy-cover/details.tex),
the [computed row bound](Minlp/IntegerQuadratic.lean) gives the joint
allowance for evaluation and threshold errors. The
[cancellation example](Minlp/EnergyCoverRows.lean) proves that an exact
polynomial can have a violation exceeding the margin even when rounding
the original expression to nearest gives zero.

### Semidefinite lifts

[Proof notes](HullProofs.md) explain how the two hull arguments work.
The [rank-four allocation theorem](Minlp/ScaleHulls.lean) rules out a
finite semidefinite lift both with and without caps. The
[signed-graph classification](Minlp/SignedClassification.lean) gives
necessary and sufficient conditions for every finite simple graph.

The [proof of nonliftability](Minlp/ScaleObstruction.lean) uses
finite-dimensional separation and growth rates of real sequences.
The [joint leaf theorem](Minlp/LeafConclusion.lean) proves exactness
for any finite number of leaves given the full leaf moment hull.
For three leaves, [that hull has a finite lift](Minlp/SignedSmall.lean).
The proof supplies the three-leaf star construction and both obstructions
required by the [component reduction](Minlp/SignedComponentsLift.lean).

## Build and check

Use [Elan](https://github.com/leanprover/elan) and run from the repository root.
The [toolchain](lean-toolchain) and [Lake manifest](lake-manifest.json) pin Lean and
mathlib to 4.35.0. The first build needs the dependencies and their compiled cache.

```sh
cd formal
export LEAN_NUM_THREADS=3
lake exe cache get
lake build
lake env lean -j1 -DwarningAsError=true Audit.lean
python3 ../tools/proof_index.py --check-lean
```

To work on one proof, use a target such as `lake build +Minlp.BooleanWidth`.
[Minlp.lean](Minlp.lean) imports the entire library. [Audit.lean](Audit.lean)
checks that it includes every Lean file directly under `Minlp/` and inspects the
transitive axiom dependencies of all their declarations, including private lemmas.
The only allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.
The check rejects proof placeholders and new axioms. A theorem’s hypotheses
remain part of its statement and need separate review.

The final command uses [ProofLinks.lean](ProofLinks.lean) to look up each
linked theorem in the compiled library. It checks the module, public name
and source line, and flags catalogue entries without a theorem link.

For a second check, run `LEAN_NUM_THREADS=2 lake env leanchecker -v Minlp`.
This replays the compiled declarations of each module with Lean’s kernel,
starting from that module’s imports.

## How to read the index

The first link in each row opens the mathematical statement in the report.
The scope link opens the chapter’s verification notes, with one entry for
each numbered result. The module links open the main proofs. “Related files”
lists supporting modules. The [proof expositions](../report/chapters/arguments.tex)
in Supplement C explain four derivations and compare them with the chapters.

A useful starting point is `upper` in [BooleanWidth](Minlp/BooleanWidth.lean).
The proof needs only the degree bound into the preceding level. The lower bound
in `sharp` is for orders that finish each level before starting the next.

## A · New results

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Book cuts for bounded quadratic stars](../report/topics/book-star-cuts/method.tex) | [Scope](../report/topics/book-star-cuts/lean.tex) | [BandForms](Minlp/BandForms.lean)<br>[BandCuts](Minlp/BandCuts.lean)<br>[BandPricing](Minlp/BandPricing.lean)<br>[BandSeparation](Minlp/BandSeparation.lean)<br>[Related files](#book-star-cuts) | `band_family` proves copositivity and failure of an SPN decomposition for every ordered set of four positive thresholds. `both_families`, `pricing` and `strict_separation` give cut validity, exact scale minimization for a fixed embedding and strict separation from Shor and McCormick. |
| [Exact Boolean optimization](../report/topics/boolean-exact/method.tex) | [Scope](../report/topics/boolean-exact/lean.tex) | [BooleanWidth](Minlp/BooleanWidth.lean)<br>[BooleanDP](Minlp/BooleanDP.lean)<br>[SpinReduction](Minlp/SpinReduction.lean)<br>[Related files](#boolean-exact) | `component_width` proves the path and cycle ordering bound. `upper` proves width at most k + 1 under the weaker one-sided degree condition. `sharp` gives matching lower bounds for level orders under additional hypotheses. `optimal` and `level_tables` cover recovery and state counts, including global flip symmetry. `span` and `minimum` prove the parity quotient bound and lift. `fix_field` and `fix_edge` give both strict fixing rules. |
| [Whole-expression composite bounds](../report/topics/composite-envelopes/method.tex) | [Scope](../report/topics/composite-envelopes/lean.tex) | [ScalarCover](Minlp/ScalarCover.lean)<br>[RadialKernels](Minlp/RadialKernels.lean)<br>[QuadraticBox](Minlp/QuadraticBox.lean)<br>[ProvenCompositeEnvelopes](Minlp/ProvenCompositeEnvelopes.lean) | `support` and `limit` prove validity and convergence for shrinking enclosures. `hessian_bound` holds through the kernel center. `signed_taylor` gives a cubic error for the whole sum. `exists_minimizing_candidate` and `candidate_count` justify at most 3^d face candidates. |
| [Bounds from exclusive geometric regions](../report/topics/exclusive-region-points/method.tex) | [Scope](../report/topics/exclusive-region-points/lean.tex) | [ExclusiveRegions](Minlp/ExclusiveRegions.lean)<br>[ExclusiveRegionCover](Minlp/ExclusiveRegionCover.lean)<br>[ExclusiveRegionWork](Minlp/ExclusiveRegionWork.lean)<br>[ProvenExclusiveRegionPoints](Minlp/ProvenExclusiveRegionPoints.lean) | `relaxed_zero`, `occupied_floor`, `exact_joint` and `completion` give the relaxation gap, occupied-set bound, attained support dual on compact convex sets and pruning rule. |
| [Exact search on finite images and rational fibers](../report/topics/finite-fibers/method.tex) | [Scope](../report/topics/finite-fibers/lean.tex) | [FiniteImages](Minlp/FiniteImages.lean)<br>[FiniteFibersWork](Minlp/FiniteFibersWork.lean)<br>[ProvenFiniteFibers](Minlp/ProvenFiniteFibers.lean) | `laurent_image`, `card_search`, `lift_search` and `quadratic_fibers` cover exact decoding, at most two left values per right value, unique triangular lifts, integer interval intersections and minimizer recovery. |
| [Ordered-grid assignment counts](../report/topics/grid-counts/method.tex) | [Scope](../report/topics/grid-counts/lean.tex) | [OrderedCounts](Minlp/OrderedCounts.lean)<br>[GreedyAllocation](Minlp/GreedyAllocation.lean)<br>[ProvenGridCounts](Minlp/ProvenGridCounts.lean) | `integer_distance` and `grid_reduction` give the sharp distance floor and a block assignment attaining it for each count vector. `greedy_assignment` and `Run.optimal` allow arbitrary ties. |
| [Tours through ellipsoidal neighborhoods](../report/topics/neighborhood-tours/method.tex) | [Scope](../report/topics/neighborhood-tours/lean.tex) | [NeighborhoodTours](Minlp/NeighborhoodTours.lean)<br>[ProvenNeighborhoodTours](Minlp/ProvenNeighborhoodTours.lean) | `star_floor`, `cutoff`, `location_dual_attained` and `leaf_dual_from_stars` cover both bounds, pruning and optimal support directions for a fixed tour. |
| [Nuclear-model eigenvalue bound](../report/topics/nuclear-root-bounds/method.tex) | [Scope](../report/topics/nuclear-root-bounds/lean.tex) | [TerminalBound](Minlp/TerminalBound.lean)<br>[Depletion](Minlp/Depletion.lean)<br>[TerminalBands](Minlp/TerminalBands.lean)<br>[ProvenNuclearRootBounds](Minlp/ProvenNuclearRootBounds.lean) | `type_caps`, `copy_cap`, `amount_cap` and `peaking` give the three reload bounds and the terminal eigenvalue estimate. `logarithmic_bound` and `rational_bound` cover depletion. `robust_peak` and `priced_peak` allow signed powers under supplied residual and fuel bounds. |
| [Packing floors from consecutive windows and subset chains](../report/topics/packing-floors/method.tex) | [Scope](../report/topics/packing-floors/lean.tex) | [ThreeCenters](Minlp/ThreeCenters.lean)<br>[PackingWindows](Minlp/PackingWindows.lean)<br>[ProvenPackingFloors](Minlp/ProvenPackingFloors.lean) | `least_span` and `span_formula` give the sharp three-center result with attainment. `composition`, `order_bound`, `pair_chains` and `area_floor` cover unequal margins, subset recursion and coupling between axes. Oler’s separate classical bound is outside this result. |
| [Dense resource bands](../report/topics/resource-band/method.tex) | [Scope](../report/topics/resource-band/lean.tex) | [ResourceBand](Minlp/ResourceBand.lean)<br>[ProvenResourceBand](Minlp/ProvenResourceBand.lean)<br>[ResourceBandAlgorithm](Minlp/ResourceBandAlgorithm.lean)<br>[ResourceBandWork](Minlp/ResourceBandWork.lean) | `unique_digits`, `occurs_ceil_floor`, `window` and `at_most_three` handle carries, clipping and ties. `optimal_with_rows` transfers a retained minimizer satisfying all original rows. |
| [Termwise joint curvature of rational-log and entropy blocks](../report/topics/termwise-convexity/method.tex) | [Scope](../report/topics/termwise-convexity/lean.tex) | [LogCurvature](Minlp/LogCurvature.lean)<br>[RationalLog](Minlp/RationalLog.lean)<br>[SignedBlocks](Minlp/SignedBlocks.lean)<br>[ProvenTermwiseConvexity](Minlp/ProvenTermwiseConvexity.lean) | `concaveOn_iff` proves necessity and sufficiency including boundary points. `finite_box` and `right_ray` reduce the rational test to affine and quadratic tests, with the saturation specialization. `sum_convex` and `entropy` cover signed sums and positive affine inputs. |
| [Exact objective cells for interchangeable integer patterns](../report/topics/trim-loss-cells/method.tex) | [Scope](../report/topics/trim-loss-cells/lean.tex) | [PatternEncoding](Minlp/PatternEncoding.lean)<br>[PatternCells](Minlp/PatternCells.lean)<br>[ProvenTrimLossCells](Minlp/ProvenTrimLossCells.lean) | `decode_iff`, `caps_iff`, `cells`, `optimum` and `search` connect verified local tables, pattern lifts, sorted capacities, prefix fees and finite enumeration, including excess and capacity tests. |

## A · Generalizations

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Cardinality residual core](../report/topics/cardinality-core/method.tex) | [Scope](../report/topics/cardinality-core/lean.tex) | [CardinalityCore](Minlp/CardinalityCore.lean)<br>[CardinalityCoreRandom](Minlp/CardinalityCoreRandom.lean)<br>[CardinalityCoreWork](Minlp/CardinalityCoreWork.lean)<br>[ProvenCardinalityCore](Minlp/ProvenCardinalityCore.lean) | `count_slice`, `core_enumeration` and `recover` give the reduction and reconstruction. `proposal_iff` proves triple coverage for any positive budget b using a sample of min(n, b + 3) vertices. |
| [Constrained ordered counts](../report/topics/constrained-counts/method.tex) | [Scope](../report/topics/constrained-counts/lean.tex) | [OrderedCounts](Minlp/OrderedCounts.lean)<br>[ProvenConstrainedCounts](Minlp/ProvenConstrainedCounts.lean) | `block_reduction` covers group-specific signed profiles, Monge unary costs and count restrictions. `frontier_optimal` proves exact prefix optimization with two-level rows. |
| [Count-frontier dynamic programming](../report/topics/count-frontier/method.tex) | [Scope](../report/topics/count-frontier/lean.tex) | [CountFrontier](Minlp/CountFrontier.lean)<br>[ProvenCountFrontier](Minlp/ProvenCountFrontier.lean) | `normalize`, `recurrence`, `parent_bag`, `tree_recurrence` and `optimum` handle signed totals, traceback and elimination on a valid decomposition. |
| [Certified pump flow floors and station loss tangents](../report/topics/pump-floors/method.tex) | [Scope](../report/topics/pump-floors/lean.tex) | [PumpFloors](Minlp/PumpFloors.lean)<br>[ProvenPumpFloors](Minlp/ProvenPumpFloors.lean) | `price_le`, `row`, `station`, `station_accepted` and `volume` prove isolated pump and station bounds, including interval certification, tangent losses and supplied residual allowances. |

## A · Combinations

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Binary quadratic optimization on interaction-count forests](../report/topics/binary-count-forest/method.tex) | [Scope](../report/topics/binary-count-forest/lean.tex) | [CountForest](Minlp/CountForest.lean)<br>[ProvenBinaryCountForest](Minlp/ProvenBinaryCountForest.lean) | Twin classes, signed count reduction and cheapest lift feed the subtree messages. `subtree_optimum`, `traceback`, `work`, `attainer` and `carrier` give optimality, work and recovery. |
| [Certified facility Lagrangian root bounds](../report/topics/facility-lagrangian/method.tex) | [Scope](../report/topics/facility-lagrangian/lean.tex) | [FacilityBounds](Minlp/FacilityBounds.lean)<br>[ProvenFacilityLagrangian](Minlp/ProvenFacilityLagrangian.lean) | `product_pricing` and `flow_pricing` cover both endpoint reductions and prefix search. `lp_dual` and `certificate` give the master bound and optimality test. Error bounds take certified residuals as inputs. |
| [Finite images of nonlinear expressions and bounded products](../report/topics/finite-log-images/method.tex) | [Scope](../report/topics/finite-log-images/lean.tex) | [FiniteLog](Minlp/FiniteLog.lean)<br>[ProvenFiniteLogImages](Minlp/ProvenFiniteLogImages.lean) | `table_hull`, `partition_hull`, `two_values` and `numerical_lift` prove the shared-table and product descriptions, the two-value equivalence and simultaneous lifting under the stated error bands. |
| [Integer graph-square infeasibility](../report/topics/integer-energy/method.tex) | [Scope](../report/topics/integer-energy/lean.tex) | [IntegerEnergy](Minlp/IntegerEnergy.lean)<br>[ProvenIntegerEnergy](Minlp/ProvenIntegerEnergy.lean) | `decomposition`, `domain_bound`, `integrality_slack` and `no_accepted` prove the integer domain and near-integer exclusions. `computed_infeasible` requires explicit error bounds. |
| [Rectilinear location-allocation floors and partition certificates](../report/topics/location-allocation/method.tex) | [Scope](../report/topics/location-allocation/lean.tex) | [LocationAllocation](Minlp/LocationAllocation.lean)<br>[PartitionDP](Minlp/PartitionDP.lean)<br>[LocationAllocationErrors](Minlp/LocationAllocationErrors.lean)<br>[ProvenLocationAllocation](Minlp/ProvenLocationAllocation.lean) | `grid_minimizer`, `single_source`, `split_floor` and `transport_prices` handle both assignment models. The anchored recurrence includes the exact candidate count. `float_minimum` assumes per-operation rounding bounds. |
| [Rounded deep-pedigree lattice lifting](../report/topics/pedigree-deep/method.tex) | [Scope](../report/topics/pedigree-deep/lean.tex) | [Pedigree](Minlp/Pedigree.lean)<br>[ProvenPedigreeDeep](Minlp/ProvenPedigreeDeep.lean) | `rounded`, `inverse_certificate`, `weighted_gap`, `extension` and `returned_bound` give the rounded lattice lift, weighted interpolation error and return guarantee under the specified tolerances. |
| [Certified integer-square pedigree lifting](../report/topics/pedigree-lifting/method.tex) | [Scope](../report/topics/pedigree-lifting/lean.tex) | [Pedigree](Minlp/Pedigree.lean)<br>[ProvenPedigreeLifting](Minlp/ProvenPedigreeLifting.lean) | `square_hull`, `exact_projection`, `proposer`, `joint_hull`, `lifted_tolerance` and `transport` cover recognition, integrality, joint epigraphs and certification from exact identities. |
| [Quadratic path cuts](../report/topics/quadratic-path-cuts/method.tex) | [Scope](../report/topics/quadratic-path-cuts/lean.tex) | [PathCuts](Minlp/PathCuts.lean)<br>[ProvenQuadraticPathCuts](Minlp/ProvenQuadraticPathCuts.lean) | `copositive`, `valid`, `uniform_minimum` and `strict_separation` establish path-cut validity, exact uniform pricing and separation even with consistent triple laws. |
| [Rectangle layouts with separable costs](../report/topics/rectangle-layouts/method.tex) | [Scope](../report/topics/rectangle-layouts/lean.tex) | [RectangleLayout](Minlp/RectangleLayout.lean)<br>[AxisStationary](Minlp/AxisStationary.lean)<br>[AxisOptimality](Minlp/AxisOptimality.lean)<br>[RectanglePublication](Minlp/RectanglePublication.lean)<br>[FiniteFarkas](Minlp/FiniteFarkas.lean)<br>[Related files](#rectangle-layouts) | `exact_decoding` and `canonical_cover` justify the reduction. `strong_duality` gives finite maximizing multipliers on every nonempty axis polytope, including dependent active rows. `termination`, `frontier_lower` and `complete_rounded` cover the search with rechecked witnesses. `publish` transfers the gap through objective scaling. |
| [Reflection sections and wider-window exact search](../report/topics/reflection-rescue/method.tex) | [Scope](../report/topics/reflection-rescue/lean.tex) | [Walsh](Minlp/Walsh.lean)<br>[Reflection](Minlp/Reflection.lean)<br>[ReflectionWindow](Minlp/ReflectionWindow.lean)<br>[Related files](#reflection-rescue) | `full_group` gives the exact integer Walsh test at any degree. `optimal_reduction` chooses a section of least reach. `solve` proves the window recurrence recovers a cube minimizer, with state and traceback counts and a separate carrier lift. |
| [Station-pattern certificates for shared-service assignment](../report/topics/shared-service-models/method.tex) | [Scope](../report/topics/shared-service-models/lean.tex) | [StationPatterns](Minlp/StationPatterns.lean)<br>[ProvenSharedServiceModels](Minlp/ProvenSharedServiceModels.lean)<br>[SharedServiceErrors](Minlp/SharedServiceErrors.lean) | `exact_value`, `pricing`, `threshold` and `certificate` give station feasibility and optimality with complete lists and exact optimization over them. For nonempty columns and a feasible master, [`master`](Minlp/PartitionPatternsLP.lean) also supplies the matching LP prices needed by `partition_supremum`. |

## A · Applications to new model classes

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Conditional shared-service perspective cuts](../report/topics/shared-service-conditional/method.tex) | [Scope](../report/topics/shared-service-conditional/lean.tex) | [ConditionalService](Minlp/ConditionalService.lean)<br>[ConditionalServiceBounds](Minlp/ConditionalServiceBounds.lean)<br>[ServiceHullRational](Minlp/ServiceHullRational.lean)<br>[ProvenSharedServiceConditional](Minlp/ProvenSharedServiceConditional.lean) | `block_iff` and `perspective_iff` treat all four encodings. `tangent_family` and `exact_cut` establish the joint cuts. `accepted` and `stored` account for selector displacement, source residuals and row rounding given error bounds. |
| [Diagonal attainment](../report/topics/diagonal-attainment/method.tex) | [Scope](../report/topics/diagonal-attainment/lean.tex) | [DiagonalAttainment](Minlp/DiagonalAttainment.lean)<br>[DiagonalSearch](Minlp/DiagonalSearch.lean)<br>[ProvenDiagonalAttainment](Minlp/ProvenDiagonalAttainment.lean) | `average_le` and `attainment` reduce the search to the diagonal for any common finite positive domain and any shared coordinate cost. `strict_certificate` proves uniqueness from strict enclosures. `log_tail` and `exp_tail` give series error bounds. |
| [Perspective cuts for exclusive shared service](../report/topics/shared-service-perspective/method.tex) | [Scope](../report/topics/shared-service-perspective/lean.tex) | [ServiceHull](Minlp/ServiceHull.lean)<br>[ServiceHullRational](Minlp/ServiceHullRational.lean)<br>[ConditionalServiceBounds](Minlp/ConditionalServiceBounds.lean)<br>[ProvenSharedServicePerspective](Minlp/ProvenSharedServicePerspective.lean) | `interval_hull`, `closed` and `family_iff` characterize the closed hull of an isolated exclusive block by independent supports. `capacity_hull`, `touching` and `cone_lift` cover the rational model with inactive modes and an optional service cap. |

## A · Known methods

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Acceptance-containing mixing delivery bounds](../report/topics/mixfix/method.tex) | [Scope](../report/topics/mixfix/lean.tex) | [Mixing](Minlp/Mixing.lean)<br>[MixingNetwork](Minlp/MixingNetwork.lean)<br>[ProvenMixfix](Minlp/ProvenMixfix.lean) | `Hull.sound` and `exact_exclusion` cover exact quality propagation. `deficit` and `delivery_cap` allow residuals. `network`, `aggregate` and `contradiction` cancel internal flows and bound total delivery even with cycles and zero inventory. |
| [Allocation projection and source-preserving on/off separation](../report/topics/allocation-projection/method.tex) | [Scope](../report/topics/allocation-projection/lean.tex) | [AllocationProjection](Minlp/AllocationProjection.lean)<br>[AllocationProjectionPaid](Minlp/AllocationProjectionPaid.lean)<br>[AllocationProjectionQuadratic](Minlp/AllocationProjectionQuadratic.lean)<br>[AllocationProjectionSearch](Minlp/AllocationProjectionSearch.lean)<br>[Related files](#allocation-projection) | `complete_bank` and `aggregate_bank` prove capped duality including endpoints. `rational_flows` and `master` give recovery. `coarse_le`, `marginal_le` and `trace_iff` prove both search bounds and completeness. `paid_root` covers source and cost allowances. |
| [Binary aliases from endpoint rows and strict objective dominance](../report/topics/binary-aliases/method.tex) | [Scope](../report/topics/binary-aliases/lean.tex) | [BinaryAliasSafety](Minlp/BinaryAliasSafety.lean)<br>[BinaryAliases](Minlp/BinaryAliases.lean)<br>[SpinReduction](Minlp/SpinReduction.lean)<br>[ProvenBinaryAliases](Minlp/ProvenBinaryAliases.lean) | `endpoint`, `forced`, `substitution` and `chain` prove the identities and preserve minimizers through elimination. `length_le` bounds the number of reductions. `transfer` allows a supplied movement and evaluation error budget. |
| [Certified chordal Shor root bounds](../report/topics/chordal-shor/method.tex) | [Scope](../report/topics/chordal-shor/lean.tex) | [ChordalShor](Minlp/ChordalShor.lean)<br>[ChordalShorBounds](Minlp/ChordalShorBounds.lean)<br>[ChordalShorCompletion](Minlp/ChordalShorCompletion.lean)<br>[ChordalShorDuality](Minlp/ChordalShorDuality.lean)<br>[ChordalShorElimination](Minlp/ChordalShorElimination.lean)<br>[ChordalShorSlater](Minlp/ChordalShorSlater.lean)<br>[Related files](#chordal-shor) | `repair`, `charge_once`, `checked_bound` and `infeasible` certify matrix repair, bounds and infeasibility. `completion`, `dense_values` and `strong_duality` prove the chordal reduction and price attainment under a perfect elimination order, explicit norm rows and the stated Slater conditions. |
| [Certified dual-gap budgets for integer quadratics](../report/topics/dual-gap-budgets/method.tex) | [Scope](../report/topics/dual-gap-budgets/lean.tex) | [DualGap](Minlp/DualGap.lean)<br>[DualGapAllowances](Minlp/DualGapAllowances.lean)<br>[DualGapSearch](Minlp/DualGapSearch.lean)<br>[ProvenDualGapBudgets](Minlp/ProvenDualGapBudgets.lean) | `identity`, `lag_minimum` and `lower_bound` use a certified factorization and one multiplier vector. `skip_safe`, `enumerate_iff` and `prefix_count` cover pruning and enumeration. `paid_of_rounding` and `unique_optimum` handle allowances and fixing. |
| [Certified frustrated-cycle bounds and rows](../report/topics/frustrated-cycles/method.tex) | [Scope](../report/topics/frustrated-cycles/lean.tex) | [FrustratedCycles](Minlp/FrustratedCycles.lean)<br>[FrustratedMW](Minlp/FrustratedMW.lean)<br>[FrustratedPacking](Minlp/FrustratedPacking.lean)<br>[FrustratedRows](Minlp/FrustratedRows.lean)<br>[FrustratedTolerance](Minlp/FrustratedTolerance.lean)<br>[FrustratedWalks](Minlp/FrustratedWalks.lean)<br>[Related files](#frustrated-cycles) | `cycles`, `chords`, `separation_oracle` and `equivalent` connect odd-mask cuts, double-cover separation and multiset packing. `approximation` proves the factor for a completed exact run under the routing and cutoff conditions. `exact_bound` and `safe_bound` handle pricing and tolerances. |
| [Certified low-dimensional box bounds](../report/topics/low-dimension-engine/method.tex) | [Scope](../report/topics/low-dimension-engine/lean.tex) | [LowBox](Minlp/LowBox.lean)<br>[LowBoxRadial](Minlp/LowBoxRadial.lean)<br>[LowBoxSearch](Minlp/LowBoxSearch.lean)<br>[Matern](Minlp/Matern.lean)<br>[MaternSum](Minlp/MaternSum.lean)<br>[RadialKernels](Minlp/RadialKernels.lean)<br>[QuadraticBox](Minlp/QuadraticBox.lean)<br>[Related files](#low-dimension-engine) | `taylor`, `faces` and `cubic_cell` certify interval and Taylor bounds. `hessian_lipschitz` proves the tighter Matérn constant a³/3 + 22a∣b − a²/3∣ through the center. `lifted_cell` combines this with face bounds for signed sums and offsets. `cover` and `stop_carrier` certify the reported gap when the stopping test passes. |
| [Certified lower bounds for fixed-outline block layouts](../report/topics/dissection-layouts/method.tex) | [Scope](../report/topics/dissection-layouts/lean.tex) | [Dissection](Minlp/Dissection.lean)<br>[DissectionTiling](Minlp/DissectionTiling.lean)<br>[ProvenDissectionLayouts](Minlp/ProvenDissectionLayouts.lean) | `accepted_code`, `pair_floor`, `safe` and `refute` handle rounding, separation and multiplier bounds. `frontier`, `exhausted` and `publish` give interrupted and completed bounds with allowances. `tiling` and `rigid` cover zero slack. |
| [Certified partition pattern proofs](../report/topics/partition-patterns/method.tex) | [Scope](../report/topics/partition-patterns/lean.tex) | [PartitionPatterns](Minlp/PartitionPatterns.lean)<br>[PartitionPatternsBlock](Minlp/PartitionPatternsBlock.lean)<br>[PartitionPatternsDominance](Minlp/PartitionPatternsDominance.lean)<br>[PartitionPatternsEnum](Minlp/PartitionPatternsEnum.lean)<br>[PartitionPatternsLP](Minlp/PartitionPatternsLP.lean)<br>[PartitionPatternsPair](Minlp/PartitionPatternsPair.lean)<br>[PartitionPatternsSafety](Minlp/PartitionPatternsSafety.lean)<br>[StationPatterns](Minlp/StationPatterns.lean)<br>[FiniteFarkas](Minlp/FiniteFarkas.lean)<br>[Related files](#partition-patterns) | `pair_to_cover` and `exact_cover` prove both encodings. `master` and `rational_supremum` derive price bounds from feasibility and nonempty columns. `search_exact`, `count`, `filter_column`, `exact_search` and `exact_finish` cover enumeration, pruning and publication. |
| [Complete finite covers from integer energy rows and binary flows](../report/topics/finite-energy-cover/method.tex) | [Scope](../report/topics/finite-energy-cover/lean.tex) | [EnergyCover](Minlp/EnergyCover.lean)<br>[EnergyCycle](Minlp/EnergyCycle.lean)<br>[EnergyCycleSearch](Minlp/EnergyCycleSearch.lean)<br>[Related files](#finite-energy-cover) | `certificate`, `midpoint_row`, `carrier`, `chords` and `verifier_margin` prove the finite covers, exact binary extensions and residual bounds. `fourcycle`, `resource_iff` and `optimal` give the four-cycle reduction and implicit search. `sharp_four`, `sharp_six` and `work` cover sharpness and the operation model. |
| [Concave rank-one cardinality](../report/topics/concave-cardinality/method.tex) | [Scope](../report/topics/concave-cardinality/lean.tex) | [ConcaveCount](Minlp/ConcaveCount.lean)<br>[ConcaveCountSweep](Minlp/ConcaveCountSweep.lean)<br>[ConcaveSweepWork](Minlp/ConcaveSweepWork.lean)<br>[ProvenConcaveCardinality](Minlp/ProvenConcaveCardinality.lean) | `recognition`, `extrema` and `chord_scan` cover the rank-one reduction and the secant test. `prefix_coverage`, `sweep` and `optimal` handle simultaneous crossings, ties and count intervals. `event_bound` and `cut_bound` bound the work. |
| [Conditioned assignment floors and DAG path search](../report/topics/onehot-transport-floor/method.tex) | [Scope](../report/topics/onehot-transport-floor/lean.tex) | [TransportFloorGrid](Minlp/TransportFloorGrid.lean)<br>[TransportFloorPaid](Minlp/TransportFloorPaid.lean)<br>[TransportFloorPath](Minlp/TransportFloorPath.lean)<br>[TransportFloorSpan](Minlp/TransportFloorSpan.lean)<br>[Related files](#onehot-transport-floor) | `conditioned` and `master` derive the assignment floor. `northwest_optimal`, `completion` and `dual_prices` justify the rank-one greedy rule. `bellman`, `conditional_exact`, `optimal` and `span` cover path conditioning, pruning and the capacity span bound. |
| [Determinant and permanent matching certificates](../report/topics/matching-certificate/method.tex) | [Scope](../report/topics/matching-certificate/lean.tex) | [MatchingCertificate](Minlp/MatchingCertificate.lean)<br>[MatchingTable](Minlp/MatchingTable.lean)<br>[MatchingCertificateSearch](Minlp/MatchingCertificateSearch.lean)<br>[Related files](#matching-certificate) | `table` and `sharp` give determinant and permanent bounds and witnesses for every order at least four with up to five excess ones. `lower_bound` proves the certificate. `Placement.complete` and `Placement.state_bound` cover placement with parity and two resource intervals. Additional constraints can exclude the witnesses. |
| [Fractional objectives and certified homogenization](../report/topics/ratio-objectives/method.tex) | [Scope](../report/topics/ratio-objectives/lean.tex) | [RatioObjectives](Minlp/RatioObjectives.lean)<br>[RatioObjectivesBits](Minlp/RatioObjectivesBits.lean)<br>[RatioObjectivesProduction](Minlp/RatioObjectivesProduction.lean)<br>[OnOffHull](Minlp/OnOffHull.lean)<br>[Related files](#ratio-objectives) | `homogenize`, `one_sided` and `project_integer` prove the transformation and private-bit projection. `certificate`, `exp_enclosure`, `production_ceiling` and `cover` prove signed bounds and search validity given denominator, row and evaluation bounds. |
| [Integer aggregate rows](../report/topics/integer-aggregate-row/method.tex) | [Scope](../report/topics/integer-aggregate-row/lean.tex) | [IntegerAggregate](Minlp/IntegerAggregate.lean)<br>[ProvenIntegerAggregateRow](Minlp/ProvenIntegerAggregateRow.lean) | `Row.ofSquare`, `Row.primitive` and `Row.aggregate` recover the primitive aggregate. `rounded_roots`, `Row.valid`, `Row.infeasible`, `Row.attainable` and `Row.hull` give the exact integer interval and its real convex hull without other constraints. |
| [Objective-grid optimality certificate for pedigree selection](../report/topics/pedigree-grid/method.tex) | [Scope](../report/topics/pedigree-grid/lean.tex) | [PedigreeGrid](Minlp/PedigreeGrid.lean)<br>[Pedigree](Minlp/Pedigree.lean)<br>[ProvenPedigreeGrid](Minlp/ProvenPedigreeGrid.lean) | `nearest_min`, `difference` and `certificate` prove grid rounding and optimality within the residual. `from_backend` explicitly requires the validity of the backend dual bound, which the paper assumes. |
| [One-hot Potts elimination](../report/topics/potts-elimination/method.tex) | [Scope](../report/topics/potts-elimination/lean.tex) | [PottsElimination](Minlp/PottsElimination.lean)<br>[PottsModel](Minlp/PottsModel.lean)<br>[PottsPatterns](Minlp/PottsPatterns.lean)<br>[ProvenPottsElimination](Minlp/ProvenPottsElimination.lean) | `gauge`, `one_hot_iff` and `collect` derive the reduction. `optimal`, `solve` and `quotient` prove traceback for arbitrary elimination orders, including the symmetry quotient. `state_count`, `transitions` and `table_bounds` give table sizes and costs. |
| [Positive monomials in log coordinates](../report/topics/log-space-monomials/method.tex) | [Scope](../report/topics/log-space-monomials/lean.tex) | [LogSpace](Minlp/LogSpace.lean)<br>[LogSpaceAdapters](Minlp/LogSpaceAdapters.lean)<br>[LogSpaceCurvature](Minlp/LogSpaceCurvature.lean)<br>[LogSpaceTables](Minlp/LogSpaceTables.lean)<br>[Related files](#log-space-monomials) | `continuous` proves positive substitution, convexity and objective preservation. `code_hull`, `count_exact` and `decoder_radius` cover discrete graphs. `tube`, `rewritten` and `additive` give the common lift under source error bounds. `physical_convex` proves the curvature test. |
| [Projected hulls of affine operating alternatives](../report/topics/option-zonotopes/method.tex) | [Scope](../report/topics/option-zonotopes/lean.tex) | [OptionZonotopes](Minlp/OptionZonotopes.lean)<br>[OptionZonotopesCert](Minlp/OptionZonotopesCert.lean)<br>[OptionZonotopesNormals](Minlp/OptionZonotopesNormals.lean)<br>[ProvenOptionZonotopes](Minlp/ProvenOptionZonotopes.lean) | `cayley`, `finite_separator`, `candidate_count` and `finite_rows` give the projected hull and finite normal set. `barycentre` and `separates_iff` test improvement over single-variable bounds. `box` and `final_row` transfer the cuts with certified errors. |
| [Reciprocal resource certificates](../report/topics/reciprocal-resource-certificate/method.tex) | [Scope](../report/topics/reciprocal-resource-certificate/lean.tex) | [ReciprocalResource](Minlp/ReciprocalResource.lean)<br>[ProvenReciprocalResourceCertificate](Minlp/ProvenReciprocalResourceCertificate.lean) | `decode`, `gap`, `floor` and `attainment` prove the exact resource bound and equality conditions. `first_min`, `generated_links`, `dual` and `optimal` justify price-based selection and certification. `strict_gap` shows the test can be inconclusive. |
| [Shared polar products and cone supports](../report/topics/polar-pair-cones/method.tex) | [Scope](../report/topics/polar-pair-cones/lean.tex) | [PolarPairs](Minlp/PolarPairs.lean)<br>[PolarPairsArc](Minlp/PolarPairsArc.lean)<br>[PolarPairsHull](Minlp/PolarPairsHull.lean)<br>[PolarPairsSafety](Minlp/PolarPairsSafety.lean)<br>[Related files](#polar-pair-cones) | `sharing`, `rotated`, `supports` and `separate` prove orientation sharing and cone separation. `switched_hull`, `arc_hull` and `disk_hull` characterize the projections. `switched_allowance` transfers errors and `no_descent` proves first-order degeneracy. |
| [Shared-scalar cubic moment hull cuts](../report/topics/shared-scalar-graphs/method.tex) | [Scope](../report/topics/shared-scalar-graphs/lean.tex) | [CubicMomentHull](Minlp/CubicMomentHull.lean)<br>[CubicMomentSpectrum](Minlp/CubicMomentSpectrum.lean)<br>[CubicMomentSupports](Minlp/CubicMomentSupports.lean) | `atoms` and `hull_iff` prove the odd-degree moment characterization including singular matrices. `two_atoms`, `rows_iff`, `eigenvector_cut` and `stored_row` cover cubic graphs, separation and rounding. `supports_iff` applies to continuous joint graphs. |
| [Small integer quadratic optimization](../report/topics/integer-quadratic/method.tex) | [Scope](../report/topics/integer-quadratic/lean.tex) | [IntegerQuadratic](Minlp/IntegerQuadratic.lean)<br>[IntegerQuadraticError](Minlp/IntegerQuadraticError.lean)<br>[IntegerQuadraticCharges](Minlp/IntegerQuadraticCharges.lean)<br>[ProvenIntegerQuadratic](Minlp/ProvenIntegerQuadratic.lean) | `decomposition`, `budget`, `prune` and `interval` give the exact square and integer bounds. `traversal`, `complete`, `published` and `live` prove optimality and transfer from a completed search with a feasible seed. `native_error` uses the stated arithmetic error model. |
| [Targeted RLT across packing and partition rows](../report/topics/onehot-rlt/method.tex) | [Scope](../report/topics/onehot-rlt/lean.tex) | [OneHotRLT](Minlp/OneHotRLT.lean)<br>[OneHotRLTWitness](Minlp/OneHotRLTWitness.lean)<br>[OneHotRLTWork](Minlp/OneHotRLTWork.lean)<br>[ProvenOneHotRLT](Minlp/ProvenOneHotRLT.lean) | `base_projection` constructs the omitted products for one row. `independent` extends this to disjoint uses and `shared_obstruction` shows why sharing matters. `accepted`, `matching`, `flow` and `zero_optimum` cover margins and fractional witnesses. |
| [Uniform-clique assignment flow](../report/topics/assignment-flow/method.tex) | [Scope](../report/topics/assignment-flow/lean.tex) | [AssignmentFlowRecognition](Minlp/AssignmentFlowRecognition.lean)<br>[AssignmentFlowNetwork](Minlp/AssignmentFlowNetwork.lean)<br>[ShortestAugmentDijkstra](Minlp/ShortestAugmentDijkstra.lean)<br>[Related files](#assignment-flow) | `recognized_iff` tests the clique partition. `solve_recognized` converts the Boolean objective to a unit-capacity flow, decodes the optimum and verifies prices. `ssp`, `bellman` and `Scan.augment` prove optimality after each augmentation and both shortest-path methods. |
| [Written perspectives and private-copy disjunctions](../report/topics/onoff-hull-forms/method.tex) | [Scope](../report/topics/onoff-hull-forms/lean.tex) | [OnOffHull](Minlp/OnOffHull.lean)<br>[OnOffHullCopies](Minlp/OnOffHullCopies.lean)<br>[OnOffHullMargins](Minlp/OnOffHullMargins.lean)<br>[ProvenOnoffHullForms](Minlp/ProvenOnoffHullForms.lean) | `written_convex`, `accepted_support`, `closure` and `gap` cover perspective rows and slice bounds. `compact_exact` proves private-copy elimination and recovery. `shadow` and `weighted_allowance` bound errors given source residuals and derivative bounds. |

## B · Theory

| Report topic | Proofs by statement | Lean modules | Selected results and assumptions |
| --- | --- | --- | --- |
| [Cutoff bounds for every real root of triangular kinetic collocation models](../report/theory/all-root-stage-bounds/method.tex) | [Scope](../report/theory/all-root-stage-bounds/lean.tex) | [StageBounds](Minlp/StageBounds.lean)<br>[Related files](#all-root-stage-bounds) | `cutoff`, `eliminate`, `adjugate_bound`, `box` and `coefficient_bound` bound every real root under the observation, determinant and matrix bounds. `box_bits` also covers the sign test, determinant evaluation, interpolation and scalar bounds with given observation radii and anchor. |
| [Division-free propagation around cycles of bilinear equalities](../report/theory/bilinear-cycle-contractor/method.tex) | [Scope](../report/theory/bilinear-cycle-contractor/lean.tex) | [BilinearCycle](Minlp/BilinearCycle.lean)<br>[ProvenBilinearCycleContractor](Minlp/ProvenBilinearCycleContractor.lean) | `projection` and `finite_intervals` prove retention for closed walks including zero scale, singleton intervals and the endpoint characterization by at most four quadratics. |
| [Exact small-block lifts for PSD constraints with bordered Z-matrix structure](../report/theory/bordered-z-matrix-lifts/method.tex) | [Scope](../report/theory/bordered-z-matrix-lifts/lean.tex) | [BorderedZ](Minlp/BorderedZ.lean)<br>[BorderedZSigns](Minlp/BorderedZSigns.lean)<br>[BorderedZWork](Minlp/BorderedZWork.lean)<br>[ProvenBorderedZMatrixLifts](Minlp/ProvenBorderedZMatrixLifts.lean) | `assembly` gives the PSD equivalence over reals and rationals, including singular blocks, their orders and their count. `polynomial_assembly` bounds the arithmetic and copy costs of producing rational blocks with indexed inputs. |
| [Exact budget-star support with few weight types](../report/theory/budget-star-oracle/method.tex) | [Scope](../report/theory/budget-star-oracle/lean.tex) | [BudgetSearch](Minlp/BudgetSearch.lean)<br>[BudgetSearchSupport](Minlp/BudgetSearchSupport.lean)<br>[LineCellsSearch](Minlp/LineCellsSearch.lean)<br>[Related files](#budget-star-oracle) | `mixed_oracle` and `convex_oracle` reduce the price search to planar cells. `enumerate_eq`, `checks_bound`, `minimize`, `search_exact` and `trials_rational` prove complete enumeration and rational finite search, including degenerate polygons. `jobs_fixed_types`, `hull_support` and `subset_sum_iff` give the counts and corollaries. |
| [One-pass optimum-preserving caps on parallel-unit counts](../report/theory/canonical-count-caps/method.tex) | [Scope](../report/theory/canonical-count-caps/lean.tex) | [CountCaps](Minlp/CountCaps.lean)<br>[ProvenCanonicalCountCaps](Minlp/ProvenCanonicalCountCaps.lean) | `least_counts`, `one_pass`, `minimizer_fixed` and `optimal_iff` give simultaneous caps with monotonicity, idempotence and preservation of every optimum, including idle stages. |
| [Joint hulls of a scalar, a convex anchor and its common-factor products](../report/theory/common-factor-anchor-hulls/method.tex) | [Scope](../report/theory/common-factor-anchor-hulls/lean.tex) | [AnchorMeasure](Minlp/AnchorMeasure.lean)<br>[DoubleAnchorRational](Minlp/DoubleAnchorRational.lean)<br>[DoubleAnchorSweepSeparation](Minlp/DoubleAnchorSweepSeparation.lean)<br>[Related files](#common-factor-anchor-hulls) | `least_law`, `finite_reduction` and `integer_hull_interval` cover arbitrary probability laws and the integer hull. `rational_hull_witness` and `rational_integer_witness` use at most n + 3 and 2n + 4 graph points. `joint_hull`, `rational_membership`, `Sweep.probeCount_le` and `rational_separation` give the square–reciprocal hull, finite scan and exact affine cuts. |
| [Compatible scalar laws for affine inputs and coupled leaves](../report/theory/common-factor-compatible-laws/method.tex) | [Scope](../report/theory/common-factor-compatible-laws/lean.tex) | [CompatibleLaws](Minlp/CompatibleLaws.lean)<br>[AffineLaws](Minlp/AffineLaws.lean)<br>[FiniteStrassen](Minlp/FiniteStrassen.lean)<br>[FiniteStrassenSupport](Minlp/FiniteStrassenSupport.lean)<br>[Related files](#common-factor-compatible-laws) | `center_interval`, `center_square` and `maximal` cover chord geometry, square uniqueness and the staircase law. `finite_strassen` constructs the coupling matrix. `affine_test`, `affine_witness`, `projection_cuts` and `chord_length` prove the affine hull, support bound and cuts. |
| [Exact optimization of common-factor products under a few linking rows](../report/theory/common-factor-linking-oracle/method.tex) | [Scope](../report/theory/common-factor-linking-oracle/lean.tex) | [LinkingModelExact](Minlp/LinkingModelExact.lean)<br>[LinkingPartition](Minlp/LinkingPartition.lean)<br>[LinkingRootsIsolation](Minlp/LinkingRootsIsolation.lean)<br>[Related files](#common-factor-linking-oracle) | `fixed_complete`, `lex_complete` and `candidates_spec` cover degenerate bases and endpoints. `Model.oracle` and `Model.optimum` start from the original data and prove exact search on the set and its hull. The bit-work proof uses a variant with degree at most 4k + 6 for k rows. Integer-domain outputs are rational. |
| [Upper caps for critical positive feedback loops](../report/theory/critical-feedback-caps/method.tex) | [Scope](../report/theory/critical-feedback-caps/lean.tex) | [CriticalFeedback](Minlp/CriticalFeedback.lean)<br>[ProvenCriticalFeedbackCaps](Minlp/ProvenCriticalFeedbackCaps.lean) | `adjusted_unit`, `constant_cap`, `affine_cap` and `no_linear_estimate` give invertibility, both coordinate caps and sharpness with the supplied positive Perron vectors. |
| [Exact one-sided relaxation of cyclic convex graph equalities](../report/theory/cyclic-graph-epigraphs/method.tex) | [Scope](../report/theory/cyclic-graph-epigraphs/lean.tex) | [CyclicEpigraph](Minlp/CyclicEpigraph.lean) | `projection`, `infimum_eq`, `recover_optimizer`, `gap` and `convex_epi` give fixed-point recovery, preservation of the optimum and a quantitative error bound. |
| [Convex lower models from quadratic equality defects](../report/theory/equality-defect-bounds/method.tex) | [Scope](../report/theory/equality-defect-bounds/lean.tex) | [EqualityDefect](Minlp/EqualityDefect.lean)<br>[ProvenEqualityDefectBounds](Minlp/ProvenEqualityDefectBounds.lean) | `model_le`, `convex_model`, `anchor_minimizes`, `product_majorant` and `floor_gap` cover the convex model, its certificate, box restriction and product corrections. |
| [Exact indicator quadratics through activation-mask value covers](../report/theory/indicator-activation-covers/method.tex) | [Scope](../report/theory/indicator-activation-covers/lean.tex) | [ActivationThresholdHeight](Minlp/ActivationThresholdHeight.lean)<br>[ActivationChartsGlobal](Minlp/ActivationChartsGlobal.lean)<br>[ActivationEquality](Minlp/ActivationEquality.lean)<br>[Related files](#indicator-activation-covers) | `planar_iff`, `signed_thresholds` and `sampled_cover` prove the signed-feature construction with ties. `chart_table` and `Model.solve` give the rational bounded-component optimizer and count the checks. `Valid.solve` handles finite mode and mask lists. `zero_iff`, `minimum` and `mask_equality_threshold` cover the one-equality reduction and rational witnesses. |
| [Integer bound-tightening closure for every incumbent cutoff](../report/theory/integer-cutoff-events/method.tex) | [Scope](../report/theory/integer-cutoff-events/lean.tex) | [CutoffEvents](Minlp/CutoffEvents.lean)<br>[CutoffTableWork](Minlp/CutoffTableWork.lean)<br>[ProvenIntegerCutoffEvents](Minlp/ProvenIntegerCutoffEvents.lean) | `all_cutoffs` proves simultaneous closure for all finite cutoffs from at most W + 1 records and 2n(W + 1) face queries. `sharp` proves the limiting example. |
| [Column-area rows for rectangle layouts in a fixed container](../report/theory/layout-column-area-cuts/method.tex) | [Scope](../report/theory/layout-column-area-cuts/lean.tex) | [ColumnArea](Minlp/ColumnArea.lean)<br>[ProvenLayoutColumnAreaCuts](Minlp/ProvenLayoutColumnAreaCuts.lean) | `strip`, `hull_rows`, `strips` and `rows` cover the area estimate, both convex hull rows and local and global tolerance charges. |
| [Envelopes of real-exponent monomials on a ratio wedge](../report/theory/monomial-wedge-envelopes/method.tex) | [Scope](../report/theory/monomial-wedge-envelopes/lean.tex) | [WedgeEnvelopes](Minlp/WedgeEnvelopes.lean)<br>[ProvenMonomialWedgeEnvelopes](Minlp/ProvenMonomialWedgeEnvelopes.lean) | `nonzero`, `degree_zero`, `domain_hull` and `envelopes` give the graph hulls, closure and envelope heights across the exponent sign cases, with coincident bounds handled separately. |
| [Exact unequal-disk packing in a narrow strip using the Supnick tour](../report/theory/narrow-strip-disk-orders/method.tex) | [Scope](../report/theory/narrow-strip-disk-orders/lean.tex) | [DiskOrders](Minlp/DiskOrders.lean)<br>[StripArea](Minlp/StripArea.lean)<br>[ProvenNarrowStripDiskOrders](Minlp/ProvenNarrowStripDiskOrders.lean)<br>[StripBitWork](Minlp/StripBitWork.lean) | `test_iff`, `optimal_strip`, `least_area`, `width_certificate` and `area_certificate` give optimal order, alternating placement and rational near-optimal packings. `polynomial_budget` gives a degree-eight bound for construction and checking with cubic charges for rational operations and comparisons. |
| [Exact one-core quadratic optimization by maximal min cuts](../report/theory/one-core-cut-oracle/method.tex) | [Scope](../report/theory/one-core-cut-oracle/lean.tex) | [OneCore](Minlp/OneCore.lean)<br>[Related files](#one-core-cut-oracle) | `largest_min_cut`, `oracle`, `solve` and `rational_optimum` give the reduction with precedence, at most 2n + 1 cut queries, at most n + 1 scalar searches and rational attainment. `solve_rows` includes repeated precedences. `polynomial` bounds the indexed schoolbook work by a polynomial of degree 23. |
| [Ceilings on the gain from bound tightening restricted to selected coordinates](../report/theory/partial-lift-obbt-ceilings/method.tex) | [Scope](../report/theory/partial-lift-obbt-ceilings/lean.tex) | [PartialLift](Minlp/PartialLift.lean)<br>[ProvenPartialLiftObbtCeilings](Minlp/ProvenPartialLiftObbtCeilings.lean) | `persistence`, `screen_subsets` and `best_slice` prove the gain ceiling, simultaneous screening and the optimal common witness using the four McCormick planes. |
| [Prefix-additivity criterion and subset DP for nonlinear ordering objectives](../report/theory/pivot-local-ordering/method.tex) | [Scope](../report/theory/pivot-local-ordering/lean.tex) | [PivotOrdering](Minlp/PivotOrdering.lean)<br>[ProvenPivotLocalOrdering](Minlp/ProvenPivotLocalOrdering.lean) | `quadratic_iff`, `optimize_pivots`, `trace_correct` and `arc_count` cover the mixed-difference criterion, subset recurrence, optimal order and table work for total orders. |
| [Removing unneeded primes from integer monomial systems](../report/theory/prime-purification/method.tex) | [Scope](../report/theory/prime-purification/lean.tex) | [PrimePurification](Minlp/PrimePurification.lean)<br>[ProvenPrimePurification](Minlp/ProvenPrimePurification.lean) | `PositiveModel.exact` and `horn_exact` handle signed exponents with positive variables and the extension to zero variables with least Horn support. |
| [Projecting source-flow provenance onto mixing-network columns by one circulation](../report/theory/provenance-circulation-cuts/method.tex) | [Scope](../report/theory/provenance-circulation-cuts/lean.tex) | [Provenance](Minlp/Provenance.lean)<br>[Hoffman](Minlp/Hoffman.lean)<br>[ProvenProvenanceCirculationCuts](Minlp/ProvenProvenanceCirculationCuts.lean) | `hoffman`, `circulation_iff_cuts` and `fullFlow_iff_min_cut` derive the circulation and cut tests over ordered fields. `projection_iff_cuts`, `exact_separation` and `lift_or_separator` give the projection and a violated row for every infeasible lift. |
| [Exact ranges of translated radial pairs and stencils](../report/theory/radial-contrast-bounds/method.tex) | [Scope](../report/theory/radial-contrast-bounds/lean.tex) | [RadialContrast](Minlp/RadialContrast.lean)<br>[ContrastAlgorithmCenters](Minlp/ContrastAlgorithmCenters.lean)<br>[ContrastEnclosureReserves](Minlp/ContrastEnclosureReserves.lean)<br>[Related files](#radial-contrast-bounds) | `pair_range`, `stencil_range`, `axis` and `attainment` give the sharp ranges. `approx_spec` and `Input.certified` prove rational enclosures and a near-optimal point from the matrix and centers, including coincident centers. `stencilReserves_spec` and `spacing_strict` certify finite approximations. The direct spacing test can be inconclusive at equality. |
| [Convex reformulation from jointly reachable recourse curvature](../report/theory/reachable-recourse-curvature/method.tex) | [Scope](../report/theory/reachable-recourse-curvature/lean.tex) | [RecourseArrangement](Minlp/RecourseArrangement.lean)<br>[RecourseConeReduction](Minlp/RecourseConeReduction.lean)<br>[RecourseGroupsRational](Minlp/RecourseGroupsRational.lean)<br>[Related files](#reachable-recourse-curvature) | `Source.exact_reformulation` proves the original model’s rational cone projection, including lower-dimensional domains, fixed terms and retained integer declarations. `reachable_count`, `margin_max_iff` and `two_sign_tests` certify the rank bound and reachability test. `Group.convex_iff` and `Source.quadratic_reformulation` give the proportional-loading case. |
| [Exact sparse product hulls on low-rank allocation polytopes](../report/theory/resource-rank-product-hulls/method.tex) | [Scope](../report/theory/resource-rank-product-hulls/lean.tex) | [AllocationLift](Minlp/AllocationLift.lean)<br>[AllocationRational](Minlp/AllocationRational.lean)<br>[ScaleHulls](Minlp/ScaleHulls.lean)<br>[Related files](#resource-rank-product-hulls) | `bipartite_lift`, `forest_lift`, `triangle_free_lift` and `capped_lift` give the small semidefinite lifts. `search_exact`, `capped_maximum` and `uncapped_maximum` prove rational support and sparse attainment. `rank_four_nonliftable` proves the obstruction for both cap choices. |
| [Exact and approximate hulls of signed quadratic stars](../report/theory/signed-star-hulls/method.tex) | [Scope](../report/theory/signed-star-hulls/lean.tex) | [SignedHulls](Minlp/SignedHulls.lean)<br>[LeafConclusion](Minlp/LeafConclusion.lean)<br>[SignedClassification](Minlp/SignedClassification.lean)<br>[Related files](#signed-star-hulls) | `signed_iff`, `repair_mem` and `star_gap` give the positive-center projection and local repair bound. `exact_hull` and `upward_hull` prove the joint leaf result. `liftable_iff` gives the classification with all three special cases proved. |
| [Path-history cuts for mixing networks with linear treatment units](../report/theory/treatment-path-cuts/method.tex) | [Scope](../report/theory/treatment-path-cuts/lean.tex) | [TreatmentModel](Minlp/TreatmentModel.lean)<br>[TreatmentMasterPlant](Minlp/TreatmentMasterPlant.lean)<br>[TreatmentDecompositionPoint](Minlp/TreatmentDecompositionPoint.lean)<br>[Related files](#treatment-path-cuts) | `Split.decomposition` recovers finitely many histories and a closed circulation from both physical models. `prefix_pricing` and `restricted_master` establish prices and dual exactness. `point_concentration_iff` and `point_fraction_iff` prove the two exact point-box projections, including zero-flow units. |
| [Exact indicator quadratics with one positive interaction through Schur submodularity](../report/theory/two-hub-indicator-submodularity/method.tex) | [Scope](../report/theory/two-hub-indicator-submodularity/lean.tex) | [TwoHub](Minlp/TwoHub.lean)<br>[HubCertificate](Minlp/HubCertificate.lean)<br>[SubmodularDual](Minlp/SubmodularDual.lean)<br>[Related files](#two-hub-indicator-submodularity) | `test_iff`, `unreachable_iff`, `branch_submodular` and `solve` give the criterion and rational optimizer, including singular boxes. `PSDWitness.iff`, `Certificate.sound`, `Certificate.tight` and `Certificate.query_count` prove a rational check of global optimality with at most 1 + n(n + 1) box witnesses per branch for n tail variables. |

## Shared results and dependencies

The numerical safety proofs cover tolerance tests, accumulated rounding
errors, lifted rows and the conditions for publishing a cut, removing a
region or ending a solve. The files are
[NumericalSafety](Minlp/NumericalSafety.lean),
[SafetyAffine](Minlp/SafetyAffine.lean),
[SafetyActivity](Minlp/SafetyActivity.lean),
[SafetyLifted](Minlp/SafetyLifted.lean),
[SafetyHandlers](Minlp/SafetyHandlers.lean),
[SafetyPublication](Minlp/SafetyPublication.lean).

The elimination proofs give rational solutions and kernel vectors, count
operations by rank and bound intermediate bit lengths. The files are
[RationalEliminationCore](Minlp/RationalEliminationCore.lean),
[RationalElimination](Minlp/RationalElimination.lean),
[RationalEliminationMinors](Minlp/RationalEliminationMinors.lean),
[RationalEliminationBounds](Minlp/RationalEliminationBounds.lean),
[RationalEliminationBits](Minlp/RationalEliminationBits.lean).

Capacity scaling selects the largest minimum source side. The proofs
cover residual paths, phase changes and indexed work in
[ScalingCutResidual](Minlp/ScalingCutResidual.lean),
[ScalingCutSearch](Minlp/ScalingCutSearch.lean),
[ScalingCut](Minlp/ScalingCut.lean),
[ScalingCutWork](Minlp/ScalingCutWork.lean).

[MergeWork](Minlp/MergeWork.lean) supplies a comparison bound for merge
sorting. [ShortestPathWork](Minlp/ShortestPathWork.lean) counts shortest
path operations under a specified priority queue cost.

[Quadratic](Minlp/Quadratic.lean) supplies the same interval and ray tests to
pricing, finite images and rational-log curvature.
[CompactHull](Minlp/CompactHull.lean) supplies compactness in finite dimension.
It uses mathlib’s Carathéodory theorem and credits the related
[CSLib Frontier result](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Analysis/Convex/CompactConvexHull.html).

The proofs import [Sion’s minimax theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Sion.html)
for region and tour duality, [Helly’s theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Convex/Radon.html)
for common center laws, [Hall’s theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/Hall/Basic.html)
for sparse supports and [Sauer–Shelah](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/SetFamily/Shatter.html)
for activation masks. The Walsh test invokes mathlib’s
[linear independence of characters](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/LinearIndependent/Basic.html#linearIndependent_monoidHom)
over the integers. These results are already in the pinned dependency.

[RationalFeasibility](Minlp/RationalFeasibility.lean) gives a rational linear
map from the reals to the rationals that fixes rational numbers and preserves
a prescribed finite set of strict signs. This turns real solutions of rational
linear systems into rational witnesses, including solutions on proper faces.
The [box](Minlp/BoxRationalExistence.lean) and
[polytope](Minlp/RationalPolytopeQP.lean) proofs use it for optimality certificates.

The following external projects provide related results on other toolchains.
They are separate from the pinned dependencies.

- [Econlib’s discrete Strassen result](https://lean4.party/docs/Econlib/Probability/Order/Strassen/DiscreteGeneral.html)
  returns a measure. Its [toolchain](https://github.com/danlyng/Econlib/blob/main/lean-toolchain)
  uses Lean 4.29. [FiniteStrassen](Minlp/FiniteStrassen.lean) constructs a
  finite coupling matrix directly from [FiniteFarkas](Minlp/FiniteFarkas.lean).
- [TauCeti’s Hoffman theorem](https://github.com/TauCetiProject/TauCeti/blob/cd41bffcb343151b3e58c89392e206b11fe78c1c/TauCeti/Combinatorics/Network/Hoffman.lean)
  targets [Lean 4.36.0-rc2](https://github.com/TauCetiProject/TauCeti/blob/cd41bffcb343151b3e58c89392e206b11fe78c1c/lean-toolchain).
  [Hoffman](Minlp/Hoffman.lean) derives the circulation criterion from
  cut inequalities in the pinned toolchain.
- [HexRealRootsTheory](https://github.com/leanprover/hex-real-roots-theory)
  provides a verified root isolator. Its [toolchain](https://github.com/leanprover/hex-real-roots-theory/blob/main/lean-toolchain)
  uses Lean 4.37. [LinkingRootsIsolation](Minlp/LinkingRootsIsolation.lean)
  proves existence and correctness of the isolating intervals and comparisons
  used here. The library does not implement the isolator.
- [Duality](https://github.com/madvorak/duality) includes matrix LP duality on
  [Lean 4.18](https://github.com/madvorak/duality/blob/main/lean-toolchain).
  [Farkas Lean](https://github.com/jmoy/farkas_lean) uses Fourier–Motzkin
  elimination on [Lean 4.28](https://github.com/jmoy/farkas_lean/blob/main/lean-toolchain).
  [FiniteFarkas](Minlp/FiniteFarkas.lean) works directly with linear forms on
  arbitrary real modules in the pinned toolchain. Its active-row multipliers
  cover lower-dimensional faces without requiring a strictly feasible point.
  The rectangle axis, partition pricing and chordal duality proofs all use it.

## Supporting modules by topic

### all-root-stage-bounds

[ProvenAllRootStageBounds](Minlp/ProvenAllRootStageBounds.lean),
[StageBoxWork](Minlp/StageBoxWork.lean),
[StageDeterminantWork](Minlp/StageDeterminantWork.lean),
[StageInterpolationWork](Minlp/StageInterpolationWork.lean),
[StageScalarWork](Minlp/StageScalarWork.lean).

### allocation-projection

[AllocationProjectionPooling](Minlp/AllocationProjectionPooling.lean),
[AllocationProjectionRounding](Minlp/AllocationProjectionRounding.lean),
[AllocationProjectionRoundingNode](Minlp/AllocationProjectionRoundingNode.lean),
[AllocationProjectionRoundingPaid](Minlp/AllocationProjectionRoundingPaid.lean),
[AllocationProjectionRoundingRows](Minlp/AllocationProjectionRoundingRows.lean),
[AllocationProjectionSeparation](Minlp/AllocationProjectionSeparation.lean),
[AllocationProjectionWork](Minlp/AllocationProjectionWork.lean),
[ProvenAllocationProjection](Minlp/ProvenAllocationProjection.lean).

### assignment-flow

[AssignmentFlow](Minlp/AssignmentFlow.lean),
[ShortestAugment](Minlp/ShortestAugment.lean),
[ShortestAugmentBellman](Minlp/ShortestAugmentBellman.lean).

[AssignmentFlowWork](Minlp/AssignmentFlowWork.lean),
[ProvenAssignmentFlow](Minlp/ProvenAssignmentFlow.lean).

### book-star-cuts

[BookStarSearch](Minlp/BookStarSearch.lean),
[ProvenBookStarCuts](Minlp/ProvenBookStarCuts.lean).

### boolean-exact

[BooleanComponents](Minlp/BooleanComponents.lean),
[ProvenBooleanExact](Minlp/ProvenBooleanExact.lean).

### budget-star-oracle

[BudgetSearchCells](Minlp/BudgetSearchCells.lean),
[BudgetSearchForms](Minlp/BudgetSearchForms.lean),
[BudgetStar](Minlp/BudgetStar.lean),
[LineCells](Minlp/LineCells.lean),
[LineCellsCount](Minlp/LineCellsCount.lean),
[LineCellsFeasibility](Minlp/LineCellsFeasibility.lean),
[PolygonMin](Minlp/PolygonMin.lean),
[PolygonMinData](Minlp/PolygonMinData.lean).

[BudgetBitWork](Minlp/BudgetBitWork.lean),
[BudgetBitWorkBound](Minlp/BudgetBitWorkBound.lean),
[BudgetBitWorkCells](Minlp/BudgetBitWorkCells.lean),
[BudgetBitWorkChoices](Minlp/BudgetBitWorkChoices.lean),
[BudgetBitWorkForms](Minlp/BudgetBitWorkForms.lean),
[BudgetBitWorkPolygon](Minlp/BudgetBitWorkPolygon.lean),
[BudgetBitWorkSearch](Minlp/BudgetBitWorkSearch.lean),
[BudgetBitWorkSupport](Minlp/BudgetBitWorkSupport.lean),
[BudgetBitWorkWitness](Minlp/BudgetBitWorkWitness.lean),
[BudgetGap](Minlp/BudgetGap.lean),
[BudgetGapLaw](Minlp/BudgetGapLaw.lean),
[BudgetGapMoments](Minlp/BudgetGapMoments.lean),
[BudgetGapProducts](Minlp/BudgetGapProducts.lean),
[BudgetGapRelaxation](Minlp/BudgetGapRelaxation.lean),
[BudgetGapSupport](Minlp/BudgetGapSupport.lean),
[BudgetGapVertices](Minlp/BudgetGapVertices.lean),
[BudgetGapWitness](Minlp/BudgetGapWitness.lean),
[ProvenBudgetStarOracle](Minlp/ProvenBudgetStarOracle.lean).

### chordal-shor

[ChordalShorErrors](Minlp/ChordalShorErrors.lean),
[ChordalShorErrorsAcceptance](Minlp/ChordalShorErrorsAcceptance.lean),
[ChordalShorErrorsBoxes](Minlp/ChordalShorErrorsBoxes.lean),
[ChordalShorErrorsChecks](Minlp/ChordalShorErrorsChecks.lean),
[ChordalShorErrorsJacobian](Minlp/ChordalShorErrorsJacobian.lean),
[ChordalShorErrorsMargin](Minlp/ChordalShorErrorsMargin.lean),
[ChordalShorErrorsTransfer](Minlp/ChordalShorErrorsTransfer.lean),
[ProvenChordalShor](Minlp/ProvenChordalShor.lean).

### common-factor-anchor-hulls

[AnchorEnvelope](Minlp/AnchorEnvelope.lean),
[AnchorMass](Minlp/AnchorMass.lean),
[AnchorRationalLaw](Minlp/AnchorRationalLaw.lean),
[AnchorRationalLawDecomposition](Minlp/AnchorRationalLawDecomposition.lean),
[AnchorReciprocal](Minlp/AnchorReciprocal.lean),
[AnchorReciprocalCuts](Minlp/AnchorReciprocalCuts.lean),
[AnchorReciprocalWeights](Minlp/AnchorReciprocalWeights.lean),
[DoubleAnchor](Minlp/DoubleAnchor.lean),
[DoubleAnchorAffine](Minlp/DoubleAnchorAffine.lean),
[DoubleAnchorBase](Minlp/DoubleAnchorBase.lean),
[DoubleAnchorConvex](Minlp/DoubleAnchorConvex.lean),
[DoubleAnchorLaw](Minlp/DoubleAnchorLaw.lean),
[DoubleAnchorSpread](Minlp/DoubleAnchorSpread.lean),
[DoubleAnchorSupports](Minlp/DoubleAnchorSupports.lean),
[DoubleAnchorSweep](Minlp/DoubleAnchorSweep.lean),
[DoubleAnchorSweepCut](Minlp/DoubleAnchorSweepCut.lean).

[AnchorBitWork](Minlp/AnchorBitWork.lean),
[AnchorBitWorkCut](Minlp/AnchorBitWorkCut.lean),
[AnchorBitWorkOutput](Minlp/AnchorBitWorkOutput.lean),
[AnchorBitWorkReciprocal](Minlp/AnchorBitWorkReciprocal.lean),
[AnchorBitWorkResults](Minlp/AnchorBitWorkResults.lean),
[AnchorBitWorkRun](Minlp/AnchorBitWorkRun.lean),
[AnchorBitWorkScan](Minlp/AnchorBitWorkScan.lean),
[AnchorBitWorkSeparation](Minlp/AnchorBitWorkSeparation.lean),
[AnchorBitWorkStack](Minlp/AnchorBitWorkStack.lean),
[AnchorBitWorkSupports](Minlp/AnchorBitWorkSupports.lean),
[AnchorBitWorkTables](Minlp/AnchorBitWorkTables.lean),
[AnchorBitWorkTails](Minlp/AnchorBitWorkTails.lean),
[ProvenCommonFactorAnchorHulls](Minlp/ProvenCommonFactorAnchorHulls.lean).

### common-factor-compatible-laws

[ProvenCommonFactorCompatibleLaws](Minlp/ProvenCommonFactorCompatibleLaws.lean).

### common-factor-linking-oracle

[LinkingBasis](Minlp/LinkingBasis.lean),
[LinkingBasisDefs](Minlp/LinkingBasisDefs.lean),
[LinkingDual](Minlp/LinkingDual.lean),
[LinkingEmbedding](Minlp/LinkingEmbedding.lean),
[LinkingModel](Minlp/LinkingModel.lean),
[LinkingModelCells](Minlp/LinkingModelCells.lean),
[LinkingModelOutput](Minlp/LinkingModelOutput.lean),
[LinkingModelSearch](Minlp/LinkingModelSearch.lean),
[LinkingOracle](Minlp/LinkingOracle.lean),
[LinkingPartitionCover](Minlp/LinkingPartitionCover.lean),
[LinkingPartitionData](Minlp/LinkingPartitionData.lean),
[LinkingPerturb](Minlp/LinkingPerturb.lean),
[LinkingPerturbDegree](Minlp/LinkingPerturbDegree.lean),
[LinkingPerturbFixed](Minlp/LinkingPerturbFixed.lean),
[LinkingPerturbSign](Minlp/LinkingPerturbSign.lean),
[LinkingPerturbSolve](Minlp/LinkingPerturbSolve.lean),
[LinkingRoots](Minlp/LinkingRoots.lean),
[LinkingRootsCell](Minlp/LinkingRootsCell.lean),
[LinkingRootsDegree](Minlp/LinkingRootsDegree.lean),
[LinkingRootsEndpoint](Minlp/LinkingRootsEndpoint.lean).

[LinkingWorkArithmetic](Minlp/LinkingWorkArithmetic.lean),
[LinkingWorkBasis](Minlp/LinkingWorkBasis.lean),
[LinkingWorkCodes](Minlp/LinkingWorkCodes.lean),
[LinkingWorkInteger](Minlp/LinkingWorkInteger.lean),
[LinkingWorkPolynomial](Minlp/LinkingWorkPolynomial.lean),
[LinkingWorkPrimitives](Minlp/LinkingWorkPrimitives.lean),
[LinkingWorkSearch](Minlp/LinkingWorkSearch.lean),
[LinkingWorkSize](Minlp/LinkingWorkSize.lean),
[LinkingWorkTrials](Minlp/LinkingWorkTrials.lean),
[ProvenCommonFactorLinkingOracle](Minlp/ProvenCommonFactorLinkingOracle.lean).

### finite-energy-cover

[EnergyCoverChords](Minlp/EnergyCoverChords.lean),
[EnergyCoverMargins](Minlp/EnergyCoverMargins.lean),
[EnergyCoverRows](Minlp/EnergyCoverRows.lean),
[EnergyCycleSharp](Minlp/EnergyCycleSharp.lean).

[ProvenEnergyLeafQueue](Minlp/ProvenEnergyLeafQueue.lean),
[ProvenFiniteEnergyCover](Minlp/ProvenFiniteEnergyCover.lean).

### frustrated-cycles

[FrustratedCoverWork](Minlp/FrustratedCoverWork.lean),
[FrustratedGreedy](Minlp/FrustratedGreedy.lean),
[FrustratedRowsWork](Minlp/FrustratedRowsWork.lean),
[FrustratedScan](Minlp/FrustratedScan.lean),
[FrustratedSearch](Minlp/FrustratedSearch.lean),
[ProvenFrustratedCycles](Minlp/ProvenFrustratedCycles.lean).

### indicator-activation-covers

[ActivationCharts](Minlp/ActivationCharts.lean),
[ActivationChartsAffine](Minlp/ActivationChartsAffine.lean),
[ActivationChartsBox](Minlp/ActivationChartsBox.lean),
[ActivationChartsCover](Minlp/ActivationChartsCover.lean),
[ActivationChartsModel](Minlp/ActivationChartsModel.lean),
[ActivationChartsSigned](Minlp/ActivationChartsSigned.lean),
[ActivationChartsSystem](Minlp/ActivationChartsSystem.lean),
[ActivationCovers](Minlp/ActivationCovers.lean),
[ActivationEqualityGadget](Minlp/ActivationEqualityGadget.lean),
[ActivationFaces](Minlp/ActivationFaces.lean),
[ActivationFacesCover](Minlp/ActivationFacesCover.lean),
[ActivationFacesLP](Minlp/ActivationFacesLP.lean),
[ActivationFeatures](Minlp/ActivationFeatures.lean),
[ActivationRegions](Minlp/ActivationRegions.lean),
[ActivationRegionsAlgebra](Minlp/ActivationRegionsAlgebra.lean),
[ActivationRegionsCover](Minlp/ActivationRegionsCover.lean),
[ActivationRegionsOrder](Minlp/ActivationRegionsOrder.lean),
[ActivationThreshold](Minlp/ActivationThreshold.lean),
[ActivationThresholdRoots](Minlp/ActivationThresholdRoots.lean),
[RationalPolytopeQP](Minlp/RationalPolytopeQP.lean),
[RationalPolytopeQPEquality](Minlp/RationalPolytopeQPEquality.lean),
[RationalPolytopeQPMasks](Minlp/RationalPolytopeQPMasks.lean).

[ActivationEqualityWork](Minlp/ActivationEqualityWork.lean),
[ActivationWorkBasis](Minlp/ActivationWorkBasis.lean),
[ActivationWorkBisection](Minlp/ActivationWorkBisection.lean),
[ActivationWorkBits](Minlp/ActivationWorkBits.lean),
[ActivationWorkCharts](Minlp/ActivationWorkCharts.lean),
[ActivationWorkComponents](Minlp/ActivationWorkComponents.lean),
[ActivationWorkDiagram](Minlp/ActivationWorkDiagram.lean),
[ActivationWorkEncoding](Minlp/ActivationWorkEncoding.lean),
[ActivationWorkGrowth](Minlp/ActivationWorkGrowth.lean),
[ActivationWorkLP](Minlp/ActivationWorkLP.lean),
[ActivationWorkLoading](Minlp/ActivationWorkLoading.lean),
[ActivationWorkLocations](Minlp/ActivationWorkLocations.lean),
[ActivationWorkMasks](Minlp/ActivationWorkMasks.lean),
[ActivationWorkModel](Minlp/ActivationWorkModel.lean),
[ActivationWorkOracle](Minlp/ActivationWorkOracle.lean),
[ActivationWorkPrograms](Minlp/ActivationWorkPrograms.lean),
[ActivationWorkRoots](Minlp/ActivationWorkRoots.lean),
[ActivationWorkSchedule](Minlp/ActivationWorkSchedule.lean),
[ActivationWorkSearch](Minlp/ActivationWorkSearch.lean),
[ActivationWorkSigned](Minlp/ActivationWorkSigned.lean),
[ActivationWorkSlabs](Minlp/ActivationWorkSlabs.lean),
[ActivationWorkTable](Minlp/ActivationWorkTable.lean),
[ActivationWorkVertex](Minlp/ActivationWorkVertex.lean),
[ProvenIndicatorActivationCovers](Minlp/ProvenIndicatorActivationCovers.lean).

### log-space-monomials

[LogSpaceErrors](Minlp/LogSpaceErrors.lean),
[ProvenLogSpaceMonomials](Minlp/ProvenLogSpaceMonomials.lean).

### low-dimension-engine

[ProvenLowDimensionEngine](Minlp/ProvenLowDimensionEngine.lean).

### matching-certificate

[MatchingPerm](Minlp/MatchingPerm.lean),
[MatchingSeeds](Minlp/MatchingSeeds.lean),
[MatchingTableDefs](Minlp/MatchingTableDefs.lean).

[ProvenMatchingCertificate](Minlp/ProvenMatchingCertificate.lean).

### one-core-cut-oracle

[OneCoreArithmetic](Minlp/OneCoreArithmetic.lean),
[OneCoreEncoding](Minlp/OneCoreEncoding.lean),
[OneCoreShor](Minlp/OneCoreShor.lean),
[ProvenOneCoreCutOracle](Minlp/ProvenOneCoreCutOracle.lean).

### onehot-transport-floor

[ProvenOnehotTransportFloor](Minlp/ProvenOnehotTransportFloor.lean),
[TransportFloorWork](Minlp/TransportFloorWork.lean).

### partition-patterns

[ProvenPartitionPatterns](Minlp/ProvenPartitionPatterns.lean).

### polar-pair-cones

[PolarPairWork](Minlp/PolarPairWork.lean),
[ProvenPolarPairCones](Minlp/ProvenPolarPairCones.lean).

### radial-contrast-bounds

[ContrastAlgorithm](Minlp/ContrastAlgorithm.lean),
[ContrastAlgorithmComparison](Minlp/ContrastAlgorithmComparison.lean),
[ContrastAlgorithmGrid](Minlp/ContrastAlgorithmGrid.lean),
[ContrastBounds](Minlp/ContrastBounds.lean),
[ContrastEnclosure](Minlp/ContrastEnclosure.lean),
[ContrastEnclosureSpacing](Minlp/ContrastEnclosureSpacing.lean).

[ProvenRadialContrastBounds](Minlp/ProvenRadialContrastBounds.lean).

### ratio-objectives

[ProvenRatioObjectives](Minlp/ProvenRatioObjectives.lean).

### reachable-recourse-curvature

[ReachableCurvature](Minlp/ReachableCurvature.lean),
[RecourseChart](Minlp/RecourseChart.lean),
[RecourseCone](Minlp/RecourseCone.lean),
[RecourseConeAnalysis](Minlp/RecourseConeAnalysis.lean),
[RecourseGroups](Minlp/RecourseGroups.lean).

[ProvenReachableRecourseCurvature](Minlp/ProvenReachableRecourseCurvature.lean),
[RecourseCellWork](Minlp/RecourseCellWork.lean),
[RecourseChartWork](Minlp/RecourseChartWork.lean),
[RecourseConeWork](Minlp/RecourseConeWork.lean),
[RecourseConstructionWork](Minlp/RecourseConstructionWork.lean),
[RecourseDataWork](Minlp/RecourseDataWork.lean),
[RecourseEncoding](Minlp/RecourseEncoding.lean),
[RecourseFactorWork](Minlp/RecourseFactorWork.lean),
[RecourseLPWork](Minlp/RecourseLPWork.lean),
[RecoursePolynomialWork](Minlp/RecoursePolynomialWork.lean),
[RecourseSignWork](Minlp/RecourseSignWork.lean).

### rectangle-layouts

[ProvenRectangleLayouts](Minlp/ProvenRectangleLayouts.lean).

### reflection-rescue

[ProvenReflectionPivot](Minlp/ProvenReflectionPivot.lean),
[ProvenReflectionRescue](Minlp/ProvenReflectionRescue.lean).

### resource-rank-product-hulls

[AllocationFaces](Minlp/AllocationFaces.lean),
[AllocationFacesCount](Minlp/AllocationFacesCount.lean),
[AllocationFacesHull](Minlp/AllocationFacesHull.lean),
[AllocationLiftBase](Minlp/AllocationLiftBase.lean),
[AllocationLiftGraph](Minlp/AllocationLiftGraph.lean),
[AllocationLiftRational](Minlp/AllocationLiftRational.lean),
[AllocationMoment](Minlp/AllocationMoment.lean),
[AllocationMomentClosed](Minlp/AllocationMomentClosed.lean),
[AllocationMomentCounts](Minlp/AllocationMomentCounts.lean),
[AllocationMomentDNN](Minlp/AllocationMomentDNN.lean),
[AllocationMomentLiftable](Minlp/AllocationMomentLiftable.lean),
[AllocationPath](Minlp/AllocationPath.lean),
[AllocationPathPairs](Minlp/AllocationPathPairs.lean),
[AllocationRationalDirection](Minlp/AllocationRationalDirection.lean),
[AllocationSimplex](Minlp/AllocationSimplex.lean),
[AllocationSimplexData](Minlp/AllocationSimplexData.lean),
[AllocationStationary](Minlp/AllocationStationary.lean),
[AllocationStationaryCheck](Minlp/AllocationStationaryCheck.lean),
[AllocationStationarySearch](Minlp/AllocationStationarySearch.lean),
[AllocationStationarySolve](Minlp/AllocationStationarySolve.lean),
[AllocationSupport](Minlp/AllocationSupport.lean),
[AllocationVertex](Minlp/AllocationVertex.lean),
[AllocationVertexColumns](Minlp/AllocationVertexColumns.lean),
[AllocationVertexRational](Minlp/AllocationVertexRational.lean),
[DNN](Minlp/DNN.lean),
[DNNBasic](Minlp/DNNBasic.lean),
[DNNBipartite](Minlp/DNNBipartite.lean),
[DNNGraph](Minlp/DNNGraph.lean).

The path and the signed-graph obstructions share the following proofs.

[ScaleAsymptotic](Minlp/ScaleAsymptotic.lean),
[ScaleBasis](Minlp/ScaleBasis.lean),
[ScaleBasisDefs](Minlp/ScaleBasisDefs.lean),
[ScaleBasisExtract](Minlp/ScaleBasisExtract.lean),
[ScaleChars](Minlp/ScaleChars.lean),
[ScaleContradiction](Minlp/ScaleContradiction.lean),
[ScaleContradictionLimit](Minlp/ScaleContradictionLimit.lean),
[ScaleDefs](Minlp/ScaleDefs.lean),
[ScaleFan](Minlp/ScaleFan.lean),
[ScaleFunctional](Minlp/ScaleFunctional.lean),
[ScaleGram](Minlp/ScaleGram.lean),
[ScaleHulls](Minlp/ScaleHulls.lean),
[ScaleInputs](Minlp/ScaleInputs.lean),
[ScaleObstruction](Minlp/ScaleObstruction.lean),
[ScalePositive](Minlp/ScalePositive.lean),
[ScaleProblem](Minlp/ScaleProblem.lean),
[ScaleProject](Minlp/ScaleProject.lean),
[ScaleSeparation](Minlp/ScaleSeparation.lean),
[ScaleStar](Minlp/ScaleStar.lean),
[ScaleWeight](Minlp/ScaleWeight.lean).

[AllocationWorkAssembly](Minlp/AllocationWorkAssembly.lean),
[AllocationWorkBlocks](Minlp/AllocationWorkBlocks.lean),
[AllocationWorkData](Minlp/AllocationWorkData.lean),
[AllocationWorkElimination](Minlp/AllocationWorkElimination.lean),
[AllocationWorkLift](Minlp/AllocationWorkLift.lean),
[AllocationWorkMaximum](Minlp/AllocationWorkMaximum.lean),
[AllocationWorkModel](Minlp/AllocationWorkModel.lean),
[AllocationWorkSupport](Minlp/AllocationWorkSupport.lean),
[AllocationWorkTrial](Minlp/AllocationWorkTrial.lean),
[AllocationWorkVertices](Minlp/AllocationWorkVertices.lean),
[ProvenResourceRankProductHulls](Minlp/ProvenResourceRankProductHulls.lean).

### signed-star-hulls

The joint leaf argument uses the following modules.

[LeafBasic](Minlp/LeafBasic.lean),
[LeafBoundary](Minlp/LeafBoundary.lean),
[LeafConclusion](Minlp/LeafConclusion.lean),
[LeafDefs](Minlp/LeafDefs.lean),
[LeafFlip](Minlp/LeafFlip.lean),
[LeafGrid](Minlp/LeafGrid.lean),
[LeafGridDefs](Minlp/LeafGridDefs.lean),
[LeafInclusion](Minlp/LeafInclusion.lean),
[LeafLocal](Minlp/LeafLocal.lean),
[LeafMatrix](Minlp/LeafMatrix.lean),
[LeafMatrixDefs](Minlp/LeafMatrixDefs.lean),
[LeafProject](Minlp/LeafProject.lean),
[LeafSegment](Minlp/LeafSegment.lean),
[LeafSeparate](Minlp/LeafSeparate.lean),
[LeafSquare](Minlp/LeafSquare.lean),
[LeafStation](Minlp/LeafStation.lean),
[LeafStationSigns](Minlp/LeafStationSigns.lean),
[LeafTests](Minlp/LeafTests.lean).

The classification also uses the [shared obstruction](#resource-rank-product-hulls)
and the following algebraic and graph results.

[Fan](Minlp/Fan.lean),
[FanBranch](Minlp/FanBranch.lean),
[FanBranchDefs](Minlp/FanBranchDefs.lean),
[FanDefs](Minlp/FanDefs.lean),
[FanHomogeneous](Minlp/FanHomogeneous.lean),
[FanLaurent](Minlp/FanLaurent.lean),
[FanLaurentMoments](Minlp/FanLaurentMoments.lean),
[FanLaurentReduction](Minlp/FanLaurentReduction.lean),
[FanLaurentRing](Minlp/FanLaurentRing.lean),
[FanLaurentStar](Minlp/FanLaurentStar.lean),
[FanOrders](Minlp/FanOrders.lean),
[FanPolynomial](Minlp/FanPolynomial.lean),
[SignedComponents](Minlp/SignedComponents.lean),
[SignedComponentsGlue](Minlp/SignedComponentsGlue.lean),
[SignedComponentsLift](Minlp/SignedComponentsLift.lean),
[SignedComponentsRound](Minlp/SignedComponentsRound.lean),
[SignedComponentsScale](Minlp/SignedComponentsScale.lean),
[SignedGraph](Minlp/SignedGraph.lean),
[SignedGraphDichotomy](Minlp/SignedGraphDichotomy.lean),
[SignedGraphProjection](Minlp/SignedGraphProjection.lean),
[SignedLiftClosure](Minlp/SignedLiftClosure.lean),
[SignedSmall](Minlp/SignedSmall.lean),
[SignedSmallCube](Minlp/SignedSmallCube.lean),
[StarBranch](Minlp/StarBranch.lean),
[StarBranchDefs](Minlp/StarBranchDefs.lean),
[StarForm](Minlp/StarForm.lean),
[StarFormDefs](Minlp/StarFormDefs.lean),
[StarFormRestrictions](Minlp/StarFormRestrictions.lean),
[StarHelly](Minlp/StarHelly.lean),
[StarIndependence](Minlp/StarIndependence.lean),
[StarMultiplicity](Minlp/StarMultiplicity.lean),
[StarOrders](Minlp/StarOrders.lean),
[StarPolynomial](Minlp/StarPolynomial.lean),
[StarRadical](Minlp/StarRadical.lean),
[StarRepair](Minlp/StarRepair.lean).

[ProvenSignedStarHulls](Minlp/ProvenSignedStarHulls.lean).

### treatment-path-cuts

[TreatmentDecomposition](Minlp/TreatmentDecomposition.lean),
[TreatmentMaster](Minlp/TreatmentMaster.lean),
[TreatmentMasterCycles](Minlp/TreatmentMasterCycles.lean),
[TreatmentPaths](Minlp/TreatmentPaths.lean),
[TreatmentSearch](Minlp/TreatmentSearch.lean),
[WalkSum](Minlp/WalkSum.lean).

[ProvenTreatmentPathCuts](Minlp/ProvenTreatmentPathCuts.lean).

### two-hub-indicator-submodularity

[BoxRational](Minlp/BoxRational.lean),
[BoxRationalExistence](Minlp/BoxRationalExistence.lean),
[BoxRationalPSD](Minlp/BoxRationalPSD.lean),
[GreedySubmod](Minlp/GreedySubmod.lean),
[GreedySubmodBound](Minlp/GreedySubmodBound.lean),
[HubCertificateBranch](Minlp/HubCertificateBranch.lean),
[HubCertificateData](Minlp/HubCertificateData.lean),
[HubCertificateQP](Minlp/HubCertificateQP.lean),
[HubCertificateTest](Minlp/HubCertificateTest.lean),
[HubReach](Minlp/HubReach.lean),
[HubReachLP](Minlp/HubReachLP.lean),
[SubmodularDualBox](Minlp/SubmodularDualBox.lean).

[ProvenTwoHubIndicatorSubmodularity](Minlp/ProvenTwoHubIndicatorSubmodularity.lean),
[TwoHubWorkBranch](Minlp/TwoHubWorkBranch.lean),
[TwoHubWorkCheck](Minlp/TwoHubWorkCheck.lean),
[TwoHubWorkOracle](Minlp/TwoHubWorkOracle.lean),
[TwoHubWorkPolynomial](Minlp/TwoHubWorkPolynomial.lean),
[TwoHubWorkQueries](Minlp/TwoHubWorkQueries.lean),
[TwoHubWorkSolve](Minlp/TwoHubWorkSolve.lean),
[TwoHubWorkTests](Minlp/TwoHubWorkTests.lean).
