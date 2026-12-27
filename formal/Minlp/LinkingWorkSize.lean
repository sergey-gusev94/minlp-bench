module

public import Minlp.LinkingWorkTrials

@[expose] public section

/-!
# Formula sizes for the two rounds of root isolation

The row count is k and N bounds the number of leaves plus slacks. Bounds
below count the entire expansion, including repeated subexpressions and
all permutations in determinants. No arithmetic sharing is needed.
-/

noncomputable section
namespace Minlp.LinkingOracle.Work

open Expr
open scoped Classical

def boundSize (N : ℕ) := N*8 + 12
def signSize (k : ℕ) := detSize k 5 + k*(detSize k 5+9) + 24
def rhsSize (N : ℕ) := N*(boundSize N+7) + 10
def leafSize (k N : ℕ) := detSize k (rhsSize N) + boundSize N + detSize k 5 + 3
def exprSize (k N : ℕ) :=
  let z := leafSize k N
  signSize k + 8*(z+N*(z+7)+10)

def degrees (k : ℕ) := 4*k+6

variable {I J : Type*} {m : Model I J} {b N : ℕ} (hs : m.DataSize b)

private theorem line_good {a q : ℚ} (h : Fits b a) (g : Fits b q) :
    Good b 1 5 (line a q) :=
  ((literal h).widen (by decide) le_rfl).plus ((literal g).times variable_good)

private theorem mulX_good {q : ℚ} (g : Fits b q) :
    Good b 1 3 (mulX q) := (literal g).times variable_good

private theorem scale_good (x : ℝ) : Good b 1 1 (scale x) := by
  unfold scale
  split
  · exact one.widen (by decide) le_rfl
  exact variable_good

private theorem pick_good {p q : Expr} (x : ℝ) (h : Good b 1 3 p) (g : Good b 1 3 q) :
    Good b 1 3 (pickMin x p q) ∧ Good b 1 3 (pickMax x p q) := by
  unfold pickMin pickMax
  split
  · exact ⟨h,g⟩
  exact ⟨g,h⟩

private theorem compare_good {p q : Expr} (h : Good b 1 3 p) (g : Good b 1 3 q) :
    Good b 2 10 (compareRatio p q) := (h.sub g).times variable_good

include hs

