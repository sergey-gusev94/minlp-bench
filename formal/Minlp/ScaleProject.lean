module

public import Minlp.ScaleDefs
public import Mathlib.LinearAlgebra.Basis.VectorSpace
public import Mathlib.Algebra.Module.Submodule.Union

@[expose] public section

/-!
# Rational exponents separating finitely many scales

We send the independent input grades to differences of unit vectors.
The remaining coordinate separates the finitely many grades that would
otherwise coincide. A functional on the quotient by the input span
supplies that coordinate without changing the prescribed differences.
-/

noncomputable section
namespace Minlp.Scale

private theorem separate {E I : Type} [AddCommGroup E] [Module ℚ E] [Finite I] (v : I → E) :
    ∃ f : E →ₗ[ℚ] ℚ, ∀ i j, f (v i) = f (v j) → v i = v j := by
  classical
  let J := {p : I × I // v p.1 ≠ v p.2}
  let := Fintype.ofFinite J
  let K (p : J) := LinearMap.ker (Module.Dual.eval ℚ E (v p.val.1 - v p.val.2))
  have proper (p : J) : K p ≠ ⊤ := by
    have h : v p.val.1 - v p.val.2 ∉ (⊥ : Submodule ℚ E) := by
      simpa only [Submodule.mem_bot, sub_eq_zero] using p.property
    obtain ⟨f, hf, _⟩ := Submodule.exists_le_ker_of_notMem h
    intro hK
    have hm : f ∈ K p := hK.symm ▸ Submodule.mem_top
    exact hf hm
  obtain ⟨f, _, h⟩ := Set.exists_of_ssubset
    (Submodule.iUnion_ssubset_of_forall_ne_top_of_card_lt Finset.univ K proper
      (by rw [ENat.card_eq_top.mpr inferInstance]; simp))
  refine ⟨f, fun i j e => ?_⟩
  by_contra hn
  apply h
  refine Set.mem_iUnion₂.mpr ⟨⟨(i,j),hn⟩,Finset.mem_univ _,?_⟩
  change f (v i - v j) = 0
  rw [map_sub, e, sub_self]

variable {D I : Type} [Fintype D] [DecidableEq D]

private theorem coord (b : D) (z : {i : D // i ≠ b} →₀ ℚ) (i : {i : D // i ≠ b}) :
    Finsupp.linearCombination ℚ (fun j : {j : D // j ≠ b} => diff b j.val) z i.val = z i := by
  rw [Finsupp.linearCombination_apply, Finsupp.sum_fintype _ _ (by simp), Finset.sum_apply]
  simp [diff, Pi.single_apply, i.property, Subtype.val_inj]

/-- A rational linear projection preserves the input exponents and
distinguishes all the specified grades. -/
theorem Scales.project [Finite I] {b : D} {x : D → Seq} (s : Scales b x)
    {v : I → Γ} (hv : Function.Injective v) :
    ∃ P : Γ →ₗ[ℚ] (D → ℚ), (∀ i, P (wt (x i)) = diff b i) ∧
      Function.Injective (fun i => P (v i)) := by
  let J := {i : D // i ≠ b}
  let T := Finsupp.linearCombination ℚ (fun j : J => wt (x j.val))
  let R := Finsupp.linearCombination ℚ (fun j : J => diff b j.val)
  have ht : T.ker = ⊥ := LinearMap.ker_eq_bot.mpr s.independent
  let q := T.range.mkQ
  obtain ⟨f, hf⟩ := separate (fun i => q (v i))
  let P := R.comp T.leftInverse + (f.comp q).smulRight (Pi.single b (1 : ℚ))
  have hT (z) : P (T z) = R z := by
    have hz : q (T z) = 0 := (Submodule.Quotient.mk_eq_zero _).mpr ⟨z,rfl⟩
    simp only [P, LinearMap.add_apply, LinearMap.comp_apply, LinearMap.smulRight_apply,
      LinearMap.leftInverse_apply_of_inj ht, hz, map_zero, zero_smul, add_zero]
  refine ⟨P, ?_, ?_⟩
  · intro i
    by_cases e : i = b
    · simp [e,s.base,diff]
    · simpa [T,R,Finsupp.linearCombination_single] using hT (Finsupp.single ⟨i,e⟩ 1)
  · intro i j h
    have hL : T.leftInverse (v i) = T.leftInverse (v j) := by
      ext k
      have H := congrFun h k.val
      have hk : R (T.leftInverse (v i)) k.val = R (T.leftInverse (v j)) k.val := by
        simpa [P,k.property] using H
      exact (coord b _ k).symm.trans (hk.trans (coord b _ k))
    have hq : q (v i) = q (v j) := by
      apply hf
      have H := congrFun h b
      simpa [P,hL] using H
    apply hv
    have hr : v i - v j ∈ T.range :=
      (Submodule.Quotient.mk_eq_zero T.range).mp (show q (v i - v j) = 0 by rw [map_sub,hq,sub_self])
    obtain ⟨z,hz⟩ := hr
    have hz0 := T.leftInverse_apply_of_inj ht z
    rw [hz,map_sub,hL,sub_self] at hz0
    rw [← hz0,map_zero] at hz
    exact sub_eq_zero.mp hz.symm

end Minlp.Scale
