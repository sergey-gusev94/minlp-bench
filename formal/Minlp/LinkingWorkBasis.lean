module

public import Minlp.LinkingWorkArithmetic

@[expose] public section

/-!
# Building all relevant Cramer formulas

Use ordered bases. Signs of the first list of polynomials fix a bound
choice for every nonbasic column. A sample in each gap and every cut
itself therefore give all necessary formulas. At zero the multiplier
for clearing the bound denominators is one instead of the scalar.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Polynomial Set
open scoped Classical
open Expr

variable {I J K : Type*}

def scan [Fintype I] (f : I → List K) := Finset.univ.toList.flatMap f

@[simp] theorem mem_scan [Fintype I] {f : I → List K} {x : K} :
    x ∈ scan f ↔ ∃ i, x ∈ f i := by simp [scan]

def zeros (L : List Expr) := L.flatMap fun p => p.poly.roots.toFinset.toList

@[simp] theorem mem_zeros {L : List Expr} {x : ℝ} :
    x ∈ zeros L ↔ ∃ p ∈ L, x ∈ p.poly.roots := by simp [zeros]

/-- Sign constancy between cuts, including identically zero polynomials. -/
theorem constant_sign {L : List Expr} {p : Expr} (hp : p ∈ L) {l u x y : ℝ}
    (free : ∀ t ∈ Ioo l u, t ∉ zeros L) (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u) :
    (0 ≤ p.poly.eval x ↔ 0 ≤ p.poly.eval y) ∧ (p.poly.eval x ≤ 0 ↔ p.poly.eval y ≤ 0) := by
  apply event_sign (T := {p.poly}) _ hx hy (Finset.mem_singleton_self _)
  intro t ht h
  obtain ⟨q,hq,hz⟩ := Finset.mem_biUnion.mp h
  rw [Finset.mem_singleton] at hq
  subst q
  exact free t ht (mem_zeros.mpr ⟨p,hp,Multiset.mem_toFinset.mp hz⟩)

def line (a b : ℚ) := (lit a).plus ((lit b).times indet)

theorem line_poly (a b : ℚ) : (line a b).poly = Model.affine a b := rfl

variable (m : Model I J)

def compareRatio (p q : Expr) := (p.sub q).times indet

theorem ratio_le (p q : Expr) {x : ℝ} (hx : x ≠ 0) :
    (compareRatio p q).poly.eval x ≤ 0 ↔ p.poly.eval x / x ≤ q.poly.eval x / x := by
  simp only [compareRatio,Expr.sub,poly,eval_mul,eval_X,eval_add,eval_neg]
  rw [← mul_le_mul_iff_left₀ (sq_pos_of_ne_zero hx) (b := p.poly.eval x / x)]
  rw [sq,← mul_assoc,← mul_assoc,div_mul_cancel₀ _ hx,div_mul_cancel₀ _ hx]
  rw [add_mul,neg_mul,← sub_eq_add_neg,sub_nonpos]

def pickMin (x : ℝ) (p q : Expr) := if (compareRatio p q).poly.eval x ≤ 0 then p else q
def pickMax (x : ℝ) (p q : Expr) := if (compareRatio p q).poly.eval x ≤ 0 then q else p

theorem pickMin_eval (p q : Expr) {x : ℝ} (hx : x ≠ 0) :
    (pickMin x p q).poly.eval x / x = min (p.poly.eval x / x) (q.poly.eval x / x) := by
  unfold pickMin
  simp only [ratio_le p q hx]
  split
  · exact (min_eq_left ‹_›).symm
  · exact (min_eq_right (le_of_not_ge ‹_›)).symm

theorem pickMax_eval (p q : Expr) {x : ℝ} (hx : x ≠ 0) :
    (pickMax x p q).poly.eval x / x = max (p.poly.eval x / x) (q.poly.eval x / x) := by
  unfold pickMax
  simp only [ratio_le p q hx]
  split
  · exact (max_eq_right ‹_›).symm
  · exact (max_eq_left (le_of_not_ge ‹_›)).symm

def mulX (q : ℚ) := (lit q).times indet
def scale (x : ℝ) := if x = 0 then lit 1 else indet

theorem scale_ne (x : ℝ) : (scale x).poly.eval x ≠ 0 := by
  by_cases h : x = 0 <;> simp [scale,poly,h]

