module

public import Minlp.BandPricing
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Tactic.FinCases

@[expose] public section

/-!
# Operation traces for book-star separation

See `report/topics/book-star-cuts/method.tex`. The input is the literal
table for one family and center orientation, and the band coefficients.
Each scalar table read, field operation or comparison costs one unit.
Copying local scalars, Boolean logic and list constructors are separate
from this arithmetic count. The log is a tree so concatenation takes one
constructor. Nothing in the count bounds the bit lengths of the scalars.
-/

noncomputable section
namespace Minlp.BandPricing.Search

inductive Op where
  | read | add | sub | neg | mul | div | compare

inductive Log where
  | empty
  | step (op : Op)
  | seq (a b : Log)

def Log.count : Log → ℕ
  | .empty => 0
  | .step _ => 1
  | .seq a b => a.count + b.count

structure Run (α : Type) where
  out : α
  log : Log

variable {α β : Type}

instance : Monad Run where
  pure x := ⟨x, .empty⟩
  bind a f :=
    let b := f a.out
    ⟨b.out, .seq a.log b.log⟩

def step (op : Op) (x : α) : Run α := ⟨x, .step op⟩

@[simp] private lemma result_step (op : Op) (x : α) : (step op x).out = x := rfl

@[simp] private lemma count_step (op : Op) (x : α) : (step op x).log.count = 1 := rfl

@[simp] private lemma result_bind (a : Run α) (f : α → Run β) :
    (a >>= f).out = (f a.out).out := rfl

@[simp] private lemma count_bind (a : Run α) (f : α → Run β) :
    (a >>= f).log.count = a.log.count + (f a.out).log.count := rfl

@[simp] private lemma result_pure (x : α) : (pure x : Run α).out = x := rfl

@[simp] private lemma count_pure (x : α) : (pure x : Run α).log.count = 0 := rfl

def four (f : Fin 4 → Run α) : Run (Fin 4 → α) := do
  let a ← f 0
  let b ← f 1
  let c ← f 2
  let d ← f 3
  return ![a,b,c,d]

@[simp] private lemma four_out (f : Fin 4 → Run α) (i : Fin 4) :
    (four f).out i = (f i).out := by fin_cases i <;> rfl

private lemma four_count (f : Fin 4 → Run α) {k : ℕ} (h : ∀ i, (f i).log.count = k) :
    (four f).log.count = 4*k := by
  simp only [four, count_bind, count_pure, h]
  omega

def traverse (f : α → Run β) : List α → Run (List β)
  | [] => pure []
  | a :: as => do
    let b ← f a
    let bs ← traverse f as
    return b :: bs

@[simp] private lemma traverse_out (f : α → Run β) (xs : List α) :
    (traverse f xs).out = xs.map (fun x => (f x).out) := by
  induction xs <;> simp_all [traverse]

private lemma traverse_count (f : α → Run β) (xs : List α)
    {k : ℕ} (h : ∀ i, (f i).log.count = k) :
    (traverse f xs).log.count = xs.length*k := by
  induction xs with
  | nil => simp [traverse]
  | cons i is ih =>
    simp only [traverse, count_bind, count_pure, h, ih, List.length_cons, Nat.succ_mul]
    omega

variable {K : Type} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- Safe totalization, matching the formal zero root assigned to a constant
line. Only the selected nonzero denominator reaches the division. -/
def quotient (x y : K) : Run K := do
  let zero ← step .compare (decide (y = 0))
  let a := if zero then 0 else x
  let b := if zero then 1 else y
  step .div (a / b)

omit [IsStrictOrderedRing K] in
@[simp] private lemma quotient_out (x y : K) : (quotient x y).out = x/y := by
  by_cases h : y = 0 <;> simp [quotient, h]

omit [IsStrictOrderedRing K] in
@[simp] private lemma quotient_count (x y : K) : (quotient x y).log.count = 2 := rfl

