# Lean proofs for the MINLP supplements

This library checks mathematical claims about families of optimization problems.
For example, [the book-cut theorem](Minlp/BandForms.lean) works for **every**
strictly increasing positive quadruple of thresholds. [The pricing proof](Minlp/BandPricing.lean)
then minimizes over scales for a fixed embedding. No benchmark solutions are inputs
to either theorem.

## Coverage

The catalogue contains 56 measured topics in Supplement A and 27 theory topics in
Supplement B. The index follows the contribution labels in each measured topic’s
`meta.json`. A topic can span several files and a file can serve several topics.

| Contribution | Topics | Full | Partial | Outside scope |
| --- | ---: | ---: | ---: | ---: |
| A · New result | 12 | 12 | 0 | 0 |
| A · Generalization | 4 | 4 | 0 | 0 |
| A · Combination | 11 | 11 | 0 | 0 |
| A · Application | 3 | 3 | 0 | 0 |
| A · Known method | 26 | 20 | 0 | 6 |
| B · Theory | 27 | 15 | 12 | 0 |
| **Total** | **83** | **65** | **12** | **6** |

The [measured decisions](../report/decisions.csv) include 43 topics
[merged](../PROTOCOL.md#6-merging) into at least one solver, counting a topic
once even if both solvers merged it. All 43 have full coverage of the results
listed here. That includes 40 enabled by default in at least one solver and
three available only behind a switch. The other seven fully covered measured
topics have no solver merge.

Among those 43, the primary labels identify ten new results, one generalization,
nine combinations and three applications. Of the 20 classified primarily as
known methods, three also carry a new-result label. These are the
[network delivery bound](Minlp/MixingNetwork.lean), the
[tighter radial Hessian bound](Minlp/Matern.lean) and the
[projection of a lifted row](Minlp/OneHotRLT.lean).
Counting both primary and secondary labels, 14 of the 43 include a new
result. Including generalizations and combinations brings the count to 30,
and including applications to new model classes brings it to 34. The
remaining nine carry only the known-method label. These labels report the
authors’ assessments. Lean verifies the mathematics. Priority is a separate
question.

**Full** means the general mathematical contribution described in the row is proved
under its stated model or certificate assumptions. This includes exactness, validity,
attainment and combinatorial bounds where indicated. **Partial** means a substantive
claim still needs proof, an external theorem has to be supplied, or the formal result
uses stronger assumptions. The topic tables below identify those gaps.

The count is for the mathematical contributions. It excludes literature background,
solver implementations, detection of model syntax, benchmark results, machine
arithmetic and bit complexity. In particular, a theorem starting from residual
bounds proves what those bounds imply. It does not establish that a particular
solver computes them correctly. An explicit bound on the number of states or
oracle calls does not bound the bit cost of each call. The bordered matrix,
narrow strip and one-core entries leave polynomial bit-cost claims open even
though their mathematical reductions are complete.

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
```

To work on one proof, use a target such as `lake build +Minlp.BooleanWidth`.
[Minlp.lean](Minlp.lean) imports the entire library. [Audit.lean](Audit.lean)
checks that it includes every Lean file directly under `Minlp/` and inspects the
transitive axiom dependencies of all their declarations, including private lemmas.
The only allowed axioms are `propext`, `Classical.choice` and `Quot.sound`.
The check rejects proof placeholders and new axioms. A theorem’s hypotheses
remain part of its statement and need separate review.

For a second check, run `LEAN_NUM_THREADS=2 lake env leanchecker -v Minlp`.
This replays the compiled declarations of each module with Lean’s kernel,
starting from that module’s imports.

## How to read the index

The first link in each row opens the mathematical statement in the report.
The module links open the proofs. Search for the given declaration names in those
files. A useful starting point is `upper` in [BooleanWidth](Minlp/BooleanWidth.lean).
The proof only needs the degree bound into the preceding level. The lower bound
in `sharp` is for orders that finish each level before starting the next.

## A · New results

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Book cuts for bounded quadratic stars](../report/topics/book-star-cuts/method.tex) | Full | [BandForms](Minlp/BandForms.lean)<br>[BandCuts](Minlp/BandCuts.lean)<br>[BandPricing](Minlp/BandPricing.lean)<br>[BandSeparation](Minlp/BandSeparation.lean) | `band_family` proves copositivity and failure of an SPN decomposition for every ordered set of four positive thresholds. `both_families`, `pricing` and `strict_separation` give cut validity, exact scale minimization for a fixed embedding and strict separation from Shor and McCormick. |
| [Exact Boolean optimization](../report/topics/boolean-exact/method.tex) | Full | [BooleanWidth](Minlp/BooleanWidth.lean)<br>[BooleanDP](Minlp/BooleanDP.lean)<br>[SpinReduction](Minlp/SpinReduction.lean) | `upper` proves width at most k + 1 under the weaker one-sided degree condition. `sharp` gives matching lower bounds for level orders under additional hypotheses. `optimal` and `level_tables` cover recovery and state counts, including global flip symmetry. `span` and `minimum` prove the parity quotient bound and lift. `fix_field` and `fix_edge` give both strict fixing rules. |
| [Whole-expression composite bounds](../report/topics/composite-envelopes/method.tex) | Full | [ScalarCover](Minlp/ScalarCover.lean)<br>[RadialKernels](Minlp/RadialKernels.lean)<br>[QuadraticBox](Minlp/QuadraticBox.lean) | `support` and `limit` prove validity and convergence for shrinking enclosures. `hessian_bound` holds through the kernel center. `signed_taylor` gives a cubic error for the whole sum. `exists_minimizing_candidate` and `candidate_count` justify at most 3^d face candidates. |
| [Bounds from exclusive geometric regions](../report/topics/exclusive-region-points/method.tex) | Full | [ExclusiveRegions](Minlp/ExclusiveRegions.lean) | `relaxed_zero`, `occupied_floor`, `exact_joint` and `completion` give the relaxation gap, occupied-set bound, attained support dual on compact convex sets and pruning rule. |
| [Exact search on finite images and rational fibers](../report/topics/finite-fibers/method.tex) | Full | [FiniteImages](Minlp/FiniteImages.lean) | `laurent_image`, `card_search`, `lift_search` and `quadratic_fibers` cover exact decoding, at most two left values per right value, unique triangular lifts, integer interval intersections and minimizer recovery. |
| [Ordered-grid assignment counts](../report/topics/grid-counts/method.tex) | Full | [OrderedCounts](Minlp/OrderedCounts.lean)<br>[GreedyAllocation](Minlp/GreedyAllocation.lean) | `integer_distance` and `grid_reduction` give the sharp distance floor and a block assignment attaining it for each count vector. `greedy_assignment` and `Run.optimal` allow arbitrary ties. |
| [Tours through ellipsoidal neighborhoods](../report/topics/neighborhood-tours/method.tex) | Full | [NeighborhoodTours](Minlp/NeighborhoodTours.lean) | `star_floor`, `cutoff`, `location_dual_attained` and `leaf_dual_from_stars` cover both bounds, pruning and optimal support directions for a fixed tour. |
| [Nuclear-model eigenvalue bound](../report/topics/nuclear-root-bounds/method.tex) | Full | [TerminalBound](Minlp/TerminalBound.lean)<br>[Depletion](Minlp/Depletion.lean)<br>[TerminalBands](Minlp/TerminalBands.lean) | `type_caps`, `copy_cap`, `amount_cap` and `peaking` give the three reload bounds and the terminal eigenvalue estimate. `logarithmic_bound` and `rational_bound` cover depletion. `robust_peak` and `priced_peak` allow signed powers under supplied residual and fuel bounds. |
| [Packing floors from consecutive windows and subset chains](../report/topics/packing-floors/method.tex) | Full | [ThreeCenters](Minlp/ThreeCenters.lean)<br>[PackingWindows](Minlp/PackingWindows.lean) | `least_span` and `span_formula` give the sharp three-center result with attainment. `composition`, `order_bound`, `pair_chains` and `area_floor` cover unequal margins, subset recursion and coupling between axes. Oler’s separate classical bound is outside this result. |
| [Dense resource bands](../report/topics/resource-band/method.tex) | Full | [ResourceBand](Minlp/ResourceBand.lean) | `unique_digits`, `occurs_ceil_floor`, `window` and `at_most_three` handle carries, clipping and ties. `optimal_with_rows` transfers a retained minimizer satisfying all original rows. |
| [Termwise joint curvature of rational-log and entropy blocks](../report/topics/termwise-convexity/method.tex) | Full | [LogCurvature](Minlp/LogCurvature.lean)<br>[RationalLog](Minlp/RationalLog.lean)<br>[SignedBlocks](Minlp/SignedBlocks.lean) | `concaveOn_iff` proves necessity and sufficiency including boundary points. `finite_box` and `right_ray` reduce the rational test to affine and quadratic tests, with the saturation specialization. `sum_convex` and `entropy` cover signed sums and positive affine inputs. |
| [Exact objective cells for interchangeable integer patterns](../report/topics/trim-loss-cells/method.tex) | Full | [PatternEncoding](Minlp/PatternEncoding.lean)<br>[PatternCells](Minlp/PatternCells.lean) | `decode_iff`, `caps_iff`, `cells`, `optimum` and `search` connect verified local tables, pattern lifts, sorted capacities, prefix fees and finite enumeration, including excess and capacity tests. |

## A · Generalizations

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Cardinality residual core](../report/topics/cardinality-core/method.tex) | Full | [CardinalityCore](Minlp/CardinalityCore.lean) | `count_slice`, `core_enumeration` and `recover` give the reduction and reconstruction. `proposal_iff` proves triple coverage for any positive budget b using a sample of min(n, b + 3) vertices. |
| [Constrained ordered counts](../report/topics/constrained-counts/method.tex) | Full | [OrderedCounts](Minlp/OrderedCounts.lean) | `block_reduction` covers group-specific signed profiles, Monge unary costs and count restrictions. `frontier_optimal` proves exact prefix optimization with two-level rows. |
| [Count-frontier dynamic programming](../report/topics/count-frontier/method.tex) | Full | [CountFrontier](Minlp/CountFrontier.lean) | `normalize`, `recurrence`, `parent_bag`, `tree_recurrence` and `optimum` handle signed totals, traceback and elimination on a valid decomposition. |
| [Certified pump flow floors and station loss tangents](../report/topics/pump-floors/method.tex) | Full | [PumpFloors](Minlp/PumpFloors.lean) | `price_le`, `row`, `station`, `station_accepted` and `volume` prove isolated pump and station bounds, including interval certification, tangent losses and supplied residual allowances. |

## A · Combinations

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Binary quadratic optimization on interaction-count forests](../report/topics/binary-count-forest/method.tex) | Full | [CountForest](Minlp/CountForest.lean) | Twin classes, signed count reduction and cheapest lift feed the subtree messages. `subtree_optimum`, `traceback`, `work`, `attainer` and `carrier` give optimality, work and recovery. |
| [Certified facility Lagrangian root bounds](../report/topics/facility-lagrangian/method.tex) | Full | [FacilityBounds](Minlp/FacilityBounds.lean) | `product_pricing` and `flow_pricing` cover both endpoint reductions and prefix search. `lp_dual` and `certificate` give the master bound and optimality test. Error bounds take certified residuals as inputs. |
| [Finite images of nonlinear expressions and bounded products](../report/topics/finite-log-images/method.tex) | Full | [FiniteLog](Minlp/FiniteLog.lean) | `table_hull`, `partition_hull`, `two_values` and `numerical_lift` prove the shared-table and product descriptions, the two-value equivalence and simultaneous lifting under the stated error bands. |
| [Integer graph-square infeasibility](../report/topics/integer-energy/method.tex) | Full | [IntegerEnergy](Minlp/IntegerEnergy.lean) | `decomposition`, `domain_bound`, `integrality_slack` and `no_accepted` prove the integer domain and near-integer exclusions. `computed_infeasible` requires explicit error bounds. |
| [Rectilinear location-allocation floors and partition certificates](../report/topics/location-allocation/method.tex) | Full | [LocationAllocation](Minlp/LocationAllocation.lean)<br>[PartitionDP](Minlp/PartitionDP.lean) | `grid_minimizer`, `single_source`, `split_floor` and `transport_prices` handle both assignment models. The anchored recurrence includes the exact candidate count. `float_minimum` assumes per-operation rounding bounds. |
| [Rounded deep-pedigree lattice lifting](../report/topics/pedigree-deep/method.tex) | Full | [Pedigree](Minlp/Pedigree.lean) | `rounded`, `inverse_certificate`, `weighted_gap`, `extension` and `returned_bound` give the rounded lattice lift, weighted interpolation error and return guarantee under the specified tolerances. |
| [Certified integer-square pedigree lifting](../report/topics/pedigree-lifting/method.tex) | Full | [Pedigree](Minlp/Pedigree.lean) | `square_hull`, `exact_projection`, `proposer`, `joint_hull`, `lifted_tolerance` and `transport` cover recognition, integrality, joint epigraphs and certification from exact identities. |
| [Quadratic path cuts](../report/topics/quadratic-path-cuts/method.tex) | Full | [PathCuts](Minlp/PathCuts.lean) | `copositive`, `valid`, `uniform_minimum` and `strict_separation` establish path-cut validity, exact uniform pricing and separation even with consistent triple laws. |
| [Rectangle layouts with separable costs](../report/topics/rectangle-layouts/method.tex) | Full | [RectangleLayout](Minlp/RectangleLayout.lean)<br>[AxisStationary](Minlp/AxisStationary.lean)<br>[AxisOptimality](Minlp/AxisOptimality.lean)<br>[RectanglePublication](Minlp/RectanglePublication.lean)<br>[FiniteFarkas](Minlp/FiniteFarkas.lean) | `exact_decoding` and `canonical_cover` justify the reduction. `strong_duality` gives finite maximizing multipliers on every nonempty axis polytope, including dependent active rows. `termination`, `frontier_lower` and `complete_rounded` cover the search with rechecked witnesses. `publish` transfers the gap through objective scaling. |
| [Reflection sections and wider-window exact search](../report/topics/reflection-rescue/method.tex) | Full | [Walsh](Minlp/Walsh.lean)<br>[Reflection](Minlp/Reflection.lean)<br>[ReflectionWindow](Minlp/ReflectionWindow.lean) | `full_group` gives the exact integer Walsh test at any degree. `optimal_reduction` chooses a section of least reach. `solve` proves the window recurrence recovers a cube minimizer, with state and traceback counts and a separate carrier lift. |
| [Station-pattern certificates for shared-service assignment](../report/topics/shared-service-models/method.tex) | Full | [StationPatterns](Minlp/StationPatterns.lean) | `exact_value`, `pricing`, `threshold` and `certificate` give station feasibility and optimality with complete lists and exact optimization over them. For nonempty columns and a feasible master, [`master`](Minlp/PartitionPatternsLP.lean) also supplies the matching LP prices needed by `partition_supremum`. |

## A · Applications to new model classes

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Conditional shared-service perspective cuts](../report/topics/shared-service-conditional/method.tex) | Full | [ConditionalService](Minlp/ConditionalService.lean)<br>[ConditionalServiceBounds](Minlp/ConditionalServiceBounds.lean)<br>[ServiceHullRational](Minlp/ServiceHullRational.lean) | `block_iff` and `perspective_iff` treat all four encodings. `tangent_family` and `exact_cut` establish the joint cuts. `accepted` and `stored` account for selector displacement, source residuals and row rounding given error bounds. |
| [Diagonal attainment](../report/topics/diagonal-attainment/method.tex) | Full | [DiagonalAttainment](Minlp/DiagonalAttainment.lean) | `average_le` and `attainment` reduce the search to the diagonal for any common finite positive domain and any shared coordinate cost. `strict_certificate` proves uniqueness from strict enclosures. `log_tail` and `exp_tail` give series error bounds. |
| [Perspective cuts for exclusive shared service](../report/topics/shared-service-perspective/method.tex) | Full | [ServiceHull](Minlp/ServiceHull.lean)<br>[ServiceHullRational](Minlp/ServiceHullRational.lean)<br>[ConditionalServiceBounds](Minlp/ConditionalServiceBounds.lean) | `interval_hull`, `closed` and `family_iff` characterize the closed hull of an isolated exclusive block by independent supports. `capacity_hull`, `touching` and `cone_lift` cover the rational model with inactive modes and an optional service cap. |

## A · Known methods with merged implementations

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Acceptance-containing mixing delivery bounds](../report/topics/mixfix/method.tex) | Full | [Mixing](Minlp/Mixing.lean)<br>[MixingNetwork](Minlp/MixingNetwork.lean) | `Hull.sound` and `exact_exclusion` cover exact quality propagation. `deficit` and `delivery_cap` allow residuals. `network`, `aggregate` and `contradiction` cancel internal flows and bound total delivery even with cycles and zero inventory. |
| [Allocation projection and source-preserving on/off separation](../report/topics/allocation-projection/method.tex) | Full | [AllocationProjection](Minlp/AllocationProjection.lean)<br>[AllocationProjectionPaid](Minlp/AllocationProjectionPaid.lean)<br>[AllocationProjectionQuadratic](Minlp/AllocationProjectionQuadratic.lean)<br>[AllocationProjectionSearch](Minlp/AllocationProjectionSearch.lean) | `complete_bank` and `aggregate_bank` prove capped duality including endpoints. `rational_flows` and `master` give recovery. `coarse_le`, `marginal_le` and `trace_iff` prove both search bounds and completeness. `paid_root` covers source and cost allowances. |
| [Binary aliases from endpoint rows and strict objective dominance](../report/topics/binary-aliases/method.tex) | Full | [BinaryAliasSafety](Minlp/BinaryAliasSafety.lean)<br>[BinaryAliases](Minlp/BinaryAliases.lean)<br>[SpinReduction](Minlp/SpinReduction.lean) | `endpoint`, `forced`, `substitution` and `chain` prove the identities and preserve minimizers through elimination. `length_le` bounds the number of reductions. `transfer` allows a supplied movement and evaluation error budget. |
| [Certified chordal Shor root bounds](../report/topics/chordal-shor/method.tex) | Full | [ChordalShor](Minlp/ChordalShor.lean)<br>[ChordalShorBounds](Minlp/ChordalShorBounds.lean)<br>[ChordalShorCompletion](Minlp/ChordalShorCompletion.lean)<br>[ChordalShorDuality](Minlp/ChordalShorDuality.lean)<br>[ChordalShorElimination](Minlp/ChordalShorElimination.lean)<br>[ChordalShorSlater](Minlp/ChordalShorSlater.lean) | `repair`, `charge_once`, `checked_bound` and `infeasible` certify matrix repair, bounds and infeasibility. `completion`, `dense_values` and `strong_duality` prove the chordal reduction and price attainment under a perfect elimination order, explicit norm rows and the stated Slater conditions. |
| [Certified dual-gap budgets for integer quadratics](../report/topics/dual-gap-budgets/method.tex) | Full | [DualGap](Minlp/DualGap.lean)<br>[DualGapAllowances](Minlp/DualGapAllowances.lean)<br>[DualGapSearch](Minlp/DualGapSearch.lean) | `identity`, `lag_minimum` and `lower_bound` use a certified factorization and one multiplier vector. `skip_safe`, `enumerate_iff` and `prefix_count` cover pruning and enumeration. `paid_of_rounding` and `unique_optimum` handle allowances and fixing. |
| [Certified frustrated-cycle bounds and rows](../report/topics/frustrated-cycles/method.tex) | Full | [FrustratedCycles](Minlp/FrustratedCycles.lean)<br>[FrustratedMW](Minlp/FrustratedMW.lean)<br>[FrustratedPacking](Minlp/FrustratedPacking.lean)<br>[FrustratedRows](Minlp/FrustratedRows.lean)<br>[FrustratedTolerance](Minlp/FrustratedTolerance.lean)<br>[FrustratedWalks](Minlp/FrustratedWalks.lean) | `cycles`, `chords`, `separation_oracle` and `equivalent` connect odd-mask cuts, double-cover separation and multiset packing. `approximation` proves the factor for a completed exact run under the routing and cutoff conditions. `exact_bound` and `safe_bound` handle pricing and tolerances. |
| [Certified low-dimensional box bounds](../report/topics/low-dimension-engine/method.tex) | Full | [LowBox](Minlp/LowBox.lean)<br>[LowBoxRadial](Minlp/LowBoxRadial.lean)<br>[LowBoxSearch](Minlp/LowBoxSearch.lean)<br>[Matern](Minlp/Matern.lean)<br>[MaternSum](Minlp/MaternSum.lean)<br>[RadialKernels](Minlp/RadialKernels.lean)<br>[QuadraticBox](Minlp/QuadraticBox.lean) | `taylor`, `faces` and `cubic_cell` certify interval and Taylor bounds. `hessian_lipschitz` proves the tighter Matérn constant a³/3 + 22a∣b − a²/3∣ through the center. `lifted_cell` combines this with face bounds for signed sums and offsets. `cover` and `stop_carrier` certify the reported gap when the stopping test passes. |
| [Certified lower bounds for fixed-outline block layouts](../report/topics/dissection-layouts/method.tex) | Full | [Dissection](Minlp/Dissection.lean)<br>[DissectionTiling](Minlp/DissectionTiling.lean) | `accepted_code`, `pair_floor`, `safe` and `refute` handle rounding, separation and multiplier bounds. `frontier`, `exhausted` and `publish` give interrupted and completed bounds with allowances. `tiling` and `rigid` cover zero slack. |
| [Certified partition pattern proofs](../report/topics/partition-patterns/method.tex) | Full | [PartitionPatterns](Minlp/PartitionPatterns.lean)<br>[PartitionPatternsBlock](Minlp/PartitionPatternsBlock.lean)<br>[PartitionPatternsDominance](Minlp/PartitionPatternsDominance.lean)<br>[PartitionPatternsEnum](Minlp/PartitionPatternsEnum.lean)<br>[PartitionPatternsLP](Minlp/PartitionPatternsLP.lean)<br>[PartitionPatternsPair](Minlp/PartitionPatternsPair.lean)<br>[PartitionPatternsSafety](Minlp/PartitionPatternsSafety.lean)<br>[StationPatterns](Minlp/StationPatterns.lean)<br>[FiniteFarkas](Minlp/FiniteFarkas.lean) | `pair_to_cover` and `exact_cover` prove both encodings. `master` and `rational_supremum` derive price bounds from feasibility and nonempty columns. `search_exact`, `count`, `filter_column`, `exact_search` and `exact_finish` cover enumeration, pruning and publication. |
| [Conditioned assignment floors and DAG path search](../report/topics/onehot-transport-floor/method.tex) | Full | [TransportFloorGrid](Minlp/TransportFloorGrid.lean)<br>[TransportFloorPaid](Minlp/TransportFloorPaid.lean)<br>[TransportFloorPath](Minlp/TransportFloorPath.lean)<br>[TransportFloorSpan](Minlp/TransportFloorSpan.lean) | `conditioned` and `master` derive the assignment floor. `northwest_optimal`, `completion` and `dual_prices` justify the rank-one greedy rule. `bellman`, `conditional_exact`, `optimal` and `span` cover path conditioning, pruning and the capacity span bound. |
| [Fractional objectives and certified homogenization](../report/topics/ratio-objectives/method.tex) | Full | [RatioObjectives](Minlp/RatioObjectives.lean)<br>[RatioObjectivesBits](Minlp/RatioObjectivesBits.lean)<br>[RatioObjectivesProduction](Minlp/RatioObjectivesProduction.lean)<br>[OnOffHull](Minlp/OnOffHull.lean) | `homogenize`, `one_sided` and `project_integer` prove the transformation and private-bit projection. `certificate`, `exp_enclosure`, `production_ceiling` and `cover` prove signed bounds and search validity given denominator, row and evaluation bounds. |
| [Objective-grid optimality certificate for pedigree selection](../report/topics/pedigree-grid/method.tex) | Full | [PedigreeGrid](Minlp/PedigreeGrid.lean)<br>[Pedigree](Minlp/Pedigree.lean) | `nearest_min`, `difference` and `certificate` prove grid rounding and optimality within the residual. `from_backend` explicitly requires the validity of the backend dual bound, which the paper assumes. |
| [One-hot Potts elimination](../report/topics/potts-elimination/method.tex) | Full | [PottsElimination](Minlp/PottsElimination.lean)<br>[PottsModel](Minlp/PottsModel.lean)<br>[PottsPatterns](Minlp/PottsPatterns.lean) | `gauge`, `one_hot_iff` and `collect` derive the reduction. `optimal`, `solve` and `quotient` prove traceback for arbitrary elimination orders, including the symmetry quotient. `state_count`, `transitions` and `table_bounds` give table sizes and costs. |
| [Positive monomials in log coordinates](../report/topics/log-space-monomials/method.tex) | Full | [LogSpace](Minlp/LogSpace.lean)<br>[LogSpaceAdapters](Minlp/LogSpaceAdapters.lean)<br>[LogSpaceCurvature](Minlp/LogSpaceCurvature.lean)<br>[LogSpaceTables](Minlp/LogSpaceTables.lean) | `continuous` proves positive substitution, convexity and objective preservation. `code_hull`, `count_exact` and `decoder_radius` cover discrete graphs. `tube`, `rewritten` and `additive` give the common lift under source error bounds. `physical_convex` proves the curvature test. |
| [Projected hulls of affine operating alternatives](../report/topics/option-zonotopes/method.tex) | Full | [OptionZonotopes](Minlp/OptionZonotopes.lean)<br>[OptionZonotopesCert](Minlp/OptionZonotopesCert.lean)<br>[OptionZonotopesNormals](Minlp/OptionZonotopesNormals.lean) | `cayley`, `finite_separator`, `candidate_count` and `finite_rows` give the projected hull and finite normal set. `barycentre` and `separates_iff` test improvement over single-variable bounds. `box` and `final_row` transfer the cuts with certified errors. |
| [Shared polar products and cone supports](../report/topics/polar-pair-cones/method.tex) | Full | [PolarPairs](Minlp/PolarPairs.lean)<br>[PolarPairsArc](Minlp/PolarPairsArc.lean)<br>[PolarPairsHull](Minlp/PolarPairsHull.lean)<br>[PolarPairsSafety](Minlp/PolarPairsSafety.lean) | `sharing`, `rotated`, `supports` and `separate` prove orientation sharing and cone separation. `switched_hull`, `arc_hull` and `disk_hull` characterize the projections. `switched_allowance` transfers errors and `no_descent` proves first-order degeneracy. |
| [Shared-scalar cubic moment hull cuts](../report/topics/shared-scalar-graphs/method.tex) | Full | [CubicMomentHull](Minlp/CubicMomentHull.lean)<br>[CubicMomentSpectrum](Minlp/CubicMomentSpectrum.lean)<br>[CubicMomentSupports](Minlp/CubicMomentSupports.lean) | `atoms` and `hull_iff` prove the odd-degree moment characterization including singular matrices. `two_atoms`, `rows_iff`, `eigenvector_cut` and `stored_row` cover cubic graphs, separation and rounding. `supports_iff` applies to continuous joint graphs. |
| [Small integer quadratic optimization](../report/topics/integer-quadratic/method.tex) | Full | [IntegerQuadratic](Minlp/IntegerQuadratic.lean)<br>[IntegerQuadraticError](Minlp/IntegerQuadraticError.lean) | `decomposition`, `budget`, `prune` and `interval` give the exact square and integer bounds. `traversal`, `complete`, `published` and `live` prove optimality and transfer from a completed search with a feasible seed. `native_error` uses the stated arithmetic error model. |
| [Targeted RLT across packing and partition rows](../report/topics/onehot-rlt/method.tex) | Full | [OneHotRLT](Minlp/OneHotRLT.lean)<br>[OneHotRLTWitness](Minlp/OneHotRLTWitness.lean) | `base_projection` constructs the omitted products for one row. `independent` extends this to disjoint uses and `shared_obstruction` shows why sharing matters. `accepted`, `matching`, `flow` and `zero_optimum` cover margins and fractional witnesses. |
| [Written perspectives and private-copy disjunctions](../report/topics/onoff-hull-forms/method.tex) | Full | [OnOffHull](Minlp/OnOffHull.lean)<br>[OnOffHullCopies](Minlp/OnOffHullCopies.lean)<br>[OnOffHullMargins](Minlp/OnOffHullMargins.lean) | `written_convex`, `accepted_support`, `closure` and `gap` cover perspective rows and slice bounds. `compact_exact` proves private-copy elimination and recovery. `shadow` and `weighted_allowance` bound errors given source residuals and derivative bounds. |

## B · Theory

| Report topic | Coverage | Lean modules | Results and limits |
| --- | --- | --- | --- |
| [Cutoff bounds for every real root of triangular kinetic collocation models](../report/theory/all-root-stage-bounds/method.tex) | Full | [StageBounds](Minlp/StageBounds.lean) | `cutoff`, `eliminate`, `adjugate_bound`, `box` and `coefficient_bound` bound every real root under the observation, determinant and matrix bounds. The certificates are inputs. |
| [Division-free propagation around cycles of bilinear equalities](../report/theory/bilinear-cycle-contractor/method.tex) | Full | [BilinearCycle](Minlp/BilinearCycle.lean) | `projection` and `finite_intervals` prove retention for closed walks including zero scale, singleton intervals and the endpoint characterization by at most four quadratics. |
| [Exact small-block lifts for PSD constraints with bordered Z-matrix structure](../report/theory/bordered-z-matrix-lifts/method.tex) | Full | [BorderedZ](Minlp/BorderedZ.lean) | `assembly` gives the PSD equivalence over reals and rationals, including singular blocks, their orders and their count. The polynomial bit-cost bound is open. |
| [Exact budget-star support with few weight types](../report/theory/budget-star-oracle/method.tex) | Partial | [BudgetStar](Minlp/BudgetStar.lean) | `mixed_oracle`, `convex_oracle`, `num_choices` and `rational_optimum` give the exceptional leaf, pricing, class counts and rational attainment. The cell arrangement and bounded polygon search remain open. |
| [One-pass optimum-preserving caps on parallel-unit counts](../report/theory/canonical-count-caps/method.tex) | Full | [CountCaps](Minlp/CountCaps.lean) | `least_counts`, `one_pass`, `minimizer_fixed` and `optimal_iff` give simultaneous caps with monotonicity, idempotence and preservation of every optimum, including idle stages. |
| [Joint hulls of a scalar, a convex anchor and its common-factor products](../report/theory/common-factor-anchor-hulls/method.tex) | Partial | [AnchorEnvelope](Minlp/AnchorEnvelope.lean) | `small_law` gives at most n + 1 atoms. `hull_interval` and `integer_hull_interval` give the single-anchor hull for convex functions with n + 3 and 2n + 4 witness bounds. Arbitrary measures, rational separation and the two-anchor theorem remain open. |
| [Compatible scalar laws for affine inputs and coupled leaves](../report/theory/common-factor-compatible-laws/method.tex) | Partial | [CompatibleLaws](Minlp/CompatibleLaws.lean)<br>[AffineLaws](Minlp/AffineLaws.lean) | `center_interval`, `center_square`, `projection`, `finite_strikes` and `maximal` cover chord geometry, square uniqueness and the staircase upper law. `affine` requires `FiniteStrassen` for sufficiency and the support bound. |
| [Exact optimization of common-factor products under a few linking rows](../report/theory/common-factor-linking-oracle/method.tex) | Partial | [LinkingOracle](Minlp/LinkingOracle.lean) | `piece_bound` and `Cover.search` give exact continuous and integer search with at most 4k + 6 tests per piece. They require a finite optimal basis cover. Degenerate cover construction and algebraic root isolation remain open. |
| [Upper caps for critical positive feedback loops](../report/theory/critical-feedback-caps/method.tex) | Full | [CriticalFeedback](Minlp/CriticalFeedback.lean) | `adjusted_unit`, `constant_cap`, `affine_cap` and `no_linear_estimate` give invertibility, both coordinate caps and sharpness with the supplied positive Perron vectors. |
| [Exact one-sided relaxation of cyclic convex graph equalities](../report/theory/cyclic-graph-epigraphs/method.tex) | Full | [CyclicEpigraph](Minlp/CyclicEpigraph.lean) | `projection`, `infimum_eq`, `recover_optimizer`, `gap` and `convex_epi` give fixed-point recovery, preservation of the optimum and a quantitative error bound. |
| [Convex lower models from quadratic equality defects](../report/theory/equality-defect-bounds/method.tex) | Full | [EqualityDefect](Minlp/EqualityDefect.lean) | `model_le`, `convex_model`, `anchor_minimizes`, `product_majorant` and `floor_gap` cover the convex model, its certificate, box restriction and product corrections. |
| [Exact indicator quadratics through activation-mask value covers](../report/theory/indicator-activation-covers/method.tex) | Partial | [ActivationCovers](Minlp/ActivationCovers.lean) | `cover` and `reduce` establish the signed-feature bound and optimization reduction with ties. `two_hub` uses sound and complete component tables. Generating the active sets and proving the equality-case hardness result remain open. |
| [Integer bound-tightening closure for every incumbent cutoff](../report/theory/integer-cutoff-events/method.tex) | Full | [CutoffEvents](Minlp/CutoffEvents.lean) | `all_cutoffs` proves simultaneous closure for all finite cutoffs from at most W + 1 records and 2n(W + 1) face queries. `sharp` proves the limiting example. |
| [Column-area rows for rectangle layouts in a fixed container](../report/theory/layout-column-area-cuts/method.tex) | Full | [ColumnArea](Minlp/ColumnArea.lean) | `strip`, `hull_rows`, `strips` and `rows` cover the area estimate, both convex hull rows and local and global tolerance charges. |
| [Envelopes of real-exponent monomials on a ratio wedge](../report/theory/monomial-wedge-envelopes/method.tex) | Full | [WedgeEnvelopes](Minlp/WedgeEnvelopes.lean) | `nonzero`, `degree_zero`, `domain_hull` and `envelopes` give the graph hulls, closure and envelope heights across the exponent sign cases, with coincident bounds handled separately. |
| [Exact unequal-disk packing in a narrow strip using the Supnick tour](../report/theory/narrow-strip-disk-orders/method.tex) | Full | [DiskOrders](Minlp/DiskOrders.lean)<br>[StripArea](Minlp/StripArea.lean) | `test_iff`, `optimal_strip`, `least_area`, `width_certificate` and `area_certificate` give optimal order, alternating placement and rational near-optimal packings. The polynomial bit-cost bound is open. |
| [Exact one-core quadratic optimization by maximal min cuts](../report/theory/one-core-cut-oracle/method.tex) | Full | [OneCore](Minlp/OneCore.lean) | `largest_min_cut`, `oracle`, `solve` and `rational_optimum` give the reduction with precedence, at most 2n + 1 cut queries, at most n + 1 scalar searches and rational attainment. The polynomial bit-cost bound is open. |
| [Ceilings on the gain from bound tightening restricted to selected coordinates](../report/theory/partial-lift-obbt-ceilings/method.tex) | Full | [PartialLift](Minlp/PartialLift.lean) | `persistence`, `screen_subsets` and `best_slice` prove the gain ceiling, simultaneous screening and the optimal common witness using the four McCormick planes. |
| [Prefix-additivity criterion and subset DP for nonlinear ordering objectives](../report/theory/pivot-local-ordering/method.tex) | Full | [PivotOrdering](Minlp/PivotOrdering.lean) | `quadratic_iff`, `optimize_pivots`, `trace_correct` and `arc_count` cover the mixed-difference criterion, subset recurrence, optimal order and table work for total orders. |
| [Removing unneeded primes from integer monomial systems](../report/theory/prime-purification/method.tex) | Full | [PrimePurification](Minlp/PrimePurification.lean) | `PositiveModel.exact` and `horn_exact` handle signed exponents with positive variables and the extension to zero variables with least Horn support. |
| [Projecting source-flow provenance onto mixing-network columns by one circulation](../report/theory/provenance-circulation-cuts/method.tex) | Partial | [Provenance](Minlp/Provenance.lean) | `projection`, `circulation_iff_fullFlow` and `separation_of_cut` prove the two projections and a separating row from a deficient cut. `separation` assumes Hoffman’s circulation criterion to guarantee such a cut. |
| [Exact ranges of translated radial pairs and stencils](../report/theory/radial-contrast-bounds/method.tex) | Partial | [RadialContrast](Minlp/RadialContrast.lean)<br>[ContrastBounds](Minlp/ContrastBounds.lean) | `pair_range`, `stencil_range`, `allocation`, `axis` and `axis_bracket` prove the extrema, axis reduction and rational bracket with a near-optimal point. The grid enclosures exist by density. A certified procedure to compute the transcendental enclosures is missing. |
| [Convex reformulation from jointly reachable recourse curvature](../report/theory/reachable-recourse-curvature/method.tex) | Partial | [ReachableCurvature](Minlp/ReachableCurvature.lean) | `recover`, `convexOn_iff` and `conic_reformulation` prove elimination, the reachable Hessian test and the conic projection over the reals after affine reduction. Rational cone data and the separate proportional-group formulation remain open. |
| [Exact sparse product hulls on low-rank allocation polytopes](../report/theory/resource-rank-product-hulls/method.tex) | Partial | [AllocationSupport](Minlp/AllocationSupport.lean) | `uncapped_reduction`, `capped_sparse_hull`, `bipartite_bounds` and `triangle_free_bounds` prove support reduction and size bounds. The semidefinite lifts, exact rational optimization and rank-four obstruction remain open. |
| [Exact and approximate hulls of signed quadratic stars](../report/theory/signed-star-hulls/method.tex) | Partial | [SignedHulls](Minlp/SignedHulls.lean)<br>[StarHelly](Minlp/StarHelly.lean)<br>[StarRepair](Minlp/StarRepair.lean) | `signed_iff` proves the positive-center projection. `common_weights`, `repair_mem` and `star_gap` prove local-to-global repair and the objective bound. The classification of all graphs admitting a finite semidefinite lift remains open. |
| [Path-history cuts for mixing networks with linear treatment units](../report/theory/treatment-path-cuts/method.tex) | Partial | [TreatmentPaths](Minlp/TreatmentPaths.lean) | `pricing` works directly from flow balances, including closed circulations. `point_split` handles point boxes. The finite-support decomposition and a derivation of matching restricted-master prices for `master_exact` are missing. |
| [Exact indicator quadratics with one positive interaction through Schur submodularity](../report/theory/two-hub-indicator-submodularity/method.tex) | Partial | [TwoHub](Minlp/TwoHub.lean) | `coordinate_test`, `convex`, `four_branches` and `solve` prove the sign and reachability criterion, convexity and reduction to four submodular minima. The rational optimizer and independently checkable global certificate remain open. |

## Shared results and dependencies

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

The following external projects provide related results on other toolchains.
They are separate from the pinned dependencies.

- [Econlib’s discrete Strassen result](https://lean4.party/docs/Econlib/Probability/Order/Strassen/DiscreteGeneral.html)
  returns a measure. Its [toolchain](https://github.com/danlyng/Econlib/blob/main/lean-toolchain)
  uses Lean 4.29. The affine-law theorem needs a finite coupling matrix on 4.35.
- [TauCeti’s Hoffman theorem](https://github.com/TauCetiProject/TauCeti/blob/cd41bffcb343151b3e58c89392e206b11fe78c1c/TauCeti/Combinatorics/Network/Hoffman.lean)
  targets [Lean 4.36.0-rc2](https://github.com/TauCetiProject/TauCeti/blob/cd41bffcb343151b3e58c89392e206b11fe78c1c/lean-toolchain).
  The circulation proof exposes the required criterion as a hypothesis.
- [Duality](https://github.com/madvorak/duality) includes matrix LP duality on
  [Lean 4.18](https://github.com/madvorak/duality/blob/main/lean-toolchain).
  [Farkas Lean](https://github.com/jmoy/farkas_lean) uses Fourier–Motzkin
  elimination on [Lean 4.28](https://github.com/jmoy/farkas_lean/blob/main/lean-toolchain).
  [FiniteFarkas](Minlp/FiniteFarkas.lean) works directly with linear forms on
  arbitrary real modules in the pinned toolchain. Its active-row multipliers
  cover lower-dimensional faces without requiring a strictly feasible point.
  The rectangle axis, partition pricing and chordal duality proofs all use it.

## A · Measured topics outside the proof scope

These six measured topics have no solver merge and no separate coverage
claim in this index. All six have the primary label “known method”.
Two have secondary contributions. The [finite cover chapter](../report/topics/finite-energy-cover/meta.json)
adds a four-cycle cover for bipartite balances. The
[matching chapter](../report/topics/matching-certificate/meta.json) applies
known results to a new model class. The seven other measured topics without
merges have proofs in the tables above.

- [Uniform-clique assignment flow](../report/topics/assignment-flow/)
- [Concave rank-one cardinality](../report/topics/concave-cardinality/)
- [Complete finite covers from integer energy rows and binary flows](../report/topics/finite-energy-cover/)
- [Integer aggregate rows](../report/topics/integer-aggregate-row/)
- [Determinant and permanent matching certificates](../report/topics/matching-certificate/)
- [Reciprocal resource certificates](../report/topics/reciprocal-resource-certificate/)
