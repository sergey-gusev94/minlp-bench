module

public import Minlp.LogSpaceAdapters
public import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

@[expose] public section

/-!
# Exact log coordinates and residuals of rewritten rows

Convexity of the retained constraints is only needed for the convexity
conclusion. An extra bound can make the hull of a single count table
strictly larger than the hull of the remaining choices. For rewritten
rows, propagate coefficient and auxiliary errors through the monomials
before applying the denominator bound.
-/

noncomputable section
namespace Minlp.LogSpace
open Real Finset FiniteLog

variable {I J K R : Type*}

/-- The logarithmic substitution preserves feasibility and cost even
when the retained variables belong to a nonconvex set. -/
theorem physical_bijection [Fintype I] [Fintype J]
    (rs : R → Row I J K) (Z : Set (J → ℝ)) (f : Cost I J K) :
    Set.BijOn toPhysical (lifted rs Z) (source rs Z) ∧
    ∀ p, f.original (toPhysical p) = f.transformed p := by
  have h := (continuous rs Set.univ convex_univ f).1
  refine ⟨⟨?_, ?_, ?_⟩, f.preserve⟩
  · intro p hp
    exact ⟨fun _ => exp_pos _, hp.1, fun r => ((rs r).exact p).mp (hp.2 r)⟩
  · intro p hp q hq
    exact h.injOn ⟨Set.mem_univ _, hp.2⟩ ⟨Set.mem_univ _, hq.2⟩
  · intro p hp
    obtain ⟨q, hq, rfl⟩ := h.surjOn ⟨hp.1, Set.mem_univ _, hp.2.2⟩
    exact ⟨q, ⟨hp.2.1, hq.2⟩, rfl⟩

/-- Any two distinct points on the graph of the exponential have
a midpoint strictly above the graph. -/
theorem two_sided_gap {u v : ℝ} (hne : u ≠ v) :
    exp ((u+v)/2) < (exp u + exp v)/2 := by
  have h := strictConvexOn_exp.2 (Set.mem_univ u) (Set.mem_univ v) hne
    (show 0 < (1:ℝ)/2 by norm_num) (show 0 < (1:ℝ)/2 by norm_num) (by norm_num)
  simp only [smul_eq_mul] at h
  rw [show (u+v)/2 = 1/2*u + 1/2*v by ring]
  linarith only [h]

