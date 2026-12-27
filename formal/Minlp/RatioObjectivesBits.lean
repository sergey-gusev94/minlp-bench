module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.Order.Field.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Order.Interval.Set.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Private bits under homogenization

Supplement A, `ratio-objectives`. Bits are retained only in the product rows
and the bound on their weighted sum. All other rows see the scaled coordinate.
-/

noncomputable section
namespace Minlp.Ratio
open Finset Set

variable {L U s b w : ℝ}

/-- The four linear inequalities for the product of a bit and the scale. -/
def Rows (L U s b w : ℝ) : Prop :=
  L*b ≤ w ∧ w ≤ U*b ∧ s-U*(1-b) ≤ w ∧ w ≤ s-L*(1-b)

theorem product_rows (hs : s ∈ Icc L U) (hb : b ∈ Icc (0 : ℝ) 1) : Rows L U s b (s*b) := by
  refine ⟨mul_le_mul_of_nonneg_right hs.1 hb.1, mul_le_mul_of_nonneg_right hs.2 hb.1, ?_, ?_⟩
  · linarith [mul_le_mul_of_nonneg_right hs.2 (sub_nonneg.mpr hb.2)]
  · linarith [mul_le_mul_of_nonneg_right hs.1 (sub_nonneg.mpr hb.2)]

theorem binary_exact (hs : s ∈ Icc L U) (hb : b = 0 ∨ b = 1) :
    Rows L U s b w ↔ w = s*b := by
  constructor
  · rintro ⟨h₁,h₂,h₃,h₄⟩
    rcases hb with rfl|rfl <;> linarith
  · rintro rfl
    apply product_rows hs
    rcases hb with rfl|rfl <;> simp

