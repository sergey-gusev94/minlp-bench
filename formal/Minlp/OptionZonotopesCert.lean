module

public import Minlp.FiniteLog
public import Mathlib.Analysis.Convex.Function
public import Mathlib.Analysis.Normed.Group.Constructions
public import Mathlib.Analysis.Normed.Group.Real

@[expose] public section

/-!
# Admission and certification of option hull rows

See `report/topics/option-zonotopes/method.tex`. The admission argument uses
only convexity of the comparison set, compactness of the slices and a
supporting point for each pure alternative. The numerical argument applies to
the stored normal. It uses the allowances of the actual premise checks.
-/

noncomputable section
namespace Minlp.OptionZonotopes.Cert
open Finset Set
open Minlp.FiniteLog
open scoped Classical

variable {K : Type*} [Fintype K]

section Admission

private theorem fraction {z b : ℝ} (hz : z ∈ Icc (0 : ℝ) b) :
    ∃ a ∈ Icc (0 : ℝ) 1, z = a * b := by
  rcases (hz.1.trans hz.2).eq_or_lt with he|hb
  · exact ⟨0, ⟨le_rfl, zero_le_one⟩, by linarith [hz.1, hz.2]⟩
  exact ⟨z/b, ⟨div_nonneg hz.1 hb.le, (div_le_one hb).mpr hz.2⟩, (div_mul_cancel₀ _ hb.ne').symm⟩

/-- Exact projection of the mixture on a single coordinate and all
selectors. Interpolate the two endpoint mixtures with a common fraction. -/
theorem one_variable_hull {l u y : K → ℝ} (hlu : ∀ i, l i ≤ u i)
    (hy : ∀ i, 0 ≤ y i) (x : ℝ) :
    (∃ p : K → ℝ, (∀ i, p i ∈ Icc (l i) (u i)) ∧ value p y = x) ↔
    x ∈ Icc (value l y) (value u y) := by
  constructor
  · rintro ⟨p, hp, rfl⟩
    exact ⟨sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hp i).1 (hy i),
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hp i).2 (hy i)⟩
  · intro hx
    obtain ⟨a, ha, he⟩ := fraction (b := value u y - value l y) (z := x - value l y)
      ⟨sub_nonneg.mpr hx.1, sub_le_sub hx.2 le_rfl⟩
    refine ⟨fun i => l i + a * (u i - l i), fun i => ?_, ?_⟩
    · have h := sub_nonneg.mpr (hlu i)
      exact ⟨le_add_of_nonneg_right (mul_nonneg ha.1 h), by
        linarith only [mul_le_of_le_one_left h ha.2]⟩
    · have hv : value (fun i => l i + a * (u i - l i)) y =
          value l y + a * (value u y - value l y) := by
        simp only [value, add_mul, sub_mul, mul_assoc, sum_add_distrib,
          ← sum_sub_distrib, mul_sum]
      rw [hv, ← he]
      ring

