module

public import Minlp.CubicMomentSpectrum
public import Mathlib.Analysis.Convex.Combination

@[expose] public section

/-!
# Localizing matrices and linear separation of moment hulls

The hull theorem and linear rows in `report/topics/shared-scalar-graphs/method.tex`.
The zeroth coordinate is the constant 1. The moments in degrees 1, 2 and 3
are independent inputs, as at a point of the relaxation.
-/

noncomputable section

namespace Minlp.CubicMoment

open Matrix

variable {r : ℕ} {l u : ℝ} {m : ℕ → ℝ}

/-- Use all coordinates through degree 2r+1, including the constant. -/
def point (r : ℕ) (s : ℝ) : Fin (2*r+2) → ℝ := fun k => s ^ k.val

def InHull (r : ℕ) (I : Set ℝ) (m : ℕ → ℝ) : Prop :=
  (fun k : Fin (2*r+2) => m k.val) ∈ convexHull ℝ (point r '' I)

private theorem from_hull {I : Set ℝ} (h : InHull r I m) :
    m 0 = 1 ∧ ∀ a b : ℝ, (∀ x ∈ I, 0 ≤ a*x+b) →
      (a • hankel r m 1 + b • hankel r m 0).PosSemidef := by
  obtain ⟨ι, _, w, z, hw, hw₁, hz, hsum⟩ := mem_convexHull_iff_exists_fintype.mp h
  choose s hs he using hz
  have hm (k : ℕ) (hk : k ≤ 2*r+1) : m k = ∑ i, w i * s i ^ k := by
    have eq := congrFun hsum.symm (⟨k, by omega⟩ : Fin (2*r+2))
    simpa only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, ← he, point] using eq
  refine ⟨by simpa [hw₁] using hm 0 (Nat.zero_le _), ?_⟩
  intro a b hab
  let v (x : ι) (i : Fin (r+1)) := s x ^ i.val
  have eq : a • hankel r m 1 + b • hankel r m 0 =
      ∑ x, (w x * (a*s x+b)) • vecMulVec (v x) (star (v x)) := by
    ext i j
    rw [Matrix.add_apply, Matrix.smul_apply, Matrix.smul_apply, Matrix.sum_apply]
    simp only [hankel, of_apply, smul_eq_mul, Nat.add_zero]
    rw [hm _ (by omega), hm (i.val + j.val) (by omega), Finset.mul_sum, Finset.mul_sum,
      ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro x _
    simp only [Matrix.smul_apply, smul_eq_mul, star_trivial, vecMulVec_apply, v,
      pow_succ, pow_add]
    ring
  rw [eq]
  exact posSemidef_sum _ fun x _ =>
    (posSemidef_vecMulVec_self_star (v x)).smul (mul_nonneg (hw x) (hab _ (hs x)))

/-- Each finite endpoint works independently, even if the other is absent. -/
theorem lower {I : Set ℝ} (h : InHull r I m) (hl : ∀ x ∈ I, l ≤ x) :
    (hankel r m 1 - l • hankel r m 0).PosSemidef := by
  simpa only [one_smul, neg_smul, sub_eq_add_neg] using
    (from_hull h).2 1 (-l) (fun x hx => by linarith [hl x hx])

theorem upper {I : Set ℝ} (h : InHull r I m) (hu : ∀ x ∈ I, x ≤ u) :
    (u • hankel r m 0 - hankel r m 1).PosSemidef := by
  rw [sub_eq_neg_add]
  simpa only [neg_smul, one_smul] using
    (from_hull h).2 (-1) u (fun x hx => by linarith [hu x hx])

/-- Exact description of the convex hull of the odd moment curve. -/
theorem hull_iff (hlt : l < u) :
    InHull r (Set.Icc l u) m ↔ m 0 = 1 ∧ Localized r l u m := by
  refine ⟨fun h => ⟨(from_hull h).1, lower h (fun _ hx => hx.1), upper h (fun _ hx => hx.2)⟩, ?_⟩
  rintro ⟨h₀,h⟩
  obtain ⟨d,_,s,w,hs,hw,hw₁,hm⟩ := atoms hlt h₀ h
  refine mem_convexHull_of_exists_fintype w (fun i => point r (s i)) hw hw₁
    (fun i => ⟨s i, hs i, rfl⟩) ?_
  funext k
  simpa only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, point] using
    (hm k.val (by omega)).symm

theorem fixed : InHull r (Set.Icc l l) m ↔ ∀ k ≤ 2*r+1, m k = l^k := by
  simp only [InHull, Set.Icc_self, Set.image_singleton, convexHull_singleton,
    Set.mem_singleton_iff, funext_iff, point]
  exact ⟨fun h k hk => h ⟨k,by omega⟩, fun h k => h k.val (by omega)⟩

