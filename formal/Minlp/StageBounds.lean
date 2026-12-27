module

public import Mathlib.Analysis.Matrix.Normed
public import Mathlib.LinearAlgebra.Matrix.Adjugate
public import Mathlib.Algebra.Ring.GeomSum
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Cutoff bounds for every root of triangular collocation equations

See `report/theory/all-root-stage-bounds`. The intervals can have different
numbers of stages. Signs of stage coordinates and uniqueness of the root are
never assumed. Numerical constants can be replaced by outward bounds. The
matrix norm is the operator norm induced by the vector infinity norm.
-/

noncomputable section
open Finset Matrix
open scoped Matrix.Norms.Operator

namespace Minlp.StageBounds

variable {m : ℕ}
abbrev Vec (m : ℕ) := Fin m → ℝ
abbrev Mat (m : ℕ) := Matrix (Fin m) (Fin m) ℝ
def rowNorm (w : Vec m) := ∑ j, |w j|
def load (k : ℝ) (Y : Vec m) : Vec m := fun i => k * Y i ^ 2

/-- A cutoff on the full loss gives a separate observation interval. -/
theorem cutoff {I : Type*} [Fintype I] {p target weight : I → ℝ} {f ℓ U ε : ℝ}
    (objective : ℓ + ∑ i, weight i * (p i - target i)^2 ≤ f)
    (hw : ∀ i, 0 < weight i) (hf : f ≤ U)
    (i : I) (hε : 0 ≤ ε) (radius : U - ℓ ≤ weight i * ε^2) :
    ℓ ≤ U ∧ target i - ε ≤ p i ∧ |target i| - ε ≤ |p i| := by
  have hn (j : I) (_ : j ∈ univ) := mul_nonneg (hw j).le (sq_nonneg (p j - target j))
  have hs := single_le_sum hn (mem_univ i)
  have he := abs_le_of_sq_le_sq (a := p i - target i)
    (le_of_mul_le_mul_left (by linarith only [objective, hf, hs, radius]) (hw i)) hε
  have htriangle := abs_sub_abs_le_abs_sub (target i) (p i)
  rw [abs_sub_comm] at htriangle
  exact ⟨by linarith [sum_nonneg hn], by linarith [(abs_le.mp he).1], by linarith⟩

structure Stage (m : ℕ) where
  A : Mat m
  w : Vec m
  Y : Vec m
  Z : Vec m
  u : Vec m

/-- After eliminating the polynomial coefficients, u is the derivative
of the second species. The first species has derivative -load α Y. -/
structure Rows (s : Stage m) (a a' b b' α k β : ℝ) : Prop where
  first : s.Y = (fun _ => a) - s.A *ᵥ load α s.Y
  stepA : a' = a - s.w ⬝ᵥ load α s.Y
  second : s.Z = (fun _ => b) + s.A *ᵥ s.u
  stepB : b' = b + s.w ⬝ᵥ s.u
  deriv : s.u = load k s.Y - β • s.Z

