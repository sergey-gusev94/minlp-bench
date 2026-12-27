module

public import Mathlib.Algebra.Module.LinearMap.Basic
public import Mathlib.Basic.Real.Basic
public import Mathlib.Order.Interval.Set.Basic
public import Mathlib.Data.Finset.Max
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Fractional objectives and certified homogenization

Supplement A, `ratio-objectives`. The source predicate retains division
domains and integrality. A certificate for a relaxation can use any selected
finite row sides and any multipliers, paying the remaining coefficients on
a bounded box. Its source interpretation depends on the carrier row.
-/

noncomputable section
namespace Minlp.Ratio
open Finset Set

section Scale
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

def lift (D : V → ℝ) (x : V) : V × ℝ := ((D x)⁻¹ • x, (D x)⁻¹)

def recover (z : V × ℝ) : V := z.2⁻¹ • z.1

def scaled (P : Set V) (d : V →ₗ[ℝ] ℝ) (d₀ δ M : ℝ) : Set (V × ℝ) :=
  {z | z.2 ∈ Icc M⁻¹ δ⁻¹ ∧ d z.1 + d₀*z.2 = 1 ∧ recover z ∈ P}

variable {D N : V → ℝ} {x : V} {z : V × ℝ} {δ M d₀ : ℝ}

