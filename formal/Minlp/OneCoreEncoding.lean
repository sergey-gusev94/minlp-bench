module

public import Minlp.OneCore
public import Minlp.ProvenBorderedZMatrixLifts
public import Minlp.Provenance
public import Mathlib.Data.Fintype.Sum
public import Mathlib.Data.Fintype.Prod

@[expose] public section

/-!
# Rational encoding of one-core queries and answers

All intersections are computed directly from the two sets. Clearing the
network capacities together preserves every minimum cut and its largest side.
-/

noncomputable section
namespace Minlp.OneCore

open Finset

variable {I : Type*} [Fintype I] [DecidableEq I]

namespace Model

open BorderedZ

/-- Each coefficient admits a fraction whose numerator and denominator
have absolute value at most two to the power L. -/
structure InputSize (m : Model I ℚ) (L : ℕ) : Prop where
  r : Small L m.r
  v : Small L m.v
  c : Small L m.c
  p : Small L m.p
  q : Small L m.q
  a : ∀ i, Small L (m.a i)
  d : ∀ i, Small L (m.d i)
  w : ∀ i, Small L (m.w i)
  pair : ∀ i j, Small L (m.pair i j)

namespace InputSize

def weightBits (n L : ℕ) := n*(L+1)
def termBits (L H : ℕ) := L+L+1+(H+L)+1
def costBits (n L H : ℕ) := n*(termBits L H+1) + n*(weightBits n L+1)+1

/-- The exponent for a cut parameter does not depend on the recursion depth. -/
def queryBits (n L : ℕ) :=
  max (L+L+1) (costBits n L 0 + costBits n L 0 + 1 + (weightBits n L + weightBits n L + 1))

def slopeBits (n L : ℕ) := L + (L + weightBits n L) + 1
def vertexBits (n L : ℕ) := slopeBits n L + (L+L+1)
def valueBits (n L : ℕ) :=
  L + vertexBits n L + slopeBits n L + 1 + vertexBits n L + (L + costBits n L L + 1) + 1

variable {m : Model I ℚ} {L H : ℕ} (h : m.InputSize L)

omit [Fintype I] in
private theorem mask {x : ℚ} (hx : Small L x) (S : Finset I) (i : I) :
    Small L (x * bit S i) := by
  by_cases hi : i ∈ S
  · simpa [bit, hi] using hx
  simpa [bit, hi] using Small.zero L

include h

private theorem weight (S : Finset I) :
    Small (weightBits (Fintype.card I) L) (m.weight S) :=
  Small.sum_all fun i => mask (h.w i) S i

private theorem cost {t : ℚ} (ht : Small H t) (S : Finset I) :
    Small (costBits (Fintype.card I) L H) (m.cost t S) := by
  unfold Model.cost extension costBits
  refine (Small.sum_all (L := termBits L H) fun i =>
    mask (((h.a i).add (h.d i)).sub (ht.mul (h.w i))) S i).add ?_
  refine Small.sum_all fun i => Small.sum_all fun j => ?_
  rcases le_total (bit S i : ℚ) (bit S j) with hij|hij
  · rw [min_eq_left hij]
    exact mask (h.pair i j) S i
  rw [min_eq_right hij]
  exact mask (h.pair i j) S j

/-- All initial and recursive queries, uniformly over the two endpoint sets. -/
theorem query_size :
    Small (queryBits (Fintype.card I) L) m.left ∧
    Small (queryBits (Fintype.card I) L) m.right ∧
    ∀ S T, Small (queryBits (Fintype.card I) L) (m.crossing S T) := by
  have hp := h.p.mono (show L ≤ queryBits (Fintype.card I) L by unfold queryBits; omega)
  have hpq := (h.p.add h.q).mono (le_max_left _ _ :
    L+L+1 ≤ queryBits (Fintype.card I) L)
  refine ⟨?_,?_,?_⟩
  · unfold left
    rcases min_choice m.p (m.p+m.q) with e|e <;> rw [e] <;> assumption
  · unfold right
    rcases max_choice m.p (m.p+m.q) with e|e <;> rw [e] <;> assumption
  intro S T
  have hf := (h.cost (Small.zero 0) T).sub (h.cost (Small.zero 0) S)
  exact (hf.div ((h.weight T).sub (h.weight S))).mono (le_max_right ..)

theorem scalar_size (S : Finset I) {x : ℚ}
    (hx : x = 0 ∨ x = 1 ∨ (0 < m.r ∧ x = (m.scalar S).vertex)) :
    Small (vertexBits (Fintype.card I) L) x ∧
    Small (valueBits (Fintype.card I) L) (m.objective x (bit S)) := by
  have hb : Small (slopeBits (Fintype.card I) L) (m.scalar S).b :=
    h.v.sub (h.q.mul (h.weight S))
  have hv : Small (vertexBits (Fintype.card I) L) x := by
    rcases hx with rfl|rfl|⟨_,rfl⟩
    · exact Small.zero _
    · exact Small.one _
    rw [Quadratic.vertex, two_mul]
    exact hb.neg.div (h.r.add h.r)
  rw [← m.scalar_eq]
  exact ⟨hv, (((h.r.mul hv).add hb).mul hv).add (h.c.add (h.cost h.p S))⟩

