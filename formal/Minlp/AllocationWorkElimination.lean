module

public import Minlp.AllocationWorkModel

@[expose] public section

/-!
# Elimination with a trace of operand widths

The scan reads the entire column and chooses its first nonzero entry.
The recurrence charges each use of a pivoted entry and each coordinate
of the recursive solution separately. This permits recomputation. The
bound depends only on the order of the local system and the work for
one input entry. It need not be polynomial in the rank.
-/

noncomputable section
namespace Minlp.AllocationWork
open RationalElimination BorderedZ AllocationStationary

variable {I : Type*} {b n d m t : ℕ}

def pivotScan (l : List I) (f : I → Run ℚ) : Run (Option I) :=
  ⟨l.find? (fun i => decide ((f i).result ≠ 0)),
    l.flatMap fun i => width (f i).result :: (f i).trace⟩

theorem pivotScan_size {l : List I} {f : I → Run ℚ} (hl : l.length ≤ d)
    (hf : ∀ i, Sized b n (f i)) :
    Budget (d*(n+1)) ((b+1)*n) (pivotScan l f).trace := by
  have aux (rows : List I) :
      Budget (rows.length*(n+1)) ((b+1)*n) (pivotScan rows f).trace := by
    induction rows with
    | nil => exact ⟨by simp [pivotScan],by simp [pivotScan]⟩
    | cons i rows ih =>
      rw [List.length_cons,Nat.succ_mul,Nat.add_comm]
      exact ((hf i).paid.cons (width_le (hf i).small)).append ih
  exact (aux l).mono (Nat.mul_le_mul_right _ hl) le_rfl

theorem Sized.prepend {x : Run ℚ} {s : List ℕ} (hx : Sized b m x)
    (hs : Budget d ((b+1)*n) s) (hm : n ≤ m) :
    Sized b (d+m) (x.prepend s) := by
  have h := Nat.mul_le_mul_left (b+1) (Nat.le_add_left m d)
  exact ⟨hx.small.mono h,(hs.mono le_rfl ((Nat.mul_le_mul_left _ hm).trans h)).append
    (hx.paid.mono le_rfl h)⟩

def pivoted (C : I → I → Run ℚ) (i k j m : I) :=
  sub (C j m) (mul (div (C j k) (C i k)) (C i m))

def canceled (C : I → I → Run ℚ) (r : I → Run ℚ) (i k j : I) :=
  sub (r j) (mul (div (C j k) (C i k)) (r i))

variable [Fintype I] [DecidableEq I]

def substitute (C : I → I → Run ℚ) (r : I → Run ℚ) (i k : I) (z : I → Run ℚ) (m : I) :=
  add (z m) (if m = k then
    div (sub (r i) (total fun j => mul (C i j) (z j))) (C i k) else read 0)

def runElim (rows : List I) (C : I → I → Run ℚ) (r : I → Run ℚ) :
    List I → I → Run ℚ
  | [] => fun _ => read 0
  | k :: ks =>
    let test := pivotScan rows (fun i => C i k)
    let z := match test.result with
      | none => runElim rows C r ks
      | some i => substitute C r i k
        (runElim rows (pivoted C i k) (canceled C r i k) ks)
    fun m => (z m).prepend test.trace

theorem runElim_result (rows : List I) (C : I → I → Run ℚ) (r : I → Run ℚ)
    (cols : List I) (m : I) :
    (runElim rows C r cols m).result =
      Elimination.eliminate rows (fun i j => (C i j).result) (fun i => (r i).result) cols m := by
  induction cols generalizing C r m with
  | nil => rfl
  | cons k ks ih =>
    rw [runElim,Elimination.eliminate]
    simp only [Run.prepend,pivotScan]
    cases h : rows.find? (fun i => decide ((C i k).result ≠ 0)) with
    | none => exact ih C r m
    | some i =>
      simp only [substitute,add_val,apply_ite Run.result,div_val,sub_val,
        total_result,mul_val,read_val,ih,Elimination.back]
      rfl

/-- A pivoted entry uses four inputs and three arithmetic operations.
The scan takes at most d tests. Back substitution forms a dot product of
length at most d, a difference, a quotient and a sum. -/
def elimNodes (d : ℕ) : ℕ → ℕ → ℕ
  | 0,_ => 1
  | t+1,n =>
    let p := elimNodes d t (4*n+3)
    d*(n+1) + (p + 2*n + d*(n+p+2) + 4)

theorem runElim_size {rows cols : List I} {C : I → I → Run ℚ} {r : I → Run ℚ}
    (hd : Fintype.card I ≤ d) (hr : rows.length ≤ d) (hc : cols.length ≤ t)
    (hC : ∀ i j, Sized b n (C i j)) (h : ∀ i, Sized b n (r i)) (m : I) :
    Sized b (elimNodes d t n) (runElim rows C r cols m) := by
  induction t generalizing n C r cols m with
  | zero =>
    have : cols = [] := List.length_eq_zero_iff.mp (Nat.eq_zero_of_le_zero hc)
    subst cols
    exact Sized.input (Small.zero b)
  | succ t ih =>
    rw [elimNodes]
    let p := elimNodes d t (4*n+3)
    cases cols with
    | nil => exact (Sized.input (Small.zero b)).mono (by omega)
    | cons k ks =>
      have hks := Nat.le_of_succ_le_succ hc
      have scan := pivotScan_size hr (fun i => hC i k)
      rw [runElim]
      refine Sized.prepend ?_ scan (by omega)
      cases ht : (pivotScan rows (fun i => C i k)).result with
      | none =>
        exact (ih hks (fun i j => (hC i j).mono (show n ≤ 4*n+3 by omega))
          (fun i => (h i).mono (by omega)) m).mono (by omega)
      | some i =>
        have hc' (a j) : Sized b (4*n+3) (pivoted C i k a j) :=
          ((hC a j).minus (((hC a k).divide (hC i k)).times (hC i j))).mono (by omega)
        have hr' (a) : Sized b (4*n+3) (canceled C r i k a) :=
          ((h a).minus (((hC a k).divide (hC i k)).times (h i))).mono (by omega)
        have z (a) : Sized b p (runElim rows (pivoted C i k) (canceled C r i k) ks a) :=
          ih hks hc' hr' a
        simp only [substitute]
        split
        · refine ((z m).plus (((h i).minus
            (Sized.sum hd fun j => (hC i j).times (z j))).divide (hC i k))).mono ?_
          change p + (n + (d*(n+p+2)+1) + 1 + n + 1) + 1 ≤ p + 2*n + d*(n+p+2) + 4
          omega
        · exact ((z m).plus (Sized.input (Small.zero b))).mono (by omega)

end Minlp.AllocationWork
