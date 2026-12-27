module

public import Minlp.AllocationWorkElimination

@[expose] public section

/-!
# Checking and scoring a stationary system

Each status gives one primal system. The transposed systems certify
uniqueness of its allocation coordinates. All tests, including products
with the recovery multipliers, run on the restricted arrays.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset Sum
open AllocationStationary (Valid Canonical Recovers)

variable {V J : Type*} {b d : ℕ}

/-- Entries include the traces of any arithmetic used to form them. -/
structure Problem (V J : Type*) where
  A : J → V → Run ℚ
  h : J → Run ℚ
  l : V → Run ℚ
  u : V → Run ℚ
  Q : V → V → Run ℚ
  v : V → Run ℚ

namespace Problem

variable (P : Problem V J) (s : V → Option Bool)

def rows (j : J) (i : V) := (P.A j i).result
def rhs (j : J) := (P.h j).result
def lo (i : V) := (P.l i).result
def hi (i : V) := (P.u i).result
def quad (i j : V) := (P.Q i j).result
def lin (i : V) := (P.v i).result

variable [DecidableEq V]

def mat : V ⊕ J → V ⊕ J → Run ℚ
  | inl i,inl k => if s i = none then P.Q i k else read (if i = k then 1 else 0)
  | inl i,inr j => if s i = none then sub (read 0) (P.A j i) else read 0
  | inr j,inl k => P.A j k
  | inr _,inr _ => read 0

def side : V ⊕ J → Run ℚ
  | inl i => match s i with
    | none => P.v i
    | some false => P.l i
    | some true => P.u i
  | inr j => P.h j

variable [Fintype V] [Fintype J] [DecidableEq J]

def answer := runElim univ.toList (P.mat s) (P.side s) univ.toList
def alloc (i : V) := P.answer s (inl i)
def recover (i : V) := runElim univ.toList (fun j k => P.mat s k j)
  (fun k => read (if inl i = k then 1 else 0)) univ.toList

def ne := binary (fun x y => decide (x ≠ y))

def keep : Run Bool :=
  both (every fun i => guard (s i ≠ some false) (ne (P.l i) (P.u i))) <|
  both (every fun i => both (le (P.l i) (P.alloc s i)) (le (P.alloc s i) (P.u i))) <|
  both (every fun i => guard (s i = some false) (eq (P.alloc s i) (P.l i))) <|
  both (every fun i => guard (s i = some true) (eq (P.alloc s i) (P.u i))) <|
  both (every fun j => eq (total fun i => mul (P.A j i) (P.alloc s i)) (P.h j)) <|
  both (every fun i => guard (s i = none)
    (eq (sub (total fun j => mul (P.Q i j) (P.alloc s j)) (P.v i))
      (total fun j => mul (P.A j i) (P.answer s (inr j))))) <|
  every fun i => every fun k =>
    eq (total fun j => mul (P.mat s j k) (P.recover s i j))
      (read (if inl i = k then 1 else 0))

def score : Run ℚ :=
  total fun i => mul (P.alloc s i)
    (sub (total fun j => mul (P.Q i j) (P.alloc s j)) (mul (read 2) (P.v i)))

omit [Fintype V] [Fintype J] [DecidableEq J] in
private theorem mat_eq : (fun i j => (P.mat s i j).result) =
    AllocationStationary.matrix P.rows P.quad s := by
  funext i j
  cases i <;> cases j <;>
    simp [mat,AllocationStationary.matrix,rows,quad,apply_ite Run.result]

omit [Fintype V] [Fintype J] [DecidableEq V] [DecidableEq J] in
private theorem side_eq : (fun i => (P.side s i).result) =
    AllocationStationary.rhs P.rhs P.lo P.hi P.lin s := by
  funext i
  cases i with
  | inr i => rfl
  | inl i =>
    cases e : s i with
    | none => simp [side,AllocationStationary.rhs,e,lin]
    | some a => cases a <;> simp [side,AllocationStationary.rhs,e,lo,hi]

theorem alloc_eq (i : V) :
    (P.alloc s i).result = AllocationStationary.solve P.rows P.rhs P.lo P.hi P.quad P.lin
      univ.toList s i := by
  unfold alloc answer AllocationStationary.solve
  rw [runElim_result,mat_eq,side_eq]

private theorem recover_eq (i : V) (k : V ⊕ J) :
    (P.recover s i k).result = (AllocationStationary.witness P.rows P.rhs P.lo P.hi P.quad P.lin
      univ.toList s).recovery i k := by
  unfold recover AllocationStationary.witness
  rw [runElim_result]
  have e (j k) := congrFun (congrFun (P.mat_eq s) j) k
  simp only [e,read_val]

