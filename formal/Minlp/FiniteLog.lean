module

public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Algebra.BigOperators.Finsupp.Basic
public import Mathlib.Algebra.Group.Pointwise.Set.BigOperators
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Positivity

@[expose] public section

/-!
# Finite images and bounded products

The exact rows in `finite-log-images` apply to any function on a certified
finite image. A choice index need not be determined by its value. The
two-value projection below keeps all the weights fixed, even within groups
of repeated values.
-/

noncomputable section
namespace Minlp.FiniteLog
open Set Finset
open scoped Classical

variable {ι : Type*} [Fintype ι]
variable {v p z : ι → ℝ} {a b L U s t w : ℝ}

/-- The relaxed selector rows. -/
def Weights (p : ι → ℝ) := (∀ i, 0 ≤ p i) ∧ ∑ i, p i = 1

/-- Integral choices in active-index form. -/
def choice (i j : ι) : ℝ := if i = j then 1 else 0

def value (v p : ι → ℝ) := ∑ i, v i * p i

@[simp] theorem choice_value (v : ι → ℝ) (i : ι) : value v (choice i) = v i := by
  simp [value,choice]

theorem choice_weights (i : ι) : Weights (choice i) := by
  constructor
  · intro j
    unfold choice
    split <;> norm_num
  · simp [choice]

/-- All occurrences sharing an argument use the same selectors. -/
theorem shared_tables {κ : Type*} (v : ι → ℝ) (f : κ → ℝ → ℝ) (r : κ → ℝ) :
    (∃ p, (∃ i, p = choice i) ∧ s = value v p ∧ ∀ k, r k = value (f k ∘ v) p) ↔
    s ∈ Set.range v ∧ ∀ k, r k = f k s := by
  constructor
  · rintro ⟨_,⟨i,rfl⟩,rfl,h⟩
    simp only [choice_value,Function.comp_apply] at h ⊢
    exact ⟨mem_range_self _,h⟩
  · rintro ⟨⟨i,rfl⟩,h⟩
    exact ⟨choice i,⟨i,rfl⟩,(choice_value v i).symm,by simpa using h⟩

/-- Bounded products of the partition weights with a common scalar. -/
def Rows (L U : ℝ) (p : ι → ℝ) (t : ℝ) (z : ι → ℝ) :=
  (∑ i, z i) = t ∧ ∀ i, z i ∈ Icc (L*p i) (U*p i)

theorem lift (hp : Weights p) (ht : t ∈ Icc L U) :
    Rows L U p t (fun i => p i * t) := by
  refine ⟨by rw [← sum_mul,hp.2,one_mul],fun i => ?_⟩
  change p i * t ∈ Icc (L*p i) (U*p i)
  rw [mul_comm (p i)]
  exact ⟨mul_le_mul_of_nonneg_right ht.1 (hp.1 i),mul_le_mul_of_nonneg_right ht.2 (hp.1 i)⟩

theorem Rows.bounds (hz : Rows L U p t z) (hp : Weights p) : t ∈ Icc L U := by
  have hl := sum_le_sum (s := univ) fun i _ => (hz.2 i).1
  have hu := sum_le_sum (s := univ) fun i _ => (hz.2 i).2
  rw [← mul_sum,hp.2,mul_one,hz.1] at hl hu
  exact ⟨hl,hu⟩

theorem product (i : ι) (f : ℝ → ℝ) (v : ι → ℝ) (hz : Rows L U (choice i) t z) :
    (∀ j, z j = choice i j * t) ∧ value (f ∘ v) z = f (v i) * t := by
  have hzero (j : ι) (hne : j ≠ i) : z j = 0 := by
    simpa [choice,Ne.symm hne] using hz.2 j
  have hi : z i = t := by
    rw [← hz.1,sum_eq_single_of_mem i (mem_univ i) (fun j _ hj => hzero j hj)]
  constructor
  · intro j
    by_cases hj : j = i
    · simp [hj,choice,hi]
    · simp [hzero j hj,choice,Ne.symm hj]
  · unfold value
    rw [sum_eq_single_of_mem i (mem_univ i) (fun j _ hj => by rw [hzero j hj,mul_zero]), hi]
    rfl