/-- Scan a nonempty list, retaining the winner and its stored score. -/
def best (f : α → Run K) (a : α) : List α → Run (α × K)
  | [] => do
    let v ← f a
    return (a,v)
  | b :: bs => do
    let v ← f b
    let r ← best f a bs
    let keep ← step .compare (decide (r.2 ≤ v))
    return if keep then r else (b,v)

omit [Field K] [IsStrictOrderedRing K] in
private theorem best_spec (f : α → Run K) (a : α) (bs : List α) :
    let r := (best f a bs).out
    r.1 ∈ a :: bs ∧ r.2 = (f r.1).out ∧ ∀ y ∈ a :: bs, r.2 ≤ (f y).out := by
  induction bs with
  | nil => simp [best]
  | cons b bs ih =>
    obtain ⟨mem,eq,le⟩ := ih
    simp only [best, result_bind, result_step, result_pure, decide_eq_true_eq]
    split
    · rename_i h
      refine ⟨?_,eq,?_⟩
      · simp only [List.mem_cons] at mem ⊢
        tauto
      intro y hy
      rcases List.mem_cons.mp hy with rfl | hy
      · exact le _ (by simp)
      rcases List.mem_cons.mp hy with rfl | hy
      · exact h
      exact le _ (List.mem_cons_of_mem _ hy)
    · rename_i h
      refine ⟨by simp,rfl,?_⟩
      intro y hy
      rcases List.mem_cons.mp hy with rfl | hy
      · exact (le_of_not_ge h).trans (le _ (by simp))
      rcases List.mem_cons.mp hy with rfl | hy
      · exact le_rfl
      exact (le_of_not_ge h).trans (le _ (List.mem_cons_of_mem _ hy))

omit [Field K] [IsStrictOrderedRing K] in
private theorem best_count (f : α → Run K) (a : α) (bs : List α) {k : ℕ}
    (h : ∀ x, (f x).log.count = k) :
    (best f a bs).log.count = (bs.length+1)*k + bs.length := by
  induction bs with
  | nil => simp [best, h]
  | cons b bs ih =>
    simp only [best, count_bind, count_step, count_pure, ih, h, List.length_cons,
      Nat.succ_mul]
    omega

/-! ## Literal selection -/

structure Literal (K : Type) where
  index : ℕ
  pi : K
  rho : K
  sigma : K

structure Page (K : Type) where
  d : K
  e : K
  f : K

structure Triple (K : Type) where
  u : K
  v : K
  d : K

def positive (s : K) := decide (0 < s)

/-- Discard literals with nonpositive square moments once, before sampling. -/
def screen : List (Literal K) → Run (List (Literal K))
  | [] => pure []
  | l :: ls => do
    let s ← step .read l.sigma
    let ok ← step .compare (positive s)
    let rest ← screen ls
    return cond ok (l :: rest) rest

omit [IsStrictOrderedRing K] in
theorem screen_spec (ls : List (Literal K)) :
    (screen ls).log.count = 2*ls.length ∧ (screen ls).out.length ≤ ls.length ∧
    ∀ l, l ∈ (screen ls).out ↔ l ∈ ls ∧ 0 < l.sigma := by
  induction ls with
  | nil => simp [screen]
  | cons l ls ih =>
    obtain ⟨cost,len,mem⟩ := ih
    simp only [screen, count_bind, count_step, count_pure, result_bind, result_pure,
      result_step, List.length_cons, cost]
    refine ⟨by omega,?_⟩
    by_cases h : 0 < l.sigma
    · simp only [positive, h, decide_true, Bool.cond_true]
      refine ⟨Nat.succ_le_succ len,?_⟩
      intro b
      by_cases e : b = l <;> simp [e,h,mem]
    · simp only [positive, h, decide_false, Bool.cond_false]
      refine ⟨len.trans (Nat.le_succ _),?_⟩
      intro b
      by_cases e : b = l <;> simp [e,h,mem]

