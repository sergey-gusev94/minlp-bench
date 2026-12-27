module

public import Minlp.ProvenResourceBand
public import Minlp.MergeWork

@[expose] public section

/-!
# Work of the resource-band algorithm

We count exact scalar arithmetic (including quotient, remainder and floor),
comparisons, and elementary index, list and table operations. A sum over
a range is a loop with one accumulator. The input is an integer resource
row, the coefficients of a quadratic objective and a proposed square
coefficient. The operation counts do not bound operand bit lengths.
-/

namespace Minlp.ResourceBand
open Finset

namespace Model

private def summary (s : Finset ℚ) : Option (ℚ × ℚ) :=
  if h : s.Nonempty then some (s.min' h, s.max' h) else none

def join : Option (ℚ × ℚ) → Option (ℚ × ℚ) → Option (ℚ × ℚ)
  | none, a | a, none => a
  | some (x,y), some (z,t) => some (min x z, max y t)

private theorem summary_union (s t : Finset ℚ) :
    summary (s ∪ t) = join (summary s) (summary t) := by
  rcases s.eq_empty_or_nonempty with rfl|hs
  · simp [summary,join]
  rcases t.eq_empty_or_nonempty with rfl|ht
  · simp [summary,join,hs]
  have h := hs.mono (subset_union_left (s₂ := t))
  simp [summary,h,hs,ht,join,min'_union hs ht,max'_union hs ht]

private theorem summary_pair (x y : ℚ) :
    summary {x,y} = some (min x y, max x y) := by
  simp [summary,min'_insert _ _ (singleton_nonempty y),max'_insert _ _ (singleton_nonempty y)]

/-- State after processing the groups below the current place. -/
structure Acc where
  scale : ℕ
  total : ℚ
  limits : Option (ℚ × ℚ)
  work : ℕ

variable (M : Model)

/-- No search over resource values. Each iteration updates the place
and prefix fee, reads the two extremal fees when present and combines
at most two bounds. Allow 40 operations for the quotient test, loop
and updates, 16 more for a hit, and 4 per fee in the group sum. -/
def visit (L H : ℕ) : ℕ → Acc
  | 0 => ⟨1,0,none,4⟩
  | k+1 =>
    let a := visit L H k
    let r := M.m k + 1
    let b := match endpoints (L/a.scale+1) (H/a.scale) r with
      | none => (none,0)
      | some (l,h) =>
        let x := M.f k (l-1) - a.total
        let y := M.f k (h-1) - a.total
        (some (min x y, max x y),16)
    ⟨a.scale*r, a.total + ∑ j ∈ range (M.m k), M.f k j,
      join a.limits b.1, a.work + 4*M.m k + 40 + b.2⟩

private theorem visit_spec (L H k : ℕ) :
    (M.visit L H k).scale = place M.m k ∧
    (M.visit L H k).total = ∑ i ∈ range k, ∑ j ∈ range (M.m i), M.f i j ∧
    (M.visit L H k).limits = summary ((range k).biUnion (M.groupExtrema L H)) := by
  induction k with
  | zero => simp [visit,place,summary]
  | succ k ih =>
    rw [visit,place_succ,sum_range_succ,range_add_one,biUnion_insert,union_comm,summary_union]
    dsimp only
    rw [ih.1,ih.2.1,ih.2.2,groupExtrema]
    cases he : endpoints (L / place M.m k + 1) (H / place M.m k) (M.m k + 1)
    · simp [summary]
    · simp [summary_pair,change]

theorem visit_time (L H k : ℕ) :
    (M.visit L H k).work ≤ 4 * (∑ i ∈ range k, M.m i) + 56*k + 4 := by
  induction k with
  | zero => simp [visit]
  | succ k ih =>
    rw [visit,sum_range_succ]
    dsimp only
    split <;> dsimp only <;> omega

def size := ∑ i ∈ range M.n, M.m i

/-- One extrema pass, followed by the two clipping formulas. -/
def pass (L H : ℕ) : (ℕ × ℕ) × ℕ :=
  let a := M.visit L H M.n
  match a.limits with
  | none => ((L,H),a.work+2)
  | some (x,y) =>
    ((leftEnd L H (2*M.coeff) M.coeff y, rightEnd L H (2*M.coeff) M.coeff x),a.work+32)

theorem pass_eq (L H : ℕ) (hm : ∀ k < M.n, 0 < M.m k) :
    (M.pass L H).1 = M.shrink L H := by
  rw [M.shrink_extrema L H hm,pass]
  dsimp only
  rw [(M.visit_spec L H _).2.2]
  unfold extrema summary
  split_ifs <;> rfl

theorem pass_time (L H : ℕ) : (M.pass L H).2 ≤ 4*M.size + 56*M.n + 36 := by
  have := M.visit_time L H M.n
  unfold pass size
  dsimp only
  split <;> dsimp only <;> omega

/-- Compute the capacity limit by one product of the radices, then
perform a second pass only for a window of four or more indices. -/
def narrow : (ℕ × ℕ) × ℕ :=
  let r := M.pass 0 M.Q
  let w := 5*M.n + 12 + r.2
  if r.1.2 ≤ r.1.1 + 2 then (r.1,w) else
  let t := M.pass r.1.1 r.1.2
  (t.1,w+t.2)

theorem narrow_eq (hm : ∀ k < M.n, 0 < M.m k) : M.narrow.1 = M.candidates := by
  unfold narrow candidates
  dsimp only
  rw [M.pass_eq _ _ hm]
  split
  · rfl
  · exact M.pass_eq _ _ hm

