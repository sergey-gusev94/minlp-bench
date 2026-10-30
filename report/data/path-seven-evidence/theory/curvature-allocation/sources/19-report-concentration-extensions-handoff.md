# Concentration and moment extensions: R2 handoff

Only chapter 30, its coverage JSON, and this handoff were revised. The response implements MCG-R1-01 and MCG-R1-02 from the independent R1 review. Independent R2 acceptance remains pending. Chapter 31, source code, master, bibliography, original ledgers, and the R1 review files were not edited.

The shifted-box proof now states the exact common-cap polytope before applying the sort/prefix vertex rule. Baseline cancellation works at each evaluated vertex; heterogeneous shifts do not preserve the common normalized function needed for sorted-cap majorization. A same-square-root/unequal-shift example demonstrates that failure. The review's residual-cap (1,3) example distinguishes the original minimum 302 from the relaxed value 104, with original caps and all original rows required before upper-witness authority. Capped projection exclusions stay within proved concavity cells or certify every removed component. The review's four-cap example retains a feasible midpoint between two infeasible endpoints. No general unequal-function/unequal-cap greedy solver is claimed.

The chapter states the adverse proposal evidence concretely: held-out cases 5/15 have a support-cost increase of 10/9 and refused closure; cases 8/9 repair only at theta=0; the low-only diagnostic retains 64/76 certificates, 8/76 unresolved cases and 4/76 declines without added closure or timed benefit. The fixed screen has 6 exclusions per backend versus 12 for adaptive/exact comparators; that source does not state a full native cohort denominator. The separate 8800-call fused warm study has 12/18 target exclusions, with all six loose-budget cases unexcluded and exact R15 faster on those six plus one outside-gap case. Conversion, recognition and native work are excluded from warm timing. Initializer-matched ablation is still needed for Newton-step attribution. These are source-reported adverse outcomes, without local raw-log/model/witness validation or additions to a historical study denominator.

All 35 source IDs, paths and hashes are retained exactly. Six source contracts were refined: extended concentration plus stable coordinates, bordered elimination, root-free integrality, fused refinement and structured KKT proposal. Full source-body reading describes what was inspected; it does not approve every original claim or turn a proposal/evidence report into a complete solver. The R15 and general-power mathematics outside the two findings was not changed.

The exact R1 review inputs remain recorded in the immutable R1 JSON inputs array. All 102 input hashes matched before this revision. The three intended author outputs advance to R2; all other recorded inputs must remain unchanged in the final static check. Prior reviewed author identities and both R1 review-file identities are preserved below and in coverage. Original coverage static receipts and recorded code snapshots are retained as R1 observations, without a new code review.

R1 review identities:
- solver_improvements/consolidated/work/oct25-consolidation/independent-math-concentration-growth-r1.md: `cff2aacbe9144972a6a519a365fd55a3a73b4434a4cb2dca32b938cea4ddca43`.
- solver_improvements/consolidated/work/oct25-consolidation/independent-math-concentration-growth-r1.json: `596acd1ef6539b77d9ecf80c87e36bc405cee714f91bbac6c26ede15f37bc8e5`.

R1 reviewed author identities:
- solver_improvements/consolidated/report/chapters/30-concentration-moment-extensions.tex: `135fa49a83c663a415567c59a2da2d4fc5b8ada2dc8e02c6cf31d8d02939269b`.
- solver_improvements/consolidated/work/oct25-consolidation/report-concentration-extensions-coverage.json: `22562ce5c1223a1b4b1131945dd4b7ccd86d6b6dfc6b401ad64a3470243434ed`.
- solver_improvements/consolidated/work/oct25-consolidation/report-concentration-extensions-handoff.md: `13a52501e32a291fc55aaee9bef617fa5eb1457763e33ba4ebe4e5c523b729b4`.

R2 chapter SHA256: `451437ba406e5818a1841e620dd3d1098560041d27f0b4c427e7539fe07d2382`.
R2 coverage SHA256: `2fb638a8a45c0325937c1647b17bb92ebc8699eac684d20dac430a5d406e03f5`.
R2 chapter unified-diff SHA256: `7554a98bbd56ec97d3034809d3a57e768aa6c024d7860da7d2692863619438bf` (108 added lines, 22 removed lines).

R2 static validation passed: 35 unchanged exact source keys and manifest hashes, two unchanged R1 review artifacts, and 99 unchanged other R1 inputs, including chapter 31. Only the three intended author artifacts advance from R1. The diff changes exactly two chapter blocks and six source contracts. Labels, source links, references and TeX delimiters are intact; this is document integrity, not TeX rendering, raw-evidence authentication, code approval or independent R2 mathematical acceptance. Actual commands in this revision used scoped rg, cat, sed, and inline standard-library Python for JSON, text, hashes, diff and owned metadata. No project imports, tests, mathematical sanity scripts, jobs, native/solver calls, builds, TeX compilation or CI inspection ran. No helper or additional artifact was written.