def prepare (p : Page K) (l : Literal K) : Run (Triple K) := do
  let e ← step .read p.e
  let f ← step .read p.f
  let d ← step .read p.d
  let a ← step .read l.pi
  let b ← step .read l.rho
  let c ← step .read l.sigma
  let u ← step .mul (e*a)
  let v ← step .mul (f*b)
  let w ← step .mul (d*c)
  return ⟨u,v,w⟩

def line (x : K) (t : Triple K) : Run K := do
  let a ← step .sub (1-x)
  let b ← step .mul (t.u*a)
  let c ← step .mul (t.v*x)
  step .add (b+c)

def gain (x : K) (t : Triple K) : Run K := do
  let y ← line x t
  let z ← step .compare (min 0 y)
  let u ← step .mul (z*z)
  quotient u t.d

def score (p : Page K) (x : K) (l : Literal K) : Run K := do
  let t ← prepare p l
  let g ← gain x t
  step .neg (-g)

def benefit (p : Page K) (x : K) (l : Literal K) : K :=
  max 0 (-(p.e*(1-x)*l.pi + p.f*x*l.rho)) ^ 2 / (p.d*l.sigma)

omit [IsStrictOrderedRing K] in
private theorem score_count (p : Page K) (x : K) (l : Literal K) :
    (score p x l).log.count = 18 := rfl

private theorem score_out (p : Page K) (x : K) (l : Literal K) :
    (score p x l).out = -benefit p x l := by
  have rel (a : K) : max 0 (-a) = -min 0 a := by
    rcases le_total a 0 with h | h
    · rw [max_eq_right (neg_nonneg.mpr h), min_eq_right h]
    · rw [max_eq_left (neg_nonpos.mpr h), min_eq_left h, neg_zero]
  simp only [score, prepare, gain, line, result_bind, result_step, result_pure, quotient_out,
    benefit, rel, neg_mul_neg, sq, mul_right_comm p.e (1-x) l.pi, mul_right_comm p.f x l.rho]

/-- The same literal may win on several pages. -/
def sample (p : Fin 4 → Page K) (x : K) (l : Literal K) (ls : List (Literal K)) :=
  four fun j => best (score (p j) x) l ls

theorem sample_spec (p : Fin 4 → Page K) (x : K) (l : Literal K) (ls : List (Literal K)) :
    let s := sample p x l ls
    s.log.count = 76 * (ls.length + 1) - 4 ∧
    ∀ j, (s.out j).1 ∈ l :: ls ∧
      ∀ m ∈ l :: ls, benefit (p j) x m ≤ benefit (p j) x (s.out j).1 := by
  intro s
  constructor
  · have h := four_count (fun j => best (score (p j) x) l ls)
      (fun j => best_count _ _ _ (score_count (p j) x))
    unfold s sample
    omega
  intro j
  simp only [s, sample, four_out]
  obtain ⟨mem,eq,low⟩ := best_spec (score (p j) x) l ls
  refine ⟨mem,fun m hm => ?_⟩
  have h := low m hm
  rw [eq, score_out, score_out, neg_le_neg_iff] at h
  exact h

/-- Returning to the original table, the four winners maximize the gains
over precisely the eligible literals. Screening is shared across samples. -/
theorem select_literals (p : Fin 4 → Page K) (x : K) (table : List (Literal K))
    {l : Literal K} {ls : List (Literal K)} (live : (screen table).out = l :: ls) :
    let s := sample p x l ls
    s.log.count ≤ 76 * table.length ∧
    ∀ j, (s.out j).1 ∈ table ∧ 0 < (s.out j).1.sigma ∧
      ∀ m ∈ table, 0 < m.sigma → benefit (p j) x m ≤ benefit (p j) x (s.out j).1 := by
  intro s
  obtain ⟨_,size,members⟩ := screen_spec table
  rw [live, List.length_cons] at size
  rw [live] at members
  obtain ⟨steps,winners⟩ := sample_spec p x l ls
  refine ⟨?_,fun j => ?_⟩
  · unfold s
    omega
  obtain ⟨mem,upper⟩ := winners j
  obtain ⟨inTable,good⟩ := (members _).mp mem
  exact ⟨inTable,good,fun m hm pos => upper m ((members m).mpr ⟨hm,pos⟩)⟩

