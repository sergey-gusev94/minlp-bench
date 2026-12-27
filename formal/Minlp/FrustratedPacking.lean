module

public import Minlp.FrustratedCycles
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Frustrated-cycle certificates

The two sorts of edges are represented by a disjoint sum. The certificate applies
to arbitrary real capacities and multiplicities in ℕ. Normalization therefore
works even if a floating-point search stops early or uses repeated traversals.
-/

noncomputable section
namespace Minlp.Frustrated

open Finset
variable {V E C : Type*}

theorem carrier {a b z t g : ℝ} (r : ℝ) (ha : a ≠ 0)
    (lower : 0 ≤ b/a → t ≤ a*z+g) (upper : b/a ≤ 0 → a*z+g ≤ t) :
    b/a*(t-g) + r ≤ b*z+r := by
  have eq : b/a * a = b := div_mul_cancel₀ b ha
  rcases le_total 0 (b/a) with h | h
  · linarith only [mul_le_mul_of_nonneg_left (lower h) h,congrArg (· * z) eq]
  · linarith only [mul_le_mul_of_nonpos_left (upper h) h,congrArg (· * z) eq]

theorem box_minimum {x l u : ℝ} (c : ℝ) (hl : l ≤ x) (hu : x ≤ u) :
    min (c*l) (c*u) ≤ c*x := by
  rcases le_total 0 c with h|h
  · exact min_le_of_left_le (mul_le_mul_of_nonneg_left hl h)
  · exact min_le_of_right_le (mul_le_mul_of_nonpos_left hu h)

def sign (s : ℝ) := decide (s < 0)

theorem signed (s t : ℝ) : s*t = min s 0 + |s| *atom (sign s) t := by
  by_cases h : s < 0
  · simp [sign,atom,h,abs_of_neg h,min_eq_left h.le]
    ring
  · simp [sign,atom,h,abs_of_nonneg (not_lt.mp h),min_eq_right (not_lt.mp h)]

/-- Outward coefficient enclosures, including those straddling zero. -/
theorem minorant {l s u t : ℝ} (hl : l ≤ s) (hu : s ≤ u) (ht : 0 ≤ t ∧ t ≤ 1) :
    (if 0 ≤ l then l*t else if u ≤ 0 then l+(-u)*(1-t) else l) ≤ s*t := by
  split
  · exact mul_le_mul_of_nonneg_right hl ht.1
  split
  · linarith only [hl,mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr ht.2)]
  · rename_i hn _
    linarith only [mul_le_mul_of_nonneg_right hl ht.1,
      mul_nonpos_of_nonpos_of_nonneg (not_le.mp hn).le (sub_nonneg.mpr ht.2)]

section Atoms
variable [Fintype V] [DecidableEq V] [Fintype E]
variable (u v : E → V) (L : V → ℝ) (Q : E → ℝ)

def field (i : V) := L i + ∑ e, ((if u e = i then Q e / 2 else 0) +
  (if v e = i then Q e / 2 else 0))

def coeff : V ⊕ E → ℝ := Sum.elim (field u v L Q) (fun e => -Q e/2)

def lifted (x : V → ℝ) (p : E → ℝ) : V ⊕ E → ℝ :=
  Sum.elim x (fun e => dist (x (u e)) (x (v e)) (p e))

def base (s : C → ℝ) [Fintype C] : ℝ := ∑ e, min (s e) 0

/-- Identity on the entire lifted space. Anchor coefficients collect both
orientations of every edge. Purely linear coordinates may be included in V. -/
theorem atoms (x : V → ℝ) (p : E → ℝ) :
    (∑ i, L i*x i) + (∑ e, Q e*p e) =
    base (coeff u v L Q) + ∑ e, |coeff u v L Q e| *
      atom (sign (coeff u v L Q e)) (lifted u v x p e) := by
  unfold base
  rw [← sum_add_distrib]
  simp_rw [← signed]
  rw [Fintype.sum_sum_type]
  simp only [coeff,lifted,Sum.elim_inl,Sum.elim_inr,field,add_mul,sum_add_distrib,sum_mul]
  rw [add_assoc, add_assoc, sum_comm (s := (univ : Finset V)),
    sum_comm (s := (univ : Finset V))]
  congr 1
  rw [← sum_add_distrib,← sum_add_distrib]
  apply sum_congr rfl
  intro e _
  simp [ite_mul,dist]
  ring

def half (e : E) : ℝ := if -Q e/2 < 0 then 0 else 1/2

omit [Fintype E] in
theorem half_mc (e : E) : Mc (1/2) (1/2) (half Q e) := by
  unfold half
  split <;> norm_num [Mc]

