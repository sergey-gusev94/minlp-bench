module

public import Minlp.ContrastAlgorithm
public import Mathlib.Analysis.Matrix.PosDef

@[expose] public section

/-!
# Rational collinear centers in a rational metric

The input to the bracket algorithm consists of coordinates, a matrix
and weights. The direction, axis coordinates, squared norm
and output point use rational arithmetic. The proof uses the inner
product induced by the positive definite matrix.
-/

namespace Minlp.ContrastAlgorithm
open Matrix Set RadialKernels RadialContrast

structure Input (ι κ : Type*) where
  I : Finset ι
  a : ℚ
  b : ℚ
  α : ι → ℚ
  β : ℚ
  H : Matrix κ κ ℚ
  p : ι → κ → ℚ
  q : κ → ℚ

structure Result (κ : Type*) where
  lower : ℚ
  upper : ℚ
  point : κ → ℚ

namespace Input
variable {ι κ : Type*} [Fintype κ] (P : Input ι κ)

/-- Real collinearity is sufficient. No rational parametrization is assumed. -/
def Collinear : Prop :=
  ∃ u : κ → ℝ, ∀ i ∈ P.I, ∃ x : ℝ, ∀ j, (P.p i j : ℝ) - P.q j = x * u j

noncomputable def metric := P.H.map (fun x => (x : ℝ))

noncomputable def lift (x : κ → ℚ) : κ → ℝ := fun j => x j

noncomputable def objective (z : κ → ℝ) : ℝ :=
  let k (c : κ → ℚ) :=
    let v := z - lift c
    profile P.a P.b (Real.sqrt (v ⬝ᵥ (P.metric *ᵥ v)))
  (∑ i ∈ P.I, (P.α i : ℝ)*k (P.p i)) - (P.β : ℝ)*k P.q

variable [LinearOrder ι] [LinearOrder κ]

def distinct := P.I.filter fun i => P.p i ≠ P.q

