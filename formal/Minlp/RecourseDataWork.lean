module

public import Minlp.RecourseChartWork
public import Minlp.RecourseConeReduction
public import Minlp.RecourseArrangement

@[expose] public section

/-!
# Rational data for private recourse

The input is the original quadratic matrix, affine coefficients and boxes.
Every entry in the pulled rows and every threshold is evaluated by a rational
arithmetic trace. A scan identifies the private terms that need thresholds.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ AllocationWork ReachableCurvature
open scoped Classical

variable {K V D I : Type} [Fintype V] [Fintype D] {n b : ℕ}

theorem eval_coeff (a : (D → ℝ) →ₗ[ℝ] ℝ) {f : D → ℚ}
    (h : ∀ j, (f j : ℝ) = a (Pi.single j 1)) (y : D → ℝ) :
    lin f y = a y := by
  have e : ∑ j : D, y j • Pi.single j (1:ℝ) = y := by
    ext i
    simp [Finset.sum_apply,Pi.single_apply]
  rw [lin,← e]
  conv => lhs; rw [e]
  rw [map_sum]
  exact sum_congr rfl fun j _ => by rw [h,map_smul,smul_eq_mul,mul_comm]

omit [Fintype V] in
theorem chart_single (T : D → V → ℚ) (j : D) :
    chartMap T (Pi.single j 1) = liftQ (T j) := by
  rw [chart_sum]
  simp [Pi.single_apply,ite_smul]

theorem dot_pull (a : V → ℚ) (T : D → V → ℚ) (y : D → ℝ) :
    lin (fun j => (dot a (T j)).result) y = lin a (chartMap T y) := by
  apply eval_coeff ((linear a).comp (chartMap T).toLinearMap)
  intro j
  change _ = lin a (chartMap T _)
  rw [chart_single,dot_cast]

def shifted (r : ℚ) (a p : V → ℚ) := sub (read r) (dot a p)

theorem shifted_cast (r : ℚ) (a p : V → ℚ) :
    ((shifted r a p).result : ℝ) = r - lin a (liftQ p) := by
  simp only [shifted,sub,binary,AllocationWork.read,Rat.cast_sub,dot_cast]

theorem shifted_size {r : ℚ} {a p : V → ℚ} (hv : Fintype.card V ≤ n)
    (hr : Small b r) (ha : ∀ i, Small b (a i)) (hp : ∀ i, Small b (p i)) :
    Sized b (1+(n*4+1)+1) (shifted r a p) :=
  (Sized.input hr).minus (dot_size hv ha hp)

namespace Poly
variable (P : Poly K V) (p : V → ℚ) (T : D → V → ℚ)

def project : Poly K D where
  A := Matrix.of fun i j => (dot (P.A i) (T j)).result
  rhs := fun i => (shifted (P.rhs i) (P.A i) p).result

theorem project_rows : (P.project p T).rows = P.rows.pull (liftQ p) (chartMap T) := by
  have e : (P.project p T).rows.lhs = (P.rows.pull (liftQ p) (chartMap T)).lhs :=
    funext fun i => LinearMap.ext (fun y => dot_pull (P.A i) T y)
  have r : (P.project p T).rows.rhs = (P.rows.pull (liftQ p) (chartMap T)).rhs :=
    funext fun i => shifted_cast _ _ _
  exact congrArg₂ ReachableCurvature.Model.Rows.mk e r

def projectTrace [Fintype K] := visits fun i : K =>
  (visits fun j : D => (dot (P.A i) (T j)).trace) ++ (shifted (P.rhs i) (P.A i) p).trace

def entry (n : ℕ) := 1+(n*4+1)+1

theorem project_bound [Fintype K] (hv : Fintype.card V ≤ n) (hd : Fintype.card D ≤ n)
    (hk : Fintype.card K ≤ n) (h : P.Fits b) (hp : ∀ i, Small b (p i))
    (ht : ∀ j i, Small b (T j i)) :
    (P.project p T).Fits ((b+1)*entry n) ∧
    Budget (n*(n*entry n + entry n)) ((b+1)*entry n) (P.projectTrace p T) := by
  have lhs (i j) : Sized b (entry n) (dot (P.A i) (T j)) :=
    (dot_size hv (h.1 i) (ht j)).mono (by unfold entry; omega)
  have rhs (i) := shifted_size hv (h.2 i) (h.1 i) hp
  refine ⟨⟨fun i j => (lhs i j).small,fun i => (rhs i).small⟩,?_⟩
  exact (Budget.copies _ (fun i => (Budget.copies _ (fun j =>
    (lhs i j).paid)).append (rhs i).paid)).mono (by unfold entry; gcongr) le_rfl

