module

public import Minlp.FiniteLog
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

@[expose] public section

/-!
# Count and code graphs in log space

The tables of `report/topics/log-space-monomials/method.tex` retain the
individual code bits, even when several codes produce the same count.
-/
noncomputable section
namespace Minlp.LogSpace
open Finset Real FiniteLog

variable {K J : Type*} [Fintype K]

/-- A table can expose a vector of coordinates for each code. In particular,
the bit coordinates need not be functions of the decoded count. -/
theorem finite_graph {E : Type*} [AddCommGroup E] [Module ℝ E] (v : K → E) :
    convexHull ℝ (Set.range v) = {x | ∃ w, Weights w ∧ ∑ i, w i • v i = x} := by
  classical
  ext x
  rw [convexHull_range_eq_exists_affineCombination]
  constructor
  · rintro ⟨s, w, hw, hw', he⟩
    refine ⟨fun i => if i ∈ s then w i else 0, ⟨fun i => ?_, ?_⟩, ?_⟩
    · change 0 ≤ if i ∈ s then w i else 0
      split
      · exact hw _ ‹_›
      · exact le_rfl
    · rw [sum_ite_mem _ _ w, univ_inter, hw']
    · rw [affineCombination_eq_linear_combination _ _ _ hw'] at he
      simp only [ite_smul, zero_smul, sum_ite_mem, univ_inter, he]
  · rintro ⟨w, hw, he⟩
    exact ⟨univ, w, fun i _ => hw.1 i, hw.2, by
      rw [affineCombination_eq_linear_combination _ _ _ hw.2, he]⟩

theorem code_hull (bits : K → J → ℝ) (v : K → ℝ) :
    convexHull ℝ (Set.range fun k => (bits k, v k, log (v k))) =
      {p | ∃ w, Weights w ∧ (∀ j, value (fun k => bits k j) w = p.1 j) ∧
        value v w = p.2.1 ∧ value (log ∘ v) w = p.2.2} := by
  rw [finite_graph]
  ext p
  simp only [Prod.ext_iff, Prod.fst_sum, Prod.snd_sum, Prod.smul_fst,
    Prod.smul_snd, funext_iff, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
    value, Function.comp_apply, mul_comm]

theorem count_hull (v : K → ℝ) :
    convexHull ℝ (Set.range fun k => (v k, log (v k))) =
      {p | ∃ w, Weights w ∧ value v w = p.1 ∧ value (log ∘ v) w = p.2} := by
  rw [finite_graph]
  ext p
  simp only [Prod.ext_iff, Prod.fst_sum, Prod.snd_sum, Prod.smul_fst, Prod.smul_snd,
    smul_eq_mul, value, Function.comp_apply, mul_comm]

theorem count_exact (v : K → ℝ) (n u : ℝ) :
    (∃ w, (∃ i, w = choice i) ∧ n = value v w ∧ u = value (log ∘ v) w) ↔
    n ∈ Set.range v ∧ u = log n := by
  simpa using (shared_tables (s := n) v (fun _ : Unit => log) (fun _ => u))

def Bit (x : ℝ) := x = 0 ∨ x = 1

private theorem bit_extreme {w bit : K → ℝ} (hw : Weights w) (hb : ∀ i, Bit (bit i))
    {b : ℝ} (hint : Bit b) (he : value bit w = b) {i : K} (hi : w i ≠ 0) : bit i = b := by
  rcases hint with rfl | rfl
  · have hz := (sum_eq_zero_iff_of_nonneg (s := univ) (f := fun k => bit k * w k)
      (fun k _ => mul_nonneg (by rcases hb k with h|h <;> simp [h]) (hw.1 k))).mp he
    exact (mul_eq_zero.mp (hz i (mem_univ i))).resolve_right hi
  · have h : (∑ k, (1 - bit k) * w k) = 0 := by
      unfold value at he
      simp only [sub_mul, one_mul, sum_sub_distrib, hw.2, he, sub_self]
    have hz := (sum_eq_zero_iff_of_nonneg (s := univ) (f := fun k => (1 - bit k) * w k)
      (fun k _ => mul_nonneg (by rcases hb k with e|e <;> simp [e]) (hw.1 k))).mp h
    exact (sub_eq_zero.mp ((mul_eq_zero.mp (hz i (mem_univ i))).resolve_right hi)).symm

/-- At integral marginals every code with positive weight is that bit vector.
The decoder may have repeated values and need not be injective. -/
theorem code_exact (bits : K → J → ℝ) (decode : (J → ℝ) → ℝ)
    (hb : ∀ i j, Bit (bits i j)) (b : J → ℝ) (hi : ∀ j, Bit (b j)) (n u : ℝ) :
    (∃ w, Weights w ∧ (∀ j, value (fun i => bits i j) w = b j) ∧
      value (decode ∘ bits) w = n ∧ value (log ∘ decode ∘ bits) w = u) ↔
    b ∈ Set.range bits ∧ decode b = n ∧ log (decode b) = u := by
  constructor
  · rintro ⟨w, hw, he, hn, hu⟩
    have same (i : K) (h : w i ≠ 0) : bits i = b :=
      funext fun j => bit_extreme hw (fun k => hb k j) (hi j) (he j) h
    obtain ⟨i, _, h⟩ := exists_ne_zero_of_sum_ne_zero (hw.2.trans_ne one_ne_zero)
    have hval (f : (J → ℝ) → ℝ) : value (f ∘ bits) w = f b := by
      calc
        _ = ∑ k, f b * w k := by
          apply sum_congr rfl
          intro k _
          by_cases hk : w k = 0
          · simp only [hk, mul_zero]
          · rw [Function.comp_apply, same k hk]
        _ = f b := by rw [← mul_sum, hw.2, mul_one]
    exact ⟨⟨i, same i h⟩, (hval decode).symm.trans hn, (hval (log ∘ decode)).symm.trans hu⟩
  · rintro ⟨⟨i, rfl⟩, rfl, rfl⟩
    exact ⟨choice i, choice_weights i, fun _ => choice_value _ _, choice_value _ _,
      choice_value _ _⟩

/-- Solving the residual inequality also pays for the unknown magnitude
of the physical count. -/
theorem decoder_radius {x b w : K → ℝ} {n c δ β A : ℝ}
    (hβ : 0 ≤ β) (hβ' : β < 1) (hb : ∀ i, Bit (b i)) (hx : ∀ i, |x i - b i| ≤ δ)
    (hr : |n - (c + value w x)| ≤ A + β * (|n| + (|c| + ∑ i, |w i| * (1 + δ)))) :
    |n - (c + value w b)| ≤
      (A + 2 * β * (|c| + ∑ i, |w i| * (1 + δ))) / (1 - β) + δ * ∑ i, |w i| := by
  have hx' (i : K) : |x i| ≤ 1 + δ := by
    have he : |b i| ≤ 1 := by rcases hb i with h|h <;> simp [h]
    linarith only [abs_sub_abs_le_abs_sub (x i) (b i), he, hx i]
  have hs : |c + value w x| ≤ |c| + ∑ i, |w i| * (1 + δ) := by
    apply (abs_add_le _ _).trans
    apply add_le_add_right
    apply (abs_sum_le_sum_abs _ _).trans
    apply sum_le_sum
    intro i _
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (hx' i) (abs_nonneg _)
  apply (abs_sub_le _ (c + value w x) _).trans
  apply add_le_add
  · rw [le_div_iff₀ (sub_pos.mpr hβ')]
    have hn := abs_sub_abs_le_abs_sub n (c + value w x)
    linarith only [hr, mul_le_mul_of_nonneg_left (hn.trans' (sub_le_sub_left hs _)) hβ]
  · rw [add_sub_add_left_eq_sub, mul_comm, sum_mul]
    exact value_error w hx

/-- Choose the interpreted code with unit weight. The identity logarithm
lies inside the tube even when its lower endpoint is cut by a floor. -/
theorem tube (v : K → ℝ) (i : K) {n R L : ℝ} (hc : |n - v i| ≤ R)
    (hl : L ≤ n) (hp : 0 < max (v i - R) L) :
    ∃ w, Weights w ∧ w = choice i ∧ |n - value v w| ≤ R ∧
      value (fun k => log (max (v k - R) L)) w ≤ log n ∧
      log n ≤ value (fun k => log (v k + R)) w := by
  refine ⟨choice i, choice_weights i, rfl, ?_⟩
  simp only [choice_value]
  have h : max (v i - R) L ≤ n := max_le (by linarith only [(abs_le.mp hc).1]) hl
  exact ⟨hc, log_le_log hp h, log_le_log (hp.trans_le h) (by linarith only [(abs_le.mp hc).2])⟩

end Minlp.LogSpace
