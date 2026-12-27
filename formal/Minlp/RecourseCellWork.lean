module

public import Minlp.RecourseDataWork

@[expose] public section

/-!
# Constructing the polynomial on a recourse cell

The value of each affine minimizer at chart coordinate zero determines the
linear and constant coefficients. For a free term this is an extrapolation.
The origin need not belong to that cell.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ AllocationWork ReachableCurvature
open scoped Classical

variable {V D I : Type} [Fintype V] [Fintype D] {n b : ℕ}

def clip (lo hi : ℚ) (x : Run ℚ) : Run ℚ :=
  ⟨min hi (max lo x.result), max (width hi) (width (max lo x.result)) ::
    max (width lo) (width x.result) :: x.trace⟩

theorem clip_size {lo hi : ℚ} {x : Run ℚ} (hl : Small b lo) (hu : Small b hi)
    (hx : Sized b n x) : Sized b (n+2) (clip lo hi x) := by
  let H := (b+1)*(n+2)
  have h : b ≤ H := (Nat.le_succ b).trans (Nat.le_mul_of_pos_right _ (by omega))
  have w : (b+1)*n ≤ H := Nat.mul_le_mul_left _ (by omega)
  have hm : Small H (max lo x.result) := by
    rcases le_total lo x.result with le | le
    · rw [max_eq_right le]; exact hx.small.mono w
    rw [max_eq_left le]; exact hl.mono h
  refine ⟨?_,((hx.paid.mono le_rfl w).cons (max_le (width_le (hl.mono h))
    (width_le (hx.small.mono w)))).cons (max_le (width_le (hu.mono h)) (width_le hm))⟩
  change Small H (min hi (max lo x.result))
  rcases le_total hi (max lo x.result) with le | le
  · rw [min_eq_left le]; exact hu.mono h
  rw [min_eq_right le]
  exact hm

def intercept (q : Term (D → ℝ)) : Mode → ℝ
  | .low => q.lo
  | .free => -q.a/q.d
  | .high => q.hi

