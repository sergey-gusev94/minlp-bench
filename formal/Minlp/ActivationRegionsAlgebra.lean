module

public import Minlp.ActivationRegionsOrder
public import Minlp.ActivationRegions
public import Mathlib.Algebra.QuadraticDiscriminant

@[expose] public section

/-!
# Rational encodings of the slab events

Recover a quadratic threshold from its isolating interval. A vertical
abscissa, a height and a score each use at most one square root. A crossing
uses at most two, so comparing two events uses at most four.
-/

namespace Minlp.ActivationCovers.Regions
open Radicals Finset

structure Root where
  c : ℚ
  k : ℚ
  d : ℚ
deriving DecidableEq

noncomputable def Root.real (x : Root) : ℝ := x.c + x.k * Real.sqrt (x.d : ℝ)

def rat (q : ℚ) : Root := ⟨q,0,0⟩

@[simp] theorem real_rat (q : ℚ) : (rat q).real = (q : ℝ) := by simp [rat,Root.real]

def Root.times (x : Root) (q : ℚ) : Root := ⟨q*x.c,q*x.k,x.d⟩

@[simp] theorem real_times (x : Root) (q : ℚ) : (x.times q).real = q * x.real := by
  simp only [Root.real,Root.times,Rat.cast_mul]
  ring

abbrev Location := Root × Root

noncomputable def position (p : Location) := p.1.real + p.2.real

def single (x : Root) : Location := (x,rat 0)

@[simp] theorem position_single (x : Root) : position (single x) = x.real := by
  simp [position,single]

def scalar : (l : List ℚ) → ℚ → Coeff l
  | [], c => c
  | _::l, c => (scalar l c,scalar l 0)

def terms (x y : Location) := [x.1.d,x.2.d,y.1.d,y.2.d]

/-- Coefficients of the difference y − x in the four-radical tower. -/
def difference (x y : Location) : Coeff (terms x y) :=
  ((((y.1.c+y.2.c-x.1.c-x.2.c,y.2.k),scalar [y.2.d] y.1.k),
    scalar [y.1.d,y.2.d] (-x.2.k)),scalar [x.2.d,y.1.d,y.2.d] (-x.1.k))

def ordered (x y : Location) : Bool := nonneg (terms x y) (difference x y)

theorem ordered_iff (x y : Location) : ordered x y ↔ position x ≤ position y := by
  have eq : value (terms x y) (difference x y) = position y - position x := by
    simp [difference,terms,value,scalar,position,Root.real]
    ring
  rw [ordered,nonneg_iff,eq,sub_nonneg]

def plus (a b c : ℚ) : Root := ⟨-b/(2*a),1/(2*a),discrim a b c⟩
def minus (a b c : ℚ) : Root := ⟨-b/(2*a),-1/(2*a),discrim a b c⟩

def recover (a b c l r : ℚ) : Root :=
  if a = 0 then rat (-c/b) else
  let z := single (plus a b c)
  if ¬ordered z (single (rat l)) ∧ ordered z (single (rat r)) then plus a b c else minus a b c

/-- The isolating interval is open on the left and closed on the right. -/
theorem recover_spec {a b c l r : ℚ} {x : ℝ} (nd : a ≠ 0 ∨ b ≠ 0)
    (root : a * (x*x) + b*x + c = 0) (hl : (l : ℝ) < x) (hr : x ≤ (r : ℝ))
    (unique : ∀ y : ℝ, (l : ℝ) < y → y ≤ (r : ℝ) → a * (y*y) + b*y + c = 0 → y = x) :
    (recover a b c l r).real = x := by
  by_cases ha : a = 0
  · have hb : (b : ℝ) ≠ 0 := by exact_mod_cast nd.resolve_left (not_not.mpr ha)
    simp only [ha,Rat.cast_zero,zero_mul,zero_add] at root
    simp only [recover,ite_eq_left ha,real_rat,Rat.cast_div,Rat.cast_neg]
    apply (div_eq_iff hb).mpr
    linarith
  have na : (a : ℝ) ≠ 0 := by exact_mod_cast ha
  have hd : (↑(discrim a b c) : ℝ) = discrim (a : ℝ) b c := by simp [discrim]
  have nn : 0 ≤ (↑(discrim a b c) : ℝ) := by
    rw [hd,discrim_eq_sq_of_quadratic_eq_zero root]
    exact sq_nonneg _
  have spec (y : ℝ) : a * (y*y) + b*y + c = 0 ↔
      y = (plus a b c).real ∨ y = (minus a b c).real := by
    rw [quadratic_eq_zero_iff na (hd.symm.trans (Real.mul_self_sqrt nn).symm)]
    simp only [plus,minus,Root.real]
    push_cast
    ring_nf
  simp only [recover,ite_eq_right ha,ordered_iff,position_single,real_rat,not_le]
  split
  next h => exact unique _ h.1 h.2 ((spec _).mpr (.inl rfl))
  next h =>
    rcases (spec x).mp root with e|e
    · exact (h (e ▸ And.intro hl hr)).elim
    exact e.symm