/-- Convex combination of the two endpoint graphs, including degenerate scales. -/
theorem product_hull (hs : s ∈ Icc L U) (hb : b ∈ Icc (0 : ℝ) 1) :
    Rows L U s b w ↔ ∃ s₀ ∈ Icc L U, ∃ s₁ ∈ Icc L U,
      s = s₀*(1-b) + s₁*b ∧ w = s₁*b := by
  constructor
  · intro h
    rcases hb.1.eq_or_lt with he|hp
    · subst b
      exact ⟨s, hs, s, hs, by ring, (binary_exact hs (.inl rfl)).mp h⟩
    rcases hb.2.eq_or_lt with he|hu
    · subst b
      exact ⟨s, hs, s, hs, by ring, (binary_exact hs (.inr rfl)).mp h⟩
    obtain ⟨h₁,h₂,h₃,h₄⟩ := h
    have hq := sub_pos.mpr hu
    refine ⟨(s-w)/(1-b), ⟨(le_div_iff₀ hq).mpr ?_, (div_le_iff₀ hq).mpr ?_⟩,
      w/b, ⟨(le_div_iff₀ hp).mpr h₁, (div_le_iff₀ hp).mpr h₂⟩, ?_, ?_⟩
    · linarith
    · linarith
    · rw [div_mul_cancel₀ _ hq.ne', div_mul_cancel₀ _ hp.ne', sub_add_cancel]
    · rw [div_mul_cancel₀ _ hp.ne']
  · rintro ⟨s₀, h₀, s₁, h₁, rfl, rfl⟩
    refine ⟨mul_le_mul_of_nonneg_right h₁.1 hb.1, mul_le_mul_of_nonneg_right h₁.2 hb.1, ?_, ?_⟩
    · linarith [mul_le_mul_of_nonneg_right h₀.2 (sub_nonneg.mpr hb.2)]
    · linarith [mul_le_mul_of_nonneg_right h₀.1 (sub_nonneg.mpr hb.2)]

theorem project_bit (hl : 0 < L) (hs : s ∈ Icc L U) :
    (∃ b ∈ Icc (0 : ℝ) 1, Rows L U s b w) ↔ w ∈ Icc 0 s := by
  constructor
  · rintro ⟨b,hb,h⟩
    exact ⟨le_trans (mul_nonneg hl.le hb.1) h.1, h.2.2.2.trans
      (sub_le_self _ (mul_nonneg hl.le (sub_nonneg.mpr hb.2)))⟩
  · intro hw
    have hp := hl.trans_le hs.1
    have hb : w/s ∈ Icc (0 : ℝ) 1 := ⟨div_nonneg hw.1 hp.le, (div_le_one hp).mpr hw.2⟩
    exact ⟨w/s, hb, by simpa [mul_div_cancel₀ _ hp.ne'] using product_rows hs hb⟩

def weighted (m : ℕ) (a : ℕ → ℝ) := ∑ j ∈ range m, 2^j * a j

private theorem expand {m n : ℕ} (h : n < 2^m) :
    ∃ a : ℕ → ℝ, (∀ j, a j = 0 ∨ a j = 1) ∧ weighted m a = n := by
  induction m generalizing n with
  | zero =>
    rw [pow_zero] at h
    exact ⟨fun _ => 0, fun _ => .inl rfl, by simp [weighted, show n = 0 by omega]⟩
  | succ m ih =>
    rw [pow_succ] at h
    let t : ℕ := if n < 2^m then 0 else 1
    have ht : t = 0 ∨ t = 1 := by unfold t; split <;> simp
    have hq : n - 2^m*t < 2^m ∧ 2^m*t ≤ n := by
      unfold t
      split <;> simp <;> omega
    obtain ⟨a, ha, hsum⟩ := ih hq.1
    refine ⟨fun j => if j = m then (t : ℝ) else a j, fun j => ?_, ?_⟩
    · dsimp only
      split
      · rcases ht with ht|ht <;> simp [ht]
      · exact ha j
    · unfold weighted
      simp only [sum_range_succ, ↓reduceIte]
      have he : (∑ j ∈ range m, (2:ℝ)^j * (if j = m then (t : ℝ) else a j)) = weighted m a :=
        sum_congr rfl fun j hj => by rw [ite_eq_right (mem_range.mp hj).ne]
      rw [he, hsum, Nat.cast_sub hq.2]
      push_cast
      ring

private theorem integral {m : ℕ} {a : ℕ → ℝ} (ha : ∀ j ∈ range m, a j = 0 ∨ a j = 1) :
    ∃ n : ℕ, weighted m a = n := by
  induction m with
  | zero => exact ⟨0, by simp [weighted]⟩
  | succ m ih =>
    obtain ⟨n,hn⟩ := ih fun j hj => ha j (mem_range.mpr (Nat.lt_succ_of_lt (mem_range.mp hj)))
    unfold weighted at *
    rw [sum_range_succ, hn]
    rcases ha m (mem_range.mpr m.lt_succ_self) with he|he
    · exact ⟨n, by simp [he]⟩
    · exact ⟨n+2^m, by simp [he]⟩

private theorem weighted_scale (m : ℕ) (a : ℕ → ℝ) (s : ℝ) :
    weighted m (fun j => s*a j) = s*weighted m a := by
  unfold weighted
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => by ring

/-- Encoding of an arbitrary translated bounded integer. Width is the
difference of the integer endpoints. No bit is needed at width zero. -/
theorem integer_exact {m width : ℕ} (hw : width < 2^m) (hs : s ∈ Icc L U) (l : ℤ) (y : ℝ) :
    (∃ a z : ℕ → ℝ, (∀ j ∈ range m, (a j = 0 ∨ a j = 1) ∧ Rows L U s (a j) (z j)) ∧
      weighted m a ≤ width ∧ y = l*s + weighted m z) ↔
    ∃ n : ℕ, n ≤ width ∧ y = ((l : ℝ)+n)*s := by
  constructor
  · rintro ⟨a,z,ha,hb,rfl⟩
    obtain ⟨n,hn⟩ := integral fun j hj => (ha j hj).1
    have hz : weighted m z = weighted m (fun j => s*a j) := by
      apply sum_congr rfl
      intro j hj
      rw [(binary_exact hs (ha j hj).1).mp (ha j hj).2]
    rw [hn] at hb
    refine ⟨n, by exact_mod_cast hb, ?_⟩
    rw [hz, weighted_scale, hn]
    ring
  · rintro ⟨n,hn,rfl⟩
    obtain ⟨a,ha,hsum⟩ := expand (hn.trans_lt hw)
    refine ⟨a,fun j => s*a j,fun j _ => ⟨ha j,(binary_exact hs (ha j)).mpr rfl⟩, ?_, ?_⟩
    · rw [hsum]
      exact_mod_cast hn
    · rw [weighted_scale, hsum]
      ring

/-- With the scaled source bounds retained, private relaxed bits fill exactly
the same interval as the continuous relaxation. -/
theorem project_integer {m width : ℕ} (hw : width < 2^m) (hl : 0 < L) (hs : s ∈ Icc L U)
    (l y : ℝ) :
    (y ∈ Icc (l*s) ((l+width)*s) ∧ ∃ a z : ℕ → ℝ,
      (∀ j ∈ range m, a j ∈ Icc (0 : ℝ) 1 ∧ Rows L U s (a j) (z j)) ∧
      weighted m a ≤ width ∧ y = l*s + weighted m z) ↔ y ∈ Icc (l*s) ((l+width)*s) := by
  refine ⟨And.left, fun hy => ⟨hy, ?_⟩⟩
  obtain ⟨a,ha,hval⟩ := expand hw
  have hp := hl.trans_le hs.1
  have he : ∃ t ∈ Icc (0 : ℝ) 1, y = l*s + s*(t*width) := by
    rcases (Nat.cast_nonneg (α := ℝ) width).eq_or_lt with h|h
    · have h' := hy.2
      rw [← h] at h'
      exact ⟨0, by simp, by linarith [hy.1]⟩
    have hd := mul_pos hp h
    refine ⟨(y-l*s)/(s*width), ⟨div_nonneg (sub_nonneg.mpr hy.1) hd.le,
      (div_le_one hd).mpr ?_⟩, ?_⟩
    · linarith [hy.2]
    · field_simp
      ring
  have hn : (0 : ℝ) ≤ width := Nat.cast_nonneg _
  obtain ⟨t,ht,he⟩ := he
  refine ⟨fun j => t*a j,fun j => s*(t*a j), fun j _ => ?_, ?_, ?_⟩
  · have hb : t*a j ∈ Icc (0 : ℝ) 1 := by
      rcases ha j with h|h
      · simp [h]
      · simpa [h] using ht
    exact ⟨hb,product_rows hs hb⟩
  · rw [weighted_scale, hval]
    exact mul_le_of_le_one_left hn ht.2
  · rw [weighted_scale, weighted_scale, hval]
    exact he

end Minlp.Ratio
