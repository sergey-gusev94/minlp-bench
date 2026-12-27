module

public import Minlp.RationalElimination

@[expose] public section

/-!
# Symmetric elimination for the reachable recourse Hessians

A positive pivot contributes its row as a square with coefficient equal to
the reciprocal pivot. If all diagonal entries vanish, only the zero matrix
can pass. The minor bound applies to every stage, even on rejected inputs.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ
open scoped Classical

variable {V : Type*} [Fintype V]

def lin (a : V → ℚ) (x : V → ℝ) := ∑ i, (a i : ℝ) * x i

def form (A : Matrix V V ℚ) (x : V → ℝ) := ∑ i, x i * lin (A i) x

def Positive (A : Matrix V V ℚ) := ∀ x, 0 ≤ form A x

abbrev Square (V : Type*) := ℚ × (V → ℚ)

def expansion (s : List (Square V)) (x : V → ℝ) :=
  (s.map fun p => (p.1 : ℝ) * (lin p.2 x)^2).sum

private def basis (i : V) (j : V) : ℝ := if j = i then 1 else 0

private theorem lin_shift (a : V → ℚ) (x : V → ℝ) (i : V) (t : ℝ) :
    lin a (x + t • basis i) = lin a x + t * a i := by
  simp [lin,basis,mul_add,sum_add_distrib,mul_comm t]

private theorem form_shift {A : Matrix V V ℚ} (sym : ∀ i j, A i j = A j i)
    (x : V → ℝ) (i : V) (t : ℝ) :
    form A (x + t • basis i) =
      form A x + 2*t*lin (A i) x + t^2*A i i := by
  have h : ∑ j, x j * (t * (A j i : ℝ)) = t * lin (A i) x := by
    rw [lin,mul_sum]
    exact sum_congr rfl fun j _ => by rw [sym j i]; ring
  simp only [form,lin_shift,Pi.add_apply,Pi.smul_apply,smul_eq_mul,
    add_mul,mul_add,sum_add_distrib,h]
  simp [basis]
  ring

private theorem zero_diagonal {A : Matrix V V ℚ} (sym : ∀ i j, A i j = A j i)
    (hd : ∀ i, A i i = 0) (hp : Positive A) (i j : V) : A i j = 0 := by
  have hi := hp (basis j + (- (A i j : ℝ)) • basis i)
  rw [form_shift sym] at hi
  have h : form A (basis j) = 0 := by simp [form,lin,basis,hd]
  rw [h,hd i] at hi
  simp [lin,basis] at hi
  exact_mod_cast (show (A i j : ℝ) = 0 by nlinarith [sq_nonneg (A i j : ℝ)])