/-- Binary selectors summing to one are precisely the unit choices
used to state the exact count graph. -/
theorem binary_choices [Fintype K] (w : K → ℝ) :
    ((∀ i, Bit (w i)) ∧ ∑ i, w i = 1) ↔ ∃ i, w = choice i := by
  classical
  constructor
  · rintro ⟨hb,hs⟩
    obtain ⟨i, _, hi⟩ := exists_ne_zero_of_sum_ne_zero (hs.trans_ne one_ne_zero)
    have he := (hb i).resolve_left hi
    have hn (j : K) : 0 ≤ w j := by rcases hb j with h|h <;> simp [h]
    have hz : ∑ j ∈ univ.erase i, w j = 0 := by
      rw [sum_erase_eq_sub (mem_univ i), hs, he, sub_self]
    refine ⟨i, funext fun j => ?_⟩
    by_cases hj : j = i
    · simp [hj, choice, he]
    have hj' := (sum_eq_zero_iff_of_nonneg (fun j _ => hn j)).mp hz j
      (mem_erase.mpr ⟨hj,mem_univ _⟩)
    simp [choice, hj', Ne.symm hj]
  · rintro ⟨i,rfl⟩
    refine ⟨fun j => ?_, (choice_weights i).2⟩
    unfold choice Bit
    split <;> simp

/-- For any two distinct counts, an upper bound at their mean
retains the midpoint of the segment but only one graph vertex. -/
theorem count_cut_gap {a b : ℝ} (hab : a < b) :
    let G := {(a, log a), (b, log b)}
    let B := {p : ℝ × ℝ | p.1 ≤ (a + b) / 2}
    ∃ p ∈ convexHull ℝ G ∩ B, p ∉ convexHull ℝ (G ∩ B) := by
  intro G B
  have hcut : G ∩ B = {(a, log a)} := by
    ext p
    simp only [G, B, Set.mem_inter_iff, Set.mem_insert_iff, Set.mem_singleton_iff,
      Set.mem_ofPred_eq]
    constructor
    · rintro ⟨h|rfl, hp⟩
      · exact h
      · change b ≤ (a + b) / 2 at hp
        linarith
    · rintro rfl
      exact ⟨.inl rfl, by change a ≤ (a + b) / 2; linarith⟩
  have hmid := convex_convexHull ℝ G
    (subset_convexHull ℝ G (show (a, log a) ∈ G by simp [G]))
    (subset_convexHull ℝ G (show (b, log b) ∈ G by simp [G]))
    (show 0 ≤ (1:ℝ)/2 by norm_num) (show 0 ≤ (1:ℝ)/2 by norm_num)
    (by norm_num)
  refine ⟨_, ⟨hmid, ?_⟩, ?_⟩
  · change 1/2*a + 1/2*b ≤ (a+b)/2
    linarith
  · rw [hcut, convexHull_singleton, Set.mem_singleton_iff]
    intro he
    have he' : 1/2*a + 1/2*b = a := congrArg Prod.fst he
    linarith

/-- In an affine implication the sign of the lower numerator determines
which relative error factor belongs in the denominator. -/
theorem implication_bound {x y L a b A β : ℝ}
    (ha : 0 ≤ a) (hb : 0 < b) (hl : L ≤ x) (hn : 0 ≤ β) (hu : β < 1)
    (h : a*x - b*y ≤ A + β*(a*x + b*|y|)) :
    let N := (1-β)*a*L-A
    N / ((if 0 ≤ N then 1+β else 1-β)*b) ≤ y := by
  intro N
  have hN : N ≤ b*y + β*b*|y| := by
    unfold N
    linarith only [h, mul_le_mul_of_nonneg_left hl (mul_nonneg (sub_nonneg.mpr hu.le) ha)]
  rcases le_total 0 y with hy|hy
  · rw [abs_of_nonneg hy] at hN
    split
    · exact (div_le_iff₀ (mul_pos (by linarith) hb)).mpr (by linarith only [hN])
    · exact (div_nonpos_of_nonpos_of_nonneg (by linarith)
        (mul_nonneg (sub_nonneg.mpr hu.le) hb.le)).trans hy
  rw [abs_of_nonpos hy] at hN
  have hN' : N ≤ y*((1-β)*b) := by linarith only [hN]
  have hp := mul_pos (sub_pos.mpr hu) hb
  split
  · have hzero : N ≤ 0 := hN'.trans (mul_nonpos_of_nonpos_of_nonneg hy hp.le)
    have hy' : 0 ≤ y := nonneg_of_mul_nonneg_left (by linarith only [hN', ‹0 ≤ N›]) hp
    exact (div_nonpos_of_nonpos_of_nonneg hzero (by positivity)).trans hy'
  · exact (div_le_iff₀ hp).mpr hN'

/-- A term with coefficient ratio c and log changes z - z₀ on auxiliary
columns differs from the matched term by this multiplicative factor. -/
def perturbed [Fintype I] (a z z₀ : I → ℝ) (c s p : ℝ) :=
  s * (c * exp (value a z - value a z₀) * p)

theorem perturbation_bounds [Fintype I] {a z z₀ e : I → ℝ}
    {c s p δ L : ℝ} (hs : 0 ≤ s) (hp : 0 ≤ p)
    (hc : |c-1| ≤ δ) (hd : δ < 1)
    (hz : ∀ i, |z i - z₀ i| ≤ e i) (hL : ∑ i, |a i| * e i ≤ L) :
    s * ((1-δ)*exp (-L)*p) ≤ perturbed a z z₀ c s p ∧
    perturbed a z z₀ c s p ≤ s * ((1+δ)*exp L*p) := by
  have he := abs_le.mp ((value_error a hz).trans hL)
  obtain ⟨cl,cu⟩ := abs_le.mp hc
  have hc' : 1 - δ ≤ c := by linarith only [cl]
  have hc₀ := (sub_nonneg.mpr hd.le).trans hc'
  exact ⟨mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
    (mul_le_mul hc' (exp_le_exp.mpr he.1) (exp_pos _).le hc₀) hp) hs,
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
    (mul_le_mul (by linarith only [cu]) (exp_le_exp.mpr he.2) (exp_pos _).le
      (by linarith only [cu, hc₀])) hp) hs⟩