/-- A signed quotient can be recovered from its implicit denominator row. -/
theorem quotient (v : ι → ℝ) (i : ι) (hi : v i ≠ 0) (n : ℝ) :
    (∃ z, Rows L U (choice i) t z ∧ value v z = n) ↔ t ∈ Icc L U ∧ t = n / v i := by
  constructor
  · rintro ⟨z,hz,he⟩
    have hprod : value v z = v i * t := (product i id v hz).2
    exact ⟨hz.bounds (choice_weights _), (eq_div_iff hi).mpr (by rw [mul_comm, ← hprod,he])⟩
  · rintro ⟨ht,he⟩
    have hz := lift (choice_weights i) ht
    refine ⟨_,hz,?_⟩
    have hprod : value v _ = v i * t := (product i id v hz).2
    rw [hprod,mul_comm,(eq_div_iff hi).mp he]

/-- A scalar in a scaled interval is the product of the scaling factor and
an interval element. At zero weight the scalar vanishes. -/
private theorem split_mass {P Z : ℝ} (hlu : L ≤ U) (hp : 0 ≤ P)
    (hz : Z ∈ Icc (L*P) (U*P)) : ∃ x ∈ Icc L U, Z = P*x := by
  rcases hp.eq_or_lt with rfl|hp
  · exact ⟨L,left_mem_Icc.mpr hlu,by simpa using hz⟩
  exact ⟨Z/P,⟨(le_div_iff₀ hp).mpr hz.1,(div_le_iff₀ hp).mpr hz.2⟩,
    (mul_div_cancel₀ _ hp.ne').symm⟩

abbrev Point (ι : Type*) := (ι → ℝ) × ℝ × (ι → ℝ)

def disjunction (ι : Type*) (L U : ℝ) : Set (Point ι) :=
  {x | ∃ i t, t ∈ Icc L U ∧ x = (choice i,t,fun j => choice i j * t)}

/-- The full isolated partition formulation with fractional weights. -/
theorem partition_hull :
    convexHull ℝ (disjunction ι L U) =
      {x | Weights x.1 ∧ Rows L U x.1 x.2.1 x.2.2} := by
  apply Set.Subset.antisymm
  · apply convexHull_min
    · rintro _ ⟨i,t,ht,rfl⟩
      exact ⟨choice_weights i,lift (choice_weights i) ht⟩
    · rintro ⟨p,t,z⟩ ⟨hp,hz⟩ ⟨q,u,y⟩ ⟨hq,hy⟩ α β hα hβ hab
      change Weights (α • p + β • q) ∧ Rows L U (α • p + β • q) (α*t + β*u) (α • z + β • y)
      change Weights p at hp
      change Weights q at hq
      change Rows L U p t z at hz
      change Rows L U q u y at hy
      refine ⟨⟨fun i => add_nonneg (mul_nonneg hα (hp.1 i)) (mul_nonneg hβ (hq.1 i)),?_⟩,
        ?_,fun i => ?_⟩
      · simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,sum_add_distrib,← mul_sum,hp.2,hq.2,
          mul_one,hab]
      · simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,sum_add_distrib,← mul_sum,hz.1,hy.1]
      · simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,Set.mem_Icc]
        constructor
        · linarith only [mul_le_mul_of_nonneg_left (hz.2 i).1 hα,
            mul_le_mul_of_nonneg_left (hy.2 i).1 hβ]
        · linarith only [mul_le_mul_of_nonneg_left (hz.2 i).2 hα,
            mul_le_mul_of_nonneg_left (hy.2 i).2 hβ]
  · rintro ⟨p,t,z⟩ ⟨hp,hz⟩
    change Weights p at hp
    change Rows L U p t z at hz
    have ht := hz.bounds hp
    choose x hx he using fun i => split_mass (ht.1.trans ht.2) (hp.1 i) (hz.2 i)
    refine mem_convexHull_of_exists_fintype p (fun i => (choice i,x i,fun j => choice i j * x i))
      hp.1 hp.2 (fun i => ⟨i,x i,hx i,rfl⟩) ?_
    ext j
    · simp [Prod.fst_sum,sum_apply,choice]
    · simp only [Prod.snd_sum,Prod.fst_sum]
      change ∑ i, p i * x i = t
      simp only [← he,hz.1]
    · simp [Prod.snd_sum,sum_apply,choice,he]