/-- A left inverse suffices for elimination. The same substitution applies
to the row of any intermediate observation. -/
theorem eliminate {V Vi P : Mat m} {E Y Z c d : Vec m} {a a' b b' α k β : ℝ}
    (inv : Vi * V = 1) (hc : V *ᵥ c = -load α Y) (hd : V *ᵥ d = load k Y - β • Z)
    (hY : Y = (fun _ => a) + P *ᵥ c) (hZ : Z = (fun _ => b) + P *ᵥ d)
    (ha : a' = a + E ⬝ᵥ c) (hb : b' = b + E ⬝ᵥ d) :
    Rows ⟨P * Vi, E ᵥ* Vi, Y, Z, V *ᵥ d⟩ a a' b b' α k β ∧
      ∀ e : Vec m, (e ᵥ* Vi) ⬝ᵥ (V *ᵥ d) = e ⬝ᵥ d := by
  have left (x : Vec m) : Vi *ᵥ (V *ᵥ x) = x := by rw [mulVec_mulVec, inv, one_mulVec]
  have leg : Vi *ᵥ load α Y = -c := by
    have := left c
    rw [hc, mulVec_neg] at this
    simpa using congrArg Neg.neg this
  refine ⟨⟨?_, ?_, ?_, ?_, hd⟩, ?_⟩
  · change Y = (fun _ => a) - (P * Vi) *ᵥ load α Y
    rw [← mulVec_mulVec, leg, mulVec_neg, sub_neg_eq_add, ← hY]
  · change a' = a - (E ᵥ* Vi) ⬝ᵥ load α Y
    rw [← dotProduct_mulVec, leg, dotProduct_neg, sub_neg_eq_add, ← ha]
  · change Z = (fun _ => b) + (P * Vi) *ᵥ (V *ᵥ d)
    rw [← mulVec_mulVec, left, ← hZ]
  · change b' = b + (E ᵥ* Vi) ⬝ᵥ (V *ᵥ d)
    rw [← dotProduct_mulVec, left, ← hb]
  · intro e
    rw [← dotProduct_mulVec, left]

private theorem row_le (w x : Vec m) : |w ⬝ᵥ x| ≤ rowNorm w * ‖x‖ := by
  rw [rowNorm, sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (by simpa using norm_le_pi_norm x j) (abs_nonneg _)

/-- Mesh equations for the two nonnegative reaction rates k and h,
their sum α, and the second-species decay rate β. -/
structure Mesh where
  N : ℕ
  size : ℕ → ℕ
  stage : ∀ n, Stage (size n)
  a : ℕ → ℝ
  b : ℕ → ℝ
  k : ℝ
  h : ℝ
  β : ℝ
  hk : 0 ≤ k
  hh : 0 ≤ h
  hβ : 0 ≤ β
  initial : b 0 = 0
  positive : ∀ n, n < N → ∀ j, 0 < (stage n).w j
  rows : ∀ n, n < N → Rows (stage n) (a n) (a (n+1)) (b n) (b (n+1)) (k+h) k β

namespace Mesh
variable (M : Mesh) {n : ℕ} {L : ℝ}

def r (n : ℕ) := load (M.k + M.h) (M.stage n).Y

theorem r_nonneg (n : ℕ) (j : Fin (M.size n)) : 0 ≤ M.r n j :=
  mul_nonneg (add_nonneg M.hk M.hh) (sq_nonneg _)

theorem first_antitone {i j : ℕ} (hi : i ≤ j) (hj : j ≤ M.N) : M.a j ≤ M.a i := by
  induction j, hi using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    rw [(M.rows n hj).stepA]
    exact (sub_le_self _ (sum_nonneg fun j _ =>
      mul_nonneg (M.positive n hj j).le (M.r_nonneg n j))).trans (ih (Nat.le_of_lt hj))

theorem first_mesh (hL : L ≤ M.a M.N) (hn : n ≤ M.N) : L ≤ M.a n ∧ M.a n ≤ M.a 0 :=
  ⟨hL.trans (M.first_antitone hn le_rfl), M.first_antitone (Nat.zero_le _) hn⟩

theorem budget_nonneg (hL : L ≤ M.a M.N) : 0 ≤ M.a 0 - L :=
  sub_nonneg.mpr (M.first_mesh hL (Nat.zero_le _)).1

theorem consumption (hL : L ≤ M.a M.N) (hn : n < M.N) :
    (M.stage n).w ⬝ᵥ M.r n ≤ M.a 0 - L := by
  have he : M.a (n+1) = M.a n - (M.stage n).w ⬝ᵥ M.r n := (M.rows n hn).stepA
  linarith only [he, (M.first_mesh hL hn).1, (M.first_mesh hL hn.le).2]

theorem component (hL : L ≤ M.a M.N) (hn : n < M.N) (j : Fin (M.size n)) :
    (M.stage n).w j * M.r n j ≤ M.a 0 - L :=
  (single_le_sum (fun i _ => mul_nonneg (M.positive n hn i).le (M.r_nonneg n i))
    (mem_univ j)).trans (M.consumption hL hn)

/-- A signed row bound on one stage gives a strictly positive anchor. -/
theorem rates (hL : L ≤ M.a M.N) (hN : 0 < M.N) (i : Fin (M.size 0))
    {ρ : ℝ} (hρ : 0 ≤ ρ)
    (row : ∀ j, (M.stage 0).A i j ≤ ρ * (M.stage 0).w j)
    (anchor : 0 < M.a 0 - ρ * (M.a 0 - L)) :
    M.k + M.h ≤ (M.a 0 - L) /
      ((M.stage 0).w i * (M.a 0 - ρ * (M.a 0 - L))^2) := by
  have hrow : ((M.stage 0).A *ᵥ M.r 0) i ≤ ρ * ((M.stage 0).w ⬝ᵥ M.r 0) := by
    simp only [mulVec, dotProduct, mul_sum]
    refine sum_le_sum fun j _ => ?_
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (row j) (M.r_nonneg _ j)
  have hy : M.a 0 - ρ * (M.a 0 - L) ≤ (M.stage 0).Y i := by
    have he : (M.stage 0).Y i = M.a 0 - ((M.stage 0).A *ᵥ M.r 0) i :=
      congrFun (M.rows 0 hN).first i
    rw [he]
    exact sub_le_sub_left (hrow.trans (mul_le_mul_of_nonneg_left (M.consumption hL hN) hρ)) _
  have hw := M.positive 0 hN i
  apply (le_div_iff₀ (mul_pos hw (sq_pos_of_pos anchor))).mpr
  have hm := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ anchor.le hy 2) (add_nonneg M.hk M.hh)) hw.le
  have hcap := M.component hL hN i
  unfold r load at hcap
  linarith only [hm, hcap]