/-! ## Pricing a fixed embedding -/

variable (p : Row (Fin 4) K)

def readTriple (j : Fin 4) : Run (Triple K) := do
  let u ← step .read (p.u j)
  let v ← step .read (p.v j)
  let d ← step .read (p.d j)
  return ⟨u,v,d⟩

def addFour (f : Fin 4 → K) : Run K := do
  let x ← step .add (f 2 + f 3)
  let y ← step .add (f 1 + x)
  step .add (f 0 + y)

omit [LinearOrder K] [IsStrictOrderedRing K] in
@[simp] private theorem addFour_out (f : Fin 4 → K) :
    (addFour f).out = ∑ j, f j := by simp [addFour, Fin.sum_univ_succ]

def price (x : K) : Run K := do
  let a ← step .sub (1-x)
  let rr ← step .read p.rr
  let rs ← step .read p.rs
  let ss ← step .read p.ss
  let aa ← step .mul (a*a)
  let xx ← step .mul (x*x)
  let h₁ ← step .mul (rr*aa)
  let ra ← step .mul (rs*a)
  let h₂ ← step .mul (ra*x)
  let h₃ ← step .mul (ss*xx)
  let h ← step .add (h₁+h₂)
  let hub ← step .add (h+h₃)
  let g ← four (fun j => do
    let t ← readTriple p j
    gain x t)
  let sum ← addFour g
  step .sub (hub-sum)

omit [IsStrictOrderedRing K] in
private theorem price_out (x : K) : (price p x).out = p.price x := by
  simp only [price, result_bind, result_step, addFour_out, four_out, gain, line, quotient_out,
    readTriple, result_pure, Row.price, Row.hub, Row.linear, sq]

omit [IsStrictOrderedRing K] in
private theorem price_count (x : K) : (price p x).log.count = 60 := by
  simp only [price, four, addFour, gain, line, readTriple, count_bind, count_pure,
    count_step, quotient_count]

def scales (x : K) : Run (Fin 4 → K) :=
  four fun j => do
    let t ← readTriple p j
    let l ← line x t
    let z ← step .neg (-l)
    let m ← step .compare (max 0 z)
    step .div (m/t.d)

omit [IsStrictOrderedRing K] in
private theorem scales_out (x : K) : (scales p x).out = p.scales x := by
  funext j
  rw [scales, four_out]
  rfl

omit [IsStrictOrderedRing K] in
private theorem scales_count (x : K) : (scales p x).log.count = 40 := by
  simp only [scales, four, line, readTriple, count_bind, count_pure, count_step]

/-! ## Breakpoints and the right-hand cell at a breakpoint

The candidate list has fixed length. A missing interior root or rejected
vertex is replaced by zero, an endpoint that must be tested anyway.
Repeated roots require no sorting or equality tests.
-/

def below (x y : K) := decide (x < y)
def atMost (x y : K) := decide (x ≤ y)
def isZero (x : K) := decide (x = 0)

def rootOrZero (j : Fin 4) : Run K := do
  let u ← step .read (p.u j)
  let v ← step .read (p.v j)
  let s ← step .sub (v-u)
  let n ← step .neg (-u)
  let x ← quotient n s
  let lo ← step .compare (positive x)
  let hi ← step .compare (below x 1)
  return cond (lo && hi) x 0

omit [IsStrictOrderedRing K] in
private theorem root_out (j : Fin 4) : (rootOrZero p j).out =
    if 0 < p.root j ∧ p.root j < 1 then p.root j else 0 := by
  simp only [rootOrZero, result_bind, result_step, result_pure, quotient_out]
  change cond (positive (p.root j) && below (p.root j) 1) (p.root j) 0 = _
  by_cases h : 0 < p.root j <;> by_cases g : p.root j < 1 <;>
    simp [positive, below, h, g]

