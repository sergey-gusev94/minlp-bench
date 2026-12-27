module

public import Minlp.ActivationWorkComponents

@[expose] public section

/-!
# Encoding the switches and bisection arguments

The height estimate applies to every valid or invalid chart in the
implicit family. At a leaf two descriptions from the left endpoint
suffice to construct the root. Every midpoint uses one additional bit
of denominator and numerator per level.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCovers ActivationCovers.Components ActivationCovers.Block Regions
open Polynomial

variable {k N : ℕ} {r : Row 5} {x y : ℝ}

/-- Integer equation for the restriction to the score axis. -/
theorem RowSize.form (h : RowSize r k) :
    ∃ a b c : ℤ, |a| ≤ 2^k ∧ |b| ≤ 2^k ∧ |c| ≤ 2^k ∧
      ∃ e : ℝ, e ≠ 0 ∧ ∀ t : ℝ,
        (a : ℝ)*t^2+b*t+c = e * r.eval (lift (axis t)) := by
  obtain ⟨d,hd,hs,c,hc,bc⟩ := h
  obtain ⟨a,ha,ba⟩ := hs 2
  obtain ⟨b,hb,bb⟩ := hs 0
  refine ⟨a,b,c,ba,bb,bc,d,by exact_mod_cast hd.1,fun t => ?_⟩
  rw [← ha,← hb,← hc,← eval_poly]
  simp only [poly,eval_add,eval_mul,eval_C,eval_pow,eval_X]
  ring

theorem RowSize.height (h : RowSize r k)
    (hx : r.eval (lift (axis x)) = 0) (hy : r.eval (lift (axis y)) ≠ 0) :
    Height (2^k) x := by
  obtain ⟨a,b,c,ba,bb,bc,e,ne,eq⟩ := h.form
  have root : (a : ℝ)*x^2+b*x+c = 0 := by rw [eq,hx,mul_zero]
  by_cases ha : a = 0
  · have hb : b ≠ 0 := by
      intro hz
      have t := eq y
      simp only [ha,hz,Int.cast_zero,zero_mul,zero_add] at t root
      exact (mul_ne_zero ne hy) (t.symm.trans root)
    refine ⟨b,c,0,hb,bb,bc,by simp,?_⟩
    simp only [ha,Int.cast_zero,zero_mul,zero_add] at root
    push_cast
    linear_combination x*root
  exact ⟨a,b,c,ha,ba,bb,bc,root⟩

def diff (r s : Row 5) : Row 5 := ⟨r.slope-s.slope,r.intercept-s.intercept⟩

theorem diff_eval (r s : Row 5) (t : Plane) :
    (diff r s).eval (lift t) = r.eval (lift t) - s.eval (lift t) := by
  simp only [diff,Row.eval,score,Pi.sub_apply,sub_mul,sum_sub_distrib]
  ring

variable {D : Type*} {q : ℕ} {a : D → Chart 5 q}

theorem comparison_size (hs : ∀ j, ChartSize (a j) (16*(N+1)^2)) (j l : D) :
    RowSize (diff (a j).cost (a l).cost) (40*(N+1)^2) := by
  have pos : 0 < (N+1)^2 := by positivity
  exact ((hs j).1.diff (hs l).1).mono (by omega)

/-- No enumeration of the event family is used in the search. -/
theorem height (hs : ∀ j, ChartSize (a j) (16*(N+1)^2)) (x : ℝ)
    (hx : x ∈ Block.events a) : Height (2^(40*(N+1)^2)) x := by
  obtain ⟨j,hj⟩ := Set.mem_iUnion.mp hx
  rcases hj with test|cmp
  · obtain ⟨i,hi⟩ := Set.mem_iUnion.mp test
    obtain ⟨y,hy⟩ := (roots_finite (poly ((a j).test i))).exists_notMem
    apply (((hs j).2 i).mono (by omega : 16*(N+1)^2 ≤ 40*(N+1)^2)).height (y := y)
    · rw [← eval_poly]; exact hi.1
    · rw [← eval_poly]; exact fun e => hy ⟨e,hi.2⟩
  obtain ⟨l,hl⟩ := Set.mem_iUnion.mp cmp
  obtain ⟨y,hy⟩ := (roots_finite (poly (a j).cost - poly (a l).cost)).exists_notMem
  have he (t) : (diff (a j).cost (a l).cost).eval (lift (axis t)) =
      (poly (a j).cost - poly (a l).cost).eval t := by
    rw [diff_eval,eval_sub,eval_poly,eval_poly]
  exact (comparison_size hs j l).height ((he x).trans hl.1)
    (fun e => hy ⟨(he y).symm.trans e,hl.2⟩)

