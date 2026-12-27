module

public import Minlp.StarBranchDefs
public import Minlp.StarRadical

@[expose] public section

/-!
# The positive zero branches of the four-leaf star

After fixing a nonzero coordinate, the two equations eliminate the pure
powers u^d and v^d. The remaining powers have exponents at most d in t
and strictly below d in u and v. Independence on the positive branch
then forces the remainder to vanish.
-/

noncomputable section
namespace Minlp.StarForm

open Finset

private def box (m n : ℕ) (a : ℕ → ℕ → ℕ → ℝ) (t u v : ℝ) :=
  ∑ i ∈ range m, ∑ j ∈ range n, ∑ k ∈ range n, a i j k * t^i * u^j * v^k

/-- Extend the triangular coefficient table by zeros. -/
private theorem expand {d m n : ℕ} {f : ℝ → ℝ → ℝ → ℝ} (hf : Trideg d f)
    (hm : d < m) (hn : d < n) :
    ∃ a : ℕ → ℕ → ℕ → ℝ, (∀ i j k, d < i+j+k → a i j k = 0) ∧
      ∀ t u v, f t u v = box m n a t u v := by
  obtain ⟨a,ha⟩ := hf
  let b (i j k : ℕ) := if i+j+k ≤ d then a i j k else 0
  have hz (i j k : ℕ) (h : d < i+j+k) : b i j k = 0 := by simp [b,h.not_ge]
  refine ⟨b,hz,fun t u v => ?_⟩
  rw [ha, box, ← sum_subset (range_mono (show d+1 ≤ m from hm)) (by
    intro i _ hi
    rw [mem_range] at hi
    exact sum_eq_zero fun j _ => sum_eq_zero fun k _ => by rw [hz i j k (by omega)]; simp)]
  apply sum_congr rfl
  intro i hi
  rw [← sum_subset (range_mono (show d+1-i ≤ n by omega)) (by
    intro j _ hj
    rw [mem_range] at hj
    exact sum_eq_zero fun k _ => by rw [hz i j k (by omega)]; simp)]
  apply sum_congr rfl
  intro j hj
  rw [← sum_subset (range_mono (show d+1-i-j ≤ n by omega)) (by
    intro k _ hk
    rw [mem_range] at hk
    rw [hz i j k (by omega)]
    simp)]
  apply sum_congr rfl
  intro k hk
  rw [mem_range] at hk
  simp [b, show i+j+k ≤ d by omega]

private theorem axis {m n : ℕ} (hm : 0 < m) (hn : 0 < n) (g : ℕ → ℕ → ℝ)
    (h : ∀ i j, 0 < i+j → g i j = 0) :
    (∑ i ∈ range m, ∑ j ∈ range n, g i j) = g 0 0 := by
  rw [sum_eq_single_of_mem 0 (mem_range.mpr hm)]
  · exact sum_eq_single_of_mem 0 (mem_range.mpr hn) fun j _ hj => h _ _ (by omega)
  · exact fun i _ hi => sum_eq_zero fun j _ => h _ _ (by omega)

/-- The only discarded monomials are the two pure powers. -/
private theorem peel {d : ℕ} (hd : 0 < d) {a : ℕ → ℕ → ℕ → ℝ}
    (ha : ∀ i j k, d < i+j+k → a i j k = 0) (t u v : ℝ) :
    box (d+1) (d+1) a t u v =
      box (d+1) d a t u v + a 0 0 d * v^d + a 0 d 0 * u^d := by
  let e := fun i j k => a i j k * t^i * u^j * v^k
  have split (i : ℕ) :
      (∑ j ∈ range (d+1), ∑ k ∈ range (d+1), e i j k) =
      (∑ j ∈ range d, ∑ k ∈ range d, e i j k) +
        (∑ j ∈ range d, e i j d) + ∑ k ∈ range (d+1), e i d k := by
    rw [sum_range_succ]
    congr 1
    simp_rw [sum_range_succ, sum_add_distrib]
  change (∑ i ∈ range (d+1), ∑ j ∈ range (d+1), ∑ k ∈ range (d+1), e i j k) = _
  simp_rw [split, sum_add_distrib]
  rw [axis (Nat.succ_pos d) hd (fun i j => e i j d) (by
      intro i j h; simp [e, ha i j d (by omega)]),
    axis (Nat.succ_pos d) (Nat.succ_pos d) (fun i k => e i d k) (by
      intro i k h; simp [e, ha i d k (by omega)])]
  simp [e, box]

private def term (r : ℕ) (c : ℝ) (i j k : ℕ) :=
  if i = r then if j = 0 then if k = 0 then c else 0 else 0 else 0