theorem predictor :
    (∑ i, L i*(1/2)) + (∑ e, Q e * half Q e) =
    base (coeff u v L Q) + (1/2) * ∑ i, |field u v L Q i| := by
  rw [atoms u v L Q (fun _ => 1/2), Fintype.sum_sum_type, mul_sum]
  simp only [coeff,lifted,Sum.elim_inl,Sum.elim_inr]
  have hp (e : E) : atom (sign (-Q e/2)) (dist (1/2) (1/2) (half Q e)) = 0 := by
    by_cases h : -Q e/2 < 0 <;> norm_num [sign,half,h,atom,dist]
  simp_rw [hp,mul_zero,sum_const_zero,add_zero]
  congr 1
  apply sum_congr rfl
  intro i _
  cases sign (field u v L Q i) <;> simp [atom] <;> ring

/-- Grid membership for a finite sum with coefficients in gℤ. -/
private theorem on_grid {I : Type*} [Fintype I] (n : I → ℤ) (g : ℝ)
    {x : I → ℝ} (hx : Binary x) : ∃ z : ℤ, (∑ i, g*n i*x i) = g*z := by
  refine ⟨∑ i, if x i = 0 then 0 else n i, ?_⟩
  rw [Int.cast_sum,mul_sum]
  apply sum_congr rfl
  intro i _
  rcases hx i with hi|hi <;> simp [hi]

/-- The coefficient lattice step for the complete multilinear polynomial. -/
theorem round_quadratic (distinct : ∀ e, u e ≠ v e) (a : V → ℤ) (d : E → ℤ)
    {g k B : ℝ} (hg : 0 < g) {x : V → ℝ} (hx : Box x) :
    let f := fun y : V → ℝ =>
      k + ((∑ i, g*a i*y i) + ∑ e, g*d e*(y (u e)*y (v e)))
    (∀ y, Box y → B ≤ f y) → k + g * (⌈(B-k)/g⌉ : ℤ) ≤ f x := by
  intro f lower
  apply lattice hg _ _ lower hx
  · have ha : Separate fun y => ∑ i, g*a i*y i := by
      apply separate_sum (f := fun i y => g*a i*y i)
      intro i y j
      dsimp
      linarith only [congrArg (fun w : ℝ => g*a i*w) (axis_separate i y j)]
    have hd : Separate fun y => ∑ e, g*d e*(y (u e)*y (v e)) := by
      apply separate_sum (f := fun e y => g*d e*(y (u e)*y (v e)))
      intro e y j
      dsimp
      linarith only [congrArg (fun w : ℝ => g*d e*w) (pair_separate (distinct e) y j)]
    intro y j
    dsimp [f]
    linarith only [ha y j,hd y j]
  · intro y hy
    have hp : Binary (fun e => y (u e)*y (v e)) := by
      intro e
      rcases hy (u e) with h|h <;> rcases hy (v e) with h'|h' <;> simp [h,h']
    obtain ⟨n,hn⟩ := on_grid a g hy
    obtain ⟨l,hl⟩ := on_grid d g hp
    exact ⟨n+l,by simp [f,hn,hl,mul_add]⟩

end Atoms

section Certificate
variable [Fintype E] [Fintype C]
variable (m : C → E → ℕ) (θ : C → ℝ)

def load (e : E) : ℝ := ∑ j, θ j * m j e

theorem reprice (v : E → ℝ) :
    (∑ j, θ j * ∑ e, (m j e : ℝ)*v e) = ∑ e, load m θ e * v e := by
  simp only [load,sum_mul,mul_sum, mul_assoc]
  rw [sum_comm]

/-- A covering requirement r = 1-ε also handles a complete separator's tolerance.
No exactness of the products is needed for a relaxation with these rows. -/
theorem packing {c v : E → ℝ} {r K f φ : ℝ}
    (nn : ∀ j, 0 ≤ θ j) (cap : ∀ e, load m θ e ≤ c e) (hv : ∀ e, 0 ≤ v e)
    (cover : ∀ j, 0 < θ j → r ≤ ∑ e, (m j e : ℝ)*v e)
    (price : K + ∑ e, c e * v e ≤ f) (obj : f ≤ φ) :
    K + r * ∑ j, θ j ≤ φ := by
  refine le_trans (add_le_add le_rfl ?_) (price.trans obj)
  calc
    _ = ∑ j, θ j * r := by rw [mul_comm,sum_mul]
    _ ≤ ∑ j, θ j * ∑ e, (m j e : ℝ)*v e := by
        apply sum_le_sum
        intro j _
        rcases (nn j).eq_or_lt with h|h
        · simp [← h]
        · exact mul_le_mul_of_nonneg_left (cover j h) h.le
    _ = ∑ e, load m θ e * v e := reprice m θ v
    _ ≤ ∑ e, c e * v e := sum_le_sum fun e _ => mul_le_mul_of_nonneg_right (cap e) (hv e)

omit [Fintype E] in
/-- Verify a candidate after rounding its edge loads up, its weight sum down,
and dividing by an upper bound on the congestion. No search guarantee is needed. -/
theorem normalize {c : E → ℝ} {q F : ℝ}
    (hq : 0 < q) (nn : ∀ j, 0 ≤ θ j) (hl : ∀ e, load m θ e ≤ c e * q)
    (hF : F ≤ ∑ j, θ j) :
    let w := fun j => θ j / q
    (∀ j, 0 ≤ w j) ∧ (∀ e, load m w e ≤ c e) ∧ F/q ≤ ∑ j, w j := by
  refine ⟨fun j => div_nonneg (nn j) hq.le,?_,?_⟩
  · intro e
    simp only [load,div_mul_eq_mul_div]
    simp only [div_eq_mul_inv,← sum_mul]
    rw [← div_eq_mul_inv]
    exact (div_le_iff₀ hq).mpr (hl e)
  · simp only [div_eq_mul_inv,← sum_mul]
    rw [← div_eq_mul_inv,← div_eq_mul_inv]
    exact div_le_div_of_nonneg_right hF hq.le

theorem cap_third {c : E → ℝ} (nn : ∀ j, 0 ≤ θ j) (cap : ∀ e, load m θ e ≤ c e)
    (size : ∀ j, 3 ≤ ∑ e, m j e) :
    (∑ j, θ j) ≤ (∑ e, c e)/3 := by
  have h (j : C) : 3 ≤ ∑ e, (m j e : ℝ) := by exact_mod_cast size j
  rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 3),sum_mul]
  calc
    _ ≤ ∑ j, θ j * ∑ e, (m j e : ℝ)*1 := sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_left (by simpa only [mul_one] using h j) (nn j)
    _ = ∑ e, load m θ e * 1 := reprice m θ _
    _ ≤ _ := sum_le_sum fun e _ => by simpa only [mul_one] using cap e