omit [IsStrictOrderedRing K] in
private theorem root_count (j : Fin 4) : (rootOrZero p j).log.count = 8 := by
  simp only [rootOrZero, count_bind, count_step, quotient_count, count_pure]

def lefts : Run (List K) := do
  let rs ← traverse (rootOrZero p) (Finset.univ : Finset (Fin 4)).toList
  return 0 :: rs

omit [IsStrictOrderedRing K] in
private theorem lefts_length : (lefts p).out.length = 5 := by simp [lefts]

omit [IsStrictOrderedRing K] in
private theorem lefts_count : (lefts p).log.count = 32 := by
  simp [lefts, traverse_count _ _ (root_count p)]

private theorem lefts_mem (x : K) :
    x ∈ (lefts p).out ↔ x ∈ p.breaks.erase 1 := by
  simp only [lefts, result_bind, result_pure, traverse_out, List.mem_cons, List.mem_map,
    Finset.mem_toList, Finset.mem_univ, true_and, root_out]
  constructor
  · rintro (rfl | ⟨j,h⟩)
    · exact Finset.mem_erase.mpr ⟨zero_ne_one, p.zero_mem⟩
    subst x
    split
    · rename_i h
      exact Finset.mem_erase.mpr ⟨h.2.ne, by simp [Row.breaks, h, Finset.mem_image_of_mem p.root
        (Finset.mem_univ j)]⟩
    exact Finset.mem_erase.mpr ⟨zero_ne_one,p.zero_mem⟩
  · simp only [Finset.mem_erase, Row.breaks, Finset.mem_insert, Finset.mem_filter,
      Finset.mem_image, Finset.mem_univ, true_and]
    rintro ⟨ne,mem⟩
    rcases mem with h | h | ⟨⟨j,rfl⟩,lo,hi⟩
    · exact Or.inl h
    · exact (ne h).elim
    exact Or.inr ⟨j, ite_eq_left ⟨lo,hi⟩⟩

private theorem breaks_mem (x : K) : x ∈ 1 :: (lefts p).out ↔ x ∈ p.breaks := by
  rw [List.mem_cons, lefts_mem, Finset.mem_erase]
  by_cases h : x = 1 <;> simp [h, p.one_mem]

/-- Only the quadratic and linear coefficients enter the vertex. -/
def pageTerms (l : K) (j : Fin 4) : Run (K × K) := do
  let t ← readTriple p j
  let s ← step .sub (t.v-t.u)
  let n ← step .neg (-t.u)
  let root ← quotient n s
  let z ← step .compare (isZero s)
  let nonpos ← step .compare (atMost t.u 0)
  let before ← step .compare (atMost root l)
  let neg ← step .compare (below s 0)
  let pos ← step .compare (positive s)
  let on := cond z nonpos (cond before neg pos)
  let aa ← step .mul (s*s)
  let a ← step .div (aa/t.d)
  let twice ← step .mul (2*t.u)
  let bb ← step .mul (twice*s)
  let b ← step .div (bb/t.d)
  return cond on (a,b) (0,0)

omit [IsStrictOrderedRing K] in
private theorem terms_count (l : K) (j : Fin 4) :
    (pageTerms p l j).log.count = 17 := by
  simp only [pageTerms, readTriple, count_bind, count_step, count_pure, quotient_count]