theorem score_eq : (P.score s).result =
    BoxRational.value P.quad P.lin
      (AllocationStationary.solve P.rows P.rhs P.lo P.hi P.quad P.lin univ.toList s) := by
  simp only [score,total_result,mul_val,sub_val,read_val,alloc_eq,BoxRational.value]
  rfl

theorem keep_eq : (P.keep s).result = true ↔ Valid P.rows P.rhs P.lo P.hi P.quad P.lin s
    (AllocationStationary.solve P.rows P.rhs P.lo P.hi P.quad P.lin univ.toList s)
    (AllocationStationary.witness P.rows P.rhs P.lo P.hi P.quad P.lin univ.toList s) := by
  have he (a c : Run ℚ) : (ne a c).result = true ↔ a.result ≠ c.result := decide_eq_true_iff
  have e (j k) := congrFun (congrFun (P.mat_eq s) j) k
  have m (j) : (P.answer s (inr j)).result =
      (AllocationStationary.witness P.rows P.rhs P.lo P.hi P.quad P.lin univ.toList s).multiplier j := by
    unfold answer AllocationStationary.witness
    rw [runElim_result,mat_eq,side_eq]
  simp only [keep,both_result,every_result,guard_result,he,not_imp_not,le_result,
    eq_result,total_result,mul_val,sub_val,read_val,e,m,alloc_eq,recover_eq,
    Valid,Canonical,Recovers,BoxRational.slope]
  rfl

/-- Allow nine operations for forming a symmetric entry of the quadratic. -/
structure InputSize (b : ℕ) : Prop where
  positive : 1 ≤ b
  ha : ∀ j i, Sized b 1 (P.A j i)
  hh : ∀ j, Sized b 1 (P.h j)
  hl : ∀ i, Sized b 1 (P.l i)
  hu : ∀ i, Sized b 1 (P.u i)
  hq : ∀ i k, Sized b 9 (P.Q i k)
  hv : ∀ i, Sized b 9 (P.v i)

theorem two (hb : 1 ≤ b) : Small b (2 : ℚ) :=
  Small.mono (L := 1) ⟨2,1,one_ne_zero,by norm_num,by norm_num,by norm_num⟩ hb

theorem indicator (b : ℕ) (p : Prop) [Decidable p] : Sized b 1 (read (if p then 1 else 0)) := by
  split
  · exact Sized.input (Small.one b)
  · exact Sized.input (Small.zero b)

variable {P}

omit [Fintype V] [Fintype J] [DecidableEq J] in
theorem InputSize.mat (hp : P.InputSize b) (i j : V ⊕ J) : Sized b 9 (P.mat s i j) := by
  have hz := Sized.input (Small.zero b)
  cases i with
  | inl i =>
    cases j with
    | inl k =>
      simp only [Problem.mat]
      split
      · exact hp.hq i k
      · exact (indicator b _).mono (by decide)
    | inr k =>
      simp only [Problem.mat]
      split
      · exact (hz.minus (hp.ha k i)).mono (by decide)
      · exact hz.mono (by decide)
  | inr i =>
    cases j with
    | inl k => exact (hp.ha i k).mono (by decide)
    | inr k => exact hz.mono (by decide)

omit [Fintype V] [Fintype J] [DecidableEq J] [DecidableEq V] in
theorem InputSize.side (hp : P.InputSize b) (i : V ⊕ J) : Sized b 9 (P.side s i) := by
  cases i with
  | inr j => exact (hp.hh j).mono (by decide)
  | inl i =>
    simp only [Problem.side]
    split
    · exact hp.hv i
    · exact (hp.hl i).mono (by decide)
    · exact (hp.hu i).mono (by decide)

def solveNodes (d : ℕ) := elimNodes d d 9
def dotNodes (d : ℕ) := d*(9+solveNodes d+2)+1
def testNodes (d : ℕ) := 2*dotNodes d+2*solveNodes d+30
def passNodes (d : ℕ) := (d+1)*(testNodes d+1)
def keepNodes (d : ℕ) := 6*(passNodes d+1)+(d+1)*(passNodes d+1)
def scoreNodes (d : ℕ) := d*(solveNodes d+(dotNodes d+11+1)+2)+1

variable (hd : Fintype.card (V ⊕ J) ≤ d)
include hd

theorem InputSize.answer (hp : P.InputSize b) (i : V ⊕ J) :
    Sized b (solveNodes d) (P.answer s i) :=
  runElim_size hd (by simpa only [length_toList,card_univ] using hd)
    (by simpa only [length_toList,card_univ] using hd) (hp.mat s) (hp.side s) i