theorem switches_good {p : Expr} {j : J} (hp : p ∈ switches m j) : Good b 2 10 p := by
  have h : Good b 1 3 (lit (m.p j)) := (literal (hs.p j)).widen (by decide) (by decide)
  have g : Good b 1 3 (lit (m.q j)) := (literal (hs.q j)).widen (by decide) (by decide)
  simp only [switches,List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl
  · exact compare_good h g
  · exact compare_good (mulX_good (hs.l j)) h
  · exact compare_good (mulX_good (hs.l j)) g
  · exact compare_good (mulX_good (hs.u j)) h
  · exact compare_good (mulX_good (hs.u j)) g

theorem extremes_good (x : ℝ) (j : J) : Good b 1 3 (low m x j) ∧ Good b 1 3 (high m x j) := by
  have h : Good b 1 3 (lit (m.p j)) := (literal (hs.p j)).widen (by decide) (by decide)
  have g : Good b 1 3 (lit (m.q j)) := (literal (hs.q j)).widen (by decide) (by decide)
  unfold low high
  split
  · exact ⟨(literal (hs.l j)).widen (by decide) (by decide),
      (literal (hs.u j)).widen (by decide) (by decide)⟩
  exact ⟨(pick_good x (mulX_good (hs.l j)) (pick_good x h g).1).2,
    (pick_good x (mulX_good (hs.u j)) (pick_good x h g).2).1⟩

private theorem price_good (j : J ⊕ I) : Good b 1 5 (price m j) := by
  cases j with
  | inl j => exact line_good (hs.β j) (hs.γ j)
  | inr _ => exact zero.widen (by decide) (by decide)

variable [DecidableEq I]

private theorem mat_good (i : I) (j : J ⊕ I) : Good b 1 5 (mat m i j) := by
  cases j with
  | inl j => exact line_good (hs.A i j) (hs.B i j)
  | inr t =>
    simp only [mat,Sum.elim_inr]
    split
    · exact one.widen (by decide) (by decide)
    · exact zero.widen (by decide) (by decide)

variable [Fintype I] (σ : I ↪ J ⊕ I)

theorem den_good : Good b (Fintype.card I) (detSize (Fintype.card I) 5) (den m σ) :=
  (det_good (square m σ) (fun i a => mat_good hs i (σ a))).widen (by simp) le_rfl

variable [Fintype J]

omit [Fintype I] [DecidableEq I] in
theorem cap_good (i : I) : Good b 0 (Fintype.card J*8+9) (cap m i) := by
  have hl : Fits b (max |m.a| |m.b| : ℚ) := by
    push_cast
    exact hs.a.abs.max hs.bnd.abs
  have h₁ := (literal (show Fits b (|m.c i| : ℚ) by push_cast; exact (hs.c i).abs)).plus
    ((literal (show Fits b (|m.d i| : ℚ) by push_cast; exact (hs.d i).abs)).times (literal hl))
  have h₂ (j : J) :
      Good b 0 7 (((lit |m.A i j|).times (lit (max |m.l j| |m.u j|))).plus
       ((lit |m.B i j|).times (lit (max |m.p j| |m.q j|)))) := by
    apply Good.plus (s := 3) (t := 3) <;>
      apply Good.times (d := 0) (e := 0) (s := 1) (t := 1) <;> apply literal <;> push_cast
    · exact (hs.A i j).abs
    · exact (hs.l j).abs.max (hs.u j).abs
    · exact (hs.B i j).abs
    · exact (hs.p j).abs.max (hs.q j).abs
  exact ((h₁.plus (total_good _ h₂)).plus one).widen le_rfl (by omega)

omit [DecidableEq I] in
private theorem perturb_good (j : J ⊕ I) (t : ℕ) : Good b 1 7 (perturb m j t) := by
  unfold perturb
  apply Good.plus (s := 5) (t := 1)
  · split
    · exact price_good hs j
    · exact zero.widen (by decide) (by decide)
  split
  · exact one.widen (by decide) le_rfl
  · exact zero.widen (by decide) le_rfl

theorem reduced_good (j : J ⊕ I) (t : ℕ) :
    Good b (Fintype.card I+1) (signSize (Fintype.card I)) (reduced m σ j t) := by
  have h (a : I) := (cramer_good (square m σ) (fun i r => mat_good hs i (σ r))
    (fun i => mat_good hs i j) a).times (perturb_good hs (σ a) t)
  have g := (den_good hs σ).times (perturb_good hs j t)
  simp only [mul_one] at h
  refine (g.sub (total_good _ h)).widen le_rfl ?_
  simp only [signSize,add_assoc,show 7+(1+1) = 9 from rfl]
  omega

theorem first_good {p : Expr} (h : p ∈ first m σ) :
    Good b (degrees (Fintype.card I)) (exprSize (Fintype.card I) N) p := by
  have le : signSize (Fintype.card I) ≤ exprSize (Fintype.card I) N :=
    Nat.le_add_right _ _
  rw [first,List.mem_cons,List.mem_cons,List.mem_append] at h
  rcases h with rfl|rfl|ht|ht
  · exact variable_good.widen (by unfold degrees; omega) (by unfold signSize at le; omega)
  · exact (den_good hs σ).widen (by unfold degrees; omega) (by unfold signSize at le; omega)
  · obtain ⟨j,hj⟩ := mem_scan.mp ht
    exact (switches_good hs hj).widen (by unfold degrees; omega) (by unfold signSize at le; omega)
  obtain ⟨j,hj⟩ := mem_scan.mp ht
  obtain ⟨t,_,rfl⟩ := List.mem_map.mp hj
  exact (reduced_good hs σ j t).widen (by unfold degrees; omega) le

variable (hn : Fintype.card J + Fintype.card I ≤ N)
include hn

theorem chosen_good (x : ℝ) (j : J ⊕ I) : Good b 1 (boundSize N) (chosen m σ x j) := by
  have le : 3 ≤ boundSize N := by unfold boundSize; omega
  unfold chosen
  split
  · exact zero.widen (by decide) (by omega)
  cases j with
  | inl j =>
    split
    · exact (extremes_good hs x j).1.widen le_rfl le
    · exact (extremes_good hs x j).2.widen le_rfl le
  | inr i =>
    split
    · exact zero.widen (by decide) (by omega)
    · exact ((scale_good x).times (cap_good hs i)).widen le_rfl (by unfold boundSize; omega)

theorem remainder_good (x : ℝ) (i : I) : Good b 2 (rhsSize N) (remainder m σ x i) := by
  have g := (scale_good x).times (line_good (hs.c i) (hs.d i))
  have h := total_good _ (fun j => (mat_good hs i j).times (chosen_good hs σ hn x j))
  refine (g.sub h).widen le_rfl ?_
  rw [Fintype.card_sum]
  have le := Nat.mul_le_mul_right (boundSize N+7) hn
  simp only [rhsSize,show 5+boundSize N+1+1 = boundSize N+7 from by omega]
  omega

theorem sheet_good (x : ℝ) :
    let B := sheet m σ x
    let k := Fintype.card I
    Good b (k+1) (leafSize k N) B.Q ∧
    ∀ j, Good b (2*k+1) (leafSize k N) (B.Z j) := by
  have g := den_good hs σ
  refine ⟨((scale_good x).times g).widen (by omega) (by unfold leafSize; omega),fun j => ?_⟩
  change Good _ _ _ (numerator m σ x (.inl j))
  rw [numerator]
  by_cases hj : Sum.inl j ∈ Set.range σ
  · obtain ⟨a,ha⟩ := hj
    rw [← ha,σ.injective.extend_apply]
    have hmat (i a : I) : Good b 2 (rhsSize N) (square m σ i a) :=
      (mat_good hs i (σ a)).widen (by decide) (by unfold rhsSize; omega)
    exact (cramer_good _ hmat (remainder_good hs σ hn x) _).widen
      (by omega) (by unfold leafSize; omega)
  rw [Function.extend_apply' _ _ _ hj]
  exact ((chosen_good hs σ hn x (.inl j)).times g).widen (by omega) (by unfold leafSize; omega)

omit [DecidableEq I] in
theorem objective_good {B : Sheet J}
    (hq : Good b (Fintype.card I+1) (leafSize (Fintype.card I) N) B.Q)
    (hz : ∀ j, Good b (2*Fintype.card I+1) (leafSize (Fintype.card I) N) (B.Z j)) :
    let z := leafSize (Fintype.card I) N
    Good b (2*Fintype.card I+2) (z+N*(z+7)+6) (B.objective m) := by
  let z := leafSize (Fintype.card I) N
  have u := ((mulX_good hs.α).times hq).widen
    (show 1+(Fintype.card I+1) ≤ 2*Fintype.card I+2 by omega) le_rfl
  have v (j : J) : Good b (2*Fintype.card I+2) (z+6)
      ((line (m.β j) (m.γ j)).times (B.Z j)) :=
    ((line_good (hs.β j) (hs.γ j)).times (hz j)).widen (by omega) (by dsimp [z]; omega)
  refine (u.plus (total_good _ v)).widen le_rfl ?_
  rw [show z+6+1 = z+7 from by omega]
  have le := Nat.mul_le_mul_right (z+7) (show Fintype.card J ≤ N by omega)
  dsimp [z] at *
  omega

omit [DecidableEq I] in
theorem second_good {B : Sheet J}
    (hq : Good b (Fintype.card I+1) (leafSize (Fintype.card I) N) B.Q)
    (hz : ∀ j, Good b (2*Fintype.card I+1) (leafSize (Fintype.card I) N) (B.Z j))
    {p : Expr} (hp : p ∈ B.second m) :
    Good b (degrees (Fintype.card I)) (exprSize (Fintype.card I) N) p := by
  let k := Fintype.card I
  let z := leafSize k N
  have ge : 8*(z+N*(z+7)+10) ≤ exprSize k N := Nat.le_add_left _ _
  have denOK : Good b (degrees k) (exprSize k N) B.Q :=
    hq.widen (by unfold degrees; dsimp [k]; omega) (by dsimp [z,k] at *; omega)
  rw [Sheet.second,List.mem_cons,List.mem_cons,Sheet.tests,List.mem_append] at hp
  rcases hp with rfl|rfl|hl|hr
  · exact denOK
  · have obj := objective_good hs hn hq hz
    have u := obj.diff.times hq
    have v := obj.times hq.diff
    exact (u.sub v).widen (by unfold degrees;omega) (by dsimp [z,k] at *; omega)
  · obtain ⟨j,hj⟩ := mem_scan.mp hl
    have c {a : ℚ} (h : Fits b a) : Good b (2*k+2) (z+2) ((lit a).times B.Q) :=
      ((literal h).times hq).widen (by dsimp [k]; omega) (by dsimp [z,k]; omega)
    have y : Good b (2*k+2) (z+2) (B.Z j) :=
      (hz j).widen (by dsimp [k]; omega) (by dsimp [z,k]; omega)
    have t : Good b (2*k+2) (z+2) (indet.times (B.Z j)) :=
      (variable_good.times (hz j)).widen (by dsimp [k];omega) (by dsimp [z,k];omega)
    have good {a c : Expr} (ha : Good b (2*k+2) (z+2) a) (hc : Good b (2*k+2) (z+2) c) :
        Good b (degrees k) (exprSize k N) (B.nonneg a c) :=
      ((ha.sub hc).times hq).widen (by unfold degrees;dsimp [k];omega) (by dsimp [z,k] at *;omega)
    simp only [Sheet.leafTests,List.mem_cons,List.not_mem_nil,or_false] at hj
    rcases hj with rfl|rfl|rfl|rfl
    · exact good y (c (hs.l j))
    · exact good (c (hs.u j)) y
    · exact good t (c (hs.p j))
    · exact good (c (hs.q j)) t
  obtain ⟨i,hi⟩ := mem_scan.mp hr
  rw [List.mem_singleton] at hi
  subst p
  have u : Good b (2*k+2) (z+6) ((line (m.c i) (m.d i)).times B.Q) :=
    ((line_good (hs.c i) (hs.d i)).times hq).widen (by dsimp [k];omega) (by dsimp [z,k];omega)
  have v (j : J) : Good b (2*k+2) (z+6) ((line (m.A i j) (m.B i j)).times (B.Z j)) :=
    ((line_good (hs.A i j) (hs.B i j)).times (hz j)).widen
      (by dsimp [k];omega) (by dsimp [z,k];omega)
  refine ((u.sub (total_good _ v)).times hq).widen (by unfold degrees;dsimp [k];omega) ?_
  rw [show z+6+1 = z+7 from by omega]
  have le := Nat.mul_le_mul_right (z+7) (show Fintype.card J ≤ N by omega)
  dsimp [z,k] at *
  omega

omit [DecidableEq I] in
theorem outputs_good {B : Sheet J}
    (hq : Good b (Fintype.card I+1) (leafSize (Fintype.card I) N) B.Q)
    (hz : ∀ j, Good b (2*Fintype.card I+1) (leafSize (Fintype.card I) N) (B.Z j)) :
    let good := Good b (degrees (Fintype.card I)) (exprSize (Fintype.card I) N)
    good B.Q ∧ good (B.objective m) ∧ ∀ j, good (B.Z j) ∧ good (indet.times (B.Z j)) := by
  have h (p : Expr) {d s : ℕ} (g : Good b d s p) (ld : d ≤ degrees (Fintype.card I))
      (ls : s ≤ exprSize (Fintype.card I) N) := g.widen ld ls
  refine ⟨h _ hq ?_ ?_,h _ (objective_good hs hn hq hz) ?_ ?_,fun j =>
    ⟨h _ (hz j) ?_ ?_,h _ (variable_good.times (hz j)) ?_ ?_⟩⟩ <;>
    simp only [degrees,exprSize] <;> omega

omit hs hn [Fintype I] [Fintype J] [DecidableEq I] in
theorem flat_length {α β : Type*} {L : List α} {f : α → List β} {s : ℕ}
    (h : ∀ x ∈ L, (f x).length ≤ s) :
    (L.flatMap f).length ≤ L.length * s := by
  induction L with
  | nil => simp
  | cons a L ih =>
    rw [List.flatMap_cons,List.length_append,List.length_cons,Nat.succ_mul,add_comm]
    exact Nat.add_le_add (ih (fun x hx => h _ (List.mem_cons_of_mem _ hx))) (h _ List.mem_cons_self)

omit hs hn [Fintype I] [Fintype J] [DecidableEq I] in
theorem scan_length {α β : Type*} [Fintype α] {f : α → List β} {s : ℕ}
    (h : ∀ x, (f x).length ≤ s) : (scan f).length ≤ Fintype.card α * s := by
  simpa only [scan,Finset.length_toList,Finset.card_univ] using
    flat_length (L := Finset.univ.toList) (fun x _ => h x)

def testCount (N : ℕ) := 2 + 5*N + N*(N+1)

omit hs in
theorem first_length : (first m σ).length ≤ testCount N := by
  have h := scan_length (f := switches m) (s := 5) (fun _ => by simp [switches])
  have g := scan_length (f := fun j =>
    (List.range (Fintype.card (J ⊕ I)+1)).map (reduced m σ j))
    (s := N+1) (fun _ => by simp [Fintype.card_sum,hn])
  rw [Fintype.card_sum] at g
  have u := g.trans (Nat.mul_le_mul_right _ hn)
  unfold first testCount
  rw [List.length_cons,List.length_cons,List.length_append,Fintype.card_sum]
  omega

omit hs [DecidableEq I] in
theorem second_length (B : Sheet J) : (B.second m).length ≤ testCount N := by
  have h := scan_length (f := B.leafTests m) (s := 4) (fun _ => by simp [Sheet.leafTests])
  have g := scan_length (f := fun i => [B.rowTest m i]) (s := 1) (fun _ => by simp)
  unfold Sheet.second Sheet.tests testCount
  rw [List.length_cons,List.length_cons,List.length_append]
  omega

end Minlp.LinkingOracle.Work