structure Line where
  a : ℚ
  b : ℚ
  t : Root
deriving DecidableEq

namespace Line

noncomputable def test (i : Line) : Test := (![(i.a : ℝ),(i.b : ℝ)],i.t.real)

def m (i : Line) := -i.a/i.b

def active (i : Line) (q : ℚ × ℚ) : Bool :=
  ordered (single i.t) (single (rat (i.a*q.1+i.b*q.2)))

theorem active_iff (i : Line) (q : ℚ × ℚ) :
    i.active q ↔ i.test.2 ≤ score i.test.1 (point q) := by
  simp [active,ordered_iff,test,score,point,Fin.sum_univ_two]

def vertical (i : Line) := single (i.t.times (1/i.a))

def ordinate (q : ℚ) (i : Line) : Location := (rat (i.m*q), i.t.times (1/i.b))

def meet (i j : Line) : Location :=
  (j.t.times (1/j.b/(i.m-j.m)),i.t.times (-1/i.b/(i.m-j.m)))

theorem slope_test (i : Line) : slope i.test = (i.m : ℝ) := by simp [slope,test,m]

theorem vertical_test (i : Line) : position i.vertical = i.test.2 / i.test.1 0 := by
  simp [vertical,test,div_eq_mul_inv,mul_comm]

theorem ordinate_test (i : Line) (q : ℚ) :
    position (ordinate q i) = height q i.test := by
  rw [height,slope_test]
  simp [position,ordinate,test,offset,div_eq_mul_inv,mul_comm]

theorem meet_test (i j : Line) : position (meet i j) = crossing i.test j.test := by
  rw [crossing,slope_test,slope_test]
  simp only [position,meet,real_times,offset,test,Matrix.cons_val_one,Matrix.cons_val_zero]
  push_cast
  simp only [div_eq_mul_inv]
  ring

def graphs (S : Finset Line) := S.filter fun i => i.b ≠ 0

def xList (S : Finset Line) : Finset Location :=
  ((S.filter fun i => i.b = 0 ∧ i.a ≠ 0).image vertical) ∪
    (((graphs S ×ˢ graphs S).filter fun ij => ij.1.m ≠ ij.2.m).image
      fun ij => meet ij.1 ij.2)

def yList (S : Finset Line) (q : ℚ) : Finset Location :=
  (graphs S).image (ordinate q)

theorem graphs_test (S : Finset Line) :
    nonvertical (S.image test) = (graphs S).image test := by
  rw [nonvertical,filter_image]
  simp [test,graphs]

theorem xList_spec (S : Finset Line) :
    (xList S).image position = events (S.image test) := by
  rw [xList,image_union,events,graphs_test,← prodMap_image_product,filter_image,filter_image]
  simp only [image_image,Function.comp_def,vertical_test,meet_test,Prod.map_fst,Prod.map_snd,
    slope_test]
  simp [test]

theorem yList_spec (S : Finset Line) (q : ℚ) :
    (yList S q).image position = heights (S.image test) q := by
  rw [yList,heights,graphs_test]
  simp only [image_image,Function.comp_def,ordinate_test]

end Line
end Minlp.ActivationCovers.Regions