/-- From per-column log errors and per-term relative coefficient errors,
derive the log slack of the original row checked through a factorable lift. -/
theorem factorable_slack [Fintype I] [Fintype K]
    {a : K → I → ℝ} {d z z₀ e : I → ℝ} {c p : K → ℝ}
    {m c₀ s s₀ β b δ L₁ L₂ P₀ m₀ : ℝ}
    (hz : ∀ i, |z i - z₀ i| ≤ e i)
    (hL : ∀ k, ∑ i, |a k i| * e i ≤ L₁) (hD : ∑ i, |d i| * e i ≤ L₂)
    (hc : ∀ k, |c k - 1| ≤ δ) (hc₀ : |c₀-1| ≤ δ) (hd : δ < 1)
    (hp : ∀ k, 0 ≤ p k) (hP : 0 < ∑ k, p k) (hm : 0 ≤ m)
    (hs : 0 < s₀) (hs' : s₀ ≤ s) (hb : 0 ≤ b) (hβ : 0 ≤ β) (hβ' : β < 1)
    (hP₀ : P₀ ≤ ∑ k, p k) (hm₀ : m₀ ≤ m)
    (ha : (1-β)*(∑ k, perturbed (a k) z z₀ (c k) s (p k)) ≤
      (1+β)*perturbed d z z₀ c₀ s m + b) :
    let l := (1-β)*(1-δ)*exp (-L₁)
    let h := (1+β)*(1+δ)*exp L₂
    let A := b/s₀
    let D := max m₀ ((l*P₀-A)/h)
    0 < D → D ≤ m ∧ log ((∑ k, p k)/m) ≤ log ((h+A/D)/l) := by
  intro l h A D hpos
  have hs₀ := (hs.trans_le hs').le
  have hnum : s*((1-δ)*exp (-L₁)*(∑ k, p k)) ≤
      ∑ k, perturbed (a k) z z₀ (c k) s (p k) := by
    rw [mul_sum, mul_sum]
    exact sum_le_sum fun k _ => (perturbation_bounds hs₀ (hp k) (hc k) hd hz (hL k)).1
  have hden := (perturbation_bounds hs₀ hm hc₀ hd hz hD).2
  have hn : 0 ≤ δ := (abs_nonneg _).trans hc₀
  have hl : 0 < l := mul_pos (mul_pos (sub_pos.mpr hβ') (sub_pos.mpr hd)) (exp_pos _)
  have hh : 0 < h := by unfold h; positivity
  exact denominator hl hh (div_nonneg hb hs.le) hP hP₀ hm₀
    (rewritten hs hs' hb hβ hβ' hnum hden ha) hpos


section Derivatives

variable [Fintype I] [DecidableEq I] {x : I → ℝ}

/-- Differentiate in one physical coordinate with any real exponent. -/
theorem Atom.partial_derivative (m : Atom I) (hx : ∀ i, 0 < x i) (j : I) :
    HasDerivAt (fun t => m.eval (Function.update x j t))
      (m.power j * m.eval x / x j) (x j) := by
  let c := m.c * ∏ i ∈ univ.erase j, x i ^ m.power i
  have he (t : ℝ) : m.eval (Function.update x j t) = c * t ^ m.power j := by
    unfold eval c
    rw [← prod_erase_mul _ _ (mem_univ j), Function.update_self, ← mul_assoc]
    congr 2
    exact prod_congr rfl fun i hi => by rw [Function.update_of_ne (mem_erase.mp hi).1]
  have h := (Real.hasDerivAt_rpow_const (x := x j) (p := m.power j)
    (Or.inl (hx j).ne')).const_mul c
  have hx' : c * x j ^ m.power j = m.eval x := by simpa using (he (x j)).symm
  rw [Real.rpow_sub_one (hx j).ne', show c * (m.power j * (x j ^ m.power j / x j)) =
    m.power j * m.eval x / x j by rw [← hx']; ring] at h
  simp_rw [he]
  exact h

/-- The row derivative times its coordinate is a signed sum of the term
values weighted by the corresponding exponents. -/
theorem scaled_partial (S : Finset K) (m : K → Atom I) (d : Atom I)
    (hx : ∀ i, 0 < x i) (j : I) :
    deriv (fun t => (∑ k ∈ S, (m k).eval (Function.update x j t)) -
      d.eval (Function.update x j t)) (x j) * x j =
      (∑ k ∈ S, (m k).power j * (m k).eval x) - d.power j * d.eval x := by
  have h := (HasDerivAt.fun_sum (u := S) (fun k _ => (m k).partial_derivative hx j)).sub
    (d.partial_derivative hx j)
  refine (congrArg (fun y => y * x j) h.deriv).trans ?_
  rw [sub_mul, sum_mul]
  simp only [div_mul_cancel₀ _ (hx j).ne']

omit [DecidableEq I] in
private theorem atom_nonneg (hx : ∀ i, 0 < x i) (a : Atom I) : 0 ≤ a.eval x :=
  mul_nonneg a.pos.le (prod_nonneg fun i _ => Real.rpow_nonneg (hx i).le _)

private theorem magnitude (S : Finset K) (m : K → Atom I) (d : Atom I)
    (hx : ∀ i, 0 < x i) (j : I) :
    |deriv (fun t => (∑ k ∈ S, (m k).eval (Function.update x j t)) -
      d.eval (Function.update x j t)) (x j) * x j| ≤
      (∑ k ∈ S, |(m k).power j| * (m k).eval x) + |d.power j| * d.eval x := by
  rw [scaled_partial S m d hx]
  apply (abs_sub _ _).trans
  simp only [abs_mul, abs_of_nonneg (atom_nonneg hx d)]
  refine add_le_add_left ((abs_sum_le_sum_abs _ _).trans ?_) _
  exact sum_le_sum fun k _ => by rw [abs_mul, abs_of_nonneg (atom_nonneg hx (m k))]

/-- Maximum-column scale for the verifier. -/
theorem jacobian_column (S : Finset K) (m : K → Atom I) (d : Atom I)
    (hx : ∀ i, 0 < x i) (j : I) {α : ℝ}
    (hm : ∀ k ∈ S, |(m k).power j| ≤ α) (hd : |d.power j| ≤ α) :
    |deriv (fun t => (∑ k ∈ S, (m k).eval (Function.update x j t)) -
      d.eval (Function.update x j t)) (x j) * x j| ≤
      α * ((∑ k ∈ S, (m k).eval x) + d.eval x) := by
  rw [mul_add, mul_sum]
  exact (magnitude S m d hx j).trans
    (add_le_add (sum_le_sum fun k hk => mul_le_mul_of_nonneg_right (hm k hk) (atom_nonneg hx (m k)))
      (mul_le_mul_of_nonneg_right hd (atom_nonneg hx d)))

/-- Total scale for a rewritten row using the largest sum of absolute
exponents of any one term. -/
theorem jacobian_total (S : Finset K) (m : K → Atom I) (d : Atom I)
    (hx : ∀ i, 0 < x i) {E : ℝ}
    (hm : ∀ k ∈ S, ∑ j, |(m k).power j| ≤ E) (hd : ∑ j, |d.power j| ≤ E) :
    (∑ j, |deriv (fun t => (∑ k ∈ S, (m k).eval (Function.update x j t)) -
      d.eval (Function.update x j t)) (x j) * x j|) ≤
      E * ((∑ k ∈ S, (m k).eval x) + d.eval x) := by
  apply (sum_le_sum fun j _ => magnitude S m d hx j).trans
  rw [sum_add_distrib, sum_comm, mul_add, mul_sum]
  simp_rw [← sum_mul]
  exact add_le_add (sum_le_sum fun k hk => mul_le_mul_of_nonneg_right (hm k hk) (atom_nonneg hx (m k)))
    (mul_le_mul_of_nonneg_right hd (atom_nonneg hx d))

end Derivatives
end Minlp.LogSpace