private theorem box_term {d r : ℕ} (hd : 0 < d) (hr : r ≤ d) (c t u v : ℝ) :
    box (d+1) d (term r c) t u v = c * t^r := by
  rw [box, sum_eq_single_of_mem r (mem_range.mpr (by omega))]
  · rw [sum_eq_single_of_mem 0 (mem_range.mpr hd)]
    · rw [sum_eq_single_of_mem 0 (mem_range.mpr hd)]
      · simp [term]
      · exact fun k _ hk => by simp [term,hk]
    · exact fun j _ hj => by simp [term,hj]
  · exact fun i _ hi => by simp [term,hi]

private theorem box_add (m n : ℕ) (a b : ℕ → ℕ → ℕ → ℝ) (t u v : ℝ) :
    box m n (a+b) t u v = box m n a t u v + box m n b t u v := by
  simp only [box, Pi.add_apply, add_mul, sum_add_distrib]

private theorem reduce {d : ℕ} (hd : 0 < d) (A B : ℝ)
    {f : ℝ → ℝ → ℝ → ℝ} (hf : Trideg d f) :
    ∃ (p q : ℝ) (a : ℕ → ℕ → ℕ → ℝ), ∀ t u v,
      f t u v = box (d+1) d a t u v + p * (u^d - (A+t^d)) + q * (v^d - B*(1+u^d)) := by
  obtain ⟨a,ha,hf'⟩ := expand hf (Nat.lt_succ_self d) (Nat.lt_succ_self d)
  let q := a 0 0 d
  let p := a 0 d 0 + B*q
  refine ⟨p,q,a + term 0 (A*p+B*q) + term d p, fun t u v => ?_⟩
  rw [hf', peel hd ha, box_add, box_add, box_term hd (Nat.zero_le _),
    box_term hd le_rfl, pow_zero]
  unfold p q
  ring

private theorem box_zero {A B : ℝ} {d : ℕ} (hd : 0 < d) (hA : 0 < A) (hB : 0 < B)
    (a : ℕ → ℕ → ℕ → ℝ)
    (hz : ∀ t u v : ℝ, 0 < t → 0 < u → 0 < v → u^d = A+t^d → v^d = B*(1+u^d) →
      box (d+1) d a t u v = 0) : ∀ t u v, box (d+1) d a t u v = 0 := by
  have h := radical_independent hd hA hB a (by
    intro x hx
    have h₁ := add_pos hx hA
    have h₂ := mul_pos hB (add_pos (add_pos one_pos hA) hx)
    apply hz _ _ _ (Real.rpow_pos_of_pos hx _) (Real.rpow_pos_of_pos h₁ _)
      (Real.rpow_pos_of_pos h₂ _)
    · rw [Real.rpow_inv_natCast_pow h₁.le hd.ne', Real.rpow_inv_natCast_pow hx.le hd.ne',
        add_comm]
    · rw [Real.rpow_inv_natCast_pow h₂.le hd.ne', Real.rpow_inv_natCast_pow h₁.le hd.ne']
      ring)
  intro t u v
  apply sum_eq_zero
  intro i hi
  apply sum_eq_zero
  intro j hj
  apply sum_eq_zero
  intro k hk
  rw [h i (mem_range.mp hi) j (mem_range.mp hj) k (mem_range.mp hk)]
  simp

/-- Below degree d, vanishing on the positive branch implies identical vanishing. -/
theorem branch_low {A B : ℝ} {d k : ℕ} (hk : k < d) (hA : 0 < A) (hB : 0 < B)
    {f : ℝ → ℝ → ℝ → ℝ} (hf : Trideg k f)
    (hz : ∀ t u v : ℝ, 0 < t → 0 < u → 0 < v → u^d = A+t^d → v^d = B*(1+u^d) →
      f t u v = 0) : ∀ t u v, f t u v = 0 := by
  obtain ⟨a,_,ha⟩ := expand hf (show k < d+1 by omega) hk
  simp_rw [ha] at hz ⊢
  exact box_zero (by omega : 0 < d) hA hB a hz

/-- At degree d the two defining equations span all polynomials that
vanish on the positive branch. -/
theorem branch {A B : ℝ} {d : ℕ} (hd : 0 < d) (hA : 0 < A) (hB : 0 < B)
    {f : ℝ → ℝ → ℝ → ℝ} (hf : Trideg d f)
    (hz : ∀ t u v : ℝ, 0 < t → 0 < u → 0 < v → u^d = A+t^d → v^d = B*(1+u^d) →
      f t u v = 0) : ∃ p q : ℝ, ∀ t u v,
        f t u v = p*(u^d-(A+t^d)) + q*(v^d-B*(1+u^d)) := by
  obtain ⟨p,q,a,ha⟩ := reduce hd A B hf
  have zero := box_zero hd hA hB a (by
    intro t u v ht hu hv e₁ e₂
    have h := hz t u v ht hu hv e₁ e₂
    rw [ha, e₂, sub_self, e₁, sub_self] at h
    simpa using h)
  exact ⟨p,q,fun t u v => by rw [ha,zero,zero_add]⟩

end Minlp.StarForm
