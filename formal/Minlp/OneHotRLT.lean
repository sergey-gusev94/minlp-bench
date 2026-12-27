module

public import Minlp.FiniteLog

@[expose] public section

/-!
# Projection of set rows multiplied by an outside literal

In `onehot-rlt`, the mass A is the sum over retained and incompatible
choices. S includes only retained products. A missing product can be
inserted greedily, using the least value consistent with the new lower
row. The same construction works for either packing or partition rows.
-/

noncomputable section
namespace Minlp.OneHotRLT
open Finset
open scoped Classical

variable {ι : Type*} {A S t x y : ℝ}

/-- Both products of the packing inequality, with the literal and its complement. -/
def Target (A t S : ℝ) : Prop := A + t - 1 ≤ S ∧ S ≤ t

theorem complete : Target 1 t S ↔ S = t := by
  unfold Target
  constructor
  · rintro ⟨h, h'⟩
    linarith
  · rintro rfl
    constructor <;> linarith

/-- A retained or missing product in the unit box. -/
abbrev Pair := FiniteLog.McCormick 0 1 0 1

theorem pair_iff : Pair x t y ↔
    x ∈ Set.Icc (0 : ℝ) 1 ∧ t ∈ Set.Icc (0 : ℝ) 1 ∧ 0 ≤ y ∧ y ≤ x ∧ Target x t y := by
  simp only [Pair, FiniteLog.McCormick, Set.mem_Icc, Target, zero_mul, one_mul, sub_zero]
  constructor
  · rintro ⟨hx,ht,⟨hl,hu⟩,h,h'⟩
    exact ⟨hx,ht,hl,hu,by linarith,by linarith⟩
  · rintro ⟨hx,ht,hl,hu,h,h'⟩
    exact ⟨hx,ht,⟨hl,hu⟩,by linarith,by linarith⟩

/-- Once the outside literal is binary, the other choices may even be fractional. -/
theorem valid {K Z : Finset ι} {b : ι → ℝ}
    (hz : ∀ i ∈ Z, 0 ≤ b i)
    (packing : (∑ i ∈ K, b i) + (∑ i ∈ Z, b i) ≤ 1)
    (binary : t = 0 ∨ t = 1) (incompatible : ∀ i ∈ Z, b i + t ≤ 1) :
    Target ((∑ i ∈ K, b i) + ∑ i ∈ Z, b i) t (∑ i ∈ K, b i * t) := by
  rcases binary with rfl | rfl
  · simp only [Target, mul_zero, sum_const_zero]
    exact ⟨by linarith, le_rfl⟩
  · have hzero : ∑ i ∈ Z, b i = 0 := sum_eq_zero fun i hi =>
      le_antisymm (by linarith [incompatible i hi]) (hz i hi)
    simp only [Target, mul_one, hzero]
    constructor <;> linarith

/-- Incompatible products can be removed even if their columns exist. -/
theorem incompatible_zero (hx : 0 ≤ x) (ht : t = 0 ∨ t = 1) (h : x+t ≤ 1) :
    x*t = 0 := by
  rcases ht with rfl | rfl
  · exact mul_zero _
  · rw [mul_one]
    linarith

def Lift (U : Finset ι) (b : ι → ℝ) (A t S : ℝ) (w : ι → ℝ) : Prop :=
  (∀ i ∈ U, Pair (b i) t (w i)) ∧
  Target (A + ∑ i ∈ U, b i) t (S + ∑ i ∈ U, w i)

variable {U : Finset ι} {b w : ι → ℝ}

theorem Lift.project (h : Lift U b A t S w) : Target A t S := by
  have hw : 0 ≤ ∑ i ∈ U, w i :=
    sum_nonneg fun i hi => (pair_iff.mp (h.1 i hi)).2.2.1
  have hu : (∑ i ∈ U, w i) ≤ ∑ i ∈ U, b i :=
    sum_le_sum fun i hi => (pair_iff.mp (h.1 i hi)).2.2.2.1
  constructor <;> linarith only [hw,hu,h.2.1,h.2.2]