def switches (j : J) :=
  [compareRatio (lit (m.p j)) (lit (m.q j)),
   compareRatio (mulX (m.l j)) (lit (m.p j)),compareRatio (mulX (m.l j)) (lit (m.q j)),
   compareRatio (mulX (m.u j)) (lit (m.p j)),compareRatio (mulX (m.u j)) (lit (m.q j))]

def low (x : ℝ) (j : J) := if x = 0 then lit (m.l j) else
  pickMax x (mulX (m.l j)) (pickMin x (lit (m.p j)) (lit (m.q j)))

def high (x : ℝ) (j : J) := if x = 0 then lit (m.u j) else
  pickMin x (mulX (m.u j)) (pickMax x (lit (m.p j)) (lit (m.q j)))

theorem low_eval (x : ℝ) (j : J) :
    (low m x j).poly.eval x = (scale x).poly.eval x * m.lower x j := by
  by_cases hx : x = 0
  · simp [low,scale,Model.lower,poly,hx]
  rw [scale,ite_eq_right hx,poly,eval_X,mul_comm]
  apply (div_eq_iff hx).mp
  rw [low,ite_eq_right hx,pickMax_eval _ _ hx,pickMin_eval _ _ hx]
  simp [Model.lower,mulX,poly,hx]

theorem high_eval (x : ℝ) (j : J) :
    (high m x j).poly.eval x = (scale x).poly.eval x * m.upper x j := by
  by_cases hx : x = 0
  · simp [high,scale,Model.upper,poly,hx]
  rw [scale,ite_eq_right hx,poly,eval_X,mul_comm]
  apply (div_eq_iff hx).mp
  rw [high,ite_eq_right hx,pickMin_eval _ _ hx,pickMax_eval _ _ hx]
  simp [Model.upper,mulX,poly,hx]

theorem same_extremes {x y : ℝ} (hx : x ≠ 0) (hy : y ≠ 0) (j : J)
    (eq : ∀ p ∈ switches m j, p.poly.eval x ≤ 0 ↔ p.poly.eval y ≤ 0) :
    low m x j = low m y j ∧ high m x j = high m y j := by
  have h₁ := eq (compareRatio (lit (m.p j)) (lit (m.q j))) (by simp [switches])
  have h₂ := eq (compareRatio (mulX (m.l j)) (lit (m.p j))) (by simp [switches])
  have h₃ := eq (compareRatio (mulX (m.l j)) (lit (m.q j))) (by simp [switches])
  have h₄ := eq (compareRatio (mulX (m.u j)) (lit (m.p j))) (by simp [switches])
  have h₅ := eq (compareRatio (mulX (m.u j)) (lit (m.q j))) (by simp [switches])
  by_cases h : (compareRatio (lit (m.p j)) (lit (m.q j))).poly.eval y ≤ 0 <;>
    simp only [low,high,pickMax,pickMin,hx,hy,h₁,h₂,h₃,h₄,h₅,h,ite_true,ite_false,and_self]

variable [Fintype J]

def cap (i : I) :=
  let a := (lit |m.c i|).plus ((lit |m.d i|).times (lit (max |m.a| |m.b|)))
  let r := total fun j =>
    ((lit |m.A i j|).times (lit (max |m.l j| |m.u j|))).plus
    ((lit |m.B i j|).times (lit (max |m.p j| |m.q j|)))
  (a.plus r).plus (lit 1)

theorem cap_eval (i : I) (x : ℝ) : (cap m i).poly.eval x = (m.cap i : ℝ) := by
  simp only [cap,Model.cap,poly,total_poly,eval_add,eval_mul,eval_C,eval_finsetSum]
  push_cast
  rfl

def loNum (x : ℝ) : J ⊕ I → Expr := Sum.elim (low m x) (fun _ => lit 0)
def hiNum (x : ℝ) : J ⊕ I → Expr := Sum.elim (high m x) (fun i => (scale x).times (cap m i))

theorem box_eval (x : ℝ) (j : J ⊕ I) :
    (loNum m x j).poly.eval x = (scale x).poly.eval x * m.lo x j ∧
    (hiNum m x j).poly.eval x = (scale x).poly.eval x * m.hi x j := by
  cases j with
  | inl j => exact ⟨low_eval m x j,high_eval m x j⟩
  | inr i => simp [loNum,hiNum,Model.lo,Model.hi,poly,cap_eval]

