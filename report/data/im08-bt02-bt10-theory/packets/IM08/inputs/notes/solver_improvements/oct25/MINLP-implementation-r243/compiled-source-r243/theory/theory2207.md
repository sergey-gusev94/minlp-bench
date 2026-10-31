# R142: preserve correlated root facts in dominance cost differences

Status: derived only. No producer/checker or experiment implemented.

Current dominance comparisons use separately enclosed candidate constants: U_j-L_i. If both constants contain the same irrational power fact, this loses exact cancellation. Identical alternatives can fail a non-strict dominance test solely because an enclosure has positive width.

Represent each candidate constant as an exact affine form in independently checked shared root facts:
  C_i = ell_i + sum_k alpha_i,k * r_k,
where r_k is the exact value of a particular (rational base, rational exponent) power. Then
  C_j-C_i = ell_j-ell_i + sum_k (alpha_j,k-alpha_i,k)*r_k.
Coalesce equal root IDs before forming an upper enclosure. A positive difference coefficient uses the root upper endpoint; a negative coefficient uses the lower endpoint. Equal coefficients cancel exactly, even when the root itself is irrational.

In the at-most-one baseline representation, the common all-off baseline cancels and each candidate changes at most its own off/on terms. A pairwise difference therefore has only a small number of root terms after coalescing, rather than a dense full-cost expression. This can strengthen affine dominance without increasing numerical precision or weakening verification.

Every root ID must be bound to its actual original base/exponent, and every coefficient in the sparse form must be reconstructed from fresh original model data. Merely claiming that two unrelated roots share an ID would be an invalid proof. Algebraic relations between different bases, such as sqrt(8)=2*sqrt(2), are not included unless separately certified.

Example: two candidates have exactly the same sqrt(2) cost and affine slope/domain. Independent enclosures give U-L>0 and cannot prove a tie. The exact sparse-form difference is zero and can justify retaining one representative. This preserves at least one optimum, not all tied optima, so the deployment contract still matters.

This is dependency-aware interval arithmetic specialized to shared fixed-throughput costs. Novelty and solver benefit are unestablished. It may help repeated/identical alternatives; native symmetry handling may already capture some such cases.