private theorem insert_product (hs : 0 ≤ S) (hsa : S ≤ A) (ht : t ∈ Set.Icc (0 : ℝ) 1)
    (hx : x ∈ Set.Icc (0 : ℝ) 1) (h : Target A t S) (hq : A+x ≤ 1) :
    ∃ y, Pair x t y ∧ Target (A+x) t (S+y) := by
  let y := max 0 (A+x+t-1-S)
  have hlo : 0 ≤ y := le_max_left _ _
  have hnew : A+x+t-1-S ≤ y := le_max_right _ _
  have hu : y ≤ x := max_le hx.1 (by linarith only [h.1])
  have hv : y ≤ t-S := max_le (sub_nonneg.mpr h.2) (by linarith only [hq])
  refine ⟨y,pair_iff.mpr ⟨hx,ht,hlo,hu,?_,?_⟩,?_,?_⟩ <;> linarith

/-- Exact projection for one lifted row, including the empty missing set.
The only information needed about retained columns is 0 ≤ S ≤ A. -/
theorem projection (hs : 0 ≤ S) (hsa : S ≤ A) (ht : t ∈ Set.Icc (0 : ℝ) 1)
    (hb : ∀ i ∈ U, b i ∈ Set.Icc (0 : ℝ) 1) (hq : A + ∑ i ∈ U, b i ≤ 1) :
    (∃ w, Lift U b A t S w) ↔ Target A t S := by
  refine ⟨fun ⟨_,h⟩ => h.project, fun h => ?_⟩
  induction U using Finset.induction_on with
  | empty => exact ⟨0,by simp [Lift,h]⟩
  | @insert i U hi ih =>
    rw [sum_insert hi] at hq
    have hx := hb i (mem_insert_self _ _)
    obtain ⟨w,hw,hrow⟩ := ih (fun j hj => hb j (mem_insert_of_mem hj)) (by linarith [hx.1])
    have hnn : 0 ≤ ∑ j ∈ U, w j :=
      sum_nonneg fun j hj => (pair_iff.mp (hw j hj)).2.2.1
    have hle : (∑ j ∈ U, w j) ≤ ∑ j ∈ U, b j :=
      sum_le_sum fun j hj => (pair_iff.mp (hw j hj)).2.2.2.1
    obtain ⟨y,hy,hr⟩ := insert_product (add_nonneg hs hnn) (add_le_add hsa hle)
      ht hx hrow (by linarith)
    let v := Function.update w i y
    have eq : ∀ j ∈ U, v j = w j := fun j hj =>
      Function.update_of_ne (ne_of_mem_of_not_mem hj hi) _ _
    refine ⟨v,?_,?_⟩
    · intro j hj
      rcases mem_insert.mp hj with rfl | hj
      · simpa [v] using hy
      · rw [eq _ hj]
        exact hw _ hj
    · rw [sum_insert hi, sum_insert hi, sum_congr rfl eq, show v i = y from Function.update_self ..]
      constructor <;> linarith only [hr.1,hr.2]

/-- The base row may have incompatible choices with no retained column.
Their mass is included on the lower side, but they contribute no product. -/
theorem base_projection {K Z : Finset ι} {p : ι → ℝ}
    (hp : ∀ i ∈ K, Pair (b i) t (p i)) (hz : ∀ i ∈ Z, 0 ≤ b i)
    (ht : t ∈ Set.Icc (0 : ℝ) 1) (hb : ∀ i ∈ U, b i ∈ Set.Icc (0 : ℝ) 1)
    (hq : (∑ i ∈ K, b i) + (∑ i ∈ Z, b i) + (∑ i ∈ U, b i) ≤ 1) :
    (∃ w, Lift U b ((∑ i ∈ K, b i) + ∑ i ∈ Z, b i) t (∑ i ∈ K, p i) w) ↔
      Target ((∑ i ∈ K, b i) + ∑ i ∈ Z, b i) t (∑ i ∈ K, p i) :=
  projection (sum_nonneg fun i hi => (pair_iff.mp (hp i hi)).2.2.1)
    ((sum_le_sum fun i hi => (pair_iff.mp (hp i hi)).2.2.2.1).trans
      (le_add_of_nonneg_right (sum_nonneg hz))) ht hb hq