theorem recover_lift (hp : 0 < D x) : recover (lift D x) = x := by
  simp only [lift, recover, inv_inv, smul_inv_smul₀ hp.ne']

theorem objective (hp : 0 < D x) (κ α : ℝ) :
    κ + α*(N x / D x) = κ + α*((lift D x).2 * N (recover (lift D x))) := by
  rw [recover_lift hp, div_eq_inv_mul]
  rfl

/-- Both maps are exact even if the source set is nonconvex. -/
theorem homogenize {P : Set V} (d : V →ₗ[ℝ] ℝ) (hD : ∀ x, D x = d x + d₀)
    (hδ : 0 < δ) (hM : δ ≤ M) (hb : ∀ x ∈ P, D x ∈ Icc δ M) :
    BijOn (lift D) P (scaled P d d₀ δ M) ∧
    InvOn recover (lift D) P (scaled P d d₀ δ M) := by
  have hp (x) (hx : x ∈ P) := hδ.trans_le (hb x hx).1
  have hm : MapsTo (lift D) P (scaled P d d₀ δ M) := by
    intro x hx
    have h := hp x hx
    refine ⟨⟨?_, ?_⟩, ?_, by rwa [recover_lift h]⟩
    · simpa only [lift,one_div] using one_div_le_one_div_of_le h (hb x hx).2
    · simpa only [lift,one_div] using one_div_le_one_div_of_le hδ (hb x hx).1
    · simp only [lift, map_smul, smul_eq_mul]
      rw [mul_comm d₀, ← mul_add, ← hD, inv_mul_cancel₀ h.ne']
  have hi : InvOn recover (lift D) P (scaled P d d₀ δ M) := by
    refine ⟨fun x hx => recover_lift (hp x hx), fun z hz => ?_⟩
    have hs := (inv_pos.mpr (hδ.trans_le hM)).trans_le hz.1.1
    have hn := hz.2.1
    have he : D (recover z) = z.2⁻¹ := by
      rw [hD, recover, map_smul, smul_eq_mul]
      field_simp
      linarith
    rw [lift, he, inv_inv, recover, smul_inv_smul₀ hs.ne']
  exact ⟨hi.bijOn hm (fun _ hz => hz.2.2), hi⟩

theorem affine_scaled (a : V →ₗ[ℝ] ℝ) (c : ℝ) (hs : 0 < z.2) :
    z.2 * (a (recover z) + c) = a z.1 + c*z.2 := by
  rw [recover, map_smul, smul_eq_mul, mul_add, ← mul_assoc, mul_inv_cancel₀ hs.ne',
    one_mul, mul_comm z.2]

theorem row_scaled (a : V →ₗ[ℝ] ℝ) (b : ℝ) (hs : 0 < z.2) :
    a (recover z) ≤ b ↔ a z.1 ≤ b*z.2 := by
  rw [recover, map_smul, smul_eq_mul, ← div_eq_inv_mul, div_le_iff₀ hs]

theorem row_error {b ε : ℝ} (a : V →ₗ[ℝ] ℝ) (hs : 0 < z.2) (hu : z.2 ≤ δ⁻¹)
    (he : 0 ≤ ε) (hr : a (recover z) ≤ b + ε) : a z.1 - b*z.2 ≤ ε/δ := by
  rw [div_eq_mul_inv]
  linarith [(row_scaled a _ hs).mp hr, mul_le_mul_of_nonneg_left hu he]

/-- Separate normalizations describe one source point precisely when linked. -/
theorem links {w : V × ℝ} (hs : 0 < z.2) (ht : 0 < w.2) :
    w.2 • z.1 = z.2 • w.1 ↔ recover z = recover w := by
  have hl : (z.2*w.2) • recover z = w.2 • z.1 := by
    rw [mul_comm, mul_smul, recover, smul_inv_smul₀ hs.ne']
  have hr : (z.2*w.2) • recover w = z.2 • w.1 := by
    rw [mul_smul, recover, smul_inv_smul₀ ht.ne']
  rw [← hl, ← hr]
  refine ⟨fun he => ?_, congrArg _⟩
  have h := (mul_pos hs ht).ne'
  simpa only [inv_smul_smul₀ h] using congrArg (fun v => (z.2*w.2)⁻¹ • v) he

/-- Schaible's relaxation preserves all lower bounds, hence also the
infimum when it exists. This proof needs no attainment. -/
theorem nonlinear_floor {P : Set V} (hD : ∀ x ∈ P, 0 < D x) (hN : ∀ x ∈ P, 0 ≤ N x)
    (B : ℝ) :
    (∀ x ∈ P, B ≤ N x / D x) ↔
      ∀ z : V × ℝ, 0 < z.2 → recover z ∈ P → 1 ≤ z.2 * D (recover z) →
        B ≤ z.2 * N (recover z) := by
  constructor
  · intro h z _ hz hc
    refine (h _ hz).trans ?_
    rw [div_le_iff₀ (hD _ hz)]
    linarith [mul_le_mul_of_nonneg_left hc (hN _ hz)]
  · intro h x hx
    have hp := hD x hx
    have hr := recover_lift hp
    simpa only [hr, lift, div_eq_inv_mul, recover, inv_inv, smul_inv_smul₀ hp.ne'] using
      h (lift D x) (inv_pos.mpr hp) (hr.symm ▸ hx)
        (by rw [hr]; exact (inv_mul_cancel₀ hp.ne').ge)

theorem nonlinear_ceiling {P : Set V} (hD : ∀ x ∈ P, 0 < D x) (hN : ∀ x ∈ P, 0 ≤ N x)
    (B : ℝ) :
    (∀ x ∈ P, N x / D x ≤ B) ↔
      ∀ z : V × ℝ, 0 < z.2 → recover z ∈ P → z.2 * D (recover z) ≤ 1 →
        z.2 * N (recover z) ≤ B := by
  constructor
  · intro h z _ hz hc
    refine le_trans ?_ (h _ hz)
    rw [le_div_iff₀ (hD _ hz)]
    linarith [mul_le_mul_of_nonneg_left hc (hN _ hz)]
  · intro h x hx
    have hp := hD x hx
    have hr := recover_lift hp
    simpa only [hr, lift, div_eq_inv_mul, recover, inv_inv, smul_inv_smul₀ hp.ne'] using
      h (lift D x) (inv_pos.mpr hp) (hr.symm ▸ hx)
        (by rw [hr]; exact (inv_mul_cancel₀ hp.ne').le)

end Scale

section Carriers
variable {κ α z D Q ε δ ρ f B τ : ℝ}

/-- Pointwise equivalences quantify over every free carrier. In each
direction the tight choice z = f recovers the original value. -/
theorem one_sided (hα : 0 < α) :
    ((∀ z : ℝ, f ≤ z → B ≤ κ + α*z) ↔ B ≤ κ + α*f) ∧
    ((∀ z : ℝ, z ≤ f → κ + α*z ≤ B) ↔ κ + α*f ≤ B) := by
  exact ⟨⟨fun h => h f le_rfl, fun h _ hz => h.trans
    (add_le_add_right (mul_le_mul_of_nonneg_left hz hα.le) _)⟩,
    ⟨fun h => h f le_rfl, fun h _ hz => le_trans
      (add_le_add_right (mul_le_mul_of_nonneg_left hz hα.le) _) h⟩⟩

theorem product_error (hα : 0 < α) (hd : 0 < δ) (hD : δ ≤ D)
    (h : |D*z-Q| ≤ ε) :
    |(κ + α*z) - (κ + α*(Q/D))| ≤ α*(ε/δ) := by
  have hp := hd.trans_le hD
  rw [add_sub_add_left_eq_sub, ← mul_sub, abs_mul, abs_of_pos hα]
  apply mul_le_mul_of_nonneg_left _ hα.le
  rw [show z-Q/D = (D*z-Q)/D by field_simp, abs_div, abs_of_pos hp]
  exact (div_le_div_of_nonneg_right h hp.le).trans
    (div_le_div_of_nonneg_left ((abs_nonneg _).trans h) hd hD)

theorem quotient_error (hα : 0 < α) (hp : 0 < ρ) :
    (ρ*(f-z) ≤ ε → B ≤ f → κ + α*(B-ε/ρ) ≤ κ + α*z) ∧
    (-ε ≤ ρ*(f-z) → f ≤ B → κ + α*z ≤ κ + α*(B+ε/ρ)) := by
  constructor
  · intro h hB
    have ht : f-z ≤ ε/ρ := (le_div_iff₀ hp).mpr (by linarith)
    exact add_le_add_right (mul_le_mul_of_nonneg_left (by linarith) hα.le) _
  · intro h hB
    have ht : z-f ≤ ε/ρ := (le_div_iff₀ hp).mpr (by linarith)
    exact add_le_add_right (mul_le_mul_of_nonneg_left (by linarith) hα.le) _

/-- Solve a relative allowance that contains the unknown carrier itself. -/
theorem relative_floor (ht : τ ∈ Ico (0 : ℝ) 1) (hz : B - τ*|z| ≤ z) :
    min B (min (B/(1-τ)) (B/(1+τ))) ≤ z := by
  apply (min_le_right _ _).trans
  rcases le_total z 0 with h|h
  · rw [abs_of_nonpos h] at hz
    exact (min_le_left _ _).trans ((div_le_iff₀ (sub_pos.mpr ht.2)).mpr (by linarith))
  · rw [abs_of_nonneg h] at hz
    exact (min_le_right _ _).trans
      ((div_le_iff₀ (add_pos_of_pos_of_nonneg one_pos ht.1)).mpr (by linarith))

theorem propagation (ht : τ ∈ Ico (0 : ℝ) 1) (hz : z - τ*|z| ≤ B) :
    z ≤ if 0 ≤ B then B/(1-τ) else B/(1+τ) := by
  split
  · rename_i h
    rcases le_total z 0 with hz'|hz'
    · exact hz'.trans (div_nonneg h (sub_nonneg.mpr ht.2.le))
    rw [abs_of_nonneg hz'] at hz
    exact (le_div_iff₀ (sub_pos.mpr ht.2)).mpr (by linarith)
  · rename_i h
    have hz' : z ≤ 0 := by
      by_contra! hp
      rw [abs_of_pos hp] at hz
      linarith [mul_pos (sub_pos.mpr ht.2) hp]
    rw [abs_of_nonpos hz'] at hz
    exact (le_div_iff₀ (add_pos_of_pos_of_nonneg one_pos ht.1)).mpr (by linarith)

/-- Each quotient constraint can be cleared independently when the
right side is constant and the denominator is certified positive. -/
theorem clear_row (hp : 0 < D) : Q/D ≤ B ↔ Q - B*D ≤ 0 := by
  rw [div_le_iff₀ hp, sub_nonpos]

theorem common_denominator {I : Type*} [Fintype I] (c q : I → ℝ) (D : ℝ) :
    (∑ i, c i * (q i/D)) = (∑ i, c i * q i)/D := by
  simp only [div_eq_mul_inv, sum_mul, mul_assoc]

end Carriers

section LP
variable {I J : Type*} [Fintype I] [Fintype J]

/-- Expanded sides and box may already include row and evaluation allowances. -/
structure LP (I J : Type*) where
  A : I → J → ℝ
  c : J → ℝ
  c₀ : ℝ
  lo : I → ℝ
  hi : I → ℝ
  L : J → ℝ
  U : J → ℝ

namespace LP
variable (P : LP I J) (π : I → ℝ)

def residual (j : J) := P.c j - ∑ i, π i * P.A i j

def value (v : J → ℝ) := P.c₀ + ∑ j, P.c j * v j

def bound :=
  P.c₀ + (∑ i, π i * if 0 < π i then P.lo i else P.hi i) +
    ∑ j, min (P.residual π j * P.L j) (P.residual π j * P.U j)

/-- A missing side is permitted whenever the sign does not select it. In
particular zero multipliers require no conditions on either side. -/
def covers (v : J → ℝ) : Prop :=
  (∀ i, 0 < π i → P.lo i ≤ ∑ j, P.A i j * v j) ∧
  (∀ i, π i < 0 → (∑ j, P.A i j * v j) ≤ P.hi i) ∧
  ∀ j, v j ∈ Icc (P.L j) (P.U j)

theorem certificate {v : J → ℝ} (h : P.covers π v) : P.bound π ≤ P.value v := by
  have hr : (∑ i, π i * if 0 < π i then P.lo i else P.hi i) ≤
      ∑ i, π i * ∑ j, P.A i j * v j := by
    apply sum_le_sum
    intro i _
    split
    · rename_i hp
      exact mul_le_mul_of_nonneg_left (h.1 i hp) hp.le
    · rename_i hn
      rcases (le_of_not_gt hn).eq_or_lt with hz | hl
      · rw [hz, zero_mul, zero_mul]
      exact mul_le_mul_of_nonpos_left (h.2.1 i hl) hl.le
  have hb : (∑ j, min (P.residual π j * P.L j) (P.residual π j * P.U j)) ≤
      ∑ j, P.residual π j * v j := by
    apply sum_le_sum
    intro j _
    rcases le_total 0 (P.residual π j) with hp|hn
    · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (h.2.2 j).1 hp)
    · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (h.2.2 j).2 hn)
  refine (add_le_add (add_le_add_right hr P.c₀) hb).trans_eq ?_
  simp only [value, residual, sub_mul, sum_sub_distrib, sum_mul, mul_sum, mul_assoc]
  rw [sum_comm (f := fun i j => π i * (P.A i j * v j))]
  ring

/-- Transfer to a minimizing source objective, with allowance ε for the
carrier and objective evaluation. Negating the objective gives a ceiling. -/
theorem source_bound {v : J → ℝ} (h : P.covers π v) {F ε : ℝ}
    (he : P.value v ≤ F + ε) : P.bound π - ε ≤ F :=
  sub_le_iff_le_add.mpr ((P.certificate π h).trans he)

/-- A positive certificate for the zero objective closes an empty node. -/
theorem infeasible (h₀ : P.c₀ = 0) (hc : ∀ j, P.c j = 0) (hp : 0 < P.bound π) :
    ¬ ∃ v, P.covers π v := by
  rintro ⟨v,hv⟩
  apply hp.not_ge
  simpa [value,h₀,hc] using P.certificate π hv

/-- A row and box check at the normalized witness and a bound on the
objective discrepancy suffice, even when other source rows are omitted. -/
theorem affine_floor {V : Type*} [AddCommGroup V] [Module ℝ V] {D : V → ℝ}
    (a : V →ₗ[ℝ] ℝ) {c κ α ε : ℝ} {x : V} (hd : 0 < D x)
    (v : V × ℝ → J → ℝ) (h : P.covers π (v (lift D x)))
    (he : P.value (v (lift D x)) ≤ κ + α*(a (lift D x).1 + c*(lift D x).2) + ε) :
    P.bound π - ε ≤ κ + α*((a x + c)/D x) := by
  rw [objective (N := fun u => a u + c) hd, affine_scaled a c (inv_pos.mpr hd)]
  exact P.source_bound π h he

end LP

/-- Stored coefficients may be rounded in either direction. -/
theorem row_rounding {x L U : J → ℝ} (a q : J → ℝ) (hx : ∀ j, x j ∈ Icc (L j) (U j)) :
    |(∑ j, a j * x j) - ∑ j, q j * x j| ≤
      ∑ j, |a j - q j| * max |L j| |U j| := by
  rw [← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro j _
  rw [← sub_mul, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  rw [abs_le]
  constructor
  · linarith [le_max_left |L j| |U j|, neg_le_abs (L j), (hx j).1]
  · exact (hx j).2.trans ((le_abs_self _).trans (le_max_right _ _))

end LP

section Search

/-- A checked integer label with a tolerance has a child in the expanded
branch. At zero tolerance this is the exact integer branch. -/
theorem branch {x η s : ℝ} {k : ℤ} (m : ℤ) (hs : 0 < s) (hx : |x-k| ≤ η) :
    x*s ≤ ((m:ℝ) + η)*s ∨ ((m:ℝ) + 1 - η)*s ≤ x*s := by
  rcases le_or_gt k m with h|h
  · have hm : (k:ℝ) ≤ m := by exact_mod_cast h
    exact Or.inl (mul_le_mul_of_nonneg_right (by linarith [(abs_le.mp hx).2]) hs.le)
  · have hm : (m:ℝ) + 1 ≤ k := by exact_mod_cast (show m + 1 ≤ k by omega)
    exact Or.inr (mul_le_mul_of_nonneg_right (by linarith [(abs_le.mp hx).1]) hs.le)

/-- Live bounds suffice on interruption. The covering hypothesis allows a
closed leaf only when it is empty or proves the incumbent floor. -/
theorem cover {X T : Type*} (F : X → ℝ) (P : Set X) (live : Finset T)
    (leaf : T → Set X) (B : T → ℝ) {p : X} (hp : p ∈ P)
    (hb : ∀ t ∈ live, ∀ x ∈ P, x ∈ leaf t → B t ≤ F x)
    (hc : ∀ x ∈ P, F p ≤ F x ∨ ∃ t ∈ live, x ∈ leaf t) :
    (∀ x ∈ P, (insert (F p) (live.image B)).min' (insert_nonempty _ _) ≤ F x) ∧
    (live = ∅ → IsLeast (F '' P) (F p)) := by
  constructor
  · intro x hx
    rcases hc x hx with h|⟨t,ht,hx'⟩
    · exact (min'_le _ _ (mem_insert_self _ _)).trans h
    · exact (min'_le _ _ (mem_insert_of_mem (mem_image_of_mem B ht))).trans (hb t ht x hx hx')
  · intro he
    refine ⟨⟨p,hp,rfl⟩, ?_⟩
    rintro _ ⟨x,hx,rfl⟩
    simpa [he] using hc x hx

end Search
end Minlp.Ratio