theorem InputSize.alloc (hp : P.InputSize b) (i : V) :
    Sized b (solveNodes d) (P.alloc s i) := hp.answer s hd (inl i)

theorem InputSize.recover (hp : P.InputSize b) (i : V) (j : V ⊕ J) :
    Sized b (solveNodes d) (P.recover s i j) :=
  runElim_size hd (by simpa only [length_toList,card_univ] using hd)
    (by simpa only [length_toList,card_univ] using hd)
    (fun a c => hp.mat s c a) (fun _ => (indicator b _).mono (by decide)) j

theorem InputSize.score (hp : P.InputSize b) : Sized b (scoreNodes d) (P.score s) := by
  have dx : Fintype.card V ≤ d := by rw [Fintype.card_sum] at hd; omega
  have a := hp.alloc s hd
  exact Sized.sum dx fun i => (a i).times
    ((Sized.sum dx fun j => (hp.hq i j).times (a j)).minus
      ((Sized.input (two hp.positive)).times (hp.hv i)))

omit hd [Fintype V] [Fintype J] [DecidableEq J] [DecidableEq V] in
private theorem compare {x y : Run ℚ} {n m : ℕ}
    (op : ℚ → ℚ → Bool) (hx : Sized b n x) (hy : Sized b m y) :
    Checked b (n+m+1) (binary op x y) := Sized.pair _ hx hy

omit hd [Fintype V] [Fintype J] [DecidableEq J] [DecidableEq V] in
private theorem aux {I : Type*} [Fintype I] (di : Fintype.card I ≤ d)
      {f : I → Run Bool} (h : ∀ i, Checked b (testNodes d) (f i)) :
      Checked b (passNodes d) (every f) := Checked.all di h

theorem InputSize.keep (hp : P.InputSize b) : Checked b (keepNodes d) (P.keep s) := by
  have dx : Fintype.card V ≤ d := by rw [Fintype.card_sum] at hd; omega
  have dy : Fintype.card J ≤ d := by rw [Fintype.card_sum] at hd; omega
  have a := hp.alloc s hd
  have dot (i : V) : Sized b (dotNodes d) (total fun j => mul (P.Q i j) (P.alloc s j)) :=
    Sized.sum dx fun j => (hp.hq i j).times (a j)
  have col (i : V) : Sized b (dotNodes d) (total fun j => mul (P.A j i) (P.answer s (inr j))) :=
    Sized.sum dy fun j => ((hp.ha j i).mono (show 1 ≤ 9 by decide)).times (hp.answer s hd _)
  have row (j : J) : Sized b (dotNodes d) (total fun i => mul (P.A j i) (P.alloc s i)) :=
    Sized.sum dx fun i => ((hp.ha j i).mono (show 1 ≤ 9 by decide)).times (a i)
  have cert (i : V) (k : V ⊕ J) : Sized b (dotNodes d)
      (total fun j => mul (P.mat s j k) (P.recover s i j)) :=
    Sized.sum hd fun j => (hp.mat s j k).times (hp.recover s hd i j)
  unfold Problem.keep
  refine Checked.mono (Checked.conj (aux dx ?_) (Checked.conj (aux dx ?_)
    (Checked.conj (aux dx ?_) (Checked.conj (aux dx ?_) (Checked.conj (aux dy ?_)
      (Checked.conj (aux dx ?_) (Checked.all dx fun i => aux hd ?_))))))) ?_
  · intro i
    exact (Checked.gated _ (compare _ (hp.hl i) (hp.hu i))).mono (by unfold testNodes; omega)
  · intro i
    exact ((compare _ (hp.hl i) (a i)).conj (compare _ (a i) (hp.hu i))).mono
      (by unfold testNodes; omega)
  · intro i
    exact (Checked.gated _ (compare _ (a i) (hp.hl i))).mono (by unfold testNodes; omega)
  · intro i
    exact (Checked.gated _ (compare _ (a i) (hp.hu i))).mono (by unfold testNodes; omega)
  · intro j
    exact (compare _ (row j) (hp.hh j)).mono (by unfold testNodes; omega)
  · intro i
    exact (Checked.gated _ (compare _ ((dot i).minus (hp.hv i)) (col i))).mono
      (by unfold testNodes; omega)
  · intro k
    exact (compare _ (cert i k) (indicator b _)).mono (by unfold testNodes; omega)
  · unfold keepNodes
    omega

end Problem
end Minlp.AllocationWork
