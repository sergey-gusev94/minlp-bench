# Final scope distinctions and remaining research methods

This supplements `scope-audit.md`. It records a read-only check of the current October 26 research after the initial campaign inventory. Historical component timings and checks below were read from the notes; they were not rerun under `minlp-bench/PROTOCOL.md`. It does not authorize publication or server runs and does not claim that every eligible method has been implemented.

## Exact discrete energy and network methods remain eligible

No newer direct overlap or superseding result was found for integer unary energy floors, graph-square infeasibility, unique integer-minimum fibers, finite low-energy C4 covers, or bounded signed/weighted binary cycle-rank enumeration. These methods use complete covers or exact identities on original integer points. A free scalar objective-carrier projection does not turn them into a continuous hull method.

The strongest source boundaries are explicit:

- `research-20261026-decomposition/directions/large-conservation-components.md:69–79` permits independent outside integer coordinates but requires every network arc to be continuous and excludes integer network flows and other constraints. The stronger `directions/block-separable-network-baseline.md:69–78` has only continuous flows and no integer variables. A continuous circulation may be arbitrarily small; these results do not replace a positive discrete circulation-energy gap or the resulting complete finite cover.
- The latest decomposition `STATUS.md:51–59` describes continuous nonlinear, spectral, affine-slice and conic responses with expanded finite mode tables and approximation costs. This is distinct from a purely finite exact original-domain energy proof. Its use of finite modes alone does not establish supersession.
- `research-20261026-joint-convexification/directions/quadratic-coupling/note.md:40` explicitly distinguishes the older binary count/elimination kernels from its continuous resource leaves. The actual continuous domain is at lines 57–79.
- The latest joint `STATUS.md:7,38,42` concerns continuous star moment hulls, shared Shor/RLT, and leaf-hull completion. The “integer row” at `RESULTS.md:1448` has integer coefficients for a continuous moment inequality; it is not integer-domain minimization. The R4 selectors at `RESULTS.md:264–275` concern common scalar laws and moments, rather than finite covers of original integer points.
- `research-20261026-bound-tightening/REPORT.md:1–80` retains the OBBT certificate, protected-region, cutoff and repair setting. Its integer cutoff paths at lines 116–119 share face events under fixed continuous bounds. Its fixed-input circulation repair at lines 234–242 is a pooling lift-feasibility operation. Neither supplies a replacement for the narrow original-domain integer energy and finite-cover proofs.

The older exact mechanisms are documented in consolidated chapters `28-energy-parity-extensions.tex:187–205,248–255,483–536` and `29-network-alias-extensions.tex:123–140,613–628,656–678`. This is a scope verdict, not a speed endorsement or a proof that a particular implementation covers every listed extension.

## C6–C10 are continuous methods; C11 is a separate lattice corollary

The initial Discopt inventory's phrase “pure finite integer C6–C10” needs qualification. In `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/extended-concentration-theory.md`, C6–C10 at lines 5–117 concern continuous capped resources, continuous concave cost budgets, continuous simplex edges and square-root projected domains. C8 is explicitly node-local propagation. Finite vertex or edge enumeration in a continuous theorem does not make its variable domain integer.

These continuous variants remain excluded by the user's broad October 26 relatedness restriction. They must not be marked implemented by an integer count, grid, diagonal or energy feature.

C11 at lines 119–125 is different: a common independently attainable resource lattice makes the continuous majorization minimizer integer-feasible. The note explicitly calls this derived, unimplemented and untested as an integer solver. General rational weights do not imply its common-lattice premise, and extra coupling can destroy attainment. A tightly recognized finite C11 implementation would need its own admission proof, original-model checks and speed case. Current neighboring features do not establish that coverage. This remains a separately assessed, unimplemented finite specialization, rather than an implemented C6–C10 family.

## Finite mixed-radix resource bands remain distinct and unimplemented natively

Consolidated `report/chapters/20-resource-value-oracles.tex:979–1004` specifies the finite binary problem

`min p*z + A*r*r + B*r + D`, with `r=w*z<=C`, `z` binary and `A>0`.

Its exact mixed-radix density identity makes group counts unique resource ordinals. Fee-carry bounds retain every minimizing resource in a small window without assuming discrete convexity; lines 1030 onward give the inclusive band. This is a finite integer-image method and remains eligible. It is not the ordered-clique assignment, fixed-cardinality residual-cover, general small-SPD enumeration, or positive-exchangeable diagonal method merely because those also use counts or quadratics.

The latest explicit source is `solver_improvements/oct25/discopt-source-tip-from-d98a7460-01dd94761d82/discopt/docs/performance-research/theory-local-midpoint.tex`:

- Lines 5–9 preserve the earlier three-candidate method separately from the extra local-band pass.
- Lines 11–29 give a bounded-integer component, not a guarded solver. The huge analytic fixture is not native speed evidence.
- Lines 79–91 report 68/91 completions versus 59/91 for one pass, but 43/59 shared completions are slower, up to ratio 1.21730. The later changed warm diagnostic does not erase this negative evidence.
- Lines 125–131 and 203–214 describe the nonuniform midpoint theorem as component-tested, with no guarded implementation or timing and with native authority still open.
- Lines 265–272 explicitly retain unchanged production and a missing compiled-module qualification boundary.

The source audit `solver_improvements/consolidated/work/oct25-consolidation/discopt-source-audit.md`, findings D03–D05, also identifies an exhaustive O(N) audit allocation before the three-candidate check and the missing original-Model/native parity. That audit code cannot be copied as bounded production work.

Disposition: eligible finite research, with mixed predecessor/refinement evidence and unresolved native integration. The current campaign must either implement and qualify a selected coherent method or record a specific deferral. It must not report this method as covered by a neighboring feature. Historical comparison against a grouped component is not a current whole-solver speed result.

## Other uses of “midpoint” and “resource band” must stay separate

`compiled-source-r243/README.txt:259` and consolidated `29-network-alias-extensions.tex:60–85` discuss exact nonnegative aggregation of original resource rows, including a midpoint of two diagonal rows that isolates one integer balance-feasible center when neither individual row suffices. This is a discrete energy-cover extension and remains eligible, but the README labels it kernel-tested only, without native integration or timing. The current energy-cover author confirmed that both implementations test original resource rows independently and do not aggregate them. This extension remains unimplemented here.

`compiled-source-r243/theory/theory3432.md` was a derived, unimplemented extension for equalities and two-sided quadratic energy bands in the historical source. An oriented side can supply a necessary cover, while the original equality or other side must still filter every candidate. The current energy-cover author reports that Python supports either inequality orientation and both orientations of an equality; native supports both oriented sides of a ranged row and checks both original sides on every point. That is a concrete directional-use implementation, not coverage of all interpolation or joint multi-resource threshold extensions in the note. It remains narrower than multi-resource aggregation.

In contrast, `compiled-source-r243/theory/theory2171.md` (R135) reduces an at-most-one activity with continuous throughput and a state variable to rectangular-domain throughput endpoints. It is derived only, has no dedicated reader or timing, and is related to the continuous recourse/resource research. It remains excluded under the user's scope restriction. It is not the finite mixed-radix band method.

All paths above are relative to `/home/sgusev/repo/minlp-notes/` unless otherwise stated. The final research checks used bounded source reads and independent joint/decomposition scope reviewers. No research files, feature files, publication state or server state were changed.
