# Improvements and alternatives

Each disposition concerns the narrow frozen-round objective-only consumer. It does not claim an optimal possible algorithm or rule out future work.

| Idea | Proof/value | Decision and complete cost boundary |
| --- | --- | --- |
| Direct signed fibers (AF1) | Best diagnostic lift at the supplied input, no Slater anchor; signs and squares included. | Core. Full O(n+m) arithmetic, plus admission, actual-row check and certificates. No second slice LP. |
| Frozen point plus frozen scalar floor (BT03-F) | New explicit specialization: a frozen feasible input lies inside exact frozen support box; refibering A and cutoff prove the sandwich; old lower floor survives nesting. | Incorporate. Try before a paid checkpoint. No vector-dual transport or stale-lift assumption. May be weak because L0 is old; no solver-time theorem. |
| Cached rebuilt objective point/floor | Base AF1 allows any valid point/floor, not necessarily an optimum or fresh solve. | Incorporate after complete survival validation and nesting proof for the scalar floor. Full relevant row validation is paid; no old boolean flags. |
| Coordinate-extrema pooling | Componentwise maxima of lower support values need only O(n) state. Adding the candidate makes A nonempty. | Incorporate. Copying and validating each dense native point costs at least its size; capture only useful available points, not an unbounded reservoir. |
| Redundant in-sweep bound updates | Every R0 point satisfies its certified support bounds, so intersecting R0 with those bounds leaves the frozen feasible set unchanged. | Incorporate this exact compatibility lemma; it does not certify existing floating exports, integer rounding or changes to envelope rows. |
| Bounded checkpoint at existing stages | One rebuilt objective checkpoint may replace many remaining signed LPs. | Conditional policy only. Try cheap reuse first; at most one extra checkpoint per round initially. Count build, certificate recovery, warm-state loss, fallback and all admission costs. |
| AF2 occurrence weights | Conservative sufficient loss/cutoff bound; square incidence counted twice. | Optional prescreen; direct fibers are at least as strong at the same arithmetic order. No expensive scheduler in initial core. |
| Pointwise graph-deficit cap | V<=f(x) and direct fiber difference is bounded by graph-repair deficit. | Incorporated as proof/comparison; direct evaluation already captures it. Separate caches add no demonstrated benefit. |
| Incident-product sparse reuse | Correct with same input, endpoint/row identities and fully valid cached sums. | Defer. Full O(H+n+m) checks are simpler for first consumer. Changing x can force a full refresh; infrastructure cost may erase saving. |
| LP after each direction | Mathematically possible if each fresh state is proved correctly. | Reject initial policy: acquisition can rival a directional probe and destroy warm-state amortization. No cost evidence supports it. |
| P3 heterogeneous endpoint precision | Conditional geometric-gap work comparison exists in inexact-precision. | Defer: native engine supplies no certified geometric work/refinement premise. Weights alone do not supply it. |
| P4 integer-bound separation | Exact rational frozen support rounding under separately proved bounds. | Outside this continuous comparator; combining rounding changes witness and scope. Not smuggled into AF1. |
| T1/T5 exact graph/selected-set common witness | Stronger temporal scope for a named coordinate set; complete recourse can handle linked products. | Comparison only. Can yield a weaker one-round ceiling, and a slice LP may cost more than probes. Not a free generalization. |
| Component-local/movable-block repair | Reviewed fixed-input/local witness and independent selected-block LP contracts. | Defer until an authentic linked-row workload and cheap native repair exist. Objective-only fibers already separate. Selected squares/internal block edges excluded in MB. |
| New cuts, product-linked rows, recursive DAG | Original AF1 automatic independence/nesting proof fails. | Refuse. Full separately proved row-aware extension required; current packet proves none for arbitrary nonlinear rows. |
| More square tangents in current builder | Valid graph rows do not imply nested finite tangent families under box change. | Refuse under automatic AF1 admission; actual family needs a new proof, not deletion of inconvenient rows from evidence. |
| Broad BT01 provenance/dual transport | Different certificate decomposition and cross-rebuild data problem. | Deferred; not needed for scalar old floor monotonicity or direct fibers. No infrastructure project in this lane. |
| Automatic SCIP parity | Existing primal filtering/genvbounds may already cover some savings; live LP exceeds grammar. | Defer until separate actual source and marginal-cost case. Discopt reach is not SCIP reach. |

All claims need the two final whole-packet reviews. Author fixtures and historical acceptance are additional evidence, not replacements for those reviews. No speed guarantee follows from a smaller diagnostic gap or fewer support calls.