omit [IsStrictOrderedRing K] in
private theorem terms_out (l : K) (j : Fin 4) :
    (pageTerms p l j).out = ((p.pageQuad l j).a, (p.pageQuad l j).b) := by
  simp only [pageTerms, readTriple, result_bind, result_step, result_pure, quotient_out]
  let on := cond (isZero (p.slope j)) (atMost (p.u j) 0)
    (cond (atMost (p.root j) l) (below (p.slope j) 0) (positive (p.slope j)))
  change cond on (p.slope j * p.slope j / p.d j, 2*p.u j*p.slope j / p.d j) (0,0) = _
  have active : on = true ↔ p.active l j := by
    by_cases z : p.slope j = 0 <;> by_cases b : p.root j ≤ l <;>
      simp [on, isZero, atMost, below, positive, Row.active, z, b]
  cases h : on with
  | false =>
    have off := mt active.mpr (show on ≠ true by simp [h])
    simp [Row.pageQuad, off]
  | true => simp [Row.pageQuad, active.mp h, sq]

def cellTerms (l : K) : Run (K × K) := do
  let t ← four (pageTerms p l)
  let sa ← addFour (fun j => (t j).1)
  let sb ← addFour (fun j => (t j).2)
  let rr ← step .read p.rr
  let rs ← step .read p.rs
  let ss ← step .read p.ss
  let r ← step .sub (rr-rs)
  let u ← step .add (r+ss)
  let a ← step .sub (u-sa)
  let twice ← step .mul (2*rr)
  let v ← step .sub (rs-twice)
  let b ← step .sub (v-sb)
  return (a,b)

omit [IsStrictOrderedRing K] in
private theorem cell_count (l : K) : (cellTerms p l).log.count = 83 := by
  simp only [cellTerms, count_bind, count_step, count_pure, four_count _ (terms_count p l), addFour]

omit [IsStrictOrderedRing K] in
private theorem cell_out (l : K) :
    (cellTerms p l).out = ((p.cell l).a, (p.cell l).b) := by
  simp only [cellTerms, result_bind, result_step, result_pure, addFour_out, four_out, terms_out]
  rfl

/-- A vertex must not pass any breakpoint strictly to the right of l. -/
def allRight (l v : K) : List K → Run Bool
  | [] => pure true
  | b :: bs => do
    let lt ← step .compare (below l b)
    let le ← step .compare (atMost v b)
    let tail ← allRight l v bs
    return (!lt || le) && tail

omit [Field K] [IsStrictOrderedRing K] in
private theorem right_count (l v : K) (bs : List K) :
    (allRight l v bs).log.count = 2*bs.length := by
  induction bs <;> simp only [allRight, count_bind, count_step, count_pure,
    List.length_nil, List.length_cons]
  omega

omit [Field K] [IsStrictOrderedRing K] in
private theorem right_out (l v : K) (bs : List K) :
    (allRight l v bs).out = true ↔ ∀ b ∈ bs, l < b → v ≤ b := by
  induction bs with
  | nil => simp [allRight]
  | cons b bs ih =>
    by_cases h : l < b <;> simp [allRight, below, atMost, h, ih]

def vertexOrZero (bs : List K) (l : K) : Run K := do
  let ab ← cellTerms p l
  let n ← step .neg (-ab.2)
  let d ← step .mul (2*ab.1)
  let v ← quotient n d
  let pos ← step .compare (positive ab.1)
  let lo ← step .compare (atMost l v)
  let hi ← allRight l v bs
  return cond (pos && lo && hi) v 0

omit [IsStrictOrderedRing K] in
private theorem vertex_count (l : K) :
    (vertexOrZero p (1 :: (lefts p).out) l).log.count = 101 := by
  simp only [vertexOrZero, count_bind, count_step, count_pure, cell_count, quotient_count,
    right_count, List.length_cons, lefts_length]

private theorem vertex_out (l : K) :
    let v := (p.cell l).vertex
    (vertexOrZero p (1 :: (lefts p).out) l).out =
      if 0 < (p.cell l).a ∧ l ≤ v ∧ ∀ y ∈ p.breaks, l < y → v ≤ y then v else 0 := by
  intro v
  simp only [vertexOrZero, result_bind, result_step, result_pure, cell_out, quotient_out]
  let test := positive (p.cell l).a && atMost l v && (allRight l v (1 :: (lefts p).out)).out
  change cond test v 0 = _
  have crit : test = true ↔ 0 < (p.cell l).a ∧ l ≤ v ∧ ∀ y ∈ p.breaks, l < y → v ≤ y := by
    simp only [test, positive, atMost, Bool.and_eq_true, decide_eq_true_eq, right_out,
      breaks_mem, and_assoc]
  cases h : test with
  | true => rw [ite_eq_left (crit.mp h), Bool.cond_true]
  | false => rw [ite_eq_right (mt crit.mpr (by simp [h])), Bool.cond_false]