variable [Fintype I] [DecidableEq I]

def mat (i : I) : J ⊕ I → Expr :=
  Sum.elim (fun j => line (m.A i j) (m.B i j)) (fun t => lit (if i = t then 1 else 0))

def price : J ⊕ I → Expr :=
  Sum.elim (fun j => line (m.β j) (m.γ j)) (fun _ => lit 0)

omit [Fintype I] [Fintype J] in
theorem mat_poly (i : I) (j : J ⊕ I) : (mat m i j).poly = m.M i j := by
  cases j with
  | inl j => rfl
  | inr t => by_cases h : i = t <;> simp [mat,Model.M,h,poly]

omit [Fintype I] [Fintype J] [DecidableEq I] in
theorem price_poly (j : J ⊕ I) : (price m j).poly = m.cost j := by
  cases j with
  | inl j => rfl
  | inr t => simp [price,Model.cost,poly]

def perturb (j : J ⊕ I) (t : ℕ) :=
  (if t = 0 then price m j else lit 0).plus (lit (if t = perturbIndex j then 1 else 0))

omit [DecidableEq I] in
theorem perturb_poly (j : J ⊕ I) (t : ℕ) :
    (perturb m j t).poly = costCoeff m.cost j t := by
  unfold perturb costCoeff
  split_ifs <;> simp [poly,price_poly]

variable (σ : I ↪ J ⊕ I)

def square (i a : I) := mat m i (σ a)
def den := det (square m σ)

omit [Fintype J] in
theorem den_poly : (den m σ).poly = (basisMat m.M σ).det := by
  simp only [den,det_poly,square,mat_poly,basisMat]

def reduced (j : J ⊕ I) (t : ℕ) :=
  ((den m σ).times (perturb m j t)).sub
    (total fun a => (cramer (square m σ) (fun i => mat m i j) a).times (perturb m (σ a) t))

theorem reduced_poly (j : J ⊕ I) (t : ℕ) :
    (reduced m σ j t).poly = redCoeff m.M m.cost σ j t := by
  simp only [reduced,redCoeff,Expr.sub,poly,den_poly,total_poly,cramer_poly,
    perturb_poly,square,mat_poly,basisMat,sub_eq_add_neg]

/-- All powers are tested, even those that are identically zero. -/
def first : List Expr :=
  indet :: den m σ :: (scan (switches m) ++
    scan fun j => (List.range (Fintype.card (J ⊕ I)+1)).map (reduced m σ j))

theorem zero_first : (0 : ℝ) ∈ zeros (first m σ) := by
  exact mem_zeros.mpr ⟨indet,List.mem_cons_self,by simp [poly]⟩

theorem sign_subset {t : ℝ} (ht : t ∈ events (redTests m.M m.cost σ)) :
    t ∈ zeros (first m σ) := by
  obtain ⟨p,hp,ht⟩ := Finset.mem_biUnion.mp ht
  rw [Multiset.mem_toFinset] at ht
  rcases Finset.mem_insert.mp hp with rfl | hp
  · exact mem_zeros.mpr ⟨den m σ,by simp [first],by rwa [den_poly]⟩
  obtain ⟨j,_,hj⟩ := Finset.mem_biUnion.mp hp
  obtain ⟨s,hs,rfl⟩ := Finset.mem_image.mp hj
  have le : s ≤ Fintype.card (J ⊕ I) := by
    rcases Finset.mem_insert.mp hs with rfl|hs
    · exact Nat.zero_le _
    rcases Finset.mem_insert.mp hs with rfl|hs
    · exact perturbIndex_le _
    obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hs
    exact perturbIndex_le _
  refine mem_zeros.mpr ⟨reduced m σ j s,?_,by rwa [reduced_poly]⟩
  unfold first
  exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (List.mem_append_right _
    (mem_scan.mpr ⟨j,List.mem_map.mpr ⟨s,List.mem_range.mpr (Nat.lt_succ_of_le le),rfl⟩⟩)))