theorem first_stages (hL : L ≤ M.a M.N) (hn : n < M.N)
    {H : ℝ} (hH : 0 ≤ H)
    (row : ∀ i j, |(M.stage n).A i j| ≤ H * (M.stage n).w j) :
    ‖(M.stage n).Y‖ ≤ max |L| |M.a 0| + (M.a 0 - L) * H := by
  apply (pi_norm_le_iff_of_nonneg
    (add_nonneg (le_max_of_le_left (abs_nonneg _)) (mul_nonneg (M.budget_nonneg hL) hH))).mpr
  intro i
  have err : |((M.stage n).A *ᵥ M.r n) i| ≤ (M.a 0 - L) * H := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_right (M.consumption hL hn) hH)
    simp only [mulVec, dotProduct, sum_mul]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
    rw [abs_mul, abs_of_nonneg (M.r_nonneg _ _)]
    exact (mul_le_mul_of_nonneg_right (row i j) (M.r_nonneg n j)).trans_eq (by ring)
  have ha : |M.a n| ≤ max |L| |M.a 0| := by
    obtain ⟨hl, hu⟩ := M.first_mesh hL hn.le
    apply abs_le.mpr
    constructor
    · linarith [neg_le_abs L, le_max_left |L| |M.a 0|]
    · exact hu.trans ((le_abs_self _).trans (le_max_right _ _))
  have he : (M.stage n).Y i = M.a n - ((M.stage n).A *ᵥ M.r n) i :=
    congrFun (M.rows n hn).first i
  rw [Real.norm_eq_abs, he]
  exact (abs_sub _ _).trans (add_le_add ha err)

end Mesh

