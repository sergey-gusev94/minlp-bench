module

public import Minlp.SignedHulls

@[expose] public section

/-!
# The signed star with free leaf diagonals

The full Shor/RLT system allows the diagonal of a leaf to fall below its
mean. Raising these entries preserves all off-diagonal moments. Thus the
same projection works before and after substituting the leaf diagonals.
-/

noncomputable section
namespace Minlp.SignedHulls

variable {n : ℕ} {m s : ℝ} {q w d : Fin n → ℝ} {B : Moment n} {D : Set (Fin n)}

/-- The full system, with a lower bound on the diagonal at each observed leaf. -/
structure Full (D : Set (Fin n)) (m s : ℝ) (q w d : Fin n → ℝ) (B : Moment n) : Prop where
  symm : ∀ u v, B u v = B v u
  psd : ∀ u, 0 ≤ B u u
  norm : B c c = 1
  center : B t c = m
  cap : B t t ≤ m
  slack : B t t ≤ s
  means : ∀ i, B c (y i) = q i
  products : ∀ i, B t (y i) = w i
  diagonal : ∀ i, B (y i) (y i) ≤ q i
  observed : ∀ i ∈ D, d i ≤ B (y i) (y i)
  edges : ∀ i, Rlt m (q i) (w i)
  pairs : ∀ i j, i < j → Rlt (q i) (q j) (B (y i) (y j))

private def raise (a : Fin n → ℝ) : Moment n where
  toFun u :=
    { toFun := fun v => ∑ i, a i * u.2.2 i * v.2.2 i
      map_add' := by intros; simp [mul_add, Finset.sum_add_distrib]
      map_smul' := by intros; simp [Finset.mul_sum, mul_left_comm] }
  map_add' := by
    intro u v
    apply LinearMap.ext
    intro z
    simp [mul_add, add_mul, Finset.sum_add_distrib]
  map_smul' := by
    intro r u
    apply LinearMap.ext
    intro z
    simp [Finset.mul_sum, mul_left_comm, mul_assoc]

/-- In the full system the observed leaf squares may stay fixed when all
leaf diagonals are raised to their means. -/
theorem Full.substitute (h : Full D m s q w d B) :
    ∃ B' : Moment n, Form m s q w B' ∧ B' t t = B t t ∧
      ∀ i j, i ≠ j → B' (y i) (y j) = B (y i) (y j) := by
  let a := fun i => q i - B (y i) (y i)
  have hc (u : Coeff n) : raise a c u = 0 := by simp [raise, c]
  have ht (u : Coeff n) : raise a t u = 0 := by simp [raise, t]
  have hy (i j : Fin n) : raise a (y i) (y j) = if i = j then a i else 0 := by
    simp [raise, y, Pi.single_apply, ite_mul, mul_ite]
  refine ⟨B + raise a, ?_, by simp [ht], fun i j hij => by simp [hy,hij]⟩
  constructor
  · intro u v
    simp only [LinearMap.add_apply, h.symm u v]
    congr 1
    simp [raise, mul_right_comm]
  · intro u
    refine add_nonneg (h.psd u) ?_
    simp only [raise, LinearMap.coe_mk, AddHom.coe_mk]
    apply Finset.sum_nonneg
    intro i _
    rw [mul_assoc]
    exact mul_nonneg (sub_nonneg.mpr (h.diagonal i)) (mul_self_nonneg _)
  · simp [hc,h.norm]
  · simp [ht,h.center]
  · simpa [ht] using h.cap
  · simpa [ht] using h.slack
  · intro i
    simp [hc,h.means]
  · intro i
    simp [ht,h.products]
  · intro i
    simp [hy,a]

/-- Exactness also holds when all the original diagonal RLT rows are kept. -/
theorem signed_iff_full (D : Set (Fin n)) (m s : ℝ) (q w d : Fin n → ℝ) :
    Signed D m s q w d ↔ ∃ B, Full D m s q w d B := by
  rw [signed_iff]
  constructor
  · rintro ⟨⟨B,h,he,hp⟩,hd⟩
    exact ⟨B,h.symm,h.psd,h.norm,h.center,h.cap,h.slack,h.means,h.products,
      fun i => (h.diagonal i).le,fun i hi => (hd i hi).trans_eq (h.diagonal i).symm,he,hp⟩
  · rintro ⟨B,h⟩
    obtain ⟨B',hf,_,hp⟩ := h.substitute
    refine ⟨⟨B',hf,h.edges,fun i j hij => ?_⟩,fun i hi => (h.observed i hi).trans (h.diagonal i)⟩
    rw [hp i j hij.ne]
    exact h.pairs i j hij

end Minlp.SignedHulls