/-- The all-ones direction is nonzero in every positive dimension. -/
def direction : κ → ℚ :=
  if h : P.distinct.Nonempty then P.p (P.distinct.min' h) - P.q else 1

def support := Finset.univ.filter fun j => P.direction j ≠ 0

def coordinate (i : ι) : ℚ :=
  if h : P.support.Nonempty then
    let k := P.support.min' h
    (P.p i k - P.q k) / P.direction k
  else 0

def data : Data ι :=
  ⟨P.I, P.a, P.b, P.α, P.coordinate, P.β, P.direction ⬝ᵥ (P.H *ᵥ P.direction)⟩

def solve (ε : ℚ) : Result κ :=
  let T := P.data.solve ε
  ⟨T.L, T.U (ε/4), P.q + T.point • P.direction⟩

variable {P}

omit [LinearOrder κ] in
private theorem cross (h : P.Collinear) (i) (hi : i ∈ P.I) (j k : κ) :
    (P.p i j - P.q j)*P.direction k = (P.p i k - P.q k)*P.direction j := by
  unfold direction
  split
  next hd =>
    have hs := (Finset.mem_filter.mp (Finset.min'_mem _ hd)).1
    obtain ⟨u, hu⟩ := h
    obtain ⟨x, hx⟩ := hu i hi
    obtain ⟨y, hy⟩ := hu _ hs
    apply Rat.cast_injective (α := ℝ)
    simp only [Pi.sub_apply, Rat.cast_mul, Rat.cast_sub, hx, hy]
    ring
  next hd =>
    have he : P.p i = P.q := by
      by_contra hn
      exact hd ⟨i, Finset.mem_filter.mpr ⟨hi, hn⟩⟩
    simp [he]

variable [Nonempty κ]

omit [LinearOrder κ] in
theorem direction_ne (P : Input ι κ) : P.direction ≠ 0 := by
  unfold direction
  split
  next hd => exact sub_ne_zero.mpr (Finset.mem_filter.mp (Finset.min'_mem _ hd)).2
  next => exact one_ne_zero

theorem recover (h : P.Collinear) (i) (hi : i ∈ P.I) :
    P.p i = P.q + P.coordinate i • P.direction := by
  have hs : P.support.Nonempty := by
    by_contra hn
    apply P.direction_ne
    ext j
    by_contra hj
    exact hn ⟨j, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩
  let k := P.support.min' hs
  have hk : P.direction k ≠ 0 := (Finset.mem_filter.mp (Finset.min'_mem _ hs)).2
  ext j
  rw [coordinate, dite_eq_left hs, Pi.add_apply, Pi.smul_apply, smul_eq_mul, ← sub_eq_iff_eq_add',
    div_mul_eq_mul_div, eq_div_iff hk]
  exact cross h i hi j k

/-- A terminating computation from the original rational inputs gives
a narrow interval for the full-space supremum and a rational point
within the requested tolerance, even if the supremum is unattained. -/
theorem certified (hc : P.Collinear) (hH : P.metric.PosDef)
    (hp : Parameters P.a P.b) (hconv : 3*P.b ≤ P.a^2)
    (hα : ∀ i ∈ P.I, 0 ≤ P.α i) (hβ : 0 ≤ P.β) {ε : ℚ} (he : 0 < ε) :
    let R := P.solve ε
    let S := sSup (range P.objective)
    (R.lower : ℝ) ≤ S ∧ S ≤ R.upper ∧ R.upper - R.lower < ε ∧
      S - ε < P.objective (lift R.point) ∧
      ∃ t : ℚ, R.point = P.q + t • P.direction := by
  let G := P.metric.toNormedAddCommGroup hH
  let _ : Norm (κ → ℝ) := G.toNorm
  let _ := P.metric.toInnerProductSpace hH.posSemidef
  have hnorm (v : κ → ℝ) : ‖v‖ = Real.sqrt (v ⬝ᵥ (P.metric *ᵥ v)) := by
    change Real.sqrt ((P.metric *ᵥ v) ⬝ᵥ star v) = _
    rw [star_trivial, dotProduct_comm]
  have hw : 0 < ‖lift P.direction‖ := by
    apply (@norm_pos_iff _ G.toNormedAddGroup _).mpr
    intro h
    apply P.direction_ne
    ext j
    exact_mod_cast (show (P.direction j : ℝ) = 0 from congrFun h j)
  have hD : ‖lift P.direction‖^2 = (P.data.d₂ : ℝ) := by
    rw [hnorm, Real.sq_sqrt]
    · simp [data, lift, metric, dotProduct, mulVec]
    · simpa using hH.posSemidef.dotProduct_mulVec_nonneg (lift P.direction)
  have hd : 0 < P.data.d₂ := by
    exact_mod_cast (show 0 < (P.data.d₂ : ℝ) by rw [← hD]; positivity)
  have h : P.data.Valid := ⟨hp, hd, hα, hβ⟩
  have lift_line (x : ℚ) : lift (P.q + x • P.direction) =
      lift P.q + (x : ℝ) • lift P.direction := by
    ext j
    simp [lift]
  have hf : P.objective = total P.I (fun i => P.α i) (fun i => P.coordinate i) P.β
      (lift P.q) (lift P.direction) (profile P.a P.b) := by
    ext z
    unfold objective total
    dsimp only
    rw [hnorm]
    congr 1
    refine Finset.sum_congr rfl ?_
    intro i hi
    rw [recover hc i hi, lift_line, hnorm]
  have hr := Data.axis_bracket h hconv (lift P.q) (lift P.direction) hw hD he
  dsimp only [solve]
  rw [hf, lift_line]
  exact ⟨hr.1, hr.2.1, hr.2.2.1, hr.2.2.2, (P.data.solve ε).point, rfl⟩

end Input
end Minlp.ContrastAlgorithm