/-- An operator bound valid throughout the candidate rate interval. -/
def Resolvent (A : Mat m) (K B : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ K → ∀ x : Vec m, ‖x‖ ≤ B * ‖x + t • (A *ᵥ x)‖

/-- The determinant and adjugate certificates from the paper imply the
required operator bound. J contains the supplied polynomial coefficients. -/
theorem adjugate_bound {A : Mat m} {K B μ : ℝ} (J : ℕ → Mat m)
    (hμ : 0 < μ) (hB : 0 ≤ B)
    (det : ∀ t : ℝ, 0 ≤ t → t ≤ K → μ ≤ (1 + t • A).det)
    (expansion : ∀ t : ℝ, 0 ≤ t → t ≤ K →
      adjugate (1 + t • A) = ∑ j ∈ range m, t^j • J j)
    (major : ∑ j ∈ range m, ‖J j‖ * K^j ≤ B * μ) : Resolvent A K B := by
  intro t ht hK x
  let Q := 1 + t • A
  have adj : ‖adjugate Q‖ ≤ B * Q.det := by
    rw [show adjugate Q = _ from expansion t ht hK]
    refine (norm_sum_le _ _).trans (le_trans (sum_le_sum ?_) (major.trans
      (mul_le_mul_of_nonneg_left (det t ht hK) hB)))
    intro j _
    rw [norm_smul, Real.norm_of_nonneg (pow_nonneg ht j), mul_comm]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ht hK j) (norm_nonneg _)
  have hdet : 0 < Q.det := hμ.trans_le (det t ht hK)
  have hv : x + t • (A *ᵥ x) = Q *ᵥ x := by simp [Q, add_mulVec, smul_mulVec]
  rw [hv]
  apply le_of_mul_le_mul_left _ hdet
  calc
    Q.det * ‖x‖ = ‖adjugate Q *ᵥ (Q *ᵥ x)‖ := by
      rw [mulVec_mulVec, adjugate_mul, smul_mulVec, one_mulVec,
        norm_smul, Real.norm_of_nonneg hdet.le]
    _ ≤ _ := (linfty_opNorm_mulVec _ _).trans
      ((mul_le_mul_of_nonneg_right adj (norm_nonneg _)).trans_eq (by ring))

variable {s : Stage m} {a a' b b' α k β G K B Γ : ℝ}

private theorem Rows.deriv_eq (r : Rows s a a' b b' α k β) :
    s.u + β • (s.A *ᵥ s.u) = load k s.Y - (fun _ => β*b) := by
  have e := r.deriv
  rw [r.second, smul_add] at e
  apply eq_sub_iff_add_eq.mpr
  change s.u + β • (s.A *ᵥ s.u) + β • (fun _ => b) = _
  rw [add_assoc, add_comm (β • _), ← eq_sub_iff_add_eq]
  exact e

private theorem Rows.deriv_norm (r : Rows s a a' b b' α k β)
    (hβ : 0 ≤ β) (hg : ‖load k s.Y‖ ≤ G) :
    ‖s.u + β • (s.A *ᵥ s.u)‖ ≤ G + β * |b| := by
  rw [r.deriv_eq]
  refine (norm_sub_le _ _).trans (add_le_add hg ?_)
  exact (pi_norm_const_le (β * b)).trans_eq (by rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg hβ])

/-- At large β, use the inverse on the existing solution. Absorb the
derivative norm on the right. This avoids constructing a Neumann series. -/
theorem Rows.large_rate (r : Rows s a a' b b' α k β)
    (hβ : 0 ≤ β) (large : 2*Γ ≤ β) (hg : ‖load k s.Y‖ ≤ G)
    (R : Mat m) (inv : R * s.A = 1) (norm : ‖R‖ ≤ Γ) :
    β * ‖s.u‖ ≤ 2*Γ * (G + β * |b|) := by
  have hΓ := (norm_nonneg _).trans norm
  have step : β * ‖s.u‖ ≤ Γ * (G + β * |b| + ‖s.u‖) := by
    let z := s.u + β • (s.A *ᵥ s.u)
    have eq : β • s.u = R *ᵥ (z - s.u) := by
      unfold z
      rw [add_sub_cancel_left, mulVec_smul, mulVec_mulVec, inv, one_mulVec]
    calc
      _ = ‖β • s.u‖ := by rw [norm_smul, Real.norm_of_nonneg hβ]
      _ = _ := congrArg Norm.norm eq
      _ ≤ _ := (linfty_opNorm_mulVec _ _).trans (mul_le_mul norm
        ((norm_sub_le _ _).trans (add_le_add_left (r.deriv_norm hβ hg) _)) (norm_nonneg _) hΓ)
  linarith only [step, mul_le_mul_of_nonneg_right large (norm_nonneg s.u)]

