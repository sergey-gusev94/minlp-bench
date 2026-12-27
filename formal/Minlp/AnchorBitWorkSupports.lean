module

public import Minlp.AnchorBitWork

@[expose] public section

/-!
# Explicit supporting lines at rational atom locations

The integer case uses a line on the adjacent unit interval. The mixed
cases use a chord on the affine piece and a tangent on the curved piece.
The formulas include the branch comparison and use a bounded number of
operations even when integer endpoints are far apart.
-/

namespace Minlp.AnchorEnvelope.Sweep
open DoubleAnchor

variable {S : Set ℚ} {a b z x : ℚ}

structure Tangent where
  c : ℚ
  d : ℚ

noncomputable def Tangent.atX (L : Tangent) (y : ℝ) : ℝ := L.d*y+L.c

def Touch (a b : ℚ) (F : ℝ → ℝ) (T : ℚ → Tangent) : Prop :=
  ∀ x : ℚ, (x : ℝ) ∈ Set.Icc (a : ℝ) b →
    F x = (T x).atX x ∧ ∀ y ∈ Set.Icc (a : ℝ) (b : ℝ), (T x).atX y ≤ F y

def Cheap (S : Set ℚ) (T : ℚ → Tangent) (test : ℚ → ℚ) :=
  ∀ x ∈ S, Short S (test x) ∧
    ∃ i j, Code S (T x).c i ∧ Code S (T x).d j ∧ i ≤ 24 ∧ j ≤ 24

def invLine (x : ℚ) : Tangent := ⟨2/x,-1/x^2⟩

theorem inv_cheap : Cheap S invLine (fun _ => 0) := by
  intro x hx
  have u := Code.read hx
  exact ⟨Code.zero.short,_,_,Code.two.div u,Code.one.neg.div u.sq,by decide,by decide⟩

theorem inv_touch (ha : 0 < a) (b : ℚ) : Touch a b (fun y => 1/y) invLine := by
  intro x hx
  have ha' := Rat.cast_pos (K := ℝ) |>.mpr ha
  have hx' := ha'.trans_le hx.1
  simp only [invLine,Tangent.atX]
  push_cast
  constructor
  · field_simp
    ring
  intro y hy
  have hy' := ha'.trans_le hy.1
  rw [← sub_nonneg,show 1/y-(-1/(x:ℝ)^2*y+2/x) = (y-x)^2/(y*x^2) by field_simp; ring]
  positivity

def firstLine (a z x : ℚ) : Tangent :=
  if x ≤ z then ⟨-z^2-2*a*z,2*z+a⟩
  else ⟨x^2-a*z^2/x-(2*x+a*z^2/x^2)*x,2*x+a*z^2/x^2⟩

def secondLine (b z x : ℚ) : Tangent :=
  if x ≤ z then ⟨-x^2+b*z^2/x-(-2*x-b*z^2/x^2)*x,-2*x-b*z^2/x^2⟩
  else ⟨z^2+2*b*z,-2*z-b⟩

theorem first_cheap (ha : a ∈ S) (hz : z ∈ S) :
    Cheap S (firstLine a z) (fun x => x-z) := by
  intro x hx
  have u := Code.read hx
  have v := Code.read hz
  have r := Code.read ha
  refine ⟨(u.sub v).short,?_⟩
  unfold firstLine
  split
  · exact ⟨_,_,v.sq.neg.sub ((Code.two.mul r).mul v),(Code.two.mul v).add r,by decide,by decide⟩
  have slope := (Code.two.mul u).add ((r.mul v.sq).div u.sq)
  exact ⟨_,_,(u.sq.sub ((r.mul v.sq).div u)).sub (slope.mul u),slope,by decide,by decide⟩

theorem second_cheap (hb : b ∈ S) (hz : z ∈ S) :
    Cheap S (secondLine b z) (fun x => x-z) := by
  intro x hx
  have u := Code.read hx
  have v := Code.read hz
  have r := Code.read hb
  refine ⟨(u.sub v).short,?_⟩
  unfold secondLine
  split
  · have slope := (Code.two.neg.mul u).sub ((r.mul v.sq).div u.sq)
    exact ⟨_,_,(u.sq.neg.add ((r.mul v.sq).div u)).sub (slope.mul u),slope,by decide,by decide⟩
  exact ⟨_,_,v.sq.add ((Code.two.mul r).mul v),(Code.two.neg.mul v).sub r,by decide,by decide⟩