/-- Exact certificate at one terminal interval. -/
structure RootData (k : ℕ) (l u : ℚ) (θ : ℝ) where
  a : ℤ
  b : ℤ
  c : ℤ
  ha : |a| ≤ 2^k
  hb : |b| ≤ 2^k
  hc : |c| ≤ 2^k
  bounds : θ ∈ Set.Ioc (l : ℝ) u
  unique : ∀ t ∈ Set.Icc (l : ℝ) u, (a : ℝ)*t^2+b*t+c = 0 ↔ t = θ

def RootData.code {l u : ℚ} {θ : ℝ} (z : RootData k l u θ) :=
  recover z.a z.b z.c l u

theorem RootData.exact {l u : ℚ} {θ : ℝ} (z : RootData k l u θ) :
    z.code.real = θ := by
  obtain ⟨lt,le⟩ := z.bounds
  have root := (z.unique θ ⟨lt.le,le⟩).mpr rfl
  have nz : (z.a : ℚ) ≠ 0 ∨ (z.b : ℚ) ≠ 0 := by
    by_contra! h
    have ha := Int.cast_eq_zero.mp h.1
    have hb := Int.cast_eq_zero.mp h.2
    have hne := mt (z.unique l ⟨le_rfl,lt.le.trans le⟩).mp lt.ne
    simp [ha,hb] at root hne
    exact hne root
  exact recover_spec nz (by simpa [sq] using root) lt le fun y a b eq =>
    (z.unique y ⟨a.le,b⟩).mp (by simpa [sq] using eq)

variable {I : Type*} [Fintype I] [DecidableEq I] {p : Block I} {ind : D → Finset I}
  {l u : ℚ}

/-- Use any two valid left-endpoint descriptions, one for each mask. -/
theorem isolate_pair (hs : ∀ j, ChartSize (a j) (16*(N+1)^2))
    {θ : ℝ} (iso : Isolated a ind p l u θ) {i j : D}
    (hi : Valid (a i) (lift (axis l))) (ei : ind i = p.greatest l)
    (hj : Valid (a j) (lift (axis l))) (ej : ind j = p.greatest u) :
    Nonempty (RootData (40*(N+1)^2) l u θ) := by
  obtain ⟨a',b,c,ha,hb,hc,e,ne,form⟩ := (comparison_size hs i j).form
  obtain ⟨_,tie⟩ := iso.root i j hi ei hj ej
  refine ⟨⟨a',b,c,ha,hb,hc,iso.bounds,fun t ht => ?_⟩⟩
  rw [form,diff_eval,mul_eq_zero,or_iff_right ne,sub_eq_zero,tie t ht]

theorem midpoint {d : ℤ} (hl : Scaled d k l) (hu : Scaled d k u) :
    Scaled (2*d) (k+1) (splitAt l u) := by
  obtain ⟨a,ha,ba⟩ := hl.add hu
  refine ⟨a,?_,ba⟩
  rw [← ha,splitAt]
  push_cast
  ring

/-- Both children use the same scale, twice that of the parent. -/
theorem bisect_sizes (p : Block I) (n : ℕ) {d : ℤ} (hd : Den d k)
    (hl : Scaled d k l) (hu : Scaled d k u) :
    (∀ t ∈ (p.bisect l u n).midpoints, Small (k+n) t) ∧
    ∀ w ∈ (p.bisect l u n).leaves, Small (k+n) w.1 ∧ Small (k+n) w.2 := by
  induction n generalizing l u d k with
  | zero =>
    rw [bisect]
    split
    · simp
    · simpa using And.intro (show Small k l from ⟨d,hd,hl⟩)
        (show Small k u from ⟨d,hd,hu⟩)
  | succ n ih =>
    rw [bisect]
    split
    · simp
    have two : Den 2 1 := by unfold Den; decide
    have he : Den (2*d) (k+1) := by simpa only [add_comm] using two.mul hd
    have hm := midpoint hl hu
    have left := ih he (by simpa only [add_comm] using hl.padLeft two) hm
    have right := ih he hm (by simpa only [add_comm] using hu.padLeft two)
    rw [show k+n.succ = k+1+n by omega]
    constructor
    · intro t ht
      rcases mem_insert.mp ht with rfl|hs
      · exact (show Small (k+1) _ from ⟨_,he,hm⟩).mono (Nat.le_add_right _ _)
      exact (mem_union.mp hs).elim (left.1 t) (right.1 t)
    · intro w hw
      exact (mem_union.mp hw).elim (left.2 w) (right.2 w)

end Minlp.ActivationWork