/-- Independent missing coordinates can be assigned once, globally.
The elements of U r are unordered product identifiers. -/
theorem independent {R : Type*} {U : R → Finset ι} {b : R → ι → ℝ} {A S t : R → ℝ}
    (disj : ∀ r s i, i ∈ U r → i ∈ U s → r = s)
    (hs : ∀ r, 0 ≤ S r) (hsa : ∀ r, S r ≤ A r) (ht : ∀ r, t r ∈ Set.Icc (0 : ℝ) 1)
    (hb : ∀ r, ∀ i ∈ U r, b r i ∈ Set.Icc (0 : ℝ) 1)
    (hq : ∀ r, A r + ∑ i ∈ U r, b r i ≤ 1) :
    (∃ w, ∀ r, Lift (U r) (b r) (A r) (t r) (S r) w) ↔ ∀ r, Target (A r) (t r) (S r) := by
  refine ⟨fun ⟨_,h⟩ r => (h r).project, fun h => ?_⟩
  have localLift (r : R) := (projection (hs r) (hsa r) (ht r) (hb r) (hq r)).mpr (h r)
  choose w hw using localLift
  let v := fun i => if p : ∃ r, i ∈ U r then w p.choose i else 0
  have eq (r : R) (i : ι) (hi : i ∈ U r) : v i = w r i := by
    have p : ∃ s, i ∈ U s := ⟨r,hi⟩
    simp only [v,dite_eq_left p,disj _ r i p.choose_spec hi]
  refine ⟨v,fun r => ⟨fun i hi => ?_,?_⟩⟩
  · rw [eq _ _ hi]
    exact (hw r).1 i hi
  · rw [sum_congr (s₁ := U r) rfl (eq r)]
    exact (hw r).2

/-- Sharp limitation for two binary partitions. The retained off-diagonal
products p and q obey all four projected rows, but no common value of
the missing first diagonal can satisfy both marginals. -/
theorem shared_obstruction :
    ∃ a b p q : ℝ, a ∈ Set.Icc (0 : ℝ) 1 ∧ b ∈ Set.Icc (0 : ℝ) 1 ∧
      Pair a (1-b) p ∧ Pair (1-a) b q ∧
      Target a (1-b) p ∧ Target (1-b) a p ∧ Target (1-a) b q ∧ Target b (1-a) q ∧
      ¬ ∃ w, Target 1 a (p+w) ∧ Target 1 b (q+w) := by
  refine ⟨7/10,4/10,3/10,1/10,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · norm_num [Set.mem_Icc]
  · norm_num [Set.mem_Icc]
  · norm_num [pair_iff,Set.mem_Icc,Target]
  · norm_num [pair_iff,Set.mem_Icc,Target]
  · norm_num [Target]
  · norm_num [Target]
  · norm_num [Target]
  · norm_num [Target]
  · rintro ⟨w,ha,hb⟩
    linarith only [ha.1,hb.2]