/-- Nonnegativity in every direction for a symmetric 2 by 2 matrix. -/
def PSD (p d w : ℝ) : Prop := ∀ a b : ℝ, 0 ≤ p*a^2 + 2*d*a*b + w*b^2

theorem minors {p d w : ℝ} : PSD p d w ↔ 0 ≤ p ∧ 0 ≤ w ∧ d^2 ≤ p*w := by
  constructor
  · intro h
    have hp : 0 ≤ p := by simpa using h 1 0
    have hw : 0 ≤ w := by simpa using h 0 1
    refine ⟨hp,hw,?_⟩
    rcases hp.eq_or_lt with rfl|hp'
    · rcases hw.eq_or_lt with rfl|hw'
      · nlinarith [h (-d) 1]
      · apply le_of_mul_le_mul_left _ hw'
        nlinarith [h w (-d)]
    · apply le_of_mul_le_mul_left _ hp'
      nlinarith [h (-d) p]
  · rintro ⟨hp,hw,hdet⟩ a b
    rcases hp.eq_or_lt with rfl|hp'
    · have hd : d = 0 := by nlinarith
      simp only [hd, mul_zero, zero_mul, zero_add]
      exact mul_nonneg hw (sq_nonneg b)
    apply nonneg_of_mul_nonneg_right _ hp'
    nlinarith [sq_nonneg (p*a+d*b), mul_nonneg (sub_nonneg.mpr hdet) (sq_nonneg b)]

/-- The second-order cone condition includes the sign of the trace. -/
theorem cone {p d w : ℝ} :
    PSD p d w ↔ Real.sqrt ((2*d)^2 + (p-w)^2) ≤ p+w := by
  rw [minors, Real.sqrt_le_iff]
  constructor
  · rintro ⟨hp,hw,hd⟩
    exact ⟨add_nonneg hp hw, by nlinarith⟩
  · rintro ⟨ht,hd⟩
    exact ⟨by nlinarith [sq_nonneg d], by nlinarith [sq_nonneg d], by nlinarith⟩

private theorem matrix_psd {M : Matrix (Fin 2) (Fin 2) ℝ} (h : M 1 0 = M 0 1) :
    M.PosSemidef ↔ PSD (M 0 0) (M 0 1) (M 1 1) := by
  rw [posSemidef_iff_dotProduct_mulVec]
  have quad (v : Fin 2 → ℝ) : star v ⬝ᵥ M *ᵥ v =
      M 0 0 * v 0 ^ 2 + 2 * M 0 1 * v 0 * v 1 + M 1 1 * v 1 ^ 2 := by
    simp only [star_trivial, dotProduct, mulVec, Fin.sum_univ_two, h]
    ring
  constructor
  · intro hM a b
    have hn := hM.2 ![a,b]
    rw [quad] at hn
    exact hn
  · intro hp
    refine ⟨isHermitian_iff_isSymm.mpr ?_, fun v => (quad v).symm ▸ hp (v 0) (v 1)⟩
    ext i j
    fin_cases i <;> fin_cases j <;> simp [h]

/-- The two cubic localizers written in scalar coordinates. -/
theorem cubic (h₀ : m 0 = 1) : Localized 1 l u m ↔
    PSD (m 1 - l) (m 2 - l*m 1) (m 3 - l*m 2) ∧
    PSD (u - m 1) (u*m 1 - m 2) (u*m 2 - m 3) := by
  unfold Localized
  rw [matrix_psd (by rfl), matrix_psd (by rfl)]
  simp [hankel, h₀]

/-- The affine row for the lower bound. Negating it at the upper bound
gives the other row. -/
def row (l a b x y z : ℝ) :=
  -l*a^2 + (a^2-2*l*a*b)*x + (2*a*b-l*b^2)*y + b^2*z

theorem graph (l a b x : ℝ) : row l a b x (x^2) (x^3) = (x-l)*(a+b*x)^2 := by
  unfold row
  ring

theorem row_form (l a b x y z : ℝ) :
    row l a b x y z = (x-l)*a^2 + 2*(y-l*x)*a*b + (z-l*y)*b^2 := by
  unfold row
  ring

/-- All directions together give exactly the hull. -/
theorem rows_iff (hlt : l < u) (h₀ : m 0 = 1) :
    InHull 1 (Set.Icc l u) m ↔
      ∀ a b, 0 ≤ row l a b (m 1) (m 2) (m 3) ∧ row u a b (m 1) (m 2) (m 3) ≤ 0 := by
  rw [hull_iff hlt, and_iff_right h₀, cubic h₀]
  have neg (a b : ℝ) : row u a b (m 1) (m 2) (m 3) =
      -((u-m 1)*a^2 + 2*(u*m 1-m 2)*a*b + (u*m 2-m 3)*b^2) := by
    unfold row
    ring
  simp only [neg, row_form, neg_nonpos, PSD, forall_and]