end Poly

/-- Rational source arrays in the original coordinates. -/
structure Data (I V : Type) where
  R : Matrix V V ℚ
  c : V → ℚ
  k : ℚ
  B : I → V → ℚ
  a : I → ℚ
  d : I → ℚ
  lo : I → ℚ
  hi : I → ℚ
  sym : ∀ i j, R i j = R j i
  pos : ∀ i, 0 < d i
  box : ∀ i, lo i ≤ hi i

namespace Data
variable (S : Data I V)

structure Fits (L : ℕ) : Prop where
  R : ∀ i j, Small L (S.R i j)
  c : ∀ i, Small L (S.c i)
  k : Small L S.k
  B : ∀ i j, Small L (S.B i j)
  a : ∀ i, Small L (S.a i)
  d : ∀ i, Small L (S.d i)
  lo : ∀ i, Small L (S.lo i)
  hi : ∀ i, Small L (S.hi i)

omit [Fintype V] in
theorem Fits.mono {S : Data I V} (h : S.Fits b) (hb : b ≤ n) : S.Fits n :=
  ⟨fun i j => (h.R i j).mono hb,fun i => (h.c i).mono hb,h.k.mono hb,
   fun i j => (h.B i j).mono hb,fun i => (h.a i).mono hb,fun i => (h.d i).mono hb,
   fun i => (h.lo i).mono hb,fun i => (h.hi i).mono hb⟩

def source : Source I V where
  R := (∑ i : V, (LinearMap.proj i : (V → ℝ) →ₗ[ℝ] ℝ).smulRight
      (linear (S.R i)).toContinuousLinearMap).toContinuousLinearMap
  c := (linear S.c).toContinuousLinearMap
  k := S.k
  b := fun i => (linear (S.B i)).toContinuousLinearMap
  a := fun i => S.a i
  d := fun i => S.d i
  lo := fun i => S.lo i
  hi := fun i => S.hi i
  pos := fun i => by exact_mod_cast S.pos i
  bounds := fun i => by exact_mod_cast S.box i

theorem source_apply (x y : V → ℝ) :
    S.source.R x y = ∑ i, x i * lin (S.R i) y := by
  simp [source,linear]