theorem split_form {A : Matrix V V ℚ} (sym : ∀ i j, A i j = A j i) (p : V) (x : V → ℝ) :
    form A x = (↑(1 / A p p) : ℝ) * (lin (A p) x)^2 + form (update A p p) x := by
  have step (i) : lin (update A p p i) x =
      lin (A i) x - ((A p i : ℝ) / A p p) * lin (A p) x := by
    rw [lin,lin,lin,mul_sum,← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    rw [update_apply, sym i p]
    push_cast
    ring
  have h : ∑ i, x i * (((A p i : ℝ) / A p p) * lin (A p) x) =
      (↑(1 / A p p) : ℝ) * (lin (A p) x)^2 := by
    rw [sq,← mul_assoc]
    conv => rhs; arg 1; arg 2; unfold lin
    rw [mul_sum,sum_mul]
    refine sum_congr rfl fun i _ => ?_
    push_cast
    ring
  simp only [form,step,mul_sub,sum_sub_distrib,h,add_sub_cancel]

private theorem positive_step {A : Matrix V V ℚ} (sym : ∀ i j, A i j = A j i)
    {p : V} (nz : A p p ≠ 0) : Positive A ↔ 0 < A p p ∧ Positive (update A p p) := by
  have ne : (A p p : ℝ) ≠ 0 := by exact_mod_cast nz
  constructor
  · intro hp
    have h : 0 ≤ (A p p : ℝ) := by simpa [form,lin,basis] using hp (basis p)
    refine ⟨by exact_mod_cast lt_of_le_of_ne h ne.symm, fun x => ?_⟩
    have hx := hp (x + (-lin (A p) x / (A p p : ℝ)) • basis p)
    rw [form_shift sym,split_form sym p x] at hx
    push_cast at hx
    convert hx using 1
    field_simp
    ring
  rintro ⟨pos,rest⟩ x
  rw [split_form sym p x]
  exact add_nonneg (by positivity) (rest x)

omit [Fintype V] in
private theorem symmetric_step {A : Matrix V V ℚ} (sym : ∀ i j, A i j = A j i) (p i j : V) :
    update A p p i j = update A p p j i := by
  rw [update_apply,update_apply,sym i j,sym i p,sym j p,mul_comm]

private def live (A : Matrix V V ℚ) := univ.filter fun i => ∃ j, A i j ≠ 0

private theorem drop {A : Matrix V V ℚ} {p : V} (nz : A p p ≠ 0) :
    (live (update A p p)).card < (live A).card := by
  apply card_lt_card
  constructor
  · intro i hi
    obtain ⟨_,j,hj⟩ := mem_filter.mp hi
    refine mem_filter.mpr ⟨mem_univ i, ?_⟩
    by_contra! h
    apply hj
    rw [update_apply,h j,h p,zero_mul,zero_div,sub_zero]
  · intro sub
    obtain ⟨_,j,hj⟩ := mem_filter.mp (sub (mem_filter.mpr ⟨mem_univ p,p,nz⟩))
    apply hj
    rw [update_apply,mul_div_cancel_left₀ _ nz,sub_self]

def pivotTrace (A : Matrix V V ℚ) (p : V) :=
  [width (A p p), width (A p p)] ++ (visits fun j => [width (A p j)]) ++ updateTrace A p p

/-- The trace includes pivot search, a scan for the final zero block, the pivot sign,
the reciprocal, each copied row entry and every rank-one update. -/
def factor : ℕ → Matrix V V ℚ → Run (Option (List (Square V)))
  | 0, _ => ⟨some [], []⟩
  | k+1, A =>
    let pick := scan (fun i => A i i)
    match pick.result with
    | none =>
      let test := scan (fun p : V × V => A p.1 p.2)
      ⟨if test.result = none then some [] else none, pick.trace ++ test.trace⟩
    | some p =>
      if 0 < A p p then
        let rest := factor k (update A p p)
        ⟨rest.result.map ((1 / A p p,A p) :: ·), pick.trace ++ pivotTrace A p ++ rest.trace⟩
      else ⟨none, pick.trace ++ [width (A p p)]⟩

def Correct (A : Matrix V V ℚ) : Option (List (Square V)) → Prop
  | none => ¬Positive A
  | some s => Positive A ∧ (∀ p ∈ s, 0 < p.1) ∧ ∀ x, form A x = expansion s x

private theorem correct_aux (k : ℕ) (A : Matrix V V ℚ) (sym : ∀ i j, A i j = A j i)
    (hk : (live A).card ≤ k) : Correct A (factor k A).result := by
  have z (hz : ∀ i j, A i j = 0) : Correct A (some []) := by
    simp [Correct,Positive,form,lin,hz,expansion]
  induction k generalizing A with
  | zero =>
    apply z
    intro i j
    by_contra ne
    have h : (live A).Nonempty := ⟨i,mem_filter.mpr ⟨mem_univ _,j,ne⟩⟩
    exact (card_pos.mpr h).not_ge hk
  | succ k ih =>
    simp only [factor]
    cases h : (scan fun i => A i i).result with
    | none =>
      simp only
      split
      next he => exact z fun i j => scan_none he (i,j)
      next he =>
        intro hp
        cases hi : (scan fun p : V × V => A p.1 p.2).result with
        | none => exact he hi
        | some p => exact scan_some hi (zero_diagonal sym (scan_none h) hp p.1 p.2)
    | some p =>
      have nz : A p p ≠ 0 := scan_some (f := fun i => A i i) h
      simp only
      split
      next pos =>
        have ht := ih _ (symmetric_step sym p) (Nat.le_of_lt_succ ((drop nz).trans_le hk)) (by
          intro hz
          simp [Correct,Positive,form,lin,hz,expansion])
        cases he : (factor k (update A p p)).result with
        | none =>
          rw [he] at ht
          exact fun hp => ht ((positive_step sym nz).mp hp).2
        | some s =>
          rw [he] at ht
          obtain ⟨hp,hs,hf⟩ := ht
          refine ⟨(positive_step sym nz).mpr ⟨pos,hp⟩,?_,fun x => ?_⟩
          · simp only [List.forall_mem_cons]
            exact ⟨by simp [pos],hs⟩
          · rw [split_form sym p x,hf]
            rfl
      next neg => exact fun hp => neg ((positive_step sym nz).mp hp).1

theorem factor_correct (A : Matrix V V ℚ) (sym : ∀ i j, A i j = A j i) :
    Correct A (factor (Fintype.card V) A).result :=
  correct_aux _ A sym (card_le_univ _)


/-- Width of every output coefficient, including reciprocals. -/
def Bounded (n H : ℕ) : Option (List (Square V)) → Prop
  | none => True
  | some s => s.length ≤ n ∧ ∀ p ∈ s, Small H p.1 ∧ ∀ j, Small H (p.2 j)

def passOps (n : ℕ) := n + (2 + n + 3 * (n*n))

private theorem pivot_bound {A : Matrix V V ℚ} {H : ℕ} (cur : ∀ i j, Small H (A i j))
    (p : V) : TraceBound (pivotTrace A p)
      (2 + Fintype.card V + 3 * (Fintype.card V * Fintype.card V)) (3*H) := by
  have w (i j) : width (A i j) ≤ 3*H := (width_le (cur i j)).trans (by omega)
  have hr : TraceBound (visits fun j => [width (A p j)]) (Fintype.card V) (3*H) := by
    conv => arg 2; rw [← Nat.mul_one (Fintype.card V)]
    exact TraceBound.visits_bound fun j => by simp [TraceBound,w]
  have h : TraceBound [width (A p p),width (A p p)] 2 (3*H) := by simp [TraceBound,w]
  exact (h.append hr).append (update_bound cur p p)

private theorem stage_bound {T A : Matrix V V ℚ} {k n L : ℕ} (s : Stage T A k)
    (h : ∀ i j, Small L (T i j)) (fuel : ℕ) (hn : Fintype.card V ≤ n)
    (room : k + fuel ≤ n) :
    let H := solveBits (n+1) L
    Bounded fuel H (factor fuel A).result ∧
      TraceBound (factor fuel A).trace (fuel * passOps n) (3*H) := by
  induction fuel generalizing k A with
  | zero => simp [factor,Bounded,TraceBound]
  | succ fuel ih =>
    let H := solveBits (n+1) L
    have cur : ∀ i j, Small H (A i j) := s.small h (by omega)
    have search : TraceBound (scan (fun i => A i i)).trace n (3*H) :=
      (scan_bound fun i => cur i i).widen hn (by omega)
    simp only [factor]
    cases pick : (scan fun i => A i i).result with
    | none =>
      have last : TraceBound (scan (fun p : V × V => A p.1 p.2)).trace (n*n) (3*H) := by
        refine (scan_bound (fun p : V × V => cur p.1 p.2)).widen ?_ (by omega)
        rw [Fintype.card_prod]
        exact Nat.mul_le_mul hn hn
      refine ⟨?_,(search.append last).widen ?_ le_rfl⟩
      · simp only
        split <;> simp [Bounded]
      · rw [Nat.succ_mul,passOps]
        omega
    | some p =>
      have nz := scan_some (f := fun i => A i i) pick
      simp only
      split
      · obtain ⟨out,tail⟩ := ih (s.step p p nz) (by omega)
        refine ⟨?_,?_⟩
        · cases he : (factor fuel (update A p p)).result with
          | none => trivial
          | some a =>
            rw [he] at out
            refine ⟨Nat.succ_le_succ out.1,?_⟩
            rw [List.forall_mem_cons]
            exact ⟨⟨by simpa using (Small.one 0).div (cur p p),cur p⟩,out.2⟩
        · rw [Nat.succ_mul, Nat.add_comm]
          exact (search.append ((pivot_bound cur p).widen (by gcongr) le_rfl)).append tail
      · have w : TraceBound [width (A p p)] 1 (3*H) := by
          have := width_le (cur p p)
          simp [TraceBound]
          omega
        refine ⟨trivial,(search.append w).widen ?_ le_rfl⟩
        rw [Nat.succ_mul,passOps]
        omega

def factorWork (n L : ℕ) := n * passOps n * unitCost (3*solveBits (n+1) L)

/-- No PSD promise is required for the bit bound. A successful run returns at
most one square per dimension and includes no zero-weight squares. -/
theorem factor_bound {A : Matrix V V ℚ} {n L : ℕ} (hn : Fintype.card V ≤ n)
    (h : ∀ i j, Small L (A i j)) :
    Bounded (Fintype.card V) (solveBits (n+1) L) (factor (Fintype.card V) A).result ∧
      bitWork (factor (Fintype.card V) A).trace ≤ factorWork n L := by
  obtain ⟨out,cost⟩ := stage_bound (start A) h (Fintype.card V) hn (by omega)
  exact ⟨out,cost.bit_work.trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hn))⟩

end Minlp.RecourseWork