/-- This is the formal lexicographic test, implemented by querying the
signs of the determinant and of the listed coefficients separately. -/
def prefers (x : ℝ) (j : J ⊕ I) :=
  FirstPositive (Fintype.card (J ⊕ I)) (fun t =>
    (den m σ).poly.eval x * (reduced m σ j t).poly.eval x)

theorem prefers_iff (x : ℝ) (j : J ⊕ I) :
    prefers m σ x j ↔ chooseLower m.M m.cost σ x j := by
  simp only [prefers,chooseLower,reduced_poly,den_poly]
  rfl

def chosen (x : ℝ) (j : J ⊕ I) :=
  if j ∈ range σ then lit 0 else if prefers m σ x j then loNum m x j else hiNum m x j

theorem chosen_eval (x : ℝ) (j : J ⊕ I) :
    (chosen m σ x j).poly.eval x = (scale x).poly.eval x *
      fixedBounds m.M m.cost x (m.lo x) (m.hi x) σ j := by
  unfold chosen fixedBounds
  rw [prefers_iff]
  split
  · simp [poly]
  split
  · exact (box_eval m x j).1
  · exact (box_eval m x j).2

theorem chosen_stable {l u x y : ℝ}
    (free : ∀ t ∈ Ioo l u, t ∉ zeros (first m σ)) (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u) :
    scale x = scale y ∧ chosen m σ x = chosen m σ y := by
  have nx : x ≠ 0 := fun e => free x hx (e.symm ▸ zero_first m σ)
  have ny : y ≠ 0 := fun e => free y hy (e.symm ▸ zero_first m σ)
  have sc : scale x = scale y := by simp [scale,nx,ny]
  refine ⟨sc,?_⟩
  funext j
  have st : prefers m σ x j ↔ prefers m σ y j := by
    rw [prefers_iff,prefers_iff]
    exact chooseLower_iff _ _ _ (fun t ht h => free t ht (sign_subset m σ h)) hx hy j
  unfold chosen
  rw [st]
  cases j with
  | inr i => simp only [loNum,hiNum,Sum.elim_inr,sc]
  | inl j =>
    have eq := same_extremes m nx ny j fun p hp =>
      (constant_sign (L := first m σ) (p := p)
        (List.mem_cons_of_mem _ (List.mem_cons_of_mem _
          (List.mem_append_left _ (mem_scan.mpr ⟨j,hp⟩)))) free hx hy).2
    simp only [loNum,hiNum,Sum.elim_inl,eq.1,eq.2]

/-- A sheet contains a common denominator and one numerator per leaf. -/
structure Sheet (J : Type*) where
  Q : Expr
  Z : J → Expr

def remainder (x : ℝ) (i : I) :=
  ((scale x).times (line (m.c i) (m.d i))).sub
    (total fun j => (mat m i j).times (chosen m σ x j))

def numerator (x : ℝ) :=
  Function.extend σ (cramer (square m σ) (remainder m σ x))
    (fun j => (chosen m σ x j).times (den m σ))

def sheet (x : ℝ) : Sheet J :=
  ⟨(scale x).times (den m σ),fun j => numerator m σ x (.inl j)⟩

theorem sheet_stable {l u x y : ℝ} (free : ∀ t ∈ Ioo l u, t ∉ zeros (first m σ))
    (hx : x ∈ Ioo l u) (hy : y ∈ Ioo l u) : sheet m σ x = sheet m σ y := by
  obtain ⟨h,g⟩ := chosen_stable m σ free hx hy
  have eq : remainder m σ x = remainder m σ y := by
    funext i
    simp only [remainder,h,g]
  simp only [sheet,numerator,eq,h,g]

omit [DecidableEq I] [Fintype I] [Fintype J] in
def Sheet.point (B : Sheet J) (x : ℝ) : Model.Point J :=
  let y := fun j => (B.Z j).poly.eval x / B.Q.poly.eval x
  (x,y,fun j => x * y j)

private theorem cramer_eval (x : ℝ) (a : I) :
    (cramer (square m σ) (remainder m σ x) a).poly.eval x =
      (basisMat (fun i j => (m.M i j).eval x) σ).cramer
        (fun i => (remainder m σ x i).poly.eval x) a := by
  rw [cramer_poly,Matrix.cramer_apply,Matrix.cramer_apply]
  change (evalRingHom x) (Matrix.det _) = _
  rw [RingHom.map_det]
  congr 1
  ext i t
  change eval x (((Matrix.of (fun i a => (square m σ i a).poly)).updateCol a
    (fun i => (remainder m σ x i).poly)) i t) = _
  simp only [Matrix.updateCol_apply,Matrix.of_apply,square,mat_poly,basisMat]
  split <;> rfl

