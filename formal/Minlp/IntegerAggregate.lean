module

public import Mathlib.Analysis.Convex.Combination
public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.RingTheory.Int.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Integer intervals and the integer hull of an aligned quadratic side

See `report/topics/integer-aggregate-row/method.tex`. The input is the expanded
rational polynomial after moving the selected side to the left. The interval uses
integer square root and Euclidean division throughout.
-/

namespace Minlp.IntegerAggregate
open Finset

def disc (a b e : ℤ) : ℤ := b ^ 2 - 4 * a * e

def radius (a b e : ℤ) : ℤ := (disc a b e).toNat.sqrt

/-- Negative floor of the negated quotient implements the ceiling. -/
def lower (a b e : ℤ) : ℤ := -((b + radius a b e) / (2 * a))

def upper (a b e : ℤ) : ℤ := (-b + radius a b e) / (2 * a)

private theorem sq_iff (z D : ℤ) :
    z ^ 2 ≤ D ↔ 0 ≤ D ∧ |z| ≤ (D.toNat.sqrt : ℤ) := by
  by_cases hD : 0 ≤ D
  · rw [and_iff_right hD, ← Int.natCast_natAbs, Nat.cast_le, Nat.le_sqrt',
      ← Nat.cast_le (α := ℤ), Nat.cast_pow, Int.natCast_natAbs, sq_abs, Int.toNat_of_nonneg hD]
  · exact iff_of_false (fun h => hD ((sq_nonneg z).trans h)) (fun h => hD h.1)

theorem interval {a : ℤ} (ha : 0 < a) (b e t : ℤ) :
    a * t ^ 2 + b * t + e ≤ 0 ↔
      0 ≤ disc a b e ∧ t ∈ Set.Icc (lower a b e) (upper a b e) := by
  have h2 : 0 < 2 * a := by omega
  have h4 : 0 < 4 * a := by omega
  have eq : 4 * a * (a * t ^ 2 + b * t + e) = (2 * a * t + b) ^ 2 - disc a b e := by
    unfold disc
    ring
  rw [← mul_le_mul_iff_right₀ h4, mul_zero, eq, sub_nonpos, sq_iff, abs_le,
    Set.mem_Icc, lower, upper, neg_le (b := t),
    Int.le_ediv_iff_mul_le h2, Int.le_ediv_iff_mul_le h2]
  unfold radius
  exact and_congr_right fun _ => by
    constructor <;> rintro ⟨hl, hu⟩ <;> constructor <;> linarith