/-- After bounding the decay rate, use the determinant certificate to
control both the derivative and the stage, even when β is small. -/
theorem Rows.resolved (r : Rows s a a' b b' α k β)
    (hβ : 0 ≤ β) (cap : β ≤ K) (hg : ‖load k s.Y‖ ≤ G)
    (hB : 0 ≤ B) (res : Resolvent s.A K B) :
    ‖s.u‖ ≤ B * (G + K * |b|) ∧ ‖s.Z‖ ≤ B * (|b| + ‖s.A‖ * G) := by
  constructor
  · exact (res β hβ cap _).trans (mul_le_mul_of_nonneg_left ((r.deriv_norm hβ hg).trans
      (add_le_add_right (mul_le_mul_of_nonneg_right cap (abs_nonneg b)) _)) hB)
  · have hZ : s.Z + β • (s.A *ᵥ s.Z) = (fun _ => b) + s.A *ᵥ load k s.Y := by
      have e := r.second
      rw [r.deriv, mulVec_sub, mulVec_smul, ← add_sub_assoc] at e
      exact eq_sub_iff_add_eq.mp e
    refine (res β hβ cap _).trans (mul_le_mul_of_nonneg_left ?_ hB)
    rw [hZ]
    refine (norm_add_le _ _).trans (add_le_add ?_ ((linfty_opNorm_mulVec _ _).trans
      (mul_le_mul_of_nonneg_left hg (norm_nonneg _))))
    simpa using (pi_norm_const_le (ι := Fin m) b)

namespace Mesh
variable (M : Mesh) {L d W σ γ : ℝ} {n : ℕ}

/-- One budget controls both the first derivative and the forcing in the
second equation. d may be any strictly positive common weight floor. -/
theorem derivative_budget (hL : L ≤ M.a M.N) (hn : n < M.N)
    (hd : 0 < d) (floor : ∀ j, d ≤ (M.stage n).w j) :
    ‖M.r n‖ ≤ (M.a 0 - L) / d ∧
    ‖load M.k (M.stage n).Y‖ ≤ (M.a 0 - L) / d := by
  have cap (j : Fin (M.size n)) : M.r n j ≤ (M.a 0 - L) / d := by
    rw [le_div_iff₀ hd, mul_comm]
    exact (mul_le_mul_of_nonneg_right (floor j) (M.r_nonneg n j)).trans (M.component hL hn j)
  have hdg := div_nonneg (M.budget_nonneg hL) hd.le
  constructor <;> apply (pi_norm_le_iff_of_nonneg hdg).mpr <;> intro j
  · rw [Real.norm_eq_abs, abs_of_nonneg (M.r_nonneg n j)]
    exact cap j
  · have hk : 0 ≤ load M.k (M.stage n).Y j := mul_nonneg M.hk (sq_nonneg _)
    rw [Real.norm_eq_abs, abs_of_nonneg hk]
    exact (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right M.hh) (sq_nonneg _)).trans (cap j)

/-- Both regimes satisfy the same scaled derivative estimate. -/
def Estimate (σ B γ G : ℝ) : Prop :=
  ∀ n < M.N, σ * ‖(M.stage n).u‖ ≤ B * (G + γ * (σ * |M.b n|))

theorem readout (hn : n < M.N) (v : Vec (M.size n)) (hσ : 0 ≤ σ)
    (hv : rowNorm v ≤ W) (hW : 0 ≤ W) (est : M.Estimate σ B γ G) :
    σ * |M.b n + v ⬝ᵥ (M.stage n).u| ≤
      (1 + W * B * γ) * (σ * |M.b n|) + W * B * G := by
  have err := (row_le v (M.stage n).u).trans (mul_le_mul_of_nonneg_right hv (norm_nonneg _))
  linarith only [mul_le_mul_of_nonneg_left (abs_add_le (M.b n) (v ⬝ᵥ (M.stage n).u)) hσ,
    mul_le_mul_of_nonneg_left err hσ, mul_le_mul_of_nonneg_left (est n hn) hW]