/-- Both violations are largest on the full retained and incompatible sets.
For the lower row the summands from the retained choices are xᵢ − yᵢ. -/
theorem separation {K Z K' Z' : Finset ι} {p : ι → ℝ}
    (hp : ∀ i ∈ K, Pair (b i) t (p i)) (hz : ∀ i ∈ Z, 0 ≤ b i)
    (sk : K' ⊆ K) (sz : Z' ⊆ Z) :
    (∑ i ∈ K', p i) - t ≤ (∑ i ∈ K, p i) - t ∧
    t + (∑ i ∈ Z', b i) - 1 + (∑ i ∈ K', (b i - p i)) ≤
      t + (∑ i ∈ Z, b i) - 1 + (∑ i ∈ K, (b i - p i)) := by
  have hy : (∑ i ∈ K', p i) ≤ ∑ i ∈ K, p i :=
    sum_le_sum_of_subset_of_nonneg sk fun i hi _ => (pair_iff.mp (hp i hi)).2.2.1
  have hz' : (∑ i ∈ Z', b i) ≤ ∑ i ∈ Z, b i :=
    sum_le_sum_of_subset_of_nonneg sz fun i hi _ => hz i hi
  have hd : (∑ i ∈ K', (b i - p i)) ≤ ∑ i ∈ K, (b i - p i) :=
    sum_le_sum_of_subset_of_nonneg sk fun i hi _ =>
      sub_nonneg.mpr (pair_iff.mp (hp i hi)).2.2.2.1
  constructor <;> linarith

/-! ## Acceptance allowances -/

/-- Take D = 1 for accepted coordinates in the box and D = 1 + ζ otherwise. -/
theorem product_error {δ η ζ D u v : ℝ}
    (hy : |y-x*t| ≤ δ) (hx : |x-u| ≤ η) (ht : |t-v| ≤ ζ)
    (hu : |u| ≤ 1) (hd : |t| ≤ D) :
    |y-u*v| ≤ δ + η*D + ζ := by
  have h₁ := mul_le_mul hx hd (abs_nonneg _) ((abs_nonneg _).trans hx)
  have h₂ := mul_le_mul hu ht (abs_nonneg _) (by norm_num)
  rw [← abs_mul] at h₁
  rw [← abs_mul,one_mul] at h₂
  calc
    |y-u*v| = |(y-x*t)+(x-u)*t+u*(t-v)| := by ring_nf
    _ ≤ _ := (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
      (add_le_add hy h₁)) h₂)

/-- A strict spacing test protects a rounded binary count n. The activity
has been oriented so that its common multiplier k is positive. -/
theorem rounded_count {n : ℕ} {k a ε ρ : ℝ} (hk : 0 < k) (h : |a-n| ≤ ρ)
    (test : ε < k*(1-ρ)) :
    (k*a ≤ k + ε → n ≤ 1) ∧ (|k*a-k| ≤ ε → n = 1) := by
  have hlo := mul_le_mul_of_nonneg_left (abs_le.mp h).1 hk.le
  have hhi := mul_le_mul_of_nonneg_left (abs_le.mp h).2 hk.le
  have upper (ha : k*a ≤ k + ε) : n ≤ 1 := by
    by_contra! hbad
    have hn : (2 : ℝ) ≤ n := by exact_mod_cast hbad
    linarith only [test,hlo,ha,mul_le_mul_of_nonneg_left hn hk.le]
  refine ⟨upper,fun ha => ?_⟩
  have hn := upper (by linarith [(abs_le.mp ha).2])
  cases n with
  | zero =>
    simp only [Nat.cast_zero] at hhi
    linarith only [hhi,test,(abs_le.mp ha).1]
  | succ => omega

private theorem sum_error {f g e : ι → ℝ} {K : Finset ι} (h : ∀ i ∈ K, |f i - g i| ≤ e i) :
    |(∑ i ∈ K, f i) - ∑ i ∈ K, g i| ≤ ∑ i ∈ K, e i := by
  rw [← sum_sub_distrib]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum h)

/-- The general row pays each coordinate once. A complete partition only
pays the multiplier and the retained product errors on either side. -/
theorem accepted {K Z : Finset ι} {c p e η : ι → ℝ} {u ζ : ℝ}
    (hz : ∀ i ∈ Z, 0 ≤ b i) (packing : (∑ i ∈ K, b i) + (∑ i ∈ Z, b i) ≤ 1)
    (binary : u = 0 ∨ u = 1) (incompatible : ∀ i ∈ Z, b i + u ≤ 1)
    (ht : |t-u| ≤ ζ) (hk : ∀ i ∈ K, |c i - b i| ≤ η i)
    (hZ : ∀ i ∈ Z, |c i - b i| ≤ η i) (hp : ∀ i ∈ K, |p i - b i*u| ≤ e i) :
    let ρ := ζ + ∑ i ∈ K, e i
    (∑ i ∈ K, p i) ≤ t + ρ ∧
    t + (∑ i ∈ K, c i) + (∑ i ∈ Z, c i) - 1 ≤
      (∑ i ∈ K, p i) + ρ + (∑ i ∈ K, η i) + (∑ i ∈ Z, η i) ∧
    ((∑ i ∈ K, b i) + (∑ i ∈ Z, b i) = 1 → |(∑ i ∈ K, p i) - t| ≤ ρ) := by
  dsimp only
  have hv := valid hz packing binary incompatible
  have hprod := abs_le.mp (sum_error hp)
  have hx := abs_le.mp ht
  refine ⟨?_,?_,fun he => ?_⟩
  · linarith only [hv.2,hprod.2,hx.1]
  · linarith only [hv.1,hprod.1,hx.2,(abs_le.mp (sum_error hk)).2,(abs_le.mp (sum_error hZ)).2]
  · rw [he,complete] at hv
    rw [hv] at hprod
    rw [abs_le]
    constructor <;> linarith only [hprod.1,hprod.2,hx.1,hx.2]

/-! ## Auxiliary bounds in the appendix -/

