# Count-frontier kernel: contract and proof

The input is a multilinear integer polynomial f(x)=sum_M c_M product(i in M)x_i on n independent binary variables, and one signed integer resource interval L<=sum_i w_i*x_i<=U. The kernel computes the exact minimum and one attainer, or returns a bounded-work refusal. An empty selected total set is returned separately, with no public infeasibility authority. Native source recognition and whole-model validation belong to the calling SCIP presolver.

The implementation is fresh C++11 in `src/scip/countfrontier_internal.hpp`. Its interface is `scip_countfrontier::solve(n, terms, weights, lower, upper, stop)`, with `Term{mask,coefficient}` and `Result{success,empty,value,total,assignment,stats,reason}`. A complete exact answer has `success=true` and `empty=false`. A refusal has neither flag; an exhausted but empty total set has only `empty=true`.

## Elimination tree

Construct the primal graph: variables sharing a nonzero monomial form a clique. Repeatedly remove the variable with the fewest missing edges among its remaining neighbors, breaking ties by degree and original variable index. Make its remaining neighborhood a clique before removing it. This deterministic min-fill order depends only on polynomial structure.

For an eliminated variable v, its separator S_v is its remaining neighborhood at its elimination. Its parent is the separator vertex eliminated first afterward; an empty separator makes the node a child of a virtual root. Every child separator is contained in its parent's bag consisting of the parent variable and parent separator. This follows from the fill clique: all other vertices of the child's separator remain adjacent to its earliest-eliminated member. Each polynomial monomial belongs to the node of its earliest-eliminated variable; because the monomial was initially a clique, all remaining variables of that monomial occur in that node's separator. Constant terms belong only to the virtual root.

For each parent, its child subtrees partition the parent subtree variables other than the parent own variable. Different child subtrees are disjoint; ancestor and descendant subtrees are nested. A separator variable belongs outside its conditioned subtree and is not counted as a resource contribution inside that subtree.

## Message invariant

Let V_v be the eliminated variables in v's subtree. The message M_v(s,t) is the least sum of all polynomial terms owned in that subtree, among assignments of V_v with separator assignment s and forgotten total t=sum(i in V_v)w_i*x_i. Impossible cells have an infinity sentinel distinct from every finite integer cost.

For a fixed bag assignment (s,b), initialize the local polynomial cost and own resource w_v*b. Combine children one at a time. A child separator assignment is the exact projection of the parent bag assignment. Combine the current prefix profile with the child's conditioned message by min-plus convolution:

    next[t] = min_{p+q=t} (previous[p] + M_child(project(s,b),q)).

The own variable is counted exactly once at initialization, and child subtrees are disjoint. The graph separator property ensures there is no remaining polynomial term joining different child interiors. The child message invariant therefore implies the parent invariant. Minimizing over b in {0,1} finishes M_v. The virtual root performs the same child convolutions without an own variable, adds constant terms once, and filters totals in [L,U] only after all components are combined. Its minimum is exactly the requested constrained optimum.

Signed child totals must never be filtered against the final interval early. For example, two independent components with weights -2 and +2 can jointly attain total zero even though the first alone has total -2. The implementation retains each subtree's entire attainable enclosing interval, from the sum of its negative weights to the sum of its positive weights.

## Traceback and replay

For every output cell the message records the selected own bit. For every fixed bag assignment and child-convolution layer it records the selected child total at each prefix total. Walking layers backward splits the parent total into disjoint child totals plus the own contribution. Recursing through the elimination tree sets each original variable exactly once. The kernel checks this ownership explicitly and independently re-evaluates the input polynomial and signed resource at the full reconstructed 64-bit assignment. It returns authority only when both values agree with the root optimum and selected total and the selected total lies in [L,U].

No source variable fixing is implied by this kernel. The result is one exact attainer, not a uniqueness certificate.

## Admission and resource limits