def envelope (W B γ G : ℝ) (n : ℕ) :=
  W * B * G * ∑ i ∈ range n, (1 + W * B * γ)^i

theorem propagate (hn : n ≤ M.N) (hσ : 0 ≤ σ) (hW : 0 ≤ W) (hB : 0 ≤ B) (hγ : 0 ≤ γ)
    (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W) (est : M.Estimate σ B γ G) :
    σ * |M.b n| ≤ envelope W B γ G n := by
  induction n with
  | zero => simp [envelope, M.initial]
  | succ j ih =>
    rw [(M.rows j hn).stepB]
    refine (M.readout hn _ hσ (weights j hn) hW est).trans ?_
    have m := mul_le_mul_of_nonneg_left (ih (Nat.le_of_lt hn))
      (show 0 ≤ 1 + W * B * γ by positivity)
    unfold envelope at *
    rw [geom_sum_succ]
    linarith only [m]

/-- The large-rate observation scales by at most H/β. -/
def rateCap (W Γ G T δ : ℝ) (q : ℕ) :=
  max (2*Γ) (((1 + T*(2*Γ)) * envelope W (2*Γ) 1 G q + T*(2*Γ)*G) / δ)

/-- A second-species observation separated from zero bounds β. No
determinant certificate on a bounded interval is needed yet. -/
theorem decay_rate {q : ℕ} (hq : q < M.N) (v : Vec (M.size q))
    {δ : ℝ} (hδ : 0 < δ) (obs : δ ≤ |M.b q + v ⬝ᵥ (M.stage q).u|)
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (hΓ : 0 ≤ Γ) (inv : ∀ j < M.N, ∃ R : Mat (M.size j),
      R * (M.stage j).A = 1 ∧ ‖R‖ ≤ Γ)
    (hg : ∀ j < M.N, ‖load M.k (M.stage j).Y‖ ≤ G) :
    M.β ≤ rateCap W Γ G (rowNorm v) δ q := by
  by_cases large : 2*Γ ≤ M.β
  · have hT : 0 ≤ rowNorm v := sum_nonneg fun _ _ => abs_nonneg _
    have est : M.Estimate M.β (2*Γ) 1 G := by
      intro j hj
      obtain ⟨R, hR, hr⟩ := inv j hj
      rw [one_mul]
      exact (M.rows j hj).large_rate M.hβ large (hg j hj) R hR hr
    apply le_max_of_le_right
    rw [le_div_iff₀ hδ]
    have bound := M.propagate hq.le M.hβ hW (by positivity) zero_le_one weights est
    have read := M.readout hq v M.hβ le_rfl hT est
    rw [mul_one] at read
    exact (mul_le_mul_of_nonneg_left obs M.hβ).trans (read.trans
      (add_le_add_left (mul_le_mul_of_nonneg_left bound (by positivity)) _))
  · exact le_max_of_le_left (le_of_not_ge large)

def uniformStage (W B K G Amax : ℝ) (N : ℕ) :=
  B * (envelope W B K G N + Amax * G)

/-- A common estimate for all rates in the certified interval. -/
theorem small_rate (cap : M.β ≤ K) (hB : 0 ≤ B)
    (res : ∀ j < M.N, Resolvent (M.stage j).A K B)
    (hg : ∀ j < M.N, ‖load M.k (M.stage j).Y‖ ≤ G) :
    M.Estimate 1 B K G := by
  intro j hj
  simp only [one_mul]
  exact ((M.rows j hj).resolved M.hβ cap (hg j hj) hB (res j hj)).1