/-- The endpoint 1 is the first candidate. These are the remaining slots. -/
def tailSlots : Run (List K) := do
  let ls ← lefts p
  let vs ← traverse (vertexOrZero p (1 :: ls)) ls
  return ls ++ vs

omit [IsStrictOrderedRing K] in
private theorem slots_length : (tailSlots p).out.length = 10 := by
  simp [tailSlots, lefts_length]

omit [IsStrictOrderedRing K] in
private theorem slots_count : (tailSlots p).log.count = 537 := by
  simp only [tailSlots, count_bind, count_pure, lefts_count, traverse_count _ _ (vertex_count p),
    lefts_length]

/-- Duplicate endpoints and padding do not change the candidate set. -/
theorem slots_mem (x : K) : x ∈ 1 :: (tailSlots p).out ↔ x ∈ p.candidates := by
  simp only [tailSlots, result_bind, result_pure, traverse_out, List.mem_cons,
    List.mem_append, List.mem_map, ← or_assoc]
  rw [← List.mem_cons, breaks_mem]
  simp only [lefts_mem, Row.candidates, Finset.mem_union, Finset.mem_image, Finset.mem_filter]
  constructor
  · rintro (h | ⟨l,hl,h⟩)
    · exact Or.inl h
    rw [vertex_out] at h
    split at h
    · rename_i pass
      exact Or.inr ⟨l, ⟨hl,pass⟩, h⟩
    · exact Or.inl (h ▸ p.zero_mem)
  · rintro (h | ⟨l,⟨hl,pass⟩,rfl⟩)
    · exact Or.inl h
    exact Or.inr ⟨l,hl,by rw [vertex_out, ite_eq_left pass]⟩

structure Solution (K : Type) where
  a : K
  x : K
  g : Fin 4 → K
  value : K

def solve : Run (Solution K) := do
  let xs ← tailSlots p
  let r ← best (price p) 1 xs
  let g ← scales p r.1
  let a ← step .sub (1-r.1)
  return ⟨a,r.1,g,r.2⟩

/-- The fixed-size search computes all eleven slots, minimizes over them
and returns the normalized hub and page scales. -/
theorem solve_spec :
    let s := (solve p).out
    (solve p).log.count = 1248 ∧ s.x ∈ p.candidates ∧
    s.a = 1-s.x ∧ s.g = p.scales s.x ∧ s.value = p.price s.x ∧
    p.value s.a s.x s.g = s.value ∧
    (∀ y ∈ Set.Icc (0 : K) 1, s.value ≤ p.price y) ∧
    (s.value < 0 ↔ ∃ a b g, 0 ≤ a ∧ 0 ≤ b ∧ (∀ j, 0 ≤ g j) ∧ p.value a b g < 0) := by
  intro s
  have cost : (solve p).log.count = 1248 := by
    simp only [solve, count_bind, count_pure, count_step, slots_count, scales_count,
      best_count _ _ _ (price_count p), slots_length]
  let r := (best (price p) 1 (tailSlots p).out).out
  obtain ⟨mem,val,low⟩ := best_spec (price p) 1 (tailSlots p).out
  have eq : s = ⟨1-r.1, r.1, p.scales r.1, r.2⟩ := by
    simp only [s, solve, result_bind, result_step, result_pure, scales_out]
    rfl
  have vr : r.2 = p.price r.1 := val.trans (price_out p _)
  have hx : r.1 ∈ p.candidates := (slots_mem p _).mp mem
  have bestPrice : ∀ y ∈ Set.Icc (0 : K) 1, r.2 ≤ p.price y := by
    apply (p.price_lower_iff _).mpr
    exact fun y hy => (low y ((slots_mem p y).mpr hy)).trans_eq (price_out p y)
  rw [eq]
  refine ⟨cost,hx,rfl,rfl,vr,(p.scales_attain _).trans vr.symm,bestPrice,?_⟩
  rw [p.negative_iff]
  exact ⟨fun h => ⟨r.1,p.candidates_subset hx,vr ▸ h⟩,
    fun ⟨y,hy,h⟩ => (bestPrice y hy).trans_lt h⟩

