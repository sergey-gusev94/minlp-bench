module

public import Mathlib.Analysis.Calculus.LocalExtr.Basic
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.Add
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.Normed.Module.FiniteDimension
public import Mathlib.Data.Set.Card
public import Mathlib.Tactic.Linarith

@[expose] public section

/-!
# Quadratic minimization on a box

See `report/topics/composite-envelopes/method.tex`. Among all minimizers
we choose one maximizing the sum of squares. This excludes any nonzero
null direction on its face, even when the box has zero-width coordinates.
-/

noncomputable section
open Set Filter
open scoped Topology

namespace Minlp.QuadraticBox

variable {ι : Type*} [Fintype ι]

/-- A real quadratic with symmetric Hessian, in coordinates indexed by `ι`. -/
structure Model (ι : Type*) [Fintype ι] where
  c : ℝ
  g : (ι → ℝ) →L[ℝ] ℝ
  H : (ι → ℝ) →L[ℝ] (ι → ℝ) →L[ℝ] ℝ
  symm : ∀ x y, H x y = H y x

def value (Q : Model ι) (x : ι → ℝ) : ℝ := Q.c + Q.g x + Q.H x x / 2

/-- Tangent vectors vanish on coordinates fixed at either bound. -/
def tangent (l u x d : ι → ℝ) : Prop :=
  ∀ i, x i = l i ∨ x i = u i → d i = 0

/-- Stationarity and trivial kernel on the free coordinates of the face.
For a vertex both conditions hold automatically. -/
def candidates (Q : Model ι) (l u : ι → ℝ) : Set (ι → ℝ) :=
  {x | x ∈ Icc l u ∧ (∀ d, tangent l u x d → Q.g d + Q.H x d = 0) ∧
    (∀ d, tangent l u x d → (∀ e, tangent l u x e → Q.H d e = 0) → d = 0)}

private theorem along (Q : Model ι) (x d : ι → ℝ) (t : ℝ) :
    value Q (x + t • d) =
      value Q x + t * (Q.g d + Q.H x d) + t^2 * Q.H d d / 2 := by
  simp only [value, map_add, map_smul, add_apply, smul_apply, smul_eq_mul, Q.symm d x]
  ring

variable {l u x d : ι → ℝ}

private theorem nearby (hx : x ∈ Icc l u) (hd : tangent l u x d) :
    ∀ᶠ t : ℝ in 𝓝 0, x + t • d ∈ Icc l u := by
  suffices h : ∀ᶠ t : ℝ in 𝓝 0, ∀ i, x i + t*d i ∈ Icc (l i) (u i) from
    h.mono fun _ h => ⟨fun i => (h i).1, fun i => (h i).2⟩
  apply eventually_all.mpr
  intro i
  by_cases hi : x i = l i ∨ x i = u i
  · exact Eventually.of_forall fun _ => by simpa [hd i hi] using
      (show x i ∈ Icc (l i) (u i) from ⟨hx.1 i, hx.2 i⟩)
  · have hlo := lt_of_le_of_ne (hx.1 i) (fun he => hi (.inl he.symm))
    have hhi := lt_of_le_of_ne (hx.2 i) (fun he => hi (.inr he))
    have ht : Tendsto (fun t : ℝ => x i + t*d i) (𝓝 0) (𝓝 (x i)) := by
      simpa using! ((continuous_const.add (continuous_id.mul continuous_const) :
        Continuous (fun t : ℝ => x i + t*d i)).tendsto 0)
    exact ht.eventually (Icc_mem_nhds hlo hhi)