private theorem signed_sum {K : Finset ι} (c z : ι → ℝ)
    (h : ∀ i ∈ K, 0 ≤ z i ∧ z i ≤ t) :
    (∑ i ∈ K, min (c i) 0)*t ≤ ∑ i ∈ K, c i*z i ∧
    (∑ i ∈ K, c i*z i) ≤ (∑ i ∈ K, max (c i) 0)*t := by
  simp only [sum_mul]
  constructor <;> apply sum_le_sum <;> intro i hi
  · exact (mul_le_mul_of_nonpos_left (h i hi).2 (min_le_right _ _)).trans
      (mul_le_mul_of_nonneg_right (min_le_left _ _) (h i hi).1)
  · exact (mul_le_mul_of_nonneg_right (le_max_left _ _) (h i hi).1).trans
      (mul_le_mul_of_nonneg_left (h i hi).2 (le_max_right _ _))

/-- A fixed star of pairwise products implies all four Glover bounds.
The two sums of coefficient extrema refer to this same anchor t. -/
theorem compact_factor {K : Finset ι} (c : ι → ℝ) (hp : ∀ i ∈ K, Pair (b i) t (w i)) :
    let L := ∑ i ∈ K, min (c i) 0
    let H := ∑ i ∈ K, max (c i) 0
    let X := ∑ i ∈ K, c i*b i
    let z := ∑ i ∈ K, c i*w i
    L*t ≤ z ∧ z ≤ H*t ∧ X-H*(1-t) ≤ z ∧ z ≤ X-L*(1-t) := by
  have base (i) (hi : i ∈ K) := (pair_iff.mp (hp i hi)).2.2
  have ht := signed_sum (K := K) (t := t) c w fun i hi =>
    ⟨(base i hi).1,(base i hi).2.2.2⟩
  have hc := signed_sum (K := K) (t := 1-t) c (fun i => b i - w i) fun i hi =>
    ⟨sub_nonneg.mpr (base i hi).2.1,by linarith only [(base i hi).2.2.1]⟩
  simp only [mul_sub, sum_sub_distrib] at hc
  dsimp only
  refine ⟨ht.1,ht.2,?_,?_⟩ <;> linarith only [hc.1,hc.2]

/-- A certificate from any row multipliers and their reduced costs.
Only the row side selected by the sign is required. A zero reduced cost
does not require a finite bound on its column. -/
theorem lp_bound {R : Type*} [Fintype R] [Fintype ι] (d : ℝ) (M : R → ι → ℝ)
    (π side : R → ℝ) (c z r lo hi : ι → ℝ)
    (pos : ∀ i, 0 < π i → side i ≤ ∑ j, M i j * z j)
    (neg : ∀ i, π i < 0 → (∑ j, M i j * z j) ≤ side i)
    (hbox : ∀ j, r j ≠ 0 → z j ∈ Set.Icc (lo j) (hi j))
    (residual : ∀ j, r j = c j - ∑ i, π i * M i j) :
    d + (∑ i, π i * side i) + (∑ j, min (r j * lo j) (r j * hi j)) ≤
      d + ∑ j, c j * z j := by
  have row : (∑ i, π i * side i) ≤ ∑ i, π i * ∑ j, M i j * z j := by
    apply sum_le_sum
    intro i _
    rcases lt_trichotomy (π i) 0 with h | h | h
    · exact mul_le_mul_of_nonpos_left (neg i h) h.le
    · simp [h]
    · exact mul_le_mul_of_nonneg_left (pos i h) h.le
  have col : (∑ j, min (r j * lo j) (r j * hi j)) ≤ ∑ j, r j * z j := by
    apply sum_le_sum
    intro j _
    rcases lt_trichotomy (r j) 0 with h | h | h
    · exact (min_le_right _ _).trans (mul_le_mul_of_nonpos_left (hbox j h.ne).2 h.le)
    · simp [h]
    · exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_left (hbox j h.ne').1 h.le)
  have decomp : ∑ j, r j*z j = (∑ j, c j*z j) - ∑ i, π i * ∑ j, M i j * z j := by
    simp only [residual,sub_mul,sum_sub_distrib,sum_mul,mul_sum,mul_assoc]
    rw [sum_comm (f := fun j i => π i * (M i j * z j))]
  linarith

end Minlp.OneHotRLT