private theorem affine {l h : ℝ} (d c : ℝ) :
    ConvexOn ℝ (Set.Icc l h) (fun y => d*y+c) := by
  refine ⟨convex_Icc l h, ?_⟩
  intro x _ y _ s t _ _ e
  simp only [smul_eq_mul]
  linarith only [congrArg (fun u => u*c) e]

theorem first_touch (ha : 0 < a) (hz : (z : ℝ) ∈ Set.Icc (a : ℝ) b) :
    Touch a b (A a z) (firstLine a z) := by
  intro x hx
  have ha' := Rat.cast_pos (K := ℝ) |>.mpr ha
  have hp := ha'.trans_le hx.1
  unfold firstLine
  split
  · rename_i h
    simp only [Tangent.atX]
    push_cast
    refine ⟨by rw [A,ite_eq_left (Rat.cast_le.mpr h)]; ring,?_⟩
    apply A_maximal ha' hz (affine _ _)
    intro y hy
    have hpos := ha'.trans_le hy.1
    rw [← sub_nonneg,show y^2-a*(z:ℝ)^2/y-((2*z+a)*y+(-(z:ℝ)^2-2*a*z)) =
      (y-z)^2*(y-a)/y by field_simp; ring]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hy.1)) hpos.le
  rename_i h
  have lt : (z : ℝ) < x := Rat.cast_lt.mpr (not_le.mp h)
  simp only [Tangent.atX]
  push_cast
  refine ⟨by rw [A,ite_eq_right lt.not_ge]; ring,?_⟩
  apply A_maximal ha' hz (affine _ _)
  intro y hy
  have hpos := ha'.trans_le hy.1
  have e : (a:ℝ)*z^2 ≤ y*x^2 :=
    mul_le_mul hy.1 (pow_le_pow_left₀ (ha'.le.trans hz.1) lt.le 2) (sq_nonneg _) hpos.le
  rw [← sub_nonneg,show y^2-a*(z:ℝ)^2/y-((2*x+a*(z:ℝ)^2/(x:ℝ)^2)*y+
    ((x:ℝ)^2-a*(z:ℝ)^2/x-(2*x+a*(z:ℝ)^2/(x:ℝ)^2)*x)) =
    (y-x)^2*(y*x^2-a*(z:ℝ)^2)/(y*x^2) by field_simp; ring]
  exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr e)) (by positivity)

theorem second_touch (ha : 0 < a) (hz : (z : ℝ) ∈ Set.Icc (a : ℝ) b) :
    Touch a b (B b z) (secondLine b z) := by
  intro x hx
  have ha' := Rat.cast_pos (K := ℝ) |>.mpr ha
  have hp := ha'.trans_le hx.1
  unfold secondLine
  split
  · rename_i h
    have le : (x:ℝ) ≤ z := Rat.cast_le.mpr h
    simp only [Tangent.atX]
    push_cast
    refine ⟨by rw [B,ite_eq_left le]; ring,?_⟩
    apply B_maximal ha' hz (affine _ _)
    intro y hy
    have hpos := ha'.trans_le hy.1
    have e : y*(x:ℝ)^2 ≤ b*(z:ℝ)^2 :=
      mul_le_mul hy.2 (pow_le_pow_left₀ hp.le le 2) (sq_nonneg _) (hpos.le.trans hy.2)
    rw [← sub_nonneg,show -y^2+b*(z:ℝ)^2/y-((-2*x-b*(z:ℝ)^2/(x:ℝ)^2)*y+
      (-(x:ℝ)^2+b*(z:ℝ)^2/x-(-2*x-b*(z:ℝ)^2/(x:ℝ)^2)*x)) =
      (y-x)^2*(b*(z:ℝ)^2-y*x^2)/(y*x^2) by field_simp; ring]
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr e)) (by positivity)
  rename_i h
  simp only [Tangent.atX]
  push_cast
  refine ⟨by rw [B,ite_eq_right (mt Rat.cast_le.mp h)]; ring,?_⟩
  apply B_maximal ha' hz (affine _ _)
  intro y hy
  have hpos := ha'.trans_le hy.1
  rw [← sub_nonneg,show -y^2+b*(z:ℝ)^2/y-((-2*z-b)*y+((z:ℝ)^2+2*b*z)) =
    (y-z)^2*(b-y)/y by field_simp; ring]
  exact div_nonneg (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hy.2)) hpos.le

def integerLine (x : ℚ) : Tangent :=
  let k : ℚ := ⌊x⌋
  ⟨(2*k+1)/(k*(k+1)),-1/(k*(k+1))⟩

theorem integer_cheap : Cheap S integerLine (fun _ => 0) := by
  intro x hx
  have k := (Code.read hx).floor
  have den := k.mul (k.add .one)
  exact ⟨Code.zero.short,_,_,((Code.two.mul k).add .one).div den,Code.one.neg.div den,
    by decide,by decide⟩