/-- On the zero-variance face both localizers force the third moment. -/
theorem singular (hlt : l < u) (h : InHull 1 (Set.Icc l u) m)
    (hz : m 2 = m 1 ^ 2) : m 3 = m 1 ^ 3 := by
  have hrow := (rows_iff hlt (from_hull h).1).mp h (-(m 1)) 1
  rw [hz] at hrow
  unfold row at hrow
  linarith only [hrow.1,hrow.2]

/-- A family admitted by both separate envelopes and the two-column
inequalities on the unit interval violates an upper localizer row. -/
theorem strict {x : ℝ} (hx : x ∈ Set.Ioo (0 : ℝ) 1) :
    x^2 ∈ Set.Icc (x^2) x ∧ x^2 ∈ Set.Icc (x^3) x ∧
      x^2 ∈ Set.Icc (0*x^2) (1*x^2) ∧ 0 < row 1 (-x) 1 x (x^2) (x^2) := by
  have h := mul_pos (pow_pos hx.1 2) (sub_pos.mpr hx.2)
  have hsq : x^2 ≤ x := by nlinarith [hx.1,hx.2]
  refine ⟨⟨le_rfl,hsq⟩, ⟨by linarith,hsq⟩, ⟨by simp [sq_nonneg], by simp⟩, ?_⟩
  unfold row
  linarith

/-- On the cubic graph the two tests therefore give a representation with
at most two atoms, even if the original distribution was much larger. -/
theorem two_atoms (hlt : l < u) (h : InHull 1 (Set.Icc l u) m) :
    ∃ d ≤ 2, ∃ (s w : Fin d → ℝ), (∀ i, s i ∈ Set.Icc l u) ∧
      (∀ i, 0 ≤ w i) ∧ (∑ i, w i) = 1 ∧ ∀ k ≤ 3, m k = ∑ i, w i * s i ^ k := by
  obtain ⟨h₀,hloc⟩ := (hull_iff hlt).mp h
  exact atoms hlt h₀ hloc