theorem symmetric (x y : V → ℝ) : S.source.R x y = S.source.R y x := by
  simp only [source_apply,lin,mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  rw [S.sym i j]
  ring

variable (p : V → ℚ) (T : D → V → ℚ)

abbrev Active := S.source.Active (chartMap T)
abbrev Fixed := S.source.Fixed (chartMap T)
abbrev reduced [Fintype I] := S.source.reduced (liftQ p) (chartMap T)

def load (i : I) (j : D) := dot (S.B i) (T j)

theorem load_eval (i : I) (y : D → ℝ) :
    lin (fun j => (S.load T i j).result) y = S.source.b i (chartMap T y) :=
  dot_pull (S.B i) T y

def activeTest (i : I) := S.lo i < S.hi i ∧
  (scan fun j => (S.load T i j).result).result ≠ none

theorem active_iff (i : I) : S.activeTest T i ↔ S.source.keep (chartMap T) i := by
  change _ ↔ ((S.lo i : ℝ) < (S.hi i : ℝ) ∧ _)
  rw [activeTest,Rat.cast_lt]
  refine and_congr_right fun _ => not_congr ?_
  constructor
  · intro he
    apply ContinuousLinearMap.ext
    intro y
    change S.source.b i (chartMap T y) = 0
    rw [← S.load_eval T]
    simp [lin,scan_none he]
  intro h
  cases e : (scan fun j => (S.load T i j).result).result with
  | none => rfl
  | some j =>
    have hh : S.source.b i (chartMap T (Pi.single j 1)) = 0 := DFunLike.congr_fun h _
    rw [chart_single] at hh
    have z : ((S.load T i j).result : ℝ) = 0 := (dot_cast _ _).trans hh
    exact (scan_some e (by exact_mod_cast z)).elim

def offset (i : I) (u : Bool) :=
  sub (sub (read 0) (shifted (S.a i) (S.B i) p))
    (mul (read (if u then S.hi i else S.lo i)) (read (S.d i)))

theorem offset_cast [Fintype I] (i : S.Active T) (u : Bool) :
    ((S.offset p i u).result : ℝ) = ((S.reduced p T).q i).offset u := by
  change _ = -((S.a i : ℝ) - lin (S.B i) (liftQ p)) -
    (if u then (S.hi i : ℝ) else S.lo i) * (S.d i : ℝ)
  simp only [offset,sub,mul,binary,AllocationWork.read,Rat.cast_sub,shifted_cast,
    Rat.cast_mul,Rat.cast_neg,zero_sub,apply_ite Rat.cast]

def inspect [Fintype I] := visits fun i : I =>
  [max (width (S.lo i)) (width (S.hi i))] ++
  (visits fun j : D => (S.load T i j).trace) ++
  (scan fun j => (S.load T i j).result).trace ++
  (S.offset p i false).trace ++ (S.offset p i true).trace

theorem inspect_bound [Fintype I] (hi : Fintype.card I ≤ n) (hv : Fintype.card V ≤ n)
    (hd : Fintype.card D ≤ n) (h : S.Fits b) (hp : ∀ i, Small b (p i))
    (ht : ∀ j i, Small b (T j i)) :
    let H := (b+1)*(1 + Poly.entry n + 1 + 3 + 1)
    (∀ i j, Small H (S.load T i j).result) ∧
    (∀ i u, Small H (S.offset p i u).result) ∧
    Budget (n*(1 + n*Poly.entry n + n + 2*(1 + Poly.entry n + 1 + 3 + 1))) H
      (S.inspect p T) := by
  let M := 1 + Poly.entry n + 1 + 3 + 1
  let H := (b+1)*M
  have hm : Poly.entry n ≤ M := by unfold M; omega
  have wh := Nat.mul_le_mul_left (b+1) hm
  have hb : b ≤ H := (Nat.le_succ _).trans (Nat.le_mul_of_pos_right _
    (show 0 < M by unfold M; omega))
  have ld (i j) : Sized b (Poly.entry n) (S.load T i j) :=
    (dot_size hv (h.B i) (ht j)).mono (by unfold Poly.entry; omega)
  have ofst (i u) : Sized b M (S.offset p i u) :=
    ((Sized.input (Small.zero b)).minus (shifted_size hv (h.a i) (h.B i) hp)).minus
      ((Sized.input (show Small b (if u then S.hi i else S.lo i) from
        by split; exact h.hi _; exact h.lo _)).times (Sized.input (h.d i)))
  have ls (i j) : Small H (S.load T i j).result := (ld i j).small.mono wh
  have step (i : I) :
      Budget (1+n*Poly.entry n+n+M+M) H
        ([max (width (S.lo i)) (width (S.hi i))] ++
          (visits fun j : D => (S.load T i j).trace) ++
          (scan fun j => (S.load T i j).result).trace ++
          (S.offset p i false).trace ++ (S.offset p i true).trace) := by
    have cmp : Budget 1 H [max (width (S.lo i)) (width (S.hi i))] := by
      exact ⟨le_rfl,by simpa using (max_le ((width_le (h.lo i)).trans hb) ((width_le (h.hi i)).trans hb))⟩
    have sc := scan_bound (ls i)
    exact (((cmp.append ((Budget.copies _ (fun j => (ld i j).paid)).mono
      (Nat.mul_le_mul_right _ hd) wh)).append ⟨sc.1.trans hd,sc.2⟩).append
      (ofst i false).paid).append (ofst i true).paid
  refine ⟨ls,fun i u => (ofst i u).small,(Budget.copies _ step).mono ?_ le_rfl⟩
  apply Nat.mul_le_mul hi
  unfold M
  omega

end Data
end Minlp.RecourseWork