/-- All-selector interval bounds imply the weaker bounds using just one
selector and the extreme endpoints of the other alternatives. -/
theorem single_selector {l u y : K → ℝ} (hy : Weights y) {x : ℝ}
    (hx : x ∈ Icc (value l y) (value u y)) (k : K) {L U : ℝ}
    (hl : ∀ i, i ≠ k → L ≤ l i) (hu : ∀ i, i ≠ k → u i ≤ U) :
    x ∈ Icc (L + (l k - L) * y k) (U + (u k - U) * y k) := by
  have h (a : ℝ) (v : K → ℝ) :
      a + (v k - a) * y k = ∑ i, (if i = k then v i else a) * y i := by
    calc
      _ = a * (∑ i, y i) + (∑ i, if i = k then (v i - a) * y i else 0) := by
        rw [hy.2, mul_one, Fintype.sum_ite_eq']
      _ = _ := by
        rw [mul_sum, ← sum_add_distrib]
        refine sum_congr rfl fun i _ => ?_
        split <;> ring
  rw [h L l, h U u]
  refine ⟨le_trans ?_ hx.1, hx.2.trans ?_⟩
  · apply sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_right _ (hy.1 i)
    split
    · exact le_rfl
    · next hi => exact hl i hi
  · apply sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_right _ (hy.1 i)
    split
    · exact le_rfl
    · next hi => exact hu i hi

/-- Uniform point of the selector simplex. -/
def centre (K : Type*) [Fintype K] : K → ℝ := fun _ => 1 / Fintype.card K

private theorem weights_convex : Convex ℝ {y : K → ℝ | Weights y} := by
  intro p hp q hq a b ha hb hab
  change Weights p at hp
  change Weights q at hq
  refine ⟨fun i => add_nonneg (mul_nonneg ha (hp.1 i)) (mul_nonneg hb (hq.1 i)), ?_⟩
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, sum_add_distrib, ← mul_sum,
    hp.2, hq.2, mul_one, hab]

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- The comparison set includes a point attaining each option support.
This holds for any valid system of single-coordinate and collected rows. -/
structure Comparison (K E : Type*) [Fintype K] [AddCommGroup E] [Module ℝ E] where
  region : Set ((K → ℝ) × E)
  convex : Convex ℝ region
  n : E →ₗ[ℝ] ℝ
  support : K → ℝ
  pure : ∀ i, ∃ x, (choice i, x) ∈ region ∧ n x = support i
  compact : ∀ y, Weights y → IsCompact (n '' {x | (y, x) ∈ region})

namespace Comparison
variable (P : Comparison K E) {y : K → ℝ}

def gap (y : K → ℝ) := sSup (P.n '' {x | (y, x) ∈ P.region}) - value P.support y

private theorem attainable (hy : Weights y) :
    value P.support y ∈ P.n '' {x | (y, x) ∈ P.region} := by
  choose p h using P.pure
  have hcomb := P.convex.sum_mem (fun i _ => hy.1 i) hy.2
    (z := fun i => (choice i, p i)) (fun i _ => (h i).1)
  have he : (∑ i, y i • (choice i, p i)).1 = y := by
    ext j
    simp [Prod.fst_sum, Finset.sum_apply, choice]
  refine ⟨(∑ i, y i • (choice i, p i)).2, ?_, ?_⟩
  · change (y, _) ∈ P.region
    generalize (∑ i, y i • (choice i, p i)) = c at hcomb he ⊢
    rw [← he]
    exact hcomb
  · rw [Prod.snd_sum, map_sum]
    apply sum_congr rfl
    intro i _
    change P.n (y i • p i) = _
    rw [map_smul, smul_eq_mul, (h i).2, mul_comm]

private theorem maximum (hy : Weights y) :
    IsGreatest (P.n '' {x | (y, x) ∈ P.region}) (P.gap y + value P.support y) := by
  rw [gap, sub_add_cancel]
  exact (P.compact y hy).isGreatest_sSup ⟨_, P.attainable hy⟩

theorem gap_nonneg (hy : Weights y) : 0 ≤ P.gap y := by
  have h := (P.maximum hy).2 (P.attainable hy)
  linarith

theorem gap_concave : ConcaveOn ℝ {z | Weights z} P.gap := by
  refine ⟨weights_convex, ?_⟩
  intro y hy z hz a b ha hb hab
  obtain ⟨x, hx, hxy⟩ := (P.maximum hy).1
  obtain ⟨w, hw, hwz⟩ := (P.maximum hz).1
  have hmem : (a • y + b • z, a • x + b • w) ∈ P.region :=
    P.convex (show (y,x) ∈ P.region from hx) (show (z,w) ∈ P.region from hw) ha hb hab
  have h := (P.maximum (weights_convex hy hz ha hb hab)).2 ⟨_, hmem, rfl⟩
  have hlin : value P.support (a • y + b • z) =
      a * value P.support y + b * value P.support z := by
    simp only [value, Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, sum_add_distrib, mul_sum]
    congr 1 <;> apply sum_congr rfl <;> intros <;> ring
  rw [map_add, map_smul, map_smul, hxy, hwz, hlin] at h
  simp only [smul_eq_mul] at h ⊢
  linarith