/-- Four planes and the certified box. -/
def McCormick (a b L U s t w : ℝ) : Prop :=
  s ∈ Icc a b ∧ t ∈ Icc L U ∧
    (w-a*t) ∈ Icc (L*(s-a)) (U*(s-a)) ∧
    (b*t-w) ∈ Icc (L*(b-s)) (U*(b-s))

private theorem mass_bounds {m : ι → ℝ} (hm : ∀ i, 0 ≤ m i) (hz : Rows L U p t z) :
    value m z ∈ Icc (L*value m p) (U*value m p) := by
  unfold value
  rw [mul_sum,mul_sum]
  constructor <;> apply sum_le_sum <;> intro i _
  · linarith only [mul_le_mul_of_nonneg_left (hz.2 i).1 (hm i)]
  · linarith only [mul_le_mul_of_nonneg_left (hz.2 i).2 (hm i)]

theorem planes (hp : Weights p) (hv : ∀ i, v i ∈ Icc a b) (hz : Rows L U p t z) :
    McCormick a b L U (value v p) t (value v z) := by
  have ha := mass_bounds (m := fun i => v i - a) (fun i => sub_nonneg.mpr (hv i).1) hz
  have hb := mass_bounds (m := fun i => b - v i) (fun i => sub_nonneg.mpr (hv i).2) hz
  simp only [value,sub_mul,sum_sub_distrib,← mul_sum,hp.2,hz.1,mul_one] at ha hb
  have hr : Rows a b p (value v p) (fun i => v i * p i) :=
    ⟨rfl,fun i =>
    ⟨mul_le_mul_of_nonneg_right (hv i).1 (hp.1 i),mul_le_mul_of_nonneg_right (hv i).2 (hp.1 i)⟩⟩
  exact ⟨hr.bounds hp,hz.bounds hp,ha,hb⟩