- n is between 2 and 64 inclusive; the bit-64 case never shifts by 64.
- Every support is in range and has degree at most four.
- The sum of absolute source coefficients is strictly less than 2^46.
- Each weight is in [-256,256], and sum_i|w_i|<=256, so every subtree total span is at most 257.
- Every separator has at most 11 variables.
- Total allocated output cells are at most 100,000.
- Stored convolution predecessor entries are at most 200,000.
- Candidate pairs examined by convolutions are at most 1,000,000.
- Metered graph, message, initialization and traceback work is at most 4,000,000 operations.
- Conservative explicit array reservations, including metadata and scratch cost arrays, stay within 32 MiB.
- The optional stop callback is checked initially, periodically during metered work, and before successful return.

Every addition checks the signed 64-bit bounds before performing the operation. In a complete admitted computation, finite message costs are sums of disjoint subsets of source coefficients and have absolute value below 2^46. The infinity sentinel `INT64_MAX` therefore cannot collide with a finite objective. Resource values fit in [-256,256], and signed 16-bit traceback totals are sufficient. A cap, failed invariant, overflow, or stop request returns a refusal with no mathematical authority.

## Targeted checks executed

The committed Criterion file is `tests/src/presol/countfrontier_core.cpp`. Eight tests pass:

1. 360 random signed-resource instances with n=2..10, constants, repeated monomials, degree up to four, positive and negative coefficients and weights; every answer is compared against independent exhaustive enumeration of all original assignments.
2. A signed-prefix regression where a -2 component and +2 component must combine before final interval filtering.
3. Disconnected polynomial components, zero weights, and an empty final interval selection.
4. A 64-variable path with objective 128*sum(i=0..62)(x_i-x_(i+1))^2-sum_i x_i: unconstrained optimum -64; exact cardinality 32 optimum 96.
5. A 64-variable weighted-field path with objective 128*sum(edge changes)-sum_i(1+i mod 3)x_i and cardinality 32: exact optimum 64, attained by the final 32 positions. Two transitions cost at least 256-96=160, so the one-transition suffix with field sum64 is globally optimal.
6. Dimensions, coefficient/weight/support boundaries, degree, interval validity, INT64_MIN coefficient refusal, immediate stop, and stop during computation.
7. A 13-clique exceeds the separator width and refuses without a witness.
8. Deterministic structures separately trigger output-cell, candidate-pair, predecessor-entry, and metered-operation refusals.

A first weighted-field test expected 65 from the 32-bit prefix; it failed because the suffix has field sum64 and objective64. The independent expected value was corrected analytically; the algorithm required no change.

The core tests were compiled with C++11, optimization, `-Wall -Wextra -Werror`, and linked against the existing Criterion 2.4.2 installation. The initial seven-test suite also passed AddressSanitizer and UndefinedBehaviorSanitizer. After adding the four independent cap-trigger fixtures and more conservative memory/work reservations, the final eight-test suite passed again; the final eight-test suite also passed AddressSanitizer and UndefinedBehaviorSanitizer (`-fsanitize=address,undefined`, `ASAN_OPTIONS=detect_leaks=0`, Criterion `--jobs=1`).

Example exact build/run command:

    g++ -std=c++11 -O2 -Wall -Wextra -Werror \
      -I/home/sgusev/worktrees/minlp-scip-count-frontier/src \
      -I/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2/include \
      /home/sgusev/worktrees/minlp-scip-count-frontier/tests/src/presol/countfrontier_core.cpp \
      -L/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2/lib \
      -Wl,-rpath,/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2/lib \
      -lcriterion -o /home/sgusev/work/minlp-campaign/count-frontier/coretests
    /home/sgusev/work/minlp-campaign/count-frontier/coretests --verbose

These checks establish correctness on the stated finite panels and boundaries. They do not measure solver speed, qualify source recognition, or replace native off-checks and server decision runs.

## Additional independent core review

A separate agent checked the entire kernel, invariant, graph ownership/projection, signed intervals, convolutions, traceback, integer/bit boundaries, resource caps, and stop handling. No correctness defect was found. Its independent standalone checker passed 1,050 exhaustive cases with 2–16 variables (801 feasible, 249 empty), 100 arbitrary relabelings of 64-variable path objectives, and boundaries near 2^44 with bit 63 and weights ±128. The review and standalone source are in `independent-kernel-review.md` and `independent-kernel-audit.cpp` in this campaign directory. Native SCIP integration was outside that focused review.