/-- Full original-point bound for integer edge multisets, with the independent
linear or carrier payments absorbed in K and the objective comparison. -/
theorem exact_bound [Fintype V] [DecidableEq V] {u v : E → V} {b : E → Bool}
    (distinct : ∀ e, u e ≠ v e) (h : ∀ j, Eulerian u v (m j))
    (ho : ∀ j, OddMask (m j) b) {x : V → ℝ} (hx : Box x)
    {c : E → ℝ} {K f φ : ℝ} (nn : ∀ j, 0 ≤ θ j) (cap : ∀ e, load m θ e ≤ c e)
    (price : K + ∑ e, c e * atom (b e) (dist (x (u e)) (x (v e)) (x (u e)*x (v e))) ≤ f)
    (obj : f ≤ φ) : K + ∑ j, θ j ≤ φ := by
  simpa only [one_mul] using packing m θ (r := 1) nn cap
    (fun e => mc_atom (product_mc (hx (u e)) (hx (v e))) (b e))
    (fun j _ => cycles u v (m j) b distinct (h j) (ho j) hx) price obj

end Certificate


section Greedy
variable [Fintype E] [DecidableEq E]

def active (c : E → ℝ) := univ.filter fun e => 0 < c e

/-- One positive short-cycle packing step. Taking the minimum residual
permanently removes an active edge. This holds for any order of cycles. -/
theorem greedy_step {s : Finset E} {c : E → ℝ}
    (nn : ∀ e, 0 ≤ c e) {i : E} (hi : i ∈ s) (pos : 0 < c i)
    (least : ∀ e ∈ s, c i ≤ c e) :
    let r := fun e => c e - if e ∈ s then c i else 0
    (∀ e, 0 ≤ r e ∧ r e ≤ c e) ∧ (active r).card < (active c).card := by
  intro r
  have bounds (e) : 0 ≤ r e ∧ r e ≤ c e := by
    unfold r
    split
    · rename_i he
      exact ⟨sub_nonneg.mpr (least e he),sub_le_self _ pos.le⟩
    · simp [nn e]
  refine ⟨bounds,card_lt_card ⟨?_,?_⟩⟩
  · intro e he
    exact mem_filter.mpr ⟨mem_univ e,lt_of_lt_of_le (mem_filter.mp he).2 (bounds e).2⟩
  · intro h
    have bad := (mem_filter.mp (h (mem_filter.mpr ⟨mem_univ i,pos⟩))).2
    simp [r,hi] at bad

omit [DecidableEq E] in
/-- The number of positive greedy steps cannot exceed the number of atoms. -/
theorem greedy_support (c : ℕ → E → ℝ) {n : ℕ}
    (decrease : ∀ j < n, (active (c (j+1))).card < (active (c j)).card) :
    n ≤ Fintype.card E := by
  have step : n + (active (c n)).card ≤ (active (c 0)).card := by
    induction n with
    | zero => simp
    | succ n ih =>
      have h := ih fun j hj => decrease j (by omega)
      have d := decrease n (by omega)
      omega
  exact le_trans (Nat.le_add_right _ _) (step.trans (card_le_univ _))

end Greedy
end Minlp.Frustrated