/-- With at most two values, fixing even the individual relaxed weights
leaves exactly the McCormick set. Zero total weight in a group needs no
division and equal endpoints are allowed. -/
theorem two_values (hp : Weights p) (hab : a ≤ b) (hv : ∀ i, v i = a ∨ v i = b) :
    (∃ z, Rows L U p t z ∧ value v z = w) ↔ McCormick a b L U (value v p) t w := by
  constructor
  · rintro ⟨z,hz,rfl⟩
    exact planes hp (fun i => (hv i).elim (fun h => h.symm ▸ left_mem_Icc.mpr hab)
      (fun h => h.symm ▸ right_mem_Icc.mpr hab)) hz
  · rintro ⟨hs,ht,ha,hb⟩
    rcases hab.eq_or_lt with rfl|hab
    · have hv' : v = fun _ => a := funext fun i => (hv i).elim id id
      subst v
      simp only [value,← mul_sum,hp.2,mul_one,sub_self,mul_zero,Set.mem_Icc] at ha
      refine ⟨_,lift hp ht,?_⟩
      rw [value, ← mul_sum, (lift hp ht).1]
      exact (sub_eq_zero.mp (le_antisymm ha.2 ha.1)).symm
    obtain ⟨x,hx,hex⟩ := split_mass (ht.1.trans ht.2) (sub_nonneg.mpr hs.2) hb
    obtain ⟨y,hy,hey⟩ := split_mass (ht.1.trans ht.2) (sub_nonneg.mpr hs.1) ha
    let z i := p i * (if v i = a then x else y)
    have h1 : b*(∑ i, z i) - value v z = b*t-w := by
      rw [hex]
      conv_rhs => lhs; lhs; rw [← mul_one b,← hp.2]
      unfold value
      rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_sub_distrib,sum_mul]
      apply sum_congr rfl
      intro i _
      rcases hv i with he|he <;> simp [z,he,hab.ne']; ring
    have h2 : value v z - a*(∑ i, z i) = w-a*t := by
      rw [hey]
      conv_rhs => lhs; rhs; rw [← mul_one a,← hp.2]
      unfold value
      rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_sub_distrib,sum_mul]
      apply sum_congr rfl
      intro i _
      rcases hv i with he|he <;> simp [z,he,hab.ne']; ring
    have he : ∑ i, z i = t := by
      apply mul_left_cancel₀ (sub_ne_zero.mpr hab.ne' : b-a ≠ 0)
      linarith only [h1,h2]
    refine ⟨z,⟨he,fun i => ?_⟩,by rw [he] at h1; linarith only [h1]⟩
    unfold z
    rw [mul_comm (p i)]
    split
    · exact ⟨mul_le_mul_of_nonneg_right hx.1 (hp.1 i),mul_le_mul_of_nonneg_right hx.2 (hp.1 i)⟩
    · exact ⟨mul_le_mul_of_nonneg_right hy.1 (hp.1 i),mul_le_mul_of_nonneg_right hy.2 (hp.1 i)⟩

/-- The isolated shared table is ideal in its own input and output coordinates. -/
theorem table_hull {κ : Type*} (v : ι → ℝ) (f : κ → ℝ → ℝ) :
    convexHull ℝ (Set.range fun i => (v i,fun k => f k (v i))) =
      {x | ∃ p, Weights p ∧ x.1 = value v p ∧ ∀ k, x.2 k = value (f k ∘ v) p} := by
  refine Set.Subset.antisymm (convexHull_min ?_ ?_) ?_
  · rintro _ ⟨i,rfl⟩
    exact ⟨choice i,choice_weights i,(choice_value v i).symm,fun k =>
      (choice_value (f k ∘ v) i).symm⟩
  · rintro ⟨s,r⟩ ⟨p,hp,hs,hr⟩ ⟨t,y⟩ ⟨q,hq,ht,hy⟩ α β hα hβ hab
    have eq (g : ι → ℝ) : value g (α • p + β • q) = α*value g p + β*value g q := by
      unfold value
      rw [mul_sum,mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
      ring
    refine ⟨α • p + β • q,⟨fun i => add_nonneg (mul_nonneg hα (hp.1 i))
      (mul_nonneg hβ (hq.1 i)),?_⟩,?_,fun k => ?_⟩
    · simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,sum_add_distrib,← mul_sum,hp.2,hq.2,
        mul_one,hab]
    · rw [eq,← hs,← ht]
      rfl
    · rw [eq,← hr,← hy]
      rfl
  · rintro ⟨s,r⟩ ⟨p,hp,hs,hr⟩
    refine mem_convexHull_of_exists_fintype p (fun i => (v i, fun k => f k (v i)))
      hp.1 hp.2 (fun i => mem_range_self i) ?_
    ext k
    · simpa [value,Prod.fst_sum,mul_comm] using hs.symm
    · simpa [value,Prod.snd_sum,sum_apply,mul_comm] using (hr k).symm

section Tolerance

/-- Widen the integer box before enumerating choices. -/
theorem canonical_box {l u x β η : ℝ} {k : ℤ} (hx : x ∈ Icc (l-β) (u+β))
    (hk : |x-k| ≤ η) : ⌈l-β-η⌉ ≤ k ∧ k ≤ ⌊u+β+η⌋ := by
  exact ⟨Int.ceil_le.mpr (by linarith [hx.1,(abs_le.mp hk).2]),
    Int.le_floor.mpr (by linarith [hx.2,(abs_le.mp hk).1])⟩

/-- Componentwise radii include unequal allowances for the source variables. -/
theorem value_error (a : ι → ℝ) {x k η : ι → ℝ} (hk : ∀ i, |x i - k i| ≤ η i) :
    |value a x - value a k| ≤ ∑ i, |a i| * η i := by
  unfold value
  rw [← sum_sub_distrib]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i _
  rw [← mul_sub,abs_mul]
  exact mul_le_mul_of_nonneg_left (hk i) (abs_nonneg _)

/-- The carrier definition may itself have a nonzero accepted residual. -/
theorem carrier_radius {α ρ d s : ℝ} (hα : α ≠ 0) (c : ι → ℝ) {x k η : ι → ℝ}
    (hk : ∀ i, |x i - k i| ≤ η i) (hr : |α*s + value c x - d| ≤ ρ) :
    |s - (d-value c k)/α| ≤ (ρ + ∑ i, |c i| * η i)/|α| := by
  rw [le_div_iff₀ (abs_pos.mpr hα),← abs_mul,sub_mul,div_mul_cancel₀ _ hα]
  rw [show s*α - (d-value c k) = (α*s+value c x-d) - (value c x-value c k) by ring]
  exact (abs_sub _ _).trans (add_le_add hr (value_error c hk))

/-- The unnormalized row margin proves at most one canonical bit.
With the lower certificate it proves exactly one. -/
theorem packing_margin {c ρ ρ' : ℝ} {x η : ι → ℝ} {k : ι → ℤ} (hc : 0 < c)
    (hk : ∀ i, |x i - (k i : ℝ)| ≤ η i)
    (hupper : c * (∑ i, x i) ≤ c + ρ) (hu : ρ < c * (1 - ∑ i, η i)) :
    (∑ i, k i) ≤ 1 ∧
    (c - ρ' ≤ c * (∑ i, x i) → ρ' < c * (1 - ∑ i, η i) → (∑ i, k i) = 1) := by
  have he := value_error (fun _ : ι => 1) hk
  simp only [value,abs_one,one_mul,← Int.cast_sum] at he
  obtain ⟨hlo,hhi⟩ := abs_le.mp he
  have h2 : ((∑ i, k i : ℤ) : ℝ) < 2 := by
    apply lt_of_mul_lt_mul_left _ hc.le
    linarith only [hu,hupper,mul_le_mul_of_nonneg_left hlo hc.le]
  have h2' : (∑ i, k i) < 2 := by exact_mod_cast h2
  refine ⟨by omega,fun hlower hl => ?_⟩
  have h0 : (0 : ℝ) < (∑ i, k i : ℤ) := by
    apply lt_of_mul_lt_mul_left _ hc.le
    linarith only [hl,hlower,mul_le_mul_of_nonneg_left hhi hc.le]
  have h0' : 0 < (∑ i, k i) := by exact_mod_cast h0
  omega

/-- The storage charge works for any positive scale, even if a stored
coefficient is zero. -/
theorem stored_row {a A x B : ι → ℝ} (hx : ∀ i, |x i| ≤ B i) {c : ℝ} (hc : 0 < c)
    (h : value a x ∈ Icc L U) :
    let E := ∑ i, |A i - c*a i| * B i
    value A x ∈ Icc (c*L-E) (c*U+E) := by
  have herr : |value A x - c*value a x| ≤ ∑ i, |A i - c*a i| * B i := by
    unfold value
    rw [mul_sum,← sum_sub_distrib]
    apply (abs_sum_le_sum_abs _ _).trans
    apply sum_le_sum
    intro i _
    rw [← mul_assoc,← sub_mul,abs_mul]
    exact mul_le_mul_of_nonneg_left (hx i) (abs_nonneg _)
  constructor
  · linarith only [(abs_le.mp herr).1,mul_le_mul_of_nonneg_left h.1 hc.le]
  · linarith only [(abs_le.mp herr).2,mul_le_mul_of_nonneg_left h.2 hc.le]

/-- A conditional table uses the actual source function value throughout
the selected neighborhood. -/
theorem table_band (i : ι) {δ : ℝ} {l u : ι → ℝ} {f : ℝ → ℝ}
    (hs : |s - value v (choice i)| ≤ δ)
    (henclose : ∀ j x, |x - v j| ≤ δ → f x ∈ Icc (l j) (u j)) :
    f s ∈ Icc (value l (choice i)) (value u (choice i)) := by
  simp only [choice_value] at hs ⊢
  exact henclose i s hs

/-- Even a nominally nonnegative factor may be slightly negative. The
extra width times the violation allowance protects both sides. -/
theorem product_band (i : ι) {β W y : ℝ} {l u : ι → ℝ}
    (ht : -β ≤ t) (hβ : 0 ≤ β) (hy : y ∈ Icc (l i) (u i)) (hw : u i - l i ≤ W)
    (hz : Rows L U (choice i) t z) :
    y*t ∈ Icc (value l z - W*β) (value u z + W*β) := by
  have hl : value l z = l i * t := (product i id l hz).2
  have hu : value u z = u i * t := (product i id u hz).2
  rw [hl,hu]
  have hbt := sub_nonneg.mpr ht
  constructor
  · linarith only [mul_nonneg (sub_nonneg.mpr hy.1) hbt,
      mul_le_mul_of_nonneg_right (show y-l i ≤ W by linarith [hy.2]) hβ]
  · linarith only [mul_nonneg (sub_nonneg.mpr hy.2) hbt,
      mul_le_mul_of_nonneg_right (show u i-y ≤ W by linarith [hy.1]) hβ]

/-- Error when a product of actual square roots uses nominal root tables. -/
theorem root_band {u v a b A B ea eb : ℝ} (hu : 0 ≤ u)
    (ha : |Real.sqrt u - a| ≤ ea) (hb : |Real.sqrt v - b| ≤ eb)
    (ha' : |a| ≤ A) (hb' : |b| ≤ B) :
    |Real.sqrt (u*v)-a*b| ≤ A*eb + B*ea + ea*eb := by
  rw [Real.sqrt_mul hu]
  have eq (x y : ℝ) : x*y-a*b = (a*(y-b)+b*(x-a))+(x-a)*(y-b) := by ring
  rw [eq]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans ?_) ?_)
  · rw [abs_mul,abs_mul]
    exact add_le_add (mul_le_mul ha' hb (abs_nonneg _) ((abs_nonneg _).trans ha'))
      (mul_le_mul hb' ha (abs_nonneg _) ((abs_nonneg _).trans hb'))
  · rw [abs_mul]
    exact mul_le_mul ha hb (abs_nonneg _) ((abs_nonneg _).trans ha)