/-- The uniform mesh bound includes the final endpoint. -/
theorem second_mesh (hn : n ≤ M.N)
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (hB : 0 ≤ B) (hK : 0 ≤ K) (hG : 0 ≤ G) (est : M.Estimate 1 B K G) :
    |M.b n| ≤ envelope W B K G M.N := by
  have h := M.propagate hn zero_le_one hW hB hK weights est
  rw [one_mul] at h
  refine h.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  exact sum_le_sum_of_subset_of_nonneg (range_mono hn) fun _ _ _ => by positivity

/-- Uniform second-species stage and derivative bounds at every interval. -/
theorem second_stages (hn : n < M.N)
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (cap : M.β ≤ K) (hB : 0 ≤ B) (hG : 0 ≤ G)
    (res : ∀ j < M.N, Resolvent (M.stage j).A K B)
    (hg : ∀ j < M.N, ‖load M.k (M.stage j).Y‖ ≤ G)
    {Amax : ℝ} (ha : ‖(M.stage n).A‖ ≤ Amax) :
    ‖(M.stage n).Z‖ ≤ uniformStage W B K G Amax M.N ∧
    ‖(M.stage n).u‖ ≤ G + K * uniformStage W B K G Amax M.N := by
  have hK := M.hβ.trans cap
  have hb := M.second_mesh hn.le hW weights hB hK hG (M.small_rate cap hB res hg)
  have hz := ((M.rows n hn).resolved M.hβ cap (hg n hn) hB (res n hn)).2.trans
    (mul_le_mul_of_nonneg_left (add_le_add hb (mul_le_mul_of_nonneg_right ha hG)) hB)
  refine ⟨hz, ?_⟩
  rw [(M.rows n hn).deriv]
  refine (norm_sub_le _ _).trans (add_le_add (hg n hn) ?_)
  rw [norm_smul, Real.norm_of_nonneg M.hβ]
  exact mul_le_mul cap hz (norm_nonneg _) hK

/-- D = 0 contradicts the lower bound on the second observation. A
negative D already contradicts `budget_nonneg`. -/
theorem budget_pos (hL : L ≤ M.a M.N)
    (hd : 0 < d) (floor : ∀ j < M.N, ∀ i, d ≤ (M.stage j).w i)
    {q : ℕ} (hq : q < M.N) (v : Vec (M.size q))
    {δ : ℝ} (hδ : 0 < δ) (obs : δ ≤ |M.b q + v ⬝ᵥ (M.stage q).u|)
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (cap : M.β ≤ K) (hB : 0 ≤ B) (res : ∀ j < M.N, Resolvent (M.stage j).A K B) :
    0 < M.a 0 - L := by
  by_contra! bad
  have he := le_antisymm bad (M.budget_nonneg hL)
  have est : M.Estimate 1 B K 0 := by
    apply M.small_rate cap hB res
    intro j hj
    simpa [he] using (M.derivative_budget hL hj hd (floor j hj)).2
  have hb := M.second_mesh hq.le hW weights hB (M.hβ.trans cap) le_rfl est
  simp only [envelope, mul_zero, zero_mul, abs_nonpos_iff] at hb
  have hu := est q hq
  simp only [one_mul, hb, abs_zero, mul_zero, add_zero] at hu
  have hzero := norm_eq_zero.mp (le_antisymm hu (norm_nonneg _))
  simp [hb, hzero] at obs
  exact hδ.not_ge obs