theorem sheet_eval {x : ℝ} (hn : (basisMat m.M σ).det.eval x ≠ 0) :
    (sheet m σ x).Q.poly.eval x ≠ 0 ∧
    (sheet m σ x).point x = Model.lift x
      (fixedPoint m.M m.cost x (fun i => (m.h i).eval x) (m.lo x) (m.hi x) σ) := by
  let A := basisMat (fun i j => (m.M i j).eval x) σ
  let v := fixedBounds m.M m.cost x (m.lo x) (m.hi x) σ
  let r := fun i => (m.h i).eval x - ∑ j, (m.M i j).eval x * v j
  let g := (scale x).poly.eval x
  have hg : g ≠ 0 := scale_ne x
  have hd : A.det ≠ 0 := by rwa [eval_basis_det] at hn
  have q : (sheet m σ x).Q.poly.eval x = g * A.det := by
    simp only [sheet,poly,eval_mul,den_poly,eval_basis_det]
    rfl
  have rhs : (fun i => (remainder m σ x i).poly.eval x) = g • r := by
    funext i
    simp only [remainder,Expr.sub,poly,eval_add,eval_neg,eval_mul,total_poly,
      eval_finsetSum,mat_poly,chosen_eval,Pi.smul_apply,smul_eq_mul,r,v,g,
      mul_add,mul_neg,Finset.mul_sum,line_poly,Model.h,sub_eq_add_neg]
    congr 2
    apply Finset.sum_congr rfl
    intro j _
    ring
  have eq (j : J ⊕ I) :
      (numerator m σ x j).poly.eval x / (sheet m σ x).Q.poly.eval x =
      Function.extend σ (fun a => A.cramer r a / A.det) v j := by
    rw [q,numerator]
    by_cases hj : j ∈ range σ
    · obtain ⟨a,rfl⟩ := hj
      rw [σ.injective.extend_apply,σ.injective.extend_apply,cramer_eval,rhs,map_smul,
        Pi.smul_apply,smul_eq_mul]
      exact mul_div_mul_left _ _ hg
    rw [Function.extend_apply' _ _ _ hj,Function.extend_apply' _ _ _ hj]
    rw [poly,eval_mul,chosen_eval,den_poly,eval_basis_det]
    change g * v j * A.det / (g * A.det) = v j
    field_simp
  refine ⟨q.symm ▸ mul_ne_zero hg hd,?_⟩
  simp only [Sheet.point,sheet,Model.lift,fixedPoint]
  have hy : (fun j => (numerator m σ x (.inl j)).poly.eval x /
      ((scale x).times (den m σ)).poly.eval x) =
      (fun j => Function.extend σ (fun a => A.cramer r a / A.det) v (.inl j)) :=
    funext fun j => eq (.inl j)
  exact congrArg (fun y : J → ℝ => (x,y,fun j => x * y j)) hy

/-- At any feasible scalar some basis recovers an optimizer of the
conditional LP, including zero and singular endpoints of other bases. -/
theorem conditional_sheet {integer : Bool} {x v : ℝ} (hx : (x,v) ∈ m.attained integer) :
    ∃ σ : I ↪ J ⊕ I, let B := sheet m σ x
      B.Q.poly.eval x ≠ 0 ∧ B.point x ∈ m.original integer ∧ m.pay (B.point x) ≤ v := by
  obtain ⟨t,ht⟩ := (m.solveAt_spec hx.1 hx.2.1).mpr ⟨v,hx⟩
  obtain ⟨_,feas,best⟩ := m.solveAt_optimal hx.1 hx.2.1 ht
  unfold Model.solveAt at ht
  split at ht
  · obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp ht
    obtain ⟨σ,hσ,rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨hn,he⟩ := sheet_eval m σ (Finset.mem_filter.mp hσ).2.1
    exact ⟨σ,hn,he.symm ▸ feas,by rw [he]; exact best _ hx.2.2⟩
  · simp at ht

end Minlp.LinkingOracle.Work
