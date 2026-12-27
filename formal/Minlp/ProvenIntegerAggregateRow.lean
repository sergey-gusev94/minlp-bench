module

public import Minlp.IntegerAggregate
public import Mathlib.Data.Rat.Lemmas

@[expose] public section

/-!
# A primitive direction and sharp support bounds for an aligned side

The pivot ratio is one. Clearing the least common denominator therefore
already yields a primitive vector. A Bézout vector then realizes every
real value between the two roots on the continuous side. Recognition
requires checking the coefficients at only one positive pivot.
-/

noncomputable section
namespace Minlp.IntegerAggregate.Row

open Finset

variable {I : Type*} [Fintype I] (R : Row I)

/-- With reduced ratios and their least common denominator, the gcd
normalization in the aggregate lemma leaves every coefficient unchanged. -/
theorem g_eq_one : R.g = 1 := by
  have rp : R.ratio R.p = 1 := div_self R.pos.ne'
  have eq : R.g * R.w R.p = R.L := by
    apply Int.cast_injective (α := ℚ)
    rw [show R.g * R.w R.p = R.raw R.p from Int.mul_ediv_cancel' (gcd_dvd (mem_univ R.p)),
      R.raw_eq, rp, one_mul, Int.cast_natCast]
  have hp : 0 < R.w R.p := pos_of_mul_pos_right
    (eq.trans_gt (Int.natCast_pos.mpr R.L_pos)) R.g_pos.le
  have hd : R.L ∣ (R.w R.p).natAbs := by
    refine lcm_dvd fun i _ => ?_
    have h : R.ratio i = (R.w i : ℚ) / R.w R.p := by
      apply (eq_div_iff (Int.cast_ne_zero.mpr hp.ne')).mpr
      have h1 := (R.ratio_eq R.p).symm.trans rp
      rw [R.ratio_eq, mul_right_comm, h1, one_mul]
    rw [h, Rat.intCast_div_eq_divInt, ← Int.natCast_dvd_natCast, Int.dvd_natAbs]
    exact Rat.den_dvd _ _
  have le : (R.L : ℤ) ≤ R.w R.p := by
    simpa only [Int.natCast_natAbs, abs_of_pos hp] using
      (Int.ofNat_le.mpr (Nat.le_of_dvd (Int.natAbs_pos.mpr hp.ne') hd))
  have hle : R.g ≤ 1 := (mul_le_mul_iff_left₀ hp).mp (by rw [eq, one_mul]; exact le)
  exact le_antisymm hle R.g_pos

/-- The unbounded variables allow both continuous endpoints to be attained.
Taking integer roundings gives the two support cuts. -/
theorem support_bounds (hD : 0 ≤ disc R.a R.b R.e) :
    let T := weight R.w '' {x | R.eval x ≤ (0 : ℝ)}
    ∃ l u : ℝ, IsLeast T l ∧ IsGreatest T u ∧
      lower R.a R.b R.e = ⌈l⌉ ∧ upper R.a R.b R.e = ⌊u⌋ := by
  let l := (-R.b - √(disc R.a R.b R.e : ℝ)) / (2 * (R.a : ℝ))
  let u := (-R.b + √(disc R.a R.b R.e : ℝ)) / (2 * (R.a : ℝ))
  have hlu : l ≤ u := div_le_div_of_nonneg_right
    (by linarith only [Real.sqrt_nonneg (disc R.a R.b R.e : ℝ)])
    (mul_nonneg (by norm_num) (Int.cast_nonneg R.a_pos.le))
  obtain ⟨z, hz⟩ := realizes R.w R.primitive 1
  have image : weight R.w '' {x | R.eval x ≤ (0 : ℝ)} = Set.Icc l u := by
    ext t
    constructor
    · rintro ⟨x,hx,rfl⟩
      exact (R.continuous_interval hD x).mp hx
    · intro ht
      have he : weight R.w (t • embed ℝ z) = t := by
        rw [map_smul, weight_embed, hz, Int.cast_one, smul_eq_mul, mul_one]
      exact ⟨_, (R.continuous_interval hD _).mpr (he.symm ▸ ht), he⟩
  exact ⟨l, u, image.symm ▸ isLeast_Icc hlu, image.symm ▸ isGreatest_Icc hlu,
    rounded_roots R.a_pos hD⟩

/-! ## Selecting a pivot and checking the expanded coefficients -/

omit [Fintype I] in
theorem repivot (p : I) (hp : 0 < R.M p p) :
    ∃ S : Row I, S.M = R.M ∧ S.d = R.d ∧ S.c = R.c ∧ S.p = p := by
  have hn : R.ratio p ≠ 0 := by
    have h : R.M p p = R.M R.p R.p * R.ratio p * R.ratio p := R.rankOne p p
    intro he
    rw [he, mul_zero] at h
    exact hp.ne' h
  exact ⟨ofSquare R.M R.d R.c R.ratio p (β := R.d R.p) R.pos hn R.rankOne R.aligned,
    rfl,rfl,rfl,rfl⟩

variable (M : I → I → ℚ) (d : I → ℚ)

def positivePivots := univ.toList.filter fun p => decide (0 < M p p)

def linearTests (p : I) := univ.toList.map fun i => decide (d i = d p * (M p i / M p p))

def pairTests (p : I) := (univ : Finset (I × I)).toList.map fun ij =>
  decide (M ij.1 ij.2 = M p p * (M p ij.1 / M p p) * (M p ij.2 / M p p))

def tested (p : I) :=
  let a := linearTests M d p
  let b := pairTests M p
  (a.all id && b.all id, a.length + b.length)

def checked (p : I) := (tested M d p).1

/-- One scan of the diagonal suffices. Test the coefficients only at the
first positive pivot. Record the number of rational comparisons. -/
def recognize : Option I × ℕ :=
  match positivePivots M with
  | [] => (none,Fintype.card I)
  | p :: _ =>
    let a := tested M d p
    (if a.1 then some p else none, Fintype.card I + a.2)

private theorem tests_iff (p : I) :
    checked M d p = true ↔
    (∀ i, d i = d p * (M p i / M p p)) ∧
      (∀ i j, M i j = M p p * (M p i / M p p) * (M p j / M p p)) := by
  simp [checked, tested, linearTests, pairTests, List.all_eq_true, Prod.forall]

private theorem checked_iff (p : I) (hp : 0 < M p p) (c : ℚ) :
    checked M d p = true ↔ ∃ R : Row I, R.M = M ∧ R.d = d ∧ R.c = c ∧ R.p = p := by
  rw [tests_iff]
  constructor
  · exact fun h => ⟨⟨M,d,c,p,hp,h.2,h.1⟩,rfl,rfl,rfl,rfl⟩
  rintro ⟨R,rfl,rfl,rfl,rfl⟩
  exact ⟨R.aligned,R.rankOne⟩

/-- Success gives an exact aligned row. Failure rules out every pivot.
The quadratic bound counts tests, each with at most two divisions,
two multiplications and one comparison. -/
theorem recognize_spec (c : ℚ) :
    let n := Fintype.card I
    (recognize M d).2 ≤ n+n+n*n ∧
    ((recognize M d).1 = none ↔ ¬∃ R : Row I, R.M = M ∧ R.d = d ∧ R.c = c) ∧
    ∀ p, (recognize M d).1 = some p →
      ∃ R : Row I, R.M = M ∧ R.d = d ∧ R.c = c ∧ R.p = p := by
  have pos (p : I) : p ∈ positivePivots M ↔ 0 < M p p := by simp [positivePivots]
  unfold recognize
  cases hs : positivePivots M with
  | nil =>
    refine ⟨by simp; omega, ⟨fun _ => ?_,fun _ => rfl⟩,by simp⟩
    rintro ⟨R,hM,_,_⟩
    have h := (pos R.p).mpr (by rw [← hM]; exact R.pos)
    simp [hs] at h
  | cons p ps =>
    have hp := (pos p).mp (by simp [hs])
    have iff := checked_iff M d p hp c
    change (Fintype.card I + (tested M d p).2 ≤ _) ∧
      ((if checked M d p then some p else none) = none ↔ _) ∧
      ∀ q, (if checked M d p then some p else none) = some q → _
    refine ⟨by simp [tested,pairTests,linearTests,Nat.add_assoc], ?_, ?_⟩
    · constructor
      · rintro he ⟨R,hM,hd,hc⟩
        obtain ⟨S,hS,hS',hS'',hp'⟩ := R.repivot p (hM.symm ▸ hp)
        have yes := iff.mpr ⟨S,hS.trans hM,hS'.trans hd,hS''.trans hc,hp'⟩
        simp [yes] at he
      intro hn
      have no : checked M d p ≠ true := by
        intro h
        obtain ⟨R,hM,hd,hc,_⟩ := iff.mp h
        exact hn ⟨R,hM,hd,hc⟩
      simp [no]
    intro q he
    by_cases hy : checked M d p = true
    · simp [hy] at he
      exact he ▸ iff.mp hy
    simp [hy] at he

/-- Count the lcm operations while clearing the denominator table. -/
def clear : List I → ℕ × ℕ
  | [] => (1,0)
  | i :: is =>
    let a := clear is
    (Nat.lcm (R.ratio i).den a.1, a.2 + 1)

omit [Fintype I] in
private theorem clear_spec [DecidableEq I] (xs : List I) :
    (R.clear xs).1 = xs.toFinset.lcm (fun i => (R.ratio i).den) ∧
      (R.clear xs).2 = xs.length := by
  induction xs with
  | nil => simp [clear]
  | cons i xs ih =>
    simp only [clear, List.toFinset_cons, lcm_insert, ih.1, ih.2, List.length_cons]
    exact ⟨rfl,trivial⟩

/-- A table of integer coefficients, with one integer division and one
multiplication per entry and one lcm operation per input ratio. -/
def direction :=
  let c := R.clear univ.toList
  (univ.toList.map (fun i => (i, (R.ratio i).num * ((c.1 / (R.ratio i).den : ℕ) : ℤ))), c.2)

theorem direction_spec :
    R.direction.1.length = Fintype.card I ∧ R.direction.2 = Fintype.card I ∧
    ∀ i z, (i,z) ∈ R.direction.1 ↔ z = R.w i := by
  classical
  have hc : (R.clear univ.toList).1 = R.L ∧ (R.clear univ.toList).2 = Fintype.card I := by
    simpa [L] using R.clear_spec univ.toList
  simp [direction,hc.1,hc.2,w,g_eq_one,raw,eq_comm]

end Minlp.IntegerAggregate.Row