/-- No sign assumption on the quotient or denominator. -/
theorem quotient_band {δ M n : ℝ} (hs : s ≠ 0) (i : ι)
    (hc : |s - v i| ≤ δ) (hm : |n/s| ≤ M) (hz : Rows L U (choice i) (n/s) z) :
    |value v z - n| ≤ δ*M := by
  have he : value v z = v i * (n/s) := (product i id v hz).2
  rw [he,show v i * (n/s) - n = (v i-s)*(n/s) by rw [sub_mul,mul_div_cancel₀ _ hs],
    abs_mul,abs_sub_comm]
  exact mul_le_mul hc hm (abs_nonneg _) ((abs_nonneg _).trans hc)

/-- Simultaneous lifting of all the installed rows. For each accepted source
point, `hnom` certifies the nominal bands at a common real lift. Each row is
affine in new auxiliaries and can depend arbitrarily on the source point.
The discrepancy in the installed activity at the rounded lift includes
export, evaluation and storage. The source checks and objective are retained. -/
theorem numerical_lift {X R : Type*} (accepted : X → Prop) (objective : X → ℝ)
    (base : X → R → ℝ) (coeff : R → ι → ℝ) (lo hi pad err : R → ℝ)
    (realLift rounded : X → ι → ℝ) (γ : ι → ℝ) (installed : X → (ι → ℝ) → R → ℝ)
    (hnom : ∀ x, accepted x → ∀ r,
      base x r + value (coeff r) (realLift x) ∈ Icc (lo r) (hi r))
    (hround : ∀ x, accepted x → ∀ i, |rounded x i - realLift x i| ≤ γ i)
    (himpl : ∀ x, accepted x → ∀ r,
      |installed x (rounded x) r - (base x r + value (coeff r) (rounded x))| ≤ err r)
    (hpad : ∀ r, err r + ∑ i, |coeff r i| * γ i ≤ pad r) :
    {q : X × ℝ | ∃ y, accepted q.1 ∧ objective q.1 = q.2 ∧
      ∀ r, installed q.1 y r ∈ Icc (lo r-pad r) (hi r+pad r)} =
    {q : X × ℝ | accepted q.1 ∧ objective q.1 = q.2} := by
  ext ⟨x,f⟩
  constructor
  · rintro ⟨y,hx,he,_⟩
    exact ⟨hx,he⟩
  · rintro ⟨hx,he⟩
    refine ⟨rounded x,hx,he,fun r => ?_⟩
    have h₁ := abs_le.mp (value_error (coeff r) (hround x hx))
    have h₂ := abs_le.mp (himpl x hx r)
    have h₃ := hnom x hx r
    change installed x (rounded x) r ∈ Set.Icc _ _
    exact ⟨by linarith only [h₁.1,h₂.1,h₃.1,hpad r],by linarith only [h₁.2,h₂.2,h₃.2,hpad r]⟩