/-! ## From the literal table to the normalized row -/

structure Input (K : Type) where
  nu : K
  mu : K
  rr : K
  rs : K
  ss : K
  page : Fin 4 → Page K
  literal : Fin 4 → Literal K

structure Data (K : Type) where
  rr : K
  rs : K
  ss : K
  terms : Fin 4 → Triple K

namespace Input
variable (E : Input K)

def data : Data K :=
  ⟨E.nu * E.rr, -2 * E.mu * E.rs, E.ss, fun j =>
    ⟨(E.page j).e * (E.literal j).pi, (E.page j).f * (E.literal j).rho,
      (E.page j).d * (E.literal j).sigma⟩⟩

def assemble : Run (Data K) := do
  let n ← step .read E.nu
  let m ← step .read E.mu
  let rr ← step .read E.rr
  let rs ← step .read E.rs
  let ss ← step .read E.ss
  let a ← step .mul (n*rr)
  let b ← step .mul (-2*m)
  let c ← step .mul (b*rs)
  let t ← four (fun j => prepare (E.page j) (E.literal j))
  return ⟨a,c,ss,t⟩

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem assemble_out : E.assemble.out = E.data := by
  simp only [assemble, data, result_bind, result_step, result_pure]
  congr 1
  funext j
  rw [four_out]
  rfl

omit [LinearOrder K] [IsStrictOrderedRing K] in
private theorem assemble_count : E.assemble.log.count = 44 := by
  simp only [assemble, prepare, four, count_bind, count_step, count_pure]

def asRow (t : Data K) (pos : ∀ j, 0 < (t.terms j).d) : Row (Fin 4) K where
  rr := t.rr
  rs := t.rs
  ss := t.ss
  u j := (t.terms j).u
  v j := (t.terms j).v
  d j := (t.terms j).d
  positive := pos

def row (h : ∀ j, 0 < (E.page j).d ∧ 0 < (E.literal j).sigma) : Row (Fin 4) K :=
  asRow E.data (fun j => mul_pos (h j).1 (h j).2)

def priceEmbedding (h : ∀ j, 0 < (E.page j).d ∧ 0 < (E.literal j).sigma) :
    Run (Solution K) :=
  let t := E.assemble
  let p := asRow t.out (fun j => by
    change 0 < (E.assemble.out.terms j).d
    rw [assemble_out]
    exact (E.row h).positive j)
  let s := solve p
  ⟨s.out, .seq t.log s.log⟩

/-- For one embedding, the 44 units for the moment coefficients precede
the 1248 units for the candidate search and scale reconstruction. -/
theorem embedding_trace (h : ∀ j, 0 < (E.page j).d ∧ 0 < (E.literal j).sigma) :
    (E.priceEmbedding h).log.count = 1292 ∧
    (E.priceEmbedding h).out = (solve (E.row h)).out := by
  have eq (t : Data K) (pos : ∀ j, 0 < (t.terms j).d) (ht : t = E.data) :
      asRow t pos = E.row h := by subst t; rfl
  unfold priceEmbedding
  dsimp only
  rw [eq _ _ E.assemble_out, Log.count, assemble_count, (solve_spec _).1]
  exact ⟨rfl,rfl⟩

end Input
end Minlp.BandPricing.Search
