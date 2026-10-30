Symmetry graph coloring can merge distinct numeric model labels when they are close under SCIP's comparison tolerances, and can omit a tiny nonzero aggregation constant. Labels such as `1e-13` and `2e-13` previously received the same color. With large variable bounds, those coefficient differences can materially change a constraint, so a graph permutation need not preserve the model.

A reduced four-variable portfolio witness confirms the problem: `(i14,i10,i9,x8)=(10860,0,89140,0.0295)` satisfies its budget and risk row. Swapping `i14` and `i9` preserves their bounds, objective and budget coefficients but changes quadratic risk from approximately `0.0008688764448` to `0.0052290724448`, across `x8^2≈0.00087025`. The captured pre-repair trace detects this invalid swap and adds `i9-i14<=0`, excluding the witness. This is a separate reduced-model diagnosis; it does not establish that false symmetry caused the wrong result on original 407420 or the original eight-stock portfolio.

Retain every nonzero aggregation constant and group ordinary/signed variable labels and constraint sides using the exact comparator paths already used for sorting. Value labels and colored edge weights require exact numeric equality, including the uniform-edge shortcut. This preserves equal-label controls, numeric `+0.0 == -0.0`, the existing centered/reflected representation of signed-variable domains and the uncolored-edge sentinel convention. It changes no solver feasibility tolerance, public API or data layout, and introduces no feature switch.

The local publication branch is `publication/repair407420-symmetry-identity`, head `e9dc363f51e1c7b42b70b61080c635a62d25c3c2`, directly based on old main `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. It modifies only `src/scip/symmetry_graph.c` and adds `tests/src/symmetry/graph.c`. Both files match the selected files in integrated candidate `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` byte for byte. The rest of this endpoint remains at a767; it has no source dependency on the seven existing domain-fix PRs or the quotient/LP/power/zero follow-ups.

Actual endpoint qualification compiles the SYM object and its tests against pinned a767 objects in each mode. All six graph-API groups pass in Debug and Release: distinct/equal values, uniform and nonuniform edge weights, ordinary and signed objective/bound labels, constraint sides and aggregation constants. Bound fixtures assert that their stored nonzero bounds differ before checking colors. The endpoint receipt records 123 passing groups per mode across four publication endpoints; six of those groups per mode belong to this PR. Earlier same-mode controls that replace only the symmetry object with the old implementation fail all six groups, while equal-label and signed-zero assertions retain their expected results.

Recorded SYM test invocations were:

```sh
SYM_QUAL_DIR='/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/publication-endpoint-qualification/ab5-local-v1'
(cd "$SYM_QUAL_DIR/runs/debug/symmetry-identity/symmetry-graph/cwd" && "$SYM_QUAL_DIR/debug/symmetry-identity/symmetry-graph" --verbose -j1)
(cd "$SYM_QUAL_DIR/runs/release/symmetry-identity/symmetry-graph/cwd" && "$SYM_QUAL_DIR/release/symmetry-identity/symmetry-graph" --verbose -j1)
```

The recorded environment uses single-threaded numerical libraries and the pinned SCIP dependency library directory; exact compiler/linker arguments, environments, input hashes and output logs are retained in the endpoint packet. These runs qualify the actual a767-based SYM endpoint, separately from the integrated candidate's evidence.

For integrated `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, recorded qualification passes 201 unit groups per mode, MAIN58 targeted native checks and 68 legacy native controls. On the separate reduced portfolio, Debug and Release report no symmetry and stop at the 60-second limit with primal value `0.0294559221813203` and dual bounds `0.027572153969672` and `0.0281886095260124`; no optimum is claimed. The four inherited numerical diagnostics remain three ERROR outcomes and one TIME outcome. Their numerical causes remain unresolved; root policy and independent review retain those errors as limitations, with no 62-PASS claim or global bug-free assertion.

The conservative impact cohort remains all 1609 campaign inputs, with no exclusion inferred from the older seven-family domain partition. This is correctness validation and supports no solver-speed claim. Static impact review is separate from runtime and whole-source approval.

Canonical evidence for integrated ab5 is now bound as follows:

- Author qualification index: accepted with the inherited numerical residual; `author-index-ab5-residual-final/qualification-index.json`, SHA256 `e7959f58b056ffbe2fd1cb21ed83e268f5443274cd923be6c9b51af5624e4e3b`.
- GPT gpt-6.1-sol whole-source review: PASS under the documented numerical-residual policy; `whole-final-ab5d7f0d/whole-review-receipt.json`, SHA256 `c5d0e5971d7cdb202fc3b5b78f98731ab30a2d1ab3cb8693216cd2503a6e9ec9`.
- Second independent whole-source review: PASS; `composition-final-ab5d7f0d/whole-review-receipt.json`, SHA256 `3168b0693825f9e7ff4182220b782134865dab47e666096d7ae9de8165ecabc8`.
- Core qualification evidence: `final-ab5d7f0d-core-handoff.json`, SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`.

These records bind the local endpoint and bounded integrated qualification.

Upstream report: [SCIP symmetry-numeric-identity report](https://github.com/scipopt/scip/issues/258).