noncomputable def segment (k : ℤ) (y : ℝ) := (2*k+1-y)/(k*(k+1))

noncomputable def interp (x : ℝ) := segment ⌊x⌋ x

theorem interp_int {k : ℤ} (h : 0 < k) : interp (k:ℝ) = 1/(k:ℝ) := by
  rw [interp,Int.floor_intCast,segment]
  have hp : 0 < (k:ℝ) := Int.cast_pos.mpr h
  field_simp
  ring

theorem interp_eq {x : ℚ} (hp : 1 ≤ x) : (rounded x : ℝ) = interp x := by
  have le : (1:ℝ) ≤ x := by exact_mod_cast hp
  have h : (1:ℤ) ≤ ⌊(x:ℝ)⌋ := Int.le_floor.mpr (by simpa)
  have hk : 0 < (⌊(x:ℝ)⌋:ℝ) := Int.cast_pos.mpr (by omega)
  simp only [rounded,interp,segment]
  push_cast
  rw [show ⌊x⌋ = ⌊(x:ℝ)⌋ by simp,show ⌈x⌉ = ⌈(x:ℝ)⌉ by simp]
  by_cases e : (x:ℝ) ∈ Set.range (Int.cast : ℤ → ℝ)
  · obtain ⟨k,e⟩ := e
    rw [← e,Int.floor_intCast,Int.ceil_intCast]
    have h' : 0 < (k:ℝ) := by linarith
    field_simp
    ring
  rw [(Int.ceil_eq_floor_add_one_iff_notMem _).mpr e,Int.cast_add,Int.cast_one]
  field_simp
  ring

private theorem segment_low {j k : ℤ} (hk : 0 < k) (hj : 0 < j) :
    segment k j ≤ 1/(j:ℝ) := by
  have h₁ : 0 < (k:ℝ) := Int.cast_pos.mpr hk
  have h₂ : 0 < (j:ℝ) := Int.cast_pos.mpr hj
  have h : 0 ≤ ((j:ℝ)-k)*(j-k-1) := by
    rcases le_or_gt j k with e|e
    · have a : (j:ℝ) ≤ k := by exact_mod_cast e
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    have a : (k:ℝ)+1 ≤ j := by exact_mod_cast (show k+1 ≤ j by omega)
    exact mul_nonneg (by linarith) (by linarith)
  unfold segment
  field_simp
  linarith

private theorem segment_le {k : ℤ} {y : ℝ} (hk : 0 < k) (hy : 1 ≤ y) :
    segment k y ≤ interp y := by
  let j := ⌊y⌋
  have hj : 0 < j := by
    have : (1:ℤ) ≤ ⌊y⌋ := Int.le_floor.mpr (by simpa)
    dsimp [j]
    omega
  have hj' := Int.cast_pos (R := ℝ) |>.mpr hj
  have l := segment_low hk hj
  have r := segment_low hk (show 0 < j+1 by omega)
  rw [Int.cast_add,Int.cast_one] at r
  have hl : 0 ≤ (j:ℝ)+1-y := sub_nonneg.mpr (Int.lt_floor_add_one y).le
  have hr : 0 ≤ y-j := sub_nonneg.mpr (Int.floor_le y)
  calc
    segment k y = ((j:ℝ)+1-y)*segment k j + (y-j)*segment k (j+1) := by
      unfold segment
      ring
    _ ≤ ((j:ℝ)+1-y)*(1/j) + (y-j)*(1/(j+1)) :=
      add_le_add (mul_le_mul_of_nonneg_left l hl) (mul_le_mul_of_nonneg_left r hr)
    _ = segment j y := by
      unfold segment
      field_simp
      ring
    _ = interp y := rfl

theorem integer_touch (ha : 1 ≤ a) (b : ℚ) : Touch a b interp integerLine := by
  intro x hx
  have h₁ : (1:ℝ) ≤ a := by exact_mod_cast ha
  have e : ∀ y, (integerLine x).atX y = segment ⌊(x:ℝ)⌋ y := by
    intro y
    simp only [integerLine,Tangent.atX,segment,Rat.floor_cast]
    push_cast
    ring
  have h : (1:ℤ) ≤ ⌊(x:ℝ)⌋ := Int.le_floor.mpr (by simpa using h₁.trans hx.1)
  exact ⟨(e _).symm,fun y hy => (e y).trans_le (segment_le (by omega) (h₁.trans hy.1))⟩

end Minlp.AnchorEnvelope.Sweep