end InputSize
end Model

/-! ## The directed network -/

abbrev Vertex (I : Type*) := Bool ⊕ I
abbrev Arc (I : Type*) := (I ⊕ I) ⊕ ((I × I) ⊕ (I × I))

def source : Vertex I := Sum.inl true
def sink : Vertex I := Sum.inl false

/-- A pair arc and an order arc may have the same endpoints. -/
def network (I : Type*) : Provenance.Network (Arc I) (Vertex I) where
  src := Sum.elim (Sum.elim (fun _ => source) Sum.inr)
    (Sum.elim (fun ij => Sum.inr ij.1) (fun ij => Sum.inr ij.1))
  dst := Sum.elim (Sum.elim Sum.inr (fun _ => sink))
    (Sum.elim (fun ij => Sum.inr ij.2) (fun ij => Sum.inr ij.2))

def leaves (A : Finset (Vertex I)) := univ.filter fun i => Sum.inr i ∈ A

def sourceSet (S : Finset I) := insert source (S.image Sum.inr : Finset (Vertex I))

omit [Fintype I] in
theorem sourceSet_spec (S : Finset I) :
    source ∈ sourceSet S ∧ sink ∉ sourceSet S := by simp [sourceSet, source, sink]

theorem leaves_sourceSet (S : Finset I) : leaves (sourceSet S) = S := by
  ext i
  simp [sourceSet, source, leaves]

theorem sourceSet_leaves {A : Finset (Vertex I)} (hs : source ∈ A) (ht : sink ∉ A) :
    sourceSet (leaves A) = A := by
  ext v
  rcases v with (_|_)|i
  · simpa [sourceSet, source, sink] using ht
  · simpa [sourceSet, source] using hs
  · simp [sourceSet, source, leaves]

namespace Model
open BorderedZ

variable (m : Model I ℚ)

def capacity (t : ℚ) : Arc I → ℚ := by
  classical
  exact Sum.elim (Sum.elim (fun i => max (-m.unary t i) 0) (fun i => max (m.unary t i) 0))
    (Sum.elim (fun ij => -m.pair ij.1 ij.2)
      (fun ij => if m.prec ij.1 ij.2 then m.cut t ∅ + 1 else 0))

theorem capacity_nonneg (t : ℚ) (e : Arc I) : 0 ≤ m.capacity t e := by
  rcases e with (i|i)|(⟨i,j⟩|⟨i,j⟩)
  · exact le_max_right _ _
  · exact le_max_right _ _
  · exact neg_nonneg.mpr (m.hp i j)
  simp only [capacity, Sum.elim_inr]
  split
  · exact add_nonneg (m.cut_nonneg t ∅) zero_le_one
  exact le_rfl

/-- The generic directed cut is exactly the cut used in the oracle. -/
theorem capacity_cut (t : ℚ) {A : Finset (Vertex I)} (hs : source ∈ A) (ht : sink ∉ A) :
    ∑ e ∈ (network I).outgoing (A : Set (Vertex I)), m.capacity t e =
      m.orderedCut t (leaves A) := by
  classical
  simp only [Provenance.Network.outgoing, sum_filter, Fintype.sum_sum_type,
    Fintype.sum_prod_type, network, capacity, Sum.elim_inl, Sum.elim_inr, mem_coe,
    orderedCut, cut, sum_add_distrib]
  rw [← add_assoc]
  refine congrArg₂ (· + ·) (congrArg₂ (· + ·) ?_ ?_) ?_
  · rw [add_comm]
    congr 1 <;> refine sum_congr rfl fun i _ => ?_ <;>
      by_cases hi : Sum.inr i ∈ A <;> simp [bit, leaves, hs, ht, hi]
  · refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    by_cases hi : Sum.inr i ∈ A <;> by_cases hj : Sum.inr j ∈ A <;> simp [bit, leaves, hi, hj]
  · refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    by_cases hi : Sum.inr i ∈ A <;> by_cases hj : Sum.inr j ∈ A <;>
      simp [orderArc, leaves, hi, hj, cut, bit]

def factor (t : ℚ) := ∏ e, (m.capacity t e).den

def integerCapacity (t : ℚ) (e : Arc I) :=
  (∏ j ∈ univ.erase e, (m.capacity t j).den) * (m.capacity t e).num.natAbs

theorem factor_pos (t : ℚ) : 0 < m.factor t :=
  prod_pos fun e _ => (m.capacity t e).den_pos