Root owns the independent R2 review and integration. Implementation priorities and existing native/evidence limits remain as stated in the chapter; this response ports no code or releases execution.

## R2 chapter diff

The diff is against the exact R1-reviewed chapter; metadata updates are confined to the three owned outputs.

```diff
--- r1/report/chapters/30-concentration-moment-extensions.tex
+++ r2/report/chapters/30-concentration-moment-extensions.tex
@@ -120,42 +120,102 @@
  h_i(z)=g_i(l_i+z/c_i)-g_i(l_i)
 \]
 are concave, nondecreasing, and zero at zero whenever the original \(g_i\)
-have those properties. The general common-cap vertex result
-of Proposition~\ref{prop:rv-common-cap} applies to these increments; they need
-not share a normalized shape. Caps become \(c_i(U_i-l_i)\). A residual
-dominance row expands, for example, to
+have those properties on the evaluated domains. Original residual caps are
+\(u_i^{\rm res}=c_i(U_i-l_i)\). These caps need not be equal, and the shifted
+functions need not share a normalized shape. For example, even with common
+\(g_i(x)=\sqrt{x}\), shifts \(l=(1,4)\) and \(c=(1,1)\) give
+\(h_1(z)=\sqrt{1+z}-1\) and \(h_2(z)=\sqrt{4+z}-2\), which differ.
+With residual caps \((2,1)\) and demand \(1\), largest-cap filling chooses
+\((1,0)\), of original cost \(2+\sqrt2\), whereas \((0,1)\) costs
+\(1+\sqrt5<2+\sqrt2\). Thus the majorization rule in
+Section~\ref{sec:cm-heterogeneous-caps} cannot be inherited after arbitrary
+heterogeneous shifts. It requires an independently established common
+normalized function. A separately certified residual dominance row expands,
+for example, to
 \[
  2c_ix_i-\sum_jc_jx_j\ge2c_il_i-\sum_jc_jl_j.
 \]
 If \(\delta\le0\), the lower-bound point already meets this resource row and
 minimizes its monotone cost; positive-residual dominance is inapplicable.
 
+For the following sort/prefix calculation, fix \(M>0\) and explicitly use
+the common-cap polytope
+\[
+ P_M=\{z:0\le z_i\le M,\ \sum_i z_i=\delta\},\qquad \delta\le nM.
+\]
+It is the original residual box/total domain when every residual cap is
+\(M\). If \(M\ge\max_i u_i^{\rm res}\), it instead contains the original
+domain and supplies a relaxation. Every \(g_i\) must be defined and concave
+throughout the enlarged evaluation interval \([l_i,l_i+M/c_i]\).
+Insufficient original capacity \(\sum u_i^{\rm res}<\delta\) can be rejected
+directly. No common \(h_i\) is required for the common-cap vertex theorem
+of Proposition~\ref{prop:rv-common-cap}; it is different from the
+identical-function heterogeneous-cap majorization theorem.
+
 Let \(\underline g_i(v)\le g_i(v)\le\overline g_i(v)\) be point
 enclosures. Define
 \[
  L_0=\sum_i\underline g_i(l_i),\qquad
  w_i(q)=\underline g_i(l_i+q/c_i)-\underline g_i(l_i).
 \]
-The differences \(w_i(q)\) need not bound true increments. Nevertheless, for
-a complete cap vertex with full indices \(J\) and residual index \(j\),
+The differences \(w_i(q)\) need not bound true increments. Write
+\(q=\lfloor\delta/M\rfloor\), \(r=\delta-qM\).
+Every vertex of \(P_M\) has \(q\) full coordinates indexed by \(J\) and,
+if \(r>0\), one residual coordinate \(j\notin J\). For each such vertex,
 \[
  L_0+\sum_{i\in J}w_i(M)+w_j(r)
  =\sum_i\underline g_i(x_i^{J,j})
  \le\sum_i g_i(x_i^{J,j}).
 \]
-Minimizing the left side over all vertices is a lower bound on the true
-concave minimum. Upper evaluations analogously give an upper bound and a
-particular upper-minimizing vertex. The lower-minimizing vertex need not be a
-feasible witness. The full/residual selection uses the common-cap
-sort/prefix/exclusion rule, with the residual index excluded from full choices.
-
-The same algebra works for disjoint subset endpoint choices. Exclusion
-between certified endpoints uses concavity of the true projected cost.
-Rounded surrogate functions have no presumed concavity. This distinction
-avoids independent subtraction of uncertain irrational baselines.
-The retained shifted square-root kernel implements this calculation;
-its node-level recognition and measured solver overhead are not established
-by the point-enclosure proof.
+omitting the residual term when \(r=0\).
+Minimizing these lower estimates over all vertices bounds the true minimum
+on \(P_M\), hence also gives a floor for the original smaller domain.
+The common-cap sort/prefix/exclusion rule selects the least surrogate cost,
+with the residual index excluded from full choices; it does not assume a
+common shifted function. Upper evaluations bound the minimum on \(P_M\)
+and supply a particular upper-minimizing vertex. For a relaxed \(P_M\),
+this upper value bounds the original minimum only if that chosen vertex
+also satisfies the original residual caps. A full-model witness must
+additionally pass the budget and every other original row and domain.
+The lower-minimizing vertex is not automatically a feasible witness.
+
+For a concrete domain distinction, take \(c=(1,1)\), \(l=(1,1)\),
+\(U=(2,4)\), \(d=5\), \(g_1(x)=x\), and \(g_2(x)=100x\).
+Residual caps are \((1,3)\), and the original minimum is \(302\) at
+\(x=(2,3)\). Choosing \(M=3\) permits the relaxed vertex \(x=(4,1)\),
+of cost \(104\). The functions extend to that point, so \(104\) is a
+relaxed floor; it is neither an original upper bound nor an original
+feasible witness.
+
+Cancellation also applies to independently enumerated group vertices at a
+fixed subset sum; it supplies point bounds, not a concavity proof.
+For uncapped groups, the minimum is the minimum of the concave pure-vertex
+branches, hence concave on the whole simplex interval. With a common cap,
+fix the number of full coordinates within each interval between multiples
+of \(M\) and reflected complementary multiples. Every vertex branch is
+concave there, so its minimum is concave there. For identical normalized
+functions with heterogeneous caps, use the prefix cells of
+\eqref{eq:cm-multihole}. Arbitrary shifted functions with unequal caps
+inherit neither that sorted-fill algorithm nor its prefix-cell partition.
+An exclusion must stay within a proved concavity cell, certify each removed
+part of a hole union, or use another bound valid on the entire removed set.
+Rounded surrogate functions themselves have no presumed concavity.
+
+Indeed, for four residual variables with cap \(1\), total \(2\), cost
+\(\sum\sqrt{z_i}\), and \(T=\{1,2\}\), the exact projection is
+\(C_T(s)+C_T(2-s)\), where
+\[
+ C_T(s)=
+ \begin{cases}\sqrt{s},&0\le s\le1,\\
+ 1+\sqrt{s-1},&1\le s\le2.\end{cases}
+\]
+At \(s=1/2,3/2\) the projected cost is \(1+\sqrt2>9/4\), but at \(s=1\)
+it is \(2\le9/4\). Deleting the whole interval between the two infeasible
+endpoints would therefore remove a feasible point.
+The retained shifted square-root kernel implements common-cap whole-vertex
+enclosures; this does not establish a general unequal-function/unequal-cap
+solver, original upper attainment from a relaxed vertex, or a global
+interval-deletion rule.
 
 \subsection{A continuous simplex edge solver and guarded roots}
 \label{sec:cm-simplex}
@@ -1512,9 +1572,35 @@
 and selected constructed comparisons. No project imports, tests, build,
 native/solver job, benchmark, or CI inspection was run for this chapter.
 Source timing reports remain source-reported evidence; kernel counts are
-not added to the historical study denominator. Reported unresolved cases,
-failed gap closure, warm-only overhead exclusions, and stronger exact
-comparators do not disappear when a mathematical proof is reconstructed.
+not added to the historical study denominator.
+
+The moment-proposal sources retain concrete adverse outcomes. The
+stable-coordinate note reports held-out cases 5 and 15 choosing upper-support
+assignments with support objective \(10/9\) above the supplied assignment;
+the rigorous certificate refused to close. Cases 8 and 9 repaired only at
+\(\theta=0\), and other lower-bound gaps remained. These distinguish
+assignment choice, repair conservatism, and bound weakness. The low-only
+elimination note reports \(64\) direct certificates, \(8\) unresolved cases,
+and \(4\) declines in a \(76\)-model correctness diagnostic: it preserves
+the reference outcomes, with no additional gap closure or timed improvement.
+An initializer-matched ablation is still needed before attributing
+structured-proposal gains to the Newton step.
+
+The fixed root-free screen reports \(6\) positive-slack exclusions per backend
+against \(12\) for the adaptive/exact comparators in its constructed native
+comparison. The fused helper's separate \(8{,}800\)-call warm study retains
+\(12\) infeasibility certificates among \(18\) constructed target cases:
+six inside-gap cases stop immediately, six outside-gap cases use one
+refinement, and six loose-budget cases use two refinements without certifying
+infeasibility. Exact R15 is faster on all six loose-budget cases and one
+outside-gap case. These warm timings preload all modules and exclude
+conversion, recognition, and native model work; they establish no fused-helper
+native performance result or default dispatch policy. All outcomes here are
+source-reported, with no local raw-log, model, or witness revalidation.
+They do not establish a false certificate, a new successful-study denominator,
+or complete-solver authority for KKT/candidate proposals. The exact restricted
+solver and independently checked primal/lower-bound requirements retain their
+separate mathematical scopes.
 
 At the recorded current code boundary, the two structural ROOT adapters list
 structural, count-assignment, energy, network, and resource-band methods.
```