/-- The all-root box. Use `cutoff` for the two observation bounds,
`eliminate` for the mesh rows and `adjugate_bound` for the operator
certificate. The weights and norms use any common outward bounds.
The last two norm estimates are the derivative bounds, which yield
the coefficient bounds by `coefficient_bound`. -/
theorem box (hL : L ≤ M.a M.N)
    (hd : 0 < d) (floor : ∀ j < M.N, ∀ i, d ≤ (M.stage j).w i)
    (i : Fin (M.size 0)) {ρ H : ℝ} (hρ : 0 ≤ ρ)
    (row : ∀ j, (M.stage 0).A i j ≤ ρ * (M.stage 0).w j)
    (anchor : 0 < M.a 0 - ρ * (M.a 0 - L))
    (hH : 0 ≤ H) (entries : ∀ n < M.N, ∀ l j, |(M.stage n).A l j| ≤ H * (M.stage n).w j)
    {q : ℕ} (hq : q < M.N) (v : Vec (M.size q))
    {δ : ℝ} (hδ : 0 < δ) (obs : δ ≤ |M.b q + v ⬝ᵥ (M.stage q).u|)
    (hW : 0 ≤ W) (weights : ∀ j < M.N, rowNorm (M.stage j).w ≤ W)
    (hΓ : 0 ≤ Γ) (inv : ∀ j < M.N, ∃ R : Mat (M.size j),
      R * (M.stage j).A = 1 ∧ ‖R‖ ≤ Γ)
    (hB : 0 ≤ B) {Amax : ℝ} (ha : ∀ n < M.N, ‖(M.stage n).A‖ ≤ Amax) :
    let D := M.a 0 - L
    let F := D / d
    let U := rateCap W Γ F (rowNorm v) δ q
    (∀ n < M.N, Resolvent (M.stage n).A U B) →
    0 < D ∧ max M.k M.h ≤ M.k + M.h ∧
    M.k + M.h ≤ D / ((M.stage 0).w i * (M.a 0 - ρ * D)^2) ∧ M.β ≤ U ∧
    (∀ n ≤ M.N, L ≤ M.a n ∧ M.a n ≤ M.a 0 ∧ |M.b n| ≤ envelope W B U F M.N) ∧
    (∀ n < M.N, ‖(M.stage n).Y‖ ≤ max |L| |M.a 0| + D * H ∧
      ‖(M.stage n).Z‖ ≤ uniformStage W B U F Amax M.N ∧
      ‖M.r n‖ ≤ F ∧ ‖(M.stage n).u‖ ≤ F + U * uniformStage W B U F Amax M.N) := by
  intro D F U res
  have hF : 0 ≤ F := div_nonneg (M.budget_nonneg hL) hd.le
  have hg (j : ℕ) (hj : j < M.N) : ‖load M.k (M.stage j).Y‖ ≤ F :=
    (M.derivative_budget hL hj hd (floor j hj)).2
  have cap : M.β ≤ U := M.decay_rate hq v hδ obs hW weights hΓ inv hg
  have hN := (Nat.zero_le q).trans_lt hq
  refine ⟨M.budget_pos hL hd floor hq v hδ obs hW weights cap hB res,
    max_le (le_add_of_nonneg_right M.hh) (le_add_of_nonneg_left M.hk),
    M.rates hL hN i hρ row anchor, cap, ?_, ?_⟩
  · intro n hn
    obtain ⟨hl, hu⟩ := M.first_mesh hL hn
    exact ⟨hl, hu, M.second_mesh hn hW weights hB (M.hβ.trans cap) hF
      (M.small_rate cap hB res hg)⟩
  · intro n hn
    obtain ⟨hz, hu⟩ := M.second_stages hn hW weights cap hB hF res hg (ha n hn)
    exact ⟨M.first_stages hL hn hH (entries n hn), hz,
      (M.derivative_budget hL hn hd (floor n hn)).1, hu⟩

end Mesh

/-- Apply the inverse derivative map to either derivative bound to
control its original polynomial coefficients. -/
theorem coefficient_bound {V Vi : Mat m} {c : Vec m} {F H : ℝ}
    (inv : Vi * V = 1) (hVi : ‖Vi‖ ≤ F) (h : ‖V *ᵥ c‖ ≤ H) : ‖c‖ ≤ F * H := by
  have hm := (linfty_opNorm_mulVec Vi (V *ᵥ c)).trans
    (mul_le_mul hVi h (norm_nonneg _) ((norm_nonneg _).trans hVi))
  rwa [mulVec_mulVec, inv, one_mulVec] at hm

end Minlp.StageBounds