/-- The continuous interval before rounding. -/
theorem real_interval {a b e : ℤ} (ha : 0 < a) (hD : 0 ≤ disc a b e) (t : ℝ) :
    (a : ℝ) * t ^ 2 + b * t + e ≤ 0 ↔
      t ∈ Set.Icc ((-b - √(disc a b e : ℝ)) / (2 * (a : ℝ)))
        ((-b + √(disc a b e : ℝ)) / (2 * (a : ℝ))) := by
  have h2 := mul_pos (show (0 : ℝ) < 2 by norm_num) (Int.cast_pos.mpr ha)
  have h4 := mul_pos (show (0 : ℝ) < 4 by norm_num) (Int.cast_pos.mpr ha)
  have eq : 4 * (a : ℝ) * (a * t ^ 2 + b * t + e) =
      (2 * (a : ℝ) * t + b) ^ 2 - (disc a b e : ℝ) := by
    simp only [disc, Int.cast_sub, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    ring
  rw [← mul_le_mul_iff_right₀ h4, mul_zero, eq, sub_nonpos,
    Real.sq_le (Int.cast_nonneg hD), Set.mem_Icc, div_le_iff₀ h2, le_div_iff₀ h2]
  constructor <;> rintro ⟨hl, hu⟩ <;> constructor <;> linarith

/-- The integer-only formulas compute the Chvátal–Gomory rounding of both bounds. -/
theorem rounded_roots {a b e : ℤ} (ha : 0 < a) (hD : 0 ≤ disc a b e) :
    lower a b e = ⌈(-b - √(disc a b e : ℝ)) / (2 * (a : ℝ))⌉ ∧
    upper a b e = ⌊(-b + √(disc a b e : ℝ)) / (2 * (a : ℝ))⌋ := by
  have hr : ⌊√(disc a b e : ℝ)⌋ = radius a b e := by
    rw [radius, ← Real.floor_real_sqrt_eq_nat_sqrt, ← Int.cast_natCast, Int.toNat_of_nonneg hD]
  have h2 : 0 ≤ 2 * a := by omega
  have he : 2 * (a : ℝ) = ((2 * a : ℤ) : ℝ) := by simp
  rw [he, ← neg_add', neg_div, Int.ceil_neg, Int.floor_div_cast_of_nonneg h2,
    Int.floor_intCast_add, ← Int.cast_neg, Int.floor_div_cast_of_nonneg h2,
    Int.floor_intCast_add, hr]
  exact ⟨rfl, rfl⟩

/-- The pivot and the exact coefficient tests on the expanded side. -/
structure Row (I : Type*) where
  M : I → I → ℚ
  d : I → ℚ
  c : ℚ
  p : I
  pos : 0 < M p p
  rankOne : ∀ i j, M i j = M p p * (M p i / M p p) * (M p j / M p p)
  aligned : ∀ i, d i = d p * (M p i / M p p)

variable {I : Type*}

def total [Fintype I] (w x : I → ℤ) : ℤ := ∑ i, w i * x i

def embed (K : Type*) [Ring K] (x : I → ℤ) : I → K := fun i => x i

theorem total_cast [Fintype I] (K : Type*) [CommRing K] (w x : I → ℤ) :
    (total w x : K) = ∑ i, (w i : K) * embed K x i := by
  simp [total, embed]

theorem realizes [Fintype I] (w : I → ℤ) (hw : univ.gcd w = 1) (k : ℤ) :
    ∃ x, total w x = k := by
  obtain ⟨z, hz⟩ := gcd_eq_sum_mul univ w
  refine ⟨fun i => z i * k, ?_⟩
  simp only [total, ← mul_assoc, ← sum_mul, ← hz, hw, one_mul]

namespace Row
variable (R : Row I)

/-- For an expanded positive square and aligned linear term, every nonzero
coordinate of the original linear form is a valid pivot. -/
def ofSquare (M : I → I → ℚ) (d : I → ℚ) (c : ℚ) (v : I → ℚ) (p : I)
    {α β : ℚ} (ha : 0 < α) (hp : v p ≠ 0)
    (hM : ∀ i j, M i j = α * v i * v j) (hd : ∀ i, d i = β * v i) : Row I where
  M := M
  d := d
  c := c
  p := p
  pos := by
    rw [hM, mul_assoc, ← pow_two]
    exact mul_pos ha (sq_pos_of_ne_zero hp)
  rankOne i j := by
    simp only [hM]
    field_simp
  aligned i := by
    simp only [hd, hM]
    field_simp

/-- Opposite sides cannot both pass the pivot test and alignment checks. -/
theorem no_opposite (S : Row I) (h : ∀ i j, S.M i j = -R.M i j) : False := by
  have hn : 0 ≤ R.M S.p S.p := by
    rw [R.rankOne, mul_assoc]
    exact mul_nonneg R.pos.le (mul_self_nonneg _)
  exact S.pos.not_ge ((h _ _).trans_le (neg_nonpos.mpr hn))

def ratio (i : I) : ℚ := R.M R.p i / R.M R.p R.p

variable [Fintype I]

def L : ℕ := univ.lcm fun i => (R.ratio i).den

def raw (i : I) : ℤ := (R.ratio i).num * ↑(R.L / (R.ratio i).den)

def g : ℤ := univ.gcd R.raw

def w (i : I) : ℤ := R.raw i / R.g

theorem L_pos : 0 < R.L :=
  Nat.pos_of_ne_zero (lcm_ne_zero_iff.mpr fun i _ => (Rat.den_pos (R.ratio i)).ne')

theorem raw_eq (i : I) : (R.raw i : ℚ) = R.ratio i * R.L := by
  have h : (R.ratio i).den ∣ R.L := dvd_lcm (f := fun j => (R.ratio j).den) (mem_univ i)
  rw [raw, Int.cast_mul, Int.cast_natCast, ← Rat.mul_den_eq_num, mul_assoc, ← Nat.cast_mul,
    Nat.mul_div_cancel' h]

private theorem pivot_ne : R.raw R.p ≠ 0 := by
  have h := R.raw_eq R.p
  rw [ratio, div_self R.pos.ne', one_mul] at h
  exact fun he => R.L_pos.ne' (by simpa [he] using h.symm)

theorem g_pos : 0 < R.g :=
  lt_of_le_of_ne Finset.Int.finsetGcd_nonneg
    (gcd_ne_zero_iff.mpr ⟨_, mem_univ _, R.pivot_ne⟩).symm

theorem primitive : univ.gcd R.w = 1 := gcd_div_eq_one (mem_univ _) R.pivot_ne

def scale : ℚ := R.g / (R.L : ℚ)

theorem ratio_eq (i : I) : R.ratio i = R.scale * R.w i := by
  have hw : R.g * R.w i = R.raw i := Int.mul_ediv_cancel' (gcd_dvd (mem_univ i))
  rw [scale, div_mul_eq_mul_div, ← Int.cast_mul, hw, R.raw_eq,
    mul_div_cancel_right₀ _ (Nat.cast_ne_zero.mpr R.L_pos.ne')]

def A : ℚ := R.M R.p R.p * R.scale ^ 2

def B : ℚ := R.d R.p * R.scale

theorem A_pos : 0 < R.A :=
  mul_pos R.pos (pow_pos (div_pos (Int.cast_pos.mpr R.g_pos) (Nat.cast_pos.mpr R.L_pos)) _)

variable {K : Type*} [Field K] [CharZero K]

def eval (x : I → K) : K :=
  (∑ i, ∑ j, R.M i j * x i * x j) + (∑ i, R.d i * x i) + R.c

/-- The reduction is a polynomial identity, even away from the lattice. -/
theorem aggregate (x : I → K) :
    R.eval x = R.A * (∑ i, R.w i * x i) ^ 2 + R.B * (∑ i, R.w i * x i) + R.c := by
  unfold eval
  congr 2
  · rw [pow_two, sum_mul_sum, mul_sum]
    refine sum_congr rfl fun i _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun j _ => ?_
    have h : R.M i j = R.M R.p R.p * R.ratio i * R.ratio j := R.rankOne i j
    rw [h, R.ratio_eq, R.ratio_eq, A]
    simp only [Rat.cast_mul, Rat.cast_pow, Rat.cast_intCast]
    ring
  · rw [mul_sum]
    refine sum_congr rfl fun i _ => ?_
    have h : R.d i = R.d R.p * R.ratio i := R.aligned i
    rw [h, R.ratio_eq, B]
    simp only [Rat.cast_mul, Rat.cast_intCast]
    ring

/- Clear all three denominators by their product. -/
def a : ℤ := R.A.num * R.B.den * R.c.den
def b : ℤ := R.B.num * R.A.den * R.c.den
def e : ℤ := R.c.num * R.A.den * R.B.den

def factor : ℚ := (R.A.den : ℚ) * R.B.den * R.c.den

theorem factor_pos : 0 < R.factor :=
  mul_pos (mul_pos (Nat.cast_pos.mpr R.A.den_pos) (Nat.cast_pos.mpr R.B.den_pos))
    (Nat.cast_pos.mpr R.c.den_pos)

private theorem coefficients :
    (R.a : ℚ) = R.factor * R.A ∧ (R.b : ℚ) = R.factor * R.B ∧ (R.e : ℚ) = R.factor * R.c := by
  simp only [factor, a, b, e, Int.cast_mul, Int.cast_natCast, ← Rat.mul_den_eq_num]
  exact ⟨by ring, by ring, by ring⟩

theorem a_pos : 0 < R.a := by
  rw [← Int.cast_pos (R := ℚ), R.coefficients.1]
  exact mul_pos R.factor_pos R.A_pos

theorem scaled_eval (x : I → K) :
    (R.factor : K) * R.eval x =
      R.a * (∑ i, (R.w i : K) * x i) ^ 2 + R.b * (∑ i, (R.w i : K) * x i) + R.e := by
  rw [R.aggregate]
  have ha := congrArg (fun q : ℚ => (q : K)) R.coefficients.1
  have hb := congrArg (fun q : ℚ => (q : K)) R.coefficients.2.1
  have he := congrArg (fun q : ℚ => (q : K)) R.coefficients.2.2
  simp only [Rat.cast_intCast, Rat.cast_mul] at ha hb he
  rw [ha, hb, he]
  ring

theorem clear_denominators (x : I → ℤ) :
    R.eval (embed ℚ x) ≤ 0 ↔ R.a * total R.w x ^ 2 + R.b * total R.w x + R.e ≤ 0 := by
  rw [← mul_le_mul_iff_right₀ R.factor_pos, mul_zero, ← Rat.cast_id R.factor,
    R.scaled_eval, ← total_cast, ← Int.cast_le (R := ℚ)]
  simp only [Int.cast_zero, Int.cast_add, Int.cast_mul, Int.cast_pow]

/-- Exact equivalence for the selected side at every integer point. -/
theorem valid (x : I → ℤ) :
    R.eval (embed ℚ x) ≤ 0 ↔ 0 ≤ disc R.a R.b R.e ∧
      total R.w x ∈ Set.Icc (lower R.a R.b R.e) (upper R.a R.b R.e) := by
  rw [R.clear_denominators, interval R.a_pos]

/-- Without variable bounds, every value in the computed interval is attained. -/
theorem attainable (k : ℤ) :
    (∃ x, R.eval (embed ℚ x) ≤ 0 ∧ total R.w x = k) ↔
      0 ≤ disc R.a R.b R.e ∧ k ∈ Set.Icc (lower R.a R.b R.e) (upper R.a R.b R.e) := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact (R.valid x).mp hx
  · intro hk
    obtain ⟨x, hx⟩ := realizes R.w R.primitive k
    exact ⟨x, (R.valid x).mpr (hx.symm ▸ hk), hx⟩

theorem infeasible (h : disc R.a R.b R.e < 0 ∨ upper R.a R.b R.e < lower R.a R.b R.e) :
    ¬ ∃ x : I → ℤ, R.eval (embed ℚ x) ≤ 0 := by
  rintro ⟨x, hx⟩
  obtain ⟨hD, hl, hu⟩ := (R.valid x).mp hx
  exact h.elim hD.not_gt (hl.trans hu).not_gt

end Row

noncomputable section

variable [Fintype I]

private theorem lattice_hull (x : I → ℝ) :
    x ∈ convexHull ℝ (Set.range (embed ℝ (I := I))) := by
  let Z := Set.range ((↑) : ℤ → ℝ)
  have hx : x ∈ convexHull ℝ (Set.univ.pi fun _ => Z) := by
    refine mem_convexHull_pi fun i _ => ?_
    exact (convex_convexHull ℝ Z).ordConnected.out
      (subset_convexHull ℝ Z ⟨⌊x i⌋, rfl⟩)
      (subset_convexHull ℝ Z ⟨⌈x i⌉, rfl⟩)
      ⟨Int.floor_le _, Int.le_ceil _⟩
  refine convexHull_mono ?_ hx
  intro y hy
  choose z hz using Set.mem_univ_pi.mp hy
  exact ⟨z, funext hz⟩

/-- Real extension of the integer aggregate. -/
def weight (w : I → ℤ) : (I → ℝ) →ₗ[ℝ] ℝ where
  toFun x := ∑ i, (w i : ℝ) * x i
  map_add' x y := by simp [mul_add, sum_add_distrib]
  map_smul' c x := by simp [mul_sum, mul_left_comm]

theorem weight_embed (w x : I → ℤ) : weight w (embed ℝ x) = total w x :=
  (total_cast ℝ w x).symm

/-- The bounds on the continuous row give the cuts by `rounded_roots`. -/
theorem Row.continuous_interval (R : Row I) (hD : 0 ≤ disc R.a R.b R.e) (x : I → ℝ) :
    R.eval x ≤ 0 ↔ weight R.w x ∈
      Set.Icc ((-R.b - √(disc R.a R.b R.e : ℝ)) / (2 * (R.a : ℝ)))
        ((-R.b + √(disc R.a R.b R.e : ℝ)) / (2 * (R.a : ℝ))) := by
  rw [← mul_le_mul_iff_right₀ (Rat.cast_pos.mpr R.factor_pos : (0 : ℝ) < ↑R.factor), mul_zero,
    R.scaled_eval]
  exact real_interval R.a_pos hD (weight R.w x)

/-- A Bézout vector gives a linear map that sends each integer pair
`(k,y)` to an integer point of the slice with aggregate `k`. Every point
of the real slab is fixed by this map on pairing it with its aggregate. -/
theorem hull (w : I → ℤ) (hw : univ.gcd w = 1) (l u : ℤ) :
    convexHull ℝ (embed ℝ '' {x | total w x ∈ Set.Icc l u}) =
      {x | weight w x ∈ Set.Icc (l : ℝ) (u : ℝ)} := by
  apply Set.Subset.antisymm
  · refine convexHull_min ?_ ((convex_Icc _ _).linear_preimage (weight w))
    rintro _ ⟨x, hx, rfl⟩
    change weight w (embed ℝ x) ∈ Set.Icc (l : ℝ) (u : ℝ)
    rw [weight_embed]
    exact ⟨Int.cast_le.mpr hx.1, Int.cast_le.mpr hx.2⟩
  intro x hx
  have hlu : l ≤ u := Int.cast_le.mp (hx.1.trans hx.2)
  let T := ((↑) : ℤ → ℝ) '' Set.Icc l u
  have ht : weight w x ∈ convexHull ℝ T :=
    (convex_convexHull ℝ T).ordConnected.out
      (subset_convexHull ℝ T ⟨l, Set.left_mem_Icc.mpr hlu, rfl⟩)
      (subset_convexHull ℝ T ⟨u, Set.right_mem_Icc.mpr hlu, rfl⟩) hx
  obtain ⟨z, hz⟩ := realizes w hw 1
  have h1 : weight w (embed ℝ z) = 1 := by rw [weight_embed, hz, Int.cast_one]
  let S := LinearMap.snd ℝ ℝ (I → ℝ)
  let P := S + (LinearMap.fst ℝ ℝ (I → ℝ) - (weight w).comp S).smulRight (embed ℝ z)
  have hp (k : ℝ) (y : I → ℝ) : P (k, y) = y + (k - weight w y) • embed ℝ z := rfl
  have hm : x ∈ P '' convexHull ℝ (T ×ˢ Set.range (embed ℝ (I := I))) :=
    ⟨(weight w x, x), mk_mem_convexHull_prod ht (lattice_hull x), by simp [hp]⟩
  rw [P.image_convexHull] at hm
  refine convexHull_mono ?_ hm
  rintro _ ⟨⟨_, _⟩, ⟨⟨k, hk, rfl⟩, ⟨y, rfl⟩⟩, rfl⟩
  let v := y + (k - total w y) • z
  have hv : embed ℝ v = P ((k : ℝ), embed ℝ y) := by
    rw [hp, weight_embed]
    ext i
    simp [v, embed]
  refine ⟨v, ?_, hv⟩
  have hvk : total w v = k := by
    apply Int.cast_injective (α := ℝ)
    rw [← weight_embed, hv, hp, map_add, map_smul, h1, smul_eq_mul, mul_one]
    ring
  change total w v ∈ Set.Icc l u
  rwa [hvk]

/-- Hull of the integer solutions without bounds or other constraints.
The discriminant test is still needed, even for the hull. -/
theorem Row.hull (R : Row I) (hD : 0 ≤ disc R.a R.b R.e) :
    convexHull ℝ (embed ℝ '' {x | R.eval (embed ℚ x) ≤ 0}) =
      {x | weight R.w x ∈ Set.Icc (lower R.a R.b R.e : ℝ) (upper R.a R.b R.e : ℝ)} := by
  have he : {x | R.eval (embed ℚ x) ≤ 0} =
      {x | total R.w x ∈ Set.Icc (lower R.a R.b R.e) (upper R.a R.b R.e)} :=
    Set.ext fun x => (R.valid x).trans (and_iff_right hD)
  rw [he, IntegerAggregate.hull R.w R.primitive]

end

end Minlp.IntegerAggregate