private theorem stationary (Q : Model ι) (hx : x ∈ Icc l u)
    (h : IsMinOn (value Q) (Icc l u) x) (hd : tangent l u x d) :
    Q.g d + Q.H x d = 0 := by
  let g := Q.g d + Q.H x d
  let f := fun t : ℝ => value Q x + t*g + t^2 * Q.H d d / 2
  have hm : IsLocalMin f 0 := by
    change ∀ᶠ t in 𝓝 (0 : ℝ), f 0 ≤ f t
    filter_upwards [nearby hx hd] with t ht
    simpa [along, f, g] using isMinOn_iff.mp h _ ht
  have hf : HasDerivAt f g 0 := by
    convert! (((hasDerivAt_id' (0 : ℝ)).mul_const g).const_add (value Q x)).add
      ((((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const (Q.H d d)).div_const 2) using 1
    norm_num
  exact hm.hasDerivAt_eq_zero hf

private def energy (x : ι → ℝ) : ℝ := ∑ i, x i ^ 2

private theorem parallel (x d : ι → ℝ) (t : ℝ) :
    energy (x + t • d) + energy (x + (-t) • d) =
      2 * energy x + 2 * t^2 * energy d := by
  simp only [energy, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

private theorem no_flat (Q : Model ι) (hx : x ∈ Icc l u)
    (h : IsMinOn (value Q) (Icc l u) x)
    (hmax : ∀ y ∈ Icc l u, value Q y = value Q x → energy y ≤ energy x)
    (hd : tangent l u x d) (hz : Q.H d d = 0) : d = 0 := by
  have hdir := stationary Q hx h hd
  have hperturb (t : ℝ) (ht : x + t • d ∈ Icc l u) : energy (x + t • d) ≤ energy x :=
    hmax _ ht (by simp [along, hdir, hz])
  have hneg : Tendsto (fun t : ℝ => -t) (𝓝 0) (𝓝 0) := by
    simpa using (continuous_neg.tendsto (0 : ℝ))
  have hp : ∀ᶠ t : ℝ in 𝓝[>] (0 : ℝ), x + t • d ∈ Icc l u ∧ x + (-t) • d ∈ Icc l u :=
    ((nearby hx hd).and (hneg.eventually (nearby hx hd))).filter_mono nhdsWithin_le_nhds
  obtain ⟨t, ⟨h₁,h₂⟩,ht⟩ := (hp.and (self_mem_nhdsWithin (s := Ioi (0 : ℝ)))).exists
  change 0 < t at ht
  by_contra hne
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
  have he : 0 < energy d := Finset.sum_pos' (fun _ _ => sq_nonneg _)
    ⟨i, Finset.mem_univ i, sq_pos_of_ne_zero hi⟩
  have hpos : 0 < 2 * t^2 * energy d := by positivity
  linarith only [hpos, parallel x d t, hperturb _ h₁, hperturb _ h₂]

/-- A global minimum is attained at a stationary point of a face with
nonsingular free Hessian. This includes vertices and point boxes. -/
theorem exists_minimizing_candidate (Q : Model ι) (hl : l ≤ u) :
    ∃ x ∈ candidates Q l u, IsMinOn (value Q) (Icc l u) x := by
  have hc : Continuous (value Q) := by unfold value; fun_prop
  obtain ⟨x, hx, h⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.mpr hl) hc.continuousOn
  have hs := (isCompact_Icc (a := l) (b := u)).inter_right (isClosed_eq hc
    (continuous_const (y := value Q x)))
  have he : Continuous (energy (ι := ι)) := by unfold energy; fun_prop
  obtain ⟨y, ⟨hy, hxy⟩, hbest⟩ :=
    hs.exists_isMaxOn ⟨x, hx, rfl⟩ he.continuousOn
  change value Q y = value Q x at hxy
  have hmin : IsMinOn (value Q) (Icc l u) y := isMinOn_iff.mpr
    fun _ hz => hxy.le.trans (isMinOn_iff.mp h _ hz)
  refine ⟨y, ⟨hy, fun d hd => stationary Q hy hmin hd, ?_⟩, hmin⟩
  intro d hd hk
  exact no_flat Q hy hmin (fun z hz heq =>
    isMaxOn_iff.mp hbest z ⟨hz, heq.trans hxy⟩) hd (hk d hd)

private def face (l u x : ι → ℝ) (i : ι) : Fin 3 :=
  if x i = l i then 0 else if x i = u i then 1 else 2

private theorem face_inj (Q : Model ι) (l u : ι → ℝ) :
    InjOn (face l u) (candidates Q l u) := by
  intro x hx y hy h
  have agree (i : ι) : (x i = l i ∨ x i = u i ∨ y i = l i ∨ y i = u i) → x i = y i := by
    have e := congrFun h i
    unfold face at e
    split_ifs at e <;> simp_all only [Fin.reduceEq] <;> grind
  have hd : tangent l u x (x - y) := by
    intro i hi
    exact sub_eq_zero.mpr (agree i (by tauto))
  apply sub_eq_zero.mp
  apply hx.2.2 _ hd
  intro e he
  have he' : tangent l u y e := by
    intro i hi
    apply he
    rw [agree i (by tauto)]
    exact hi
  rw [map_sub, sub_apply]
  linarith only [hx.2.1 e he, hy.2.1 e he']

/-- Each coordinate is fixed at the lower or upper endpoint, or free.
Each such description has at most one candidate. -/
theorem candidate_count (Q : Model ι) (l u : ι → ℝ) :
    (candidates Q l u).Finite ∧ (candidates Q l u).ncard ≤ 3 ^ Fintype.card ι := by
  classical
  have hi := face_inj Q l u
  have hm : MapsTo (face l u) (candidates Q l u) univ := mapsTo_univ _ _
  exact ⟨Set.Finite.of_injOn hm hi finite_univ, by
    simpa [Nat.card_eq_fintype_card, Fintype.card_fun] using
      Set.ncard_le_ncard_of_injOn _ hm hi⟩

/-- A lower bound verified only at the finite candidates suffices for the full box. -/
theorem lower_iff (Q : Model ι) (hl : l ≤ u) (v : ℝ) :
    (∀ x ∈ Icc l u, v ≤ value Q x) ↔ (∀ x ∈ candidates Q l u, v ≤ value Q x) := by
  refine ⟨fun h x hx => h x hx.1, fun h x hx => ?_⟩
  obtain ⟨y, hy, hmin⟩ := exists_minimizing_candidate Q hl
  exact (h y hy).trans (isMinOn_iff.mp hmin x hx)

section Error
variable [DecidableEq ι]

private theorem expand (g : (ι → ℝ) →L[ℝ] ℝ) (x : ι → ℝ) :
    g x = ∑ i, g (Pi.single i 1) * x i := by
  have eq : ∑ i, x i • (Pi.single i (1 : ℝ) : ι → ℝ) = x := by
    simp only [← Pi.single_smul', smul_eq_mul, mul_one, Finset.univ_sum_single]
  exact (congrArg g eq.symm).trans (by simp [map_sum, mul_comm])

private theorem linear_error (g f : (ι → ℝ) →L[ℝ] ℝ) {E ρ : ι → ℝ}
    (h : ∀ i, |g (Pi.single i 1) - f (Pi.single i 1)| ≤ E i) (hd : ∀ i, |d i| ≤ ρ i) :
    |g d - f d| ≤ ∑ i, E i * ρ i := by
  rw [expand g d, expand f d, ← Finset.sum_sub_distrib]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum ?_)
  intro i _
  rw [← sub_mul, abs_mul]
  exact mul_le_mul (h i) (hd i) (abs_nonneg _) ((abs_nonneg _).trans (h i))

/-- The matrix reserve counts both off-diagonal entries, with errors on the
Hessian itself and a factor of one half on the whole double sum. -/
theorem coefficient_error (Q P : Model ι) {E₀ : ℝ} {E ρ : ι → ℝ} {F : ι → ι → ℝ}
    (hc : |Q.c - P.c| ≤ E₀)
    (hg : ∀ i, |Q.g (Pi.single i 1) - P.g (Pi.single i 1)| ≤ E i)
    (hH : ∀ i j, |Q.H (Pi.single i 1) (Pi.single j 1) -
      P.H (Pi.single i 1) (Pi.single j 1)| ≤ F i j)
    (hd : ∀ i, |d i| ≤ ρ i) :
    |value Q d - value P d| ≤ E₀ + (∑ i, E i * ρ i) + (∑ i, ∑ j, F i j * ρ i * ρ j) / 2 := by
  have hh : |Q.H d d - P.H d d| ≤ ∑ i, ∑ j, F i j * ρ i * ρ j := by
    have hh' (i : ι) : |Q.H d (Pi.single i 1) - P.H d (Pi.single i 1)| ≤
        ∑ j, F i j * ρ j := by
      rw [Q.symm d, P.symm d]
      exact linear_error _ _ (hH i) hd
    apply (linear_error _ _ hh' hd).trans
    apply le_of_eq
    simp only [Finset.sum_mul]
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    ring
  unfold value
  rw [add_sub_add_comm, add_sub_add_comm Q.c, ← sub_div]
  apply (abs_add_le _ _).trans
  refine add_le_add ((abs_add_le _ _).trans (add_le_add hc (linear_error Q.g P.g hg hd))) ?_
  rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)]
  exact div_le_div_of_nonneg_right hh (by norm_num)

end Error
end Minlp.QuadraticBox