/-- Use the complementary selector weights (1 - yᵢ)/(K - 1) to put weight
exactly 1/K on y in a convex representation of the barycentre. -/
theorem barycentre (hK : 1 < Fintype.card K) (hy : Weights y) :
    P.gap y / Fintype.card K ≤ P.gap (centre K) := by
  let m : ℝ := Fintype.card K
  have hm : 1 < m := by unfold m; exact_mod_cast hK
  have hm0 : 0 < m := by linarith
  have hm1 : 0 < m - 1 := by linarith
  let z := fun i => (1 - y i) / (m - 1)
  have hz : Weights z := by
    refine ⟨fun i => div_nonneg (sub_nonneg.mpr ?_) hm1.le, ?_⟩
    · exact (single_le_sum (fun j _ => hy.1 j) (mem_univ i)).trans_eq hy.2
    · simp only [z, div_eq_mul_inv, ← sum_mul, sum_sub_distrib, hy.2, sum_const, card_univ, nsmul_eq_mul, mul_one]
      exact mul_inv_cancel₀ hm1.ne'
  have hmix : (1 / m) • y + ((m - 1) / m) • z = centre K := by
    ext i
    change (1 / m) * y i + ((m - 1) / m) * ((1 - y i) / (m - 1)) = 1 / m
    field_simp
    ring
  have h := P.gap_concave.2 hy hz (div_nonneg zero_le_one hm0.le)
    (div_nonneg hm1.le hm0.le) (by rw [← add_div]; field_simp; ring)
  rw [hmix, smul_eq_mul, smul_eq_mul] at h
  calc
    _ = (1 / m) * P.gap y := by change P.gap y / m = _; ring
    _ ≤ _ := (le_add_of_nonneg_right (mul_nonneg (div_nonneg hm1.le hm0.le)
      (P.gap_nonneg hz))).trans h