theorem narrow_time : M.narrow.2 ≤ 8*M.size + 117*M.n + 84 := by
  have := M.pass_time 0 M.Q
  have := M.pass_time (M.pass 0 M.Q).1.1 (M.pass 0 M.Q).1.2
  unfold narrow
  dsimp only
  split <;> dsimp only <;> omega

/-- Use the normalized weight as a direct place lookup. The charges are
for reading the group, extracting the count, accumulating its prefix and
producing its selected labels. -/
def countAt (q k : ℕ) := q / (M.v k / M.v₀) % (M.m k + 1)

theorem countAt_eq (q k : ℕ) (hk : k < M.n) : M.countAt q k = digit M.m q k := by
  rw [countAt,dense_weights M.m M.dense k hk,Nat.mul_div_cancel_left _ M.base_pos]
  rfl

def score (q : ℕ) : ℚ × ℕ :=
  let cost := ∑ i ∈ range M.n, ∑ j ∈ range (M.countAt q i), M.f i j
  (M.D + cost + M.coeff * q ^ 2, (∑ i ∈ range M.n, (16 + 6*M.countAt q i)) + 12)

theorem score_eq (q : ℕ) : (M.score q).1 = M.F q := by
  have eq : (∑ i ∈ range M.n, ∑ j ∈ range (M.countAt q i), M.f i j) =
      fees M.m M.f M.n q := by
    refine sum_congr rfl fun i hi => ?_
    rw [M.countAt_eq q i (mem_range.mp hi)]
  simp only [score,eq,F]

theorem score_time (q : ℕ) : (M.score q).2 ≤ 16*M.n + 6*M.size + 12 := by
  apply Nat.add_le_add_right
  have h : (∑ i ∈ range M.n, (16 + 6*M.countAt q i)) ≤
      ∑ i ∈ range M.n, (16 + 6*M.m i) := by
    refine sum_le_sum fun i hi => ?_
    rw [M.countAt_eq q i (mem_range.mp hi)]
    exact Nat.add_le_add_left (Nat.mul_le_mul_left _ (digit_bound _ _ _)) _
  simpa [sum_add_distrib, ← mul_sum,size,mul_comm] using h

/-- Compare adjacent candidates with the best index found so far.
Maintain its value so that every prefix is evaluated only once. -/
def best (L : ℕ) : ℕ → (ℕ × ℚ) × ℕ
  | 0 => let r := M.score L; ((L,r.1),r.2+3)
  | k+1 =>
    let a := best L k
    let j := L+k+1
    let b := M.score j
    (if b.1 < a.1.2 then (j,b.1) else a.1, a.2 + b.2 + 8)

theorem best_spec (L k : ℕ) :
    MinAt M.F L (L+k) (M.best L k).1.1 ∧
    (M.best L k).1.2 = M.F (M.best L k).1.1 := by
  induction k with
  | zero =>
    rw [best]
    dsimp only
    exact ⟨⟨le_rfl,le_rfl,fun t hl hh => by rw [show t = L by omega]⟩,M.score_eq L⟩
  | succ k ih =>
    obtain ⟨⟨lo,hi,least⟩,val⟩ := ih
    rw [best]
    dsimp only
    rw [M.score_eq,val]
    split
    · next lt =>
      refine ⟨⟨by omega,by omega,fun t hl hh => ?_⟩,rfl⟩
      rcases eq_or_ne t (L+k+1) with rfl|ne
      · exact le_rfl
      · exact lt.le.trans (least t hl (by omega))
    · next ge =>
      refine ⟨⟨lo,by omega,fun t hl hh => ?_⟩,val⟩
      rcases eq_or_ne t (L+k+1) with rfl|ne
      · exact le_of_not_gt ge
      · exact least t hl (by omega)

theorem best_time (L k : ℕ) :
    (M.best L k).2 ≤ (k+1)*(16*M.n + 6*M.size + 20) := by
  induction k with
  | zero =>
    have := M.score_time L
    simp only [best,zero_add,one_mul]
    omega
  | succ k ih =>
    have := M.score_time (L+k+1)
    rw [best, Nat.succ_mul]
    dsimp only
    omega

def solve : Option ℕ × ℕ :=
  let r := M.narrow
  if r.1.2 ≤ r.1.1 + 2 then
    let t := M.best r.1.1 (r.1.2-r.1.1)
    (some t.1.1, r.2 + t.2 + 5)
  else (none,r.2+4)

theorem solve_spec (hm : ∀ k < M.n, 0 < M.m k) :
    match M.solve.1 with
    | none => M.candidates.1 + 2 < M.candidates.2
    | some q => MinAt M.F M.candidates.1 M.candidates.2 q := by
  have ord := M.candidates_window.bounds.2.1
  unfold solve
  dsimp only
  rw [M.narrow_eq hm]
  split_ifs
  · simpa only [Nat.add_sub_of_le ord] using
      (M.best_spec M.candidates.1 (M.candidates.2-M.candidates.1)).1
  · exact lt_of_not_ge ‹_›

theorem solve_time : M.solve.2 ≤ 26*M.size + 165*M.n + 149 := by
  have := M.narrow_time
  unfold solve
  dsimp only
  split
  · next small =>
    have bound := (M.best_time M.narrow.1.1 (M.narrow.1.2-M.narrow.1.1)).trans
      (Nat.mul_le_mul_right _ (show M.narrow.1.2-M.narrow.1.1+1 ≤ 3 by omega))
    dsimp only
    omega
  · dsimp only
    omega

end Model
end Minlp.ResourceBand
