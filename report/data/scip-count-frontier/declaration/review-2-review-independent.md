# Independent whole-feature review: native count frontier

Reviewed commit: `cf98703939f5b3e284e123ffaeb7102f8f743319`.
Reviewer: `/root/grid_counts`, independent of the implementation and its mathematics.
Verdict: **APPROVED** within the stated static-problem and valid-presolve contract. No unresolved required change.

## Mathematics and code

I read the complete new native kernel, presolver integration, committed tests, `derivation.md`, shared kernel mathematics, and final local qualification packet. The elimination graph completes each removed neighborhood to a clique. Choosing the earliest remaining separator variable as parent gives an elimination tree whose child separator is contained in the parent bag. Each source monomial is assigned once, at its earliest eliminated variable; the constant belongs once to the virtual root. Each binary resource weight belongs once to its own node, while separator weights are excluded from the child's total. Consequently child forgotten-variable sets are disjoint, and their min-plus convolution with the parent bit computes exactly the minimum objective conditional on separator values and the complete forgotten total. Signed ranges are kept intact until root filtering. Reverse convolution predecessors and stored minimizing bits reconstruct every original bit exactly once, and independent polynomial/resource replay checks the result.

I checked zero-weight/disconnected components, negative weights, ties, empty selected totals, the virtual root, bit63 and the all-one64-bit mask, monomial ownership and projections, signed ceiling/floor after positive-GCD normalization, objective and carrier signs, finite row sides, offsets, exact integer magnitude bounds, sentinel exclusion, checked arithmetic, planned allocations, trace ranges and cancellation. The fixed caps turn incomplete work into refusal rather than a partial certificate.

The integration proves a fresh lower bound from the **actually imposed current** nonlinear objective relation and resource row. It makes no individual binary fixing. Under the accepted static mathematical problem and valid prior transformations, minimizing those rows over the binary/resource superset proves the carrier bound, even when other constraints exist. The incumbent has a separate obligation: its full point passes current and original SCIP checks, while native stores those checks do not cover are refused explicitly. The scan includes carrier VLB/VUB/implications and global/local holes, original holes, clique tables, pricing/Benders, and retained fixed/aggregated owners. Row lifecycle flags and coefficient/type/domain contracts are checked. Stop tests occur around point checking and submission, including after `SCIPtrySolFree` and before tightening. Source grammar is eager, so zero multipliers and powers do not discard unsupported domain operators.

An initial abstract concern about original/live polynomial equality was reconciled with root and the required reviewer: this is a fresh live implied bound, not a reused original polynomial certificate or optimum-preserving bit fixing. Arbitrary problem-changing callbacks and invalid presolvers are outside the explicitly supported contract. No concrete defect within the accepted static/valid-transformation contract was found; no extra canonical-source framework is required by this proof.

## Independent verification

Commands run by this reviewer:

```sh
g++ -std=c++11 -O1 -g -fsanitize=undefined -fno-sanitize-recover=all \
 -I /home/sgusev/worktrees/minlp-scip-count-frontier/src \
 /home/sgusev/work/minlp-campaign/count-frontier/review-grid-counts/native_oracle.cpp \
 -o /home/sgusev/work/minlp-campaign/count-frontier/review-grid-counts/native_oracle
/home/sgusev/work/minlp-campaign/count-frontier/review-grid-counts/native_oracle
ctest --test-dir /home/sgusev/work/minlp-campaign/count-frontier/scip/build \
 -R '^unittest-presol-countfrontier(_core)?$' --output-on-failure
```

Independent exhaustive oracle: **315** signed-resource polynomial cases, dimensions2–10, match complete enumeration in optimum, selected total and witness. Additional64-bit all-one witness, full signed256-span and interruption cases pass. UBSan reports no issue.

Both targeted CTest executables pass. Direct verbose runs confirmed **7 integration groups + 8 core groups = 15 passing groups**, including the author's360 exhaustive cases and the lifecycle/native-metadata cases. These groups are not added to independent random cases as a unique aggregate count.

The final packet's two fresh explicit-epigraph `.nl` activations return exact primal=dual64 and139 at zero nodes with the exact planned switch. The repeated baseline/candidate-off checks on four cases agree in status, objective, bound, nodes and all LP calls/iterations. I inspected those records and their complete commands, the fixed broad ten-instance prospective cohort, and the documented lack of an official positive admission. Local outcomes support correctness and activation, not timing or a solver-speed claim.

Reviewer artifacts: `../review-grid-counts/native_oracle.cpp`, `native_oracle.log`, and `native_tests.log`. The worktree remained clean at the reviewed commit. No source edits or remote actions were performed by this reviewer.