end Tolerance

open scoped Pointwise in
/-- Independent-box convolution is a finite Minkowski sum. This
characterization also covers empty boxes and zero coefficients. -/
theorem convolution (c : ℝ) (a : ι → ℝ) (l u : ι → ℤ) :
    s - c ∈ ∑ i, (fun n : ℤ => a i * n) '' Set.Icc (l i) (u i) ↔
      ∃ k : ι → ℤ, (∀ i, k i ∈ Set.Icc (l i) (u i)) ∧
        s = c + ∑ i, a i * k i := by
  rw [Set.mem_fintype_sum]
  constructor
  · rintro ⟨g,hg,he⟩
    choose k hk hk' using hg
    refine ⟨k,hk,?_⟩
    simp only [hk']
    linarith only [he]
  · rintro ⟨k,hk,rfl⟩
    exact ⟨fun i => a i * k i,fun i => ⟨k i,hk i,rfl⟩,by ring⟩

/-- One implicit base state completes an at-most-one group. The affine
link stays valid for fractional nonnegative weights as well. -/
theorem base_choice (c : ℝ) (v : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i ≤ 1) :
    let q := fun i : Option ι => i.elim (1-∑ j, p j) p
    Weights q ∧ value (fun i : Option ι => i.elim c v) q =
      c + ∑ i, (v i-c)*p i := by
  refine ⟨⟨?_,?_⟩,?_⟩
  · rintro (_|i)
    · exact sub_nonneg.mpr hs
    · exact hp i
  · simp [Fintype.sum_option]
  · simp only [value,Fintype.sum_option,Option.elim_none,Option.elim_some,sub_mul,
      sum_sub_distrib,← mul_sum]
    ring

/-- The scaled integer table avoids division of the individual stored
coefficients. -/
theorem scaled (N : ι → ℤ) {D : ℤ} (hD : D ≠ 0) :
    s = value (fun i => (N i : ℝ) / D) p ↔ (D : ℝ)*s = value (fun i => (N i : ℝ)) p := by
  have hd : (D : ℝ) ≠ 0 := by exact_mod_cast hD
  rw [← mul_right_inj' hd,value,value,mul_sum]
  simp only [← mul_assoc,mul_div_cancel₀ _ hd]

/-- Convert a certified nonnegative integer count into the active index.
Mathlib's one-term support theorem supplies the single active entry. -/
theorem integer_choice {k : ι → ℤ} (hk : ∀ i, 0 ≤ k i) (hs : ∑ i, k i = 1) :
    ∃ i, (fun j => (k j : ℝ)) = choice i := by
  have hsum : (∑ j, (k j).toNat) = 1 := by
    have hcast : ((∑ j, (k j).toNat : ℕ) : ℤ) = 1 := by
      simp only [Nat.cast_sum,Int.toNat_of_nonneg (hk _),hs]
    exact_mod_cast hcast
  rw [← Finsupp.equivFunOnFinite_symm_sum,Finsupp.sum_eq_one_iff] at hsum
  obtain ⟨i,hi⟩ := hsum
  refine ⟨i,funext fun j => ?_⟩
  have he : (k j).toNat = (Finsupp.single i 1 : ι →₀ ℕ) j := DFunLike.congr_fun hi j
  have hj : (k j : ℝ) = ((k j).toNat : ℝ) := by
    exact_mod_cast (Int.toNat_of_nonneg (hk j)).symm
  rw [hj,he,Finsupp.single_apply,choice]
  split <;> simp

/-- Widen both affine sides of a conditional unary band. The accepted
source bits themselves need neither be nonnegative nor sum to one. -/
theorem unary_band {x k η : ι → ℝ} (hk : ∀ i, |x i-k i| ≤ η i)
    (a b : ι → ℝ) {l u y : ℝ} (hy : y ∈ Icc (l+value a k) (u+value b k)) :
    y ∈ Icc (l + value a x - ∑ i, |a i| * η i)
      (u + value b x + ∑ i, |b i| * η i) :=
  ⟨by linarith only [hy.1,(abs_le.mp (value_error a hk)).2],
   by linarith only [hy.2,(abs_le.mp (value_error b hk)).1]⟩

/-- A fixed linear row activity determines the graph-output movement
exactly when only one other coordinate moves. -/
theorem amplification {ch cj dh dj : ℝ} (hc : ch ≠ 0) (h : ch*dh+cj*dj = 0) :
    |dh| = |cj| / |ch| * |dj| := by
  have he : dh = -(cj*dj)/ch := (eq_div_iff hc).mpr (by linarith)
  rw [he,abs_div,abs_neg,abs_mul,div_mul_eq_mul_div]

end Minlp.FiniteLog
