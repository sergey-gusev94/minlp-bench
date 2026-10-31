# Independent whole mathematical review of the stronger low-energy cover

Reviewer: `/root/integer_energy/math_review`.

Reviewed complete claim and proof: `threshold-proof.txt`, SHA-256 `fa80f23b0c3e503262a20066fb01d76b97d3a2fff96177d91aaa0c040766f40c`.

Verdict: **accepted within the stated domain**. No mathematical gap found. This is an independent whole-proof review, distinct from the author's checks and the parent's review. No novelty or measured solver-speed claim follows.

The source contract is sufficient: exact normalized unweighted vertex balances, one integral variable per edge of a finite simple bipartite graph, an integral center satisfying those balances and its original bounds, strictly positive diagonal rational quadratic weights, and an exact gradient decomposition into vertex potentials. The linear term at the center then vanishes for every balance-preserving displacement. Additional original constraints can only remove candidates. Their feasibility must still be checked on every candidate, as the statement requires.

For a nonzero integral displacement, every vertex in its support has degree at least two. Each support component therefore contains a bipartite cycle and at least four edges. A support with at most five edges is connected; its bipartition sizes are at least two each and sum to at most five. Four vertices force K2,2 and exactly four edges. Five vertices have parts of sizes two and three, and minimum degree two on the size-three part requires all six edges. Thus no five-edge support exists, and the only nonempty support smaller than six edges is a four-cycle.

On a four-cycle, the balance equations force a common alternating integral amplitude t. If abs(t)>=2 its energy is at least 4 times the sum of the cycle's weights, hence at least 4*E4. Any other nonzero support has at least six distinct edges and energy at least E6. Consequently B<min(E6,4*E4) leaves exactly the claimed superset: zero and signed unit four-cycles. This argument covers disconnected graphs, absent small cycles, and fewer than four or six original edges under the declared infinity convention. Coordinate bounds only remove moves.

Both strict boundary examples are valid original-model counterexamples: a unit-weight four-cycle at B=16 admits amplitude two, and a unit-weight six-cycle at B=6 admits its unit circulation. In the unit-weight four-cycle at B=15 the new cover is complete while the older B<min(E6,2*E4) gate refuses. The stated improvement is therefore strict, and neither threshold equality can be included universally.

Independent finite check: enumerated every simple labeled subgraph of K2,2, K2,3, and K3,3. For each graph, chose a spanning forest, assigned each free chord an integer from {-2,-1,0,1,2}, and recovered tree-edge values by exact vertex balance elimination. Checked the support classification and the energy implication under uniform weights and fixed-seed positive integer weights. All 7,864 graph/circulation/weight cases passed; 2,339 lay strictly inside the threshold. Also checked both boundary witnesses at exact energies 16 and 6. This finite test supports the proof and does not replace it.

No implementation has been reviewed under this receipt. In particular, a future recognizer must establish the full simple-graph source contract, exact potential identity, exact center feasibility for bounds and balances, positive weights, and full original-model checking before publishing an optimum or infeasibility result.
