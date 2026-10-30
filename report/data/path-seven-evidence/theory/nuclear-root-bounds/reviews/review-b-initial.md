# OT02 independent whole-packet review B — first target

Reviewer: /root/ot02_final_review_b, inherited gpt-6.1-sol; not a development author.
Target: ef0af23bf9f69c661741c6f6d09305b31a965d909d536ec7c8a3e25fbf3febd7.
Verdict: FAIL pending the concrete corrections and renewed final hash binding below. The core bound derivations and the actual selected-input results are sound within their stated lower-only scope.

I read the full proposed development, report-ready exposition, native findings, decision/README, all eight proposed programs, the complete relevant historical nuclear source/assessment/adverse reviews (including the B4 addendum), the active exact parser/structure/IEP antecedent programs, captured source-selection/results and baseline rows, and the relevant frozen reader/presolve/publication hooks. I assessed the whole packet, not a diff.

The K arguments are correct for F1 acyclic weighted averages, F2 strictly positive burn, and F3 capped source slacks. The CW diagonal-norm proof needs no irreducibility; lower Perron propagation properly needs positivity and identification of the original eigenvalue. The fractional knapsack proof, strict denominator test, LP weak-duality signs, outward updates and complete objective mapping are correct. The warning that the historical maximum epigraph is vacuous is correct. Original extra rows are retained for a lower-only consequence; no completion or full reload-pattern closure is inferred.

Concrete findings:

1. Incorporate the residual repair supported by the data already computed by the validator. For m=min B'p>0 and R=max(A-beta0 B)'p, beta=beta0+max(0,R)/m is valid, because A'p-beta B'p<=R-max(0,R)B'p/m<=0. It requires one rational division, with no additional sort, and can replace rejection or repeated exact Dinkelbach when a proposal is optimistic. A tiny m can make it weak; min with retained CW avoids weakening existing authority. This is a substantive cheap improvement worth including before code, rather than speculative wider search. The author has agreed to incorporate it, so the final target must be renewed.

2. The active old OSiL parser records row constants but nstruct/kchk ignore that field. I independently checked every selected captured OSiL row has zero constant, so this does not invalidate the fixed 18-input results. The proposed source contract nevertheless needs an explicit zero-constant guard or exact side normalization before those diagnostic checkers are reused. The author is correcting this. The related F2/F3 injectivity finding was separately communicated by reviewer A; it should also be preserved and corrected, without claiming that a repeated source binary has passed a production recognizer.

3. Source/cost deferral is necessary and well stated. Reader-level Discopt certificates are not a priced default-presolve consumer; the recorded repeated-row-scan observer is expensive. SCIP has no exact native source-map certificate and its 104 presolve observation was interrupted. No hardcoded historical vector/name lookup should be promoted as a generic cheap producer.

Actual independent checks:

- `PYTHONDONTWRITEBYTECODE=1 python verify_seal.py --target-only`: PASS, identical target and source bytes.
- `PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay_iep.py --saved`: exit 0; PASS all seven complete exact derivations, using retained untrusted proposals without LP/eigensolver calls.
- Independent inline Python checked every captured OSiL constraint constant is zero and every complete objective is min(-one variable) with zero offset; both 1609-row authentic BASE cohorts use their advertised frozen SHA, all 18 selected rows are limits, and every reported finite bound is weaker than the historical exact floor; all 18 stored Discopt outward floats are >= their exact caps; the four SCIP original objective variables have +inf upper bounds, three completed presolves and the incomplete104 case match the printed bounds/statuses. PASS.

I did not rerun native observers, mutate sealed content, or make a performance claim. Additional full closure, full power reformulation, expensive repeated LP search and native IEP are properly deferred. Indexed source acquisition, bounded proposals, residual repair and outward one-number publication form a justified small next scope. Final acceptance requires renewed identical final hashes, with ready_for_code=false and ROOT's actual report gate still pending.