/-- Rescale only the second coordinate. -/
def scaled (p d w σ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![p, d/σ; d/σ, w/σ^2]

/-- A failed PSD test supplies a separating direction after undoing the
change of basis. This asserts existence for the exact matrix. -/
theorem eigenvector_cut {p d w σ : ℝ} (h : ¬ PSD p d w) (hσ : σ ≠ 0) :
    ∃ (t : ℝ) (v : Fin 2 → ℝ), t < 0 ∧ v ≠ 0 ∧ scaled p d w σ *ᵥ v = t • v ∧
      p*(v 0)^2 + 2*d*v 0*(v 1/σ) + w*(v 1/σ)^2 < 0 := by
  let M := scaled p d w σ
  have herm : M.IsHermitian := by
    apply isHermitian_iff_isSymm.mpr
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  have fail : ¬ M.PosSemidef := by
    intro hm
    apply h
    intro a b
    have e := (matrix_psd (M := M) rfl).mp hm a (b*σ)
    change 0 ≤ p*a^2 + 2*(d/σ)*a*(b*σ) + (w/σ^2)*(b*σ)^2 at e
    convert e using 1
    field_simp
  rw [herm.posSemidef_iff_eigenvalues_nonneg, Pi.le_def] at fail
  obtain ⟨i,hi⟩ := not_forall.mp fail
  let v := (herm.eigenvectorBasis i).ofLp
  have hn : herm.eigenvalues i < 0 := lt_of_not_ge hi
  refine ⟨_, v, hn, (WithLp.ofLp_eq_zero 2).ne.mpr
    (herm.eigenvectorBasis.orthonormal.ne_zero i), herm.mulVec_eigenvectorBasis i, ?_⟩
  have eq : herm.eigenvalues i = star v ⬝ᵥ M *ᵥ v := herm.eigenvalues_eq i
  rw [eq] at hn
  simp only [star_trivial, dotProduct, mulVec, Fin.sum_univ_two, M, scaled,
    Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one] at hn
  convert hn using 1
  ring

/-! ## Exporting rows on the actual relaxation columns -/

/-- Bounds available for the graph-coordinate corrections, including
intervals crossing zero. -/
theorem ranges {x : ℝ} (hx : x ∈ Set.Icc l u) :
    x^2 ∈ Set.Icc (if 0 ≤ l then l^2 else if u ≤ 0 then u^2 else 0) (max (l^2) (u^2)) ∧
    x^3 ∈ Set.Icc (l^3) (u^3) := by
  have odd : Odd 3 := ⟨1, rfl⟩
  refine ⟨⟨?_,?_⟩, odd.pow_le_pow.mpr hx.1, odd.pow_le_pow.mpr hx.2⟩
  · split
    · next hl => exact pow_le_pow_left₀ hl hx.1 _
    split
    · next hu => nlinarith [hx.2]
    exact sq_nonneg _
  rcases le_total x 0 with h|h
  · exact le_max_of_le_left (by nlinarith [hx.1])
  exact le_max_of_le_right (pow_le_pow_left₀ h hx.2 _)

/-- The reference value is a lower bound for a nonnegative coefficient
and an upper bound for a nonpositive coefficient. At zero either suffices. -/
def Oriented (c ref x : ℝ) : Prop :=
  (0 ≤ c ∧ ref ≤ x) ∨ (c ≤ 0 ∧ x ≤ ref)

theorem Oriented.mono {c ref x : ℝ} (h : Oriented c ref x) : c * ref ≤ c * x := by
  rcases h with ⟨hc,h⟩ | ⟨hc,h⟩
  · exact mul_le_mul_of_nonneg_left h hc
  · exact mul_le_mul_of_nonpos_left h hc

/-- Given an exact support on the graph columns x, choose one finite
endpoint B for each rounding error. The final coefficients A, rather than
the proposed ones, control whether a one-sided extension y is safe. -/
theorem stored_row {ι : Type*} [Fintype ι] {a A B x y : ι → ℝ} {L : ℝ}
    (support : L ≤ ∑ i, a i * x i)
    (err : ∀ i, Oriented (A i - a i) (B i) (x i))
    (slack : ∀ i, Oriented (A i) (x i) (y i)) :
    L + ∑ i, (A i - a i) * B i ≤ ∑ i, A i * y i := by
  calc
    _ ≤ (∑ i, a i * x i) + ∑ i, (A i - a i) * x i :=
      add_le_add support (Finset.sum_le_sum fun i _ => (err i).mono)
    _ = ∑ i, A i * x i := by
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun _ _ => by ring
    _ ≤ _ := Finset.sum_le_sum fun i _ => (slack i).mono

/-- After the substitution s = αx+β, only the linear argument changes.
Use a positive scale κ for the lower localizer and a negative one for
the upper localizer. A single finite endpoint l is enough. -/
theorem affine_support (l a b α β x κ : ℝ) (h : 0 ≤ κ*(α*x+β-l)) :
    κ*(l*a^2 - (a^2-2*l*a*b)*β) ≤
      ∑ i : Fin 3, (![κ*(a^2-2*l*a*b)*α, κ*(2*a*b-l*b^2), κ*b^2] i) *
        (![x, (α*x+β)^2, (α*x+β)^3] i) := by
  simp [Fin.sum_univ_succ]
  have hrow : 0 ≤ κ * row l a b (α*x+β) ((α*x+β)^2) ((α*x+β)^3) := by
    rw [graph, ← mul_assoc]
    exact mul_nonneg h (sq_nonneg _)
  unfold row at hrow
  linarith only [hrow]

/-- A verified slack enclosure distinguishes a satisfied row from a
strictly violated one, independently of the eigenvalue computation. -/
theorem slack_enclosure {lo hi z τ : ℝ} (hz : z ∈ Set.Icc lo hi) (ht : 0 ≤ τ) :
    (0 ≤ lo → 0 ≤ z) ∧ (hi < -τ → z < -τ ∧ z < 0) :=
  ⟨fun h => h.trans hz.1, fun h =>
    ⟨hz.2.trans_lt h, (hz.2.trans_lt h).trans_le (neg_nonpos.mpr ht)⟩⟩

/-- Relaxation columns only need to agree on the exact extension of
each feasible original point. Nothing is assumed about the other lifts. -/
theorem relaxation_bound {X Y I : Type*} {F : Set X} {R : Set Y} (E : X → Y)
    (cost : X → ℝ) (obj : Y → ℝ) (cuts : I → Y → Prop)
    (extend : ∀ x ∈ F, E x ∈ R ∧ obj (E x) = cost x)
    (valid : ∀ i, ∀ x ∈ F, cuts i (E x)) {L : ℝ}
    (bound : ∀ y ∈ R, (∀ i, cuts i y) → L ≤ obj y) :
    ∀ x ∈ F, L ≤ cost x := by
  intro x hx
  exact (bound (E x) (extend x hx).1 (fun i => valid i x hx)).trans_eq (extend x hx).2

end Minlp.CubicMoment