theorem cell_value (q : Term (D → ℝ)) {m : Mode} {y : D → ℝ} (h : q.weak y m) :
    q.value y = q.cost 0 (intercept q m) - intercept q m * q.b y - q.loss m y / 2 := by
  unfold Term.value Term.cost Term.opt Term.loss
  rw [map_zero]
  cases m with
  | low =>
    rw [max_eq_left h,min_eq_right q.bounds.le,intercept,ite_eq_right (by decide)]
    ring
  | high =>
    rw [min_eq_left (le_max_of_le_right h),intercept,ite_eq_right (by decide)]
    ring
  | free =>
    rw [max_eq_right h.1,min_eq_right h.2,intercept,ite_eq_left rfl,Term.raw]
    field_simp [q.pos.ne']
    ring

namespace Data
variable (S : Data I V) (p : V → ℚ) (T : D → V → ℚ)

def bilinear (x y : V → ℚ) := total fun i => mul (read (x i)) (dot (S.R i) y)

theorem bilinear_cast (x y : V → ℚ) :
    ((S.bilinear x y).result : ℝ) = S.source.R (liftQ x) (liftQ y) := by
  rw [source_apply]
  simp only [bilinear,total_result,mul,binary,AllocationWork.read,Rat.cast_sum,Rat.cast_mul,dot_cast]
  rfl

def rawZero (i : I) :=
  div (sub (dot (S.B i) p) (read (S.a i))) (read (S.d i))

def fixedZero (i : I) := clip (S.lo i) (S.hi i) (S.rawZero p i)

def activeZero (i : I) : Mode → Run ℚ
  | .low => read (S.lo i)
  | .free => S.rawZero p i
  | .high => read (S.hi i)

def costZero (i : I) (z : Run ℚ) :=
  add (div (mul (read (S.d i)) (mul z z)) (read 2))
    (mul (shifted (S.a i) (S.B i) p) z)

theorem raw_cast (i : I) :
    ((S.rawZero p i).result : ℝ) = (S.source.b i (liftQ p) - S.source.a i) / S.source.d i := by
  simp only [rawZero,div,sub,binary,AllocationWork.read,Rat.cast_div,Rat.cast_sub,dot_cast]
  rfl

theorem fixed_cast (i : I) : ((S.fixedZero p i).result : ℝ) = S.source.opt (liftQ p) i := by
  simp only [fixedZero,clip,Rat.cast_min,Rat.cast_max,raw_cast]
  rfl

theorem cost_cast (i : I) (z : Run ℚ) :
    ((S.costZero p i z).result : ℝ) = S.source.cost (liftQ p) i z.result := by
  simp only [costZero,add,div,mul,binary,AllocationWork.read,Rat.cast_add,Rat.cast_div,
    Rat.cast_mul,Rat.cast_ofNat,shifted_cast]
  change _ = (S.d i : ℝ) * _^2 / 2 - (lin (S.B i) (liftQ p) - (S.a i : ℝ)) * _
  ring

variable [Fintype I]

theorem active_cast (i : S.Active T) (m : Mode) :
    ((S.activeZero p i m).result : ℝ) = intercept ((S.reduced p T).q i) m := by
  cases m with
  | low | high => rfl
  | free =>
    rw [activeZero,raw_cast,intercept]
    change _ = -(S.source.a i - S.source.b i (liftQ p)) / S.source.d i
    rw [neg_sub]

theorem cost_active (i : S.Active T) (z : Run ℚ) :
    ((S.costZero p i z).result : ℝ) = ((S.reduced p T).q i).cost 0 z.result := by
  rw [cost_cast,Term.cost,map_zero]
  change S.source.d i * _^2 / 2 - (S.source.b i (liftQ p) - S.source.a i) * _ =
    S.source.d i * _^2 / 2 - (0 - (S.source.a i - S.source.b i (liftQ p))) * _
  ring

variable (m : S.Active T → Mode)

def lossEntry (i : I) (u : Mode) (j k : D) :=
  if u = .free then div (mul (S.load T i j) (S.load T i k)) (read (S.d i)) else read 0

def quadEntry (j k : D) :=
  sub (S.bilinear (T j) (T k)) (total fun i : S.Active T => S.lossEntry T i (m i) j k)

def H : Matrix D D ℚ := Matrix.of fun j k => (S.quadEntry T m j k).result

def linEntry (j : D) :=
  sub (sub (add (dot S.c (T j)) (S.bilinear p (T j)))
    (total fun i : S.Fixed T => mul (S.fixedZero p i) (S.load T i j)))
    (total fun i : S.Active T => mul (S.activeZero p i (m i)) (S.load T i j))

def constant :=
  add (add (add (add (div (S.bilinear p p) (read 2)) (dot S.c p)) (read S.k))
    (total fun i : S.Fixed T => S.costZero p i (S.fixedZero p i)))
    (total fun i : S.Active T => S.costZero p i (S.activeZero p i (m i)))

theorem H_symmetric (j k : D) : S.H T m j k = S.H T m k j := by
  have e : (S.bilinear (T j) (T k)).result = (S.bilinear (T k) (T j)).result := by
    apply Rat.cast_injective (α := ℝ)
    rw [bilinear_cast,bilinear_cast,S.symmetric]
  simp only [H,Matrix.of_apply,quadEntry,sub,binary,e,total_result]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  unfold lossEntry
  split
  · simp [div,binary,mul,mul_comm]
  rfl

private theorem loss_eval (i : S.Active T) (y : D → ℝ) :
    (∑ j, y j * ∑ k, ((S.lossEntry T i (m i) j k).result : ℝ) * y k) =
      ((S.reduced p T).q i).loss (m i) y := by
  rw [Term.loss]
  change _ = if m i = .free then (S.source.b i (chartMap T y))^2 / (S.d i : ℝ) else 0
  by_cases h : m i = .free
  · rw [ite_eq_left h,← S.load_eval T,lin,sq,sum_mul,sum_div]
    refine sum_congr rfl fun j _ => ?_
    rw [mul_sum,mul_sum,sum_div]
    refine sum_congr rfl fun k _ => ?_
    simp only [lossEntry,h,↓reduceIte,div,mul,binary,AllocationWork.read,Rat.cast_div,
      Rat.cast_mul]
    ring
  simp [lossEntry,h,AllocationWork.read]

theorem H_eval (y : D → ℝ) : form (S.H T m) y = (S.reduced p T).hessian m y := by
  have hr : (∑ j, y j * ∑ k, S.source.R (liftQ (T j)) (liftQ (T k)) * y k) =
      (S.reduced p T).R y y := by
    change _ = S.source.R (chartMap T y) (chartMap T y)
    rw [chart_sum]
    simp only [map_sum,map_smul,_root_.sum_apply,smul_apply,smul_eq_mul,mul_sum]
    exact sum_congr rfl fun j _ => sum_congr rfl fun k _ => by rw [S.symmetric]; ring
  simp only [form,lin,H,Matrix.of_apply,quadEntry,sub,binary,Rat.cast_sub,bilinear_cast,
    total_result,Rat.cast_sum,sub_mul,sum_sub_distrib,mul_sub,hr,Model.hessian]
  congr 1
  simp only [sum_mul]
  conv => lhs; arg 2; ext j; rw [sum_comm,mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun i _ => S.loss_eval p T m i y

theorem constant_eval :
    ((S.constant p T m).result : ℝ) = (S.reduced p T).k +
      ∑ i, ((S.reduced p T).q i).cost 0 (intercept ((S.reduced p T).q i) (m i)) := by
  simp only [constant,add,div,binary,AllocationWork.read,Rat.cast_add,Rat.cast_div,
    Rat.cast_ofNat,bilinear_cast,dot_cast,total_result,Rat.cast_sum]
  congr 1
  · change _ = S.source.base (liftQ p) +
      ∑ i : S.Fixed T, S.source.cost (liftQ p) i (S.source.opt (liftQ p) i)
    simp only [cost_cast,fixed_cast]
    rfl
  exact sum_congr rfl fun i _ => by rw [cost_active,active_cast]

theorem linear_eval (y : D → ℝ) :
    lin (fun j => (S.linEntry p T m j).result) y = (S.reduced p T).c y -
      ∑ i, intercept ((S.reduced p T).q i) (m i) * ((S.reduced p T).q i).b y := by
  let a := (S.reduced p T).c.toLinearMap -
    ∑ i, intercept ((S.reduced p T).q i) (m i) • ((S.reduced p T).q i).b.toLinearMap
  have ev (x) : a x = (S.reduced p T).c x -
      ∑ i, intercept ((S.reduced p T).q i) (m i) * ((S.reduced p T).q i).b x := by
    simp [a]
  rw [← ev]
  apply eval_coeff
  intro j
  rw [ev]
  simp only [linEntry,sub,add,mul,binary,Rat.cast_sub,Rat.cast_add,bilinear_cast,
    total_result,Rat.cast_sum,Rat.cast_mul,fixed_cast,active_cast,load,dot_cast]
  congr 1
  · simp only [reduced,Source.reduced,sub_apply,add_apply,smul_apply,_root_.sum_apply,
      ContinuousLinearMap.comp_apply,ContinuousLinearMap.flip_apply,smul_eq_mul,chart_single]
    rw [S.symmetric (liftQ (T j)) (liftQ p)]
    change lin S.c _ + _ - _ = lin S.c _ + _ - _
    congr 2
    ring
  exact sum_congr rfl fun i _ => by
    change _ = _ * S.source.b i (chartMap T (Pi.single j 1))
    rw [chart_single]
    rfl

/-- The actual rational coefficients agree with the marginal on the
entire weak cell, including every tie. -/
theorem polynomial {y : D → ℝ} (hy : y ∈ (S.reduced p T).cell m) :
    (S.reduced p T).marginal y =
      form (S.H T m) y / 2 + lin (fun j => (S.linEntry p T m j).result) y +
        ((S.constant p T m).result : ℝ) := by
  have h (i) := cell_value _ (hy i)
  rw [H_eval S p,linear_eval,constant_eval,Model.marginal,Model.base,Model.hessian]
  simp only [h,sum_sub_distrib,← sum_div]
  ring

def cellTrace := (visits fun q : D × D => (S.quadEntry T m q.1 q.2).trace) ++
  (visits fun j : D => (S.linEntry p T m j).trace) ++ (S.constant p T m).trace

def cellOps (N : ℕ) :=
  let d := N*4+1
  let a := N*(1+d+1+1)+1
  let z := d+1+1+1+1+2
  let c := 1+(z+z+1)+1+1+1+(1+d+1+z+1)+1
  let h := a+(N*(d+d+1+1+1+1)+1)+1
  let l := d+a+1+(N*(z+d+1+1)+1)+1+(N*(z+d+1+1)+1)+1
  let v := a+1+1+d+1+1+1+(N*(c+1)+1)+1+(N*(c+1)+1)+1
  h+l+v

def cellWidth (N L : ℕ) := (L+1)*cellOps N

def cellBound (N L : ℕ) :=
  (N*N*cellOps N + N*cellOps N + cellOps N) * unitCost (cellWidth N L) +
    factorWork N (cellWidth N L)

def squares := factor (Fintype.card D) (S.H T m)

def cellWork := bitWork (S.cellTrace p T m) + bitWork (S.squares T m).trace

/-- All scalar expressions are charged including the two comparisons in
each clipping operation. The rational matrix handed to the factorization
is formed from the same traces as the linear coefficient and height. -/
theorem cell_bound (hi : Fintype.card I ≤ n) (hv : Fintype.card V ≤ n)
    (hd : Fintype.card D ≤ n) (hb : 1 ≤ b) (h : S.Fits b) (hp : ∀ i, Small b (p i))
    (ht : ∀ j i, Small b (T j i)) :
    let W := cellWidth n b
    (∀ j, Small W (S.linEntry p T m j).result) ∧ Small W (S.constant p T m).result ∧
    (∀ j k, Small W (S.H T m j k)) ∧
    Bounded (Fintype.card D) (solveBits (n+1) W) (S.squares T m).result ∧
    S.cellWork p T m ≤ cellBound n b := by
  have ha : Fintype.card (S.Active T) ≤ n := (Fintype.card_subtype_le _).trans hi
  have hf : Fintype.card (S.Fixed T) ≤ n := (Fintype.card_subtype_le _).trans hi
  have two : Small b 2 := by
    have e := (Small.one 0).add (Small.one 0)
    norm_num at e
    exact e.mono hb
  let d := n*4+1
  let a := n*(1+d+1+1)+1
  let z := d+1+1+1+1+2
  let c := 1+(z+z+1)+1+1+1+(1+d+1+z+1)+1
  have raw (i) : Sized b (d+1+1+1+1) (S.rawZero p i) :=
    ((dot_size hv (h.B i) hp).minus (Sized.input (h.a i))).divide (Sized.input (h.d i))
  have f (i) : Sized b z (S.fixedZero p i) := clip_size (h.lo i) (h.hi i) (raw i)
  have u (i v) : Sized b z (S.activeZero p i v) := by
    cases v
    · exact (Sized.input (h.lo i)).mono (by unfold z; omega)
    · exact (raw i).mono (by unfold z; omega)
    exact (Sized.input (h.hi i)).mono (by unfold z; omega)
  have cz (i) {x : Run ℚ} (hx : Sized b z x) : Sized b c (S.costZero p i x) :=
    (((Sized.input (h.d i)).times (hx.times hx)).divide (Sized.input two)).plus
      ((shifted_size hv (h.a i) (h.B i) hp).times hx)
  have bil {x y : V → ℚ} (hx : ∀ i, Small b (x i)) (hy : ∀ i, Small b (y i)) :
      Sized b a (S.bilinear x y) :=
    Sized.sum hv fun i => (Sized.input (hx i)).times (dot_size (x := y) hv (h.R i) hy)
  have ld (i j) : Sized b d (S.load T i j) := dot_size hv (h.B i) (ht j)
  have loss (i v j k) : Sized b (d+d+1+1+1) (S.lossEntry T i v j k) := by
    unfold lossEntry
    split
    · exact ((ld i j).times (ld i k)).divide (Sized.input (h.d i))
    exact (Sized.input (Small.zero b)).mono (by omega)
  have q (j k) : Sized b (cellOps n) (S.quadEntry T m j k) := by
    apply ((bil (ht j) (ht k)).minus (Sized.sum ha
      (fun i => loss i (m i) j k))).mono
    exact (Nat.le_add_right _ _).trans (Nat.le_add_right _ _)
  have l (j) : Sized b (cellOps n) (S.linEntry p T m j) := by
    apply ((((dot_size hv h.c (ht j)).plus (bil hp (ht j))).minus
      (Sized.sum hf fun i => (f i).times (ld i j))).minus
      (Sized.sum ha fun i => (u i (m i)).times (ld i j))).mono
    exact (Nat.le_add_left _ _).trans (Nat.le_add_right _ _)
  have v : Sized b (cellOps n) (S.constant p T m) := by
    apply (((((bil hp hp).divide (Sized.input two)).plus (dot_size hv h.c hp)).plus
      (Sized.input h.k)).plus (Sized.sum hf fun i => cz i (f i))).plus
      (Sized.sum ha fun i => cz i (u i (m i))) |>.mono
    exact Nat.le_add_left _ _
  have hq (j k) : Small (cellWidth n b) (S.H T m j k) := (q j k).small
  have paid : Budget (n*n*cellOps n+n*cellOps n+cellOps n) (cellWidth n b)
      (S.cellTrace p T m) := by
    refine (((Budget.copies _ (fun z : D × D => (q z.1 z.2).paid)).append
        (Budget.copies _ (fun j => (l j).paid))).append v.paid).mono ?_ le_rfl
    rw [Fintype.card_prod]
    gcongr
  obtain ⟨out,work⟩ := factor_bound hd hq
  exact ⟨fun j => (l j).small,v.small,hq,out,Nat.add_le_add paid.bits work⟩

theorem accept_iff :
    (S.squares T m).result.isSome = true ↔ ∀ y, 0 ≤ (S.reduced p T).hessian m y := by
  have e := factor_correct (S.H T m) (S.H_symmetric T m)
  change Correct (S.H T m) (S.squares T m).result at e
  simp only [← H_eval S p T]
  cases h : (S.squares T m).result with
  | none =>
    rw [h] at e
    exact iff_of_false (by simp) e
  | some s =>
    rw [h] at e
    exact iff_of_true rfl e.1

end Data
end Minlp.RecourseWork