theorem integerCapacity_eq (t : ℚ) (e : Arc I) :
    (m.integerCapacity t e : ℚ) = m.factor t * m.capacity t e := by
  have hn : 0 ≤ (m.capacity t e).num := Rat.num_nonneg.mpr (m.capacity_nonneg t e)
  rw [integerCapacity, factor, ← prod_erase_mul _ _ (mem_univ e), Nat.cast_mul, Nat.cast_mul,
    mul_assoc, mul_comm (_ : ℚ) (m.capacity t e), Rat.mul_den_eq_num]
  rw [← Int.cast_natCast (n := (m.capacity t e).num.natAbs), Int.natCast_natAbs,
    abs_of_nonneg hn]

theorem integer_cut (t : ℚ) {A : Finset (Vertex I)} (hs : source ∈ A) (ht : sink ∉ A) :
    ((∑ e ∈ (network I).outgoing (A : Set (Vertex I)), m.integerCapacity t e : ℕ) : ℚ) =
      m.factor t * m.orderedCut t (leaves A) := by
  rw [← m.capacity_cut t hs ht, mul_sum, Nat.cast_sum]
  exact sum_congr rfl fun e _ => m.integerCapacity_eq t e

end Model

namespace Model.InputSize
open BorderedZ

def arcs (n : ℕ) := (n+n) + (n*n+n*n)
def unaryBits (n L : ℕ) := termBits L (queryBits n L) + weightBits n L + 1
def arcBits (n L : ℕ) := max (unaryBits n L) (max L (n*(unaryBits n L+1)+1))
def capacityBits (n L : ℕ) := arcBits n L * arcs n + 1

variable {m : Model I ℚ} {L : ℕ} {t : ℚ} (h : m.InputSize L)

/-- Reduction to lowest terms can only shorten the two integers. -/
theorem reduced_size {x : ℚ} (hx : Small L x) :
    x.num.natAbs ≤ 2^L ∧ x.den ≤ 2^L := by
  obtain ⟨a,b,nb,ha,hb,rfl⟩ := hx
  have small {u : ℤ} (hu : |u| ≤ 2^L) : u.natAbs ≤ 2^L := by
    rw [← Int.ofNat_le, Int.natCast_natAbs]
    exact_mod_cast hu
  rw [Rat.intCast_div_eq_divInt]
  constructor
  · by_cases na : a = 0
    · simp [na]
    exact (Int.natAbs_le_of_dvd_ne_zero (Rat.num_dvd a nb) na).trans (small ha)
  · simpa using (Int.natAbs_le_of_dvd_ne_zero (Rat.den_dvd a b) nb).trans (small hb)

theorem arc_count (I : Type*) [Fintype I] : Fintype.card (Arc I) = arcs (Fintype.card I) := by
  simp [Arc, arcs]

private theorem max_zero {x : ℚ} (hx : Small L x) : Small L (max x 0) := by
  rcases max_choice x 0 with e|e
  · rwa [e]
  rw [e]
  exact Small.zero _

include h

theorem arc_size (ht : Small (queryBits (Fintype.card I) L) t) (e : Arc I) :
    Small (arcBits (Fintype.card I) L) (m.capacity t e) := by
  let n := Fintype.card I
  have hu (i : I) : Small (unaryBits n L) (m.unary t i) :=
    (((h.a i).add (h.d i)).sub (ht.mul (h.w i))).add (Small.sum_all (h.pair i))
  have hz : Small (n*(unaryBits n L + 1)) (m.cut t ∅) := by
    simpa [cut, bit] using Small.sum_all (fun i => max_zero (hu i).neg)
  rcases e with (i|i)|(⟨i,j⟩|⟨i,j⟩)
  · exact (max_zero (hu i).neg).mono (le_max_left ..)
  · exact (max_zero (hu i)).mono (le_max_left ..)
  · exact (h.pair i j).neg.mono ((le_max_left _ _).trans (le_max_right ..))
  simp only [capacity, Sum.elim_inr]
  split
  · exact (hz.add (Small.one 0)).mono ((le_max_right _ _).trans (le_max_right ..))
  exact Small.zero _

/-- A common width for all nonnegative integer capacities, including
precedence arcs. The factor is computed from the current query alone. -/
theorem integer_width (ht : Small (queryBits (Fintype.card I) L) t) :
    m.factor t < 2^capacityBits (Fintype.card I) L ∧
    ∀ e, m.integerCapacity t e < 2^capacityBits (Fintype.card I) L := by
  let n := Fintype.card I
  let b := arcBits n L
  have size (j : Arc I) := reduced_size (h.arc_size ht j)
  have hd (A : Finset (Arc I)) : (∏ e ∈ A, (m.capacity t e).den) ≤ ∏ _ ∈ A, 2^b :=
    prod_le_prod fun e _ => (size e).2
  have hu : (∏ _ : Arc I, 2^b : ℕ) < 2^capacityBits n L := by
    rw [prod_const, card_univ, ← pow_mul, arc_count, capacityBits]
    exact Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _)
  refine ⟨(hd univ).trans_lt hu, fun e => lt_of_le_of_lt ?_ hu⟩
  rw [← prod_erase_mul _ _ (mem_univ e)]
  exact Nat.mul_le_mul (hd _) (size e).1

end Model.InputSize

end Minlp.OneCore