/-- Some point cuts strictly beyond the one-variable comparison if and
only if one does at the uniform selector. -/
theorem separates_iff (hK : 1 < Fintype.card K) :
    (∃ y x, Weights y ∧ (y, x) ∈ P.region ∧ value P.support y < P.n x) ↔
      ∃ x, (centre K, x) ∈ P.region ∧ value P.support (centre K) < P.n x := by
  have hm : (0 : ℝ) < Fintype.card K := by exact_mod_cast (Nat.lt_trans Nat.zero_lt_one hK)
  have hc : Weights (centre K) := by
    refine ⟨fun _ => div_nonneg zero_le_one hm.le, ?_⟩
    simp [centre, hm.ne']
  constructor
  · rintro ⟨y, x, hy, hx, hcut⟩
    have hg : 0 < P.gap y := by linarith [(P.maximum hy).2 ⟨x, hx, rfl⟩]
    have hg' := lt_of_lt_of_le (div_pos hg hm) (P.barycentre hK hy)
    obtain ⟨w, hw, hval⟩ := (P.maximum hc).1
    exact ⟨w, hw, by linarith⟩
  · rintro ⟨x, hx, hv⟩
    exact ⟨_, x, hc, hx, hv⟩

end Comparison
end Admission

section Certificate

variable {I R : Type*} [Fintype I] [Fintype R]
variable {ε τ : ℝ} {y t : K → ℝ}

/-- A rounded packing row selects a single option or the null option. A lower
side within tolerance excludes the null option. -/
theorem rounded_selectors {k : K → ℤ} (hk : ∀ i, 0 ≤ k i)
    (hround : ∀ i, |y i - (k i : ℝ)| ≤ ε)
    (hgroup : (∑ i, y i) ≤ 1 + τ) (htight : Fintype.card K * ε + τ < 1) :
    ((fun i => (k i : ℝ)) = 0 ∨ ∃ j, (fun i => (k i : ℝ)) = choice j) ∧
    (1 - τ ≤ ∑ i, y i → ∃ j, (fun i => (k i : ℝ)) = choice j) := by
  have hε : τ < (1 : ℝ) * (1 - ∑ _i : K, ε) := by
    simp only [sum_const, card_univ, nsmul_eq_mul]
    linarith
  obtain ⟨hu, hl⟩ := packing_margin (ρ' := τ) zero_lt_one hround
    (by rw [one_mul]; exact hgroup) hε
  refine ⟨?_, fun h => integer_choice hk (hl (by rwa [one_mul]) hε)⟩
  rcases hu.eq_or_lt with he|hlt
  · exact Or.inr (integer_choice hk he)
  have hz : ∑ i, k i = 0 := by
    have hnon := sum_nonneg (s := univ) (fun i _ => hk i)
    omega
  left
  ext i
  simp [(sum_eq_zero_iff_of_nonneg (fun j _ => hk j)).mp hz i (mem_univ _)]

/-- Displacement of a row with selector coefficients c. For all ones this
also bounds the movement of the symbolic null selector. -/
theorem displacement (c : K → ℝ) (ht : ∀ i, |y i - t i| ≤ ε) :
    |value c y - value c t| ≤ ε * ∑ i, |c i| := by
  rw [mul_comm, sum_mul]
  exact value_error c ht

omit [Fintype K] in
/-- The selector side of the numerical box includes slightly negative values. -/
theorem selector_box (ht : ∀ i, |y i - t i| ≤ ε) (hb : ∀ i, |t i| ≤ 1) :
    ∀ i, |y i| ≤ 1 + ε := by
  intro i
  rw [add_comm]
  calc
    _ = |y i - t i + t i| := by rw [sub_add_cancel]
    _ ≤ _ := (abs_add_le _ _).trans (add_le_add (ht i) (hb i))

variable {A : R → I → ℝ} {b α β : R → ℝ} {x n : I → ℝ}

/-- The right side b here is already specialized to the rounded option. -/
def Profile (A : R → I → ℝ) (b α β : R → ℝ) (x : I → ℝ) :=
  ∀ r, value (A r) x ≤ b r + α r + β r * ‖x‖

omit [Fintype R] in
/-- Move each collected row to the rounded option, charging all selector
coefficients before cancellation. η covers the side and constant errors. -/
theorem profile_of_accepted (C : R → K → ℝ) {η : R → ℝ}
    (ht : ∀ i, |y i - t i| ≤ ε)
    (hrow : ∀ r, value (A r) x + value (C r) y ≤ b r + η r + β r * ‖x‖)
    (hallow : ∀ r, η r + ε * ∑ i, |C r i| ≤ α r) :
    Profile A (fun r => b r - value (C r) t) α β x := by
  intro r
  linarith only [hrow r, hallow r, (abs_le.mp (displacement (C r) ht)).1]

/-- An exact multiplier identity is checked coefficient by coefficient. -/
def Represents (A : R → I → ℝ) (μ : R → ℝ) (n : I → ℝ) :=
  (∀ r, 0 ≤ μ r) ∧ ∀ i, (∑ r, μ r * A r i) = n i

private theorem combine {μ u : R → ℝ} (hm : Represents A μ n)
    (hx : ∀ r, value (A r) x ≤ u r) : value n x ≤ value μ u := by
  calc
    _ = ∑ r, μ r * value (A r) x := by
      simp only [value, ← hm.2, sum_mul, mul_sum, mul_assoc]
      rw [sum_comm]
    _ ≤ _ := sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (hx r) (hm.1 r)

/-- The box can come entirely from the rows, even when no finite variable
bounds were declared. B and q may majorize the exact maxima. -/
theorem box (hx : Profile A b α β x) {B q : ℝ} (hB : 0 ≤ B) (hq : q < 1)
    (hcert : ∀ i : I, ∀ s : ℝ, s = -1 ∨ s = 1 →
      ∃ μ, Represents A μ (fun j => s * choice i j) ∧
        value μ (fun r => b r + α r) ≤ B ∧ value μ β ≤ q) :
    ‖x‖ ≤ B / (1 - q) := by
  rw [le_div_iff₀ (sub_pos.mpr hq)]
  by_cases hi : Nonempty I
  case neg =>
    have hz : x = 0 := funext fun i => False.elim (hi ⟨i⟩)
    simpa [hz] using hB
  have bound (i : I) (s : ℝ) (hs : s = -1 ∨ s = 1) : s * x i ≤ B + q * ‖x‖ := by
    obtain ⟨μ, hm, hb, hβ⟩ := hcert i s hs
    calc
      _ = value (fun j => s * choice i j) x := by
        simp [value, choice, ite_mul]
      _ ≤ _ := (combine hm hx).trans (by
        have he : value μ (fun r => b r + α r + β r * ‖x‖) =
            value μ (fun r => b r + α r) + value μ β * ‖x‖ := by
          simp only [value, mul_add, sum_add_distrib, sum_mul, mul_assoc]
        rw [he]
        exact add_le_add hb (mul_le_mul_of_nonneg_right hβ (norm_nonneg _)))
  have hnorm : ‖x‖ ≤ B + q * ‖x‖ := by
    apply (pi_norm_le_iff_of_nonempty x).2
    intro i
    rw [Real.norm_eq_abs, abs_le]
    constructor <;> linarith [bound i (-1) (Or.inl rfl), bound i 1 (Or.inr rfl)]
  linarith

/-- A nonnegative representation of the stored normal bounds its support on
the enlarged option. h may include upward rounding. -/
theorem support_bound (hx : Profile A b α β x) (hβ : ∀ r, 0 ≤ β r)
    {B h : ℝ} (hbox : ‖x‖ ≤ B) {μ : R → ℝ} (hm : Represents A μ n)
    (hside : value μ (fun r => b r + α r + β r * B) ≤ h) : value n x ≤ h :=
  (combine hm fun r => (hx r).trans
    (add_le_add_right (mul_le_mul_of_nonneg_left hbox (hβ r)) _)).trans hside

/-- Use every explicit selector, even if one is slightly negative. -/
theorem explicit_row {h : K → ℝ} {j : K}
    (ht : ∀ i, |y i - choice j i| ≤ ε) (hs : value n x ≤ h j) :
    value n x ≤ value h y + ε * ∑ i, |h i| := by
  have he := (abs_le.mp (displacement h ht)).1
  rw [choice_value] at he
  linarith

/-- The symbolic null selector needs no additional stored column. Here h₀
and h are upper support bounds and d contains the stored differences. -/
theorem null_row {h d : K → ℝ} {h₀ : ℝ} (hε : 0 ≤ ε)
    (ht : ∀ i, |y i - t i| ≤ ε)
    (hs : (t = 0 ∧ value n x ≤ h₀) ∨ (∃ j, t = choice j ∧ value n x ≤ h j)) :
    value n x ≤ h₀ + value d y +
      (ε * ∑ i, |d i|) + (1 + ε) * ∑ i, |d i - (h i - h₀)| := by
  let c := fun i => h i - h₀
  have htrue : value n x ≤ h₀ + value c t := by
    rcases hs with ⟨rfl, hh⟩ | ⟨j, rfl, hh⟩
    · simpa [value] using hh
    · rw [choice_value]
      simpa [c] using hh
  have hb : ∀ i, |t i| ≤ 1 + ε := by
    intro i
    rcases hs with ⟨rfl, _⟩ | ⟨j, rfl, _⟩
    · simp only [Pi.zero_apply, abs_zero]
      linarith
    · unfold choice
      split <;> simp only [abs_zero, abs_one] <;> linarith
  have he := (stored_row (a := c) (A := d) hb zero_lt_one (Set.mem_Icc.mpr
    ⟨le_refl (value c t), le_refl _⟩)).1
  simp only [one_mul, ← sum_mul, c] at he
  rw [mul_comm (1 + ε)]
  linarith only [he, htrue, (abs_le.mp (displacement d ht)).1]

/-- Certification after positive rescaling. The sums cover every coefficient
change, including dropped coefficients. The computed activity may differ
from the exact stored row by the supplied evaluation allowance. -/
theorem final_row {d D : K → ℝ} {N : I → ℝ} {c B δ activity error side : ℝ}
    (hc : 0 < c) (hx : ‖x‖ ≤ B) (hy : ∀ i, |y i| ≤ 1 + ε)
    (hrow : value n x ≤ value d y + δ)
    (heval : activity ≤ value N x - value D y + error)
    (hside : c * δ + (∑ i, |N i - c * n i| * B) +
      (∑ k, |D k - c * d k| * (1 + ε)) + error ≤ side) : activity ≤ side := by
  have hxc : ∀ i, |x i| ≤ B := by
    intro i
    rw [← Real.norm_eq_abs]
    exact ((pi_norm_le_iff_of_nonneg (norm_nonneg x)).mp le_rfl i).trans hx
  have hsx := (stored_row (a := n) (A := N) hxc hc (Set.mem_Icc.mpr
    ⟨le_refl (value n x), hrow⟩)).2
  have hsy := (stored_row (a := d) (A := D) hy hc (Set.mem_Icc.mpr
    ⟨le_refl (value d y), le_refl _⟩)).1
  linarith only [hsx, hsy, heval, hside]

end Certificate

section Shapes

/-! ## Special shapes in the appendix -/

variable {E : Type*} [AddCommGroup E] [Module ℝ E]
variable {C : Type*} [Fintype C] {y L : K → ℝ}

/-- Total scaled length in each direction after orienting the parallel segments. -/
def lengths (c : K → C) (y L : K → ℝ) (j : C) :=
  ∑ i with c i = j, y i * L i

private theorem group_directions (c : K → C) (u : C → E) (y r : K → ℝ) :
    ∑ i, y i • r i • u (c i) = ∑ j, lengths c y r j • u j := by
  rw [← sum_fiberwise univ c (fun i => y i • r i • u (c i))]
  refine sum_congr rfl fun j _ => ?_
  rw [lengths, sum_smul]
  refine sum_congr rfl fun i hi => ?_
  rw [smul_smul, (mem_filter.mp hi).2]

/-- Parallel segments merge into one interval per line, including zero
selectors and zero-length segments. -/
theorem segments (c : K → C) (p : K → E) (u : C → E) (x : E)
    (hy : ∀ i, 0 ≤ y i) (hl : ∀ i, 0 ≤ L i) :
    (∃ r : K → ℝ, (∀ i, r i ∈ Icc (0 : ℝ) (L i)) ∧
      x = ∑ i, y i • (p i + r i • u (c i))) ↔
    ∃ z : C → ℝ, (∀ j, z j ∈ Icc (0 : ℝ) (lengths c y L j)) ∧
      x = (∑ i, y i • p i) + ∑ j, z j • u j := by
  constructor
  · rintro ⟨r, hr, rfl⟩
    refine ⟨lengths c y r, fun j => ⟨?_, ?_⟩, ?_⟩
    · exact sum_nonneg fun i _ => mul_nonneg (hy i) (hr i).1
    · exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hr i).2 (hy i)
    · simp only [smul_add, sum_add_distrib, group_directions]
  · rintro ⟨z, hz, rfl⟩
    choose a ha he using fun j => fraction (hz j)
    let r := fun i => a (c i) * L i
    have hs : lengths c y r = z := by
      ext j
      rw [he j, lengths, lengths, mul_sum]
      refine sum_congr rfl fun i hi => ?_
      dsimp only [r]
      rw [(mem_filter.mp hi).2, mul_left_comm]
    refine ⟨r, fun i => ⟨mul_nonneg (ha _).1 (hl i),
      mul_le_of_le_one_left (hl i) (ha _).2⟩, ?_⟩
    simp only [smul_add, sum_add_distrib, group_directions, hs]

/-- On a sum of oriented segments, each endpoint choice is independent. -/
theorem segment_support (p : E) (u : C → E) (n : E →ₗ[ℝ] ℝ)
    (w : C → ℝ) (hw : ∀ j, 0 ≤ w j) :
    IsGreatest {v | ∃ z : C → ℝ, (∀ j, z j ∈ Icc (0 : ℝ) (w j)) ∧
      v = n (p + ∑ j, z j • u j)}
      (n p + ∑ j, w j * max 0 (n (u j))) := by
  constructor
  · refine ⟨fun j => if 0 ≤ n (u j) then w j else 0, fun j => ?_, ?_⟩
    · dsimp only; split <;> simp [hw]
    · simp only [map_add, map_sum, map_smul, smul_eq_mul]
      congr 1
      refine sum_congr rfl fun j _ => ?_
      split
      · next h => rw [max_eq_right h]
      · next h => rw [max_eq_left (le_of_not_ge h), zero_mul, mul_zero]
  · rintro v ⟨z, hz, rfl⟩
    simp only [map_add, map_sum, map_smul, smul_eq_mul]
    apply add_le_add_right
    refine sum_le_sum fun j _ => ?_
    exact (mul_le_mul_of_nonneg_left (le_max_right _ _) (hz j).1).trans
      (mul_le_mul_of_nonneg_right (hz j).2 (le_max_left _ _))

variable {I : Type*} [Fintype I] {γ w : I → ℝ}

private theorem weighted_cost (v : K → I → ℝ) :
    value γ (∑ i, y i • v i) = ∑ i, y i * value γ (v i) := by
  simp only [value, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => mul_left_comm _ _ _

/-- Distribute the common stream in proportion to each option's spare capacity.
If total spare capacity vanishes, positivity of the costs forces zero demand. -/
private theorem distribute (hγ : ∀ j, 0 < γ j) (hw : ∀ j, 0 ≤ w j) (hy : ∀ i, 0 ≤ y i)
    {r : K → ℝ} (hr : ∀ i, 0 ≤ r i) (hb : value γ w ≤ ∑ i, y i * r i) :
    ∃ v : K → I → ℝ, (∀ i j, 0 ≤ v i j) ∧ (∀ i, value γ (v i) ≤ r i) ∧
      ∑ i, y i • v i = w := by
  let T := ∑ i, y i * r i
  have ht : 0 ≤ T := sum_nonneg fun i _ => mul_nonneg (hy i) (hr i)
  rcases ht.eq_or_lt with he | ht
  · have hv : value γ w = 0 := le_antisymm (hb.trans_eq he.symm)
      (sum_nonneg fun j _ => mul_nonneg (hγ j).le (hw j))
    have hz : w = 0 := by
      ext j
      have hj := (sum_eq_zero_iff_of_nonneg (s := univ)
        (fun k _ => mul_nonneg (hγ k).le (hw k))).mp hv j (mem_univ j)
      exact (mul_eq_zero.mp hj).resolve_left (hγ j).ne'
    refine ⟨0, fun _ _ => le_rfl, ?_, by simp [hz]⟩
    simpa [value] using hr
  refine ⟨fun i => (r i / T) • w, fun i j => mul_nonneg (div_nonneg (hr i) ht.le) (hw j),
    fun i => ?_, ?_⟩
  · have eq : value γ ((r i / T) • w) = (r i / T) * value γ w := by
      simp only [value, Pi.smul_apply, smul_eq_mul, mul_sum]
      exact sum_congr rfl fun j _ => mul_left_comm _ _ _
    rw [eq]
    exact (mul_le_mul_of_nonneg_left hb (div_nonneg (hr i) ht.le)).trans_eq
      (div_mul_cancel₀ _ ht.ne')
  · have hsum : (∑ i, y i * (r i / T)) = 1 := by
      simp only [div_eq_mul_inv, ← mul_assoc, ← sum_mul]
      exact mul_inv_cancel₀ ht.ne'
    simp only [smul_smul, ← sum_smul, hsum, one_smul]

/-- Exact projection for alternatives with a common spare-capacity stream.
Each original alternative has its own local stream v and rate r. -/
theorem shared_capacity (u : K → E) (ψ : E →ₗ[ℝ] ℝ) (ξ : E)
    (hn : ∀ i, ψ (u i) = 1) (hγ : ∀ j, 0 < γ j)
    (hy : ∀ i, 0 ≤ y i) (hl : ∀ i, 0 ≤ L i) :
    (∃ (v : K → I → ℝ) (r : K → ℝ), (∀ i j, 0 ≤ v i j) ∧ (∀ i, 0 ≤ r i) ∧
      (∀ i, value γ (v i) + r i ≤ L i) ∧ ∑ i, y i • v i = w ∧
        ∑ i, y i • r i • u i = ξ) ↔
    (∀ j, 0 ≤ w j) ∧ value γ w + ψ ξ ≤ ∑ i, y i * L i ∧
      ∃ s : K → ℝ, (∀ i, s i ∈ Icc (0 : ℝ) (y i * L i)) ∧ ∑ i, s i • u i = ξ := by
  constructor
  · rintro ⟨v, r, hv, hr, hb, rfl, rfl⟩
    refine ⟨fun j => ?_, ?_, fun i => y i * r i, fun i => ⟨mul_nonneg (hy i) (hr i), ?_⟩,
      by simp only [smul_smul]⟩
    · rw [Finset.sum_apply]
      exact sum_nonneg fun i _ => mul_nonneg (hy i) (hv i j)
    · simp only [weighted_cost, map_sum, map_smul, smul_eq_mul, hn, mul_one, ← sum_add_distrib]
      refine sum_le_sum fun i _ => ?_
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (hb i) (hy i)
    · have hnn : 0 ≤ value γ (v i) := sum_nonneg fun j _ => mul_nonneg (hγ j).le (hv i j)
      exact mul_le_mul_of_nonneg_left (by linarith [hb i]) (hy i)
  · rintro ⟨hw, hb, s, hs, rfl⟩
    choose a ha he using fun i => fraction (hs i)
    let r := fun i => a i * L i
    have hr : ∀ i, 0 ≤ r i := fun i => mul_nonneg (ha i).1 (hl i)
    have hres : ∀ i, 0 ≤ L i - r i :=
      fun i => sub_nonneg.mpr (mul_le_of_le_one_left (hl i) (ha i).2)
    have heq (i : K) : s i = y i * r i := by rw [he i, mul_left_comm]
    simp only [map_sum, map_smul, smul_eq_mul, hn, mul_one, heq] at hb
    have htot : value γ w ≤ ∑ i, y i * (L i - r i) := by
      simp only [mul_sub, sum_sub_distrib]
      linarith
    obtain ⟨v, hv, hcap, hwv⟩ := distribute hγ hw hy hres htot
    exact ⟨v, r, hv, hr, fun i => by linarith [hcap i], hwv, by simp only [heq, smul_smul]⟩

end Shapes
end Minlp.OptionZonotopes.Cert
