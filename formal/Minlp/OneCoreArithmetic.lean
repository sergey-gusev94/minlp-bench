module

public import Minlp.OneCoreEncoding
public import Mathlib.Data.Nat.Size

@[expose] public section

/-!
# Bit charges for the one-core arithmetic

We evaluate each formula on rational values, recording its charge as we
go. A read or a rational operation on operands with at most b magnitude
bits per integer component is charged a cubic polynomial in b. This
allows ordinary long multiplication, division and Euclidean reduction.
Comparisons and array accesses can use the same conservative charge.
These costs concern the mathematical algorithm and its indexed arrays.
-/

noncomputable section
namespace Minlp.OneCore
open BorderedZ Finset

/-- Magnitude bits of the larger component of the reduced fraction. -/
def width (x : ℚ) := max x.num.natAbs.size x.den.size

def charge (b : ℕ) := 128 * (b+2)^3

theorem charge_mono : Monotone charge := by
  intro a b h
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.add_le_add_right h _) _)

theorem width_le {x : ℚ} {L : ℕ} (hx : Small L x) : width x ≤ L+1 := by
  have lt : (2:ℕ)^L < 2^(L+1) := Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _)
  obtain ⟨a,b⟩ := Model.InputSize.reduced_size hx
  exact max_le (Nat.size_le.mpr (a.trans_lt lt)) (Nat.size_le.mpr (b.trans_lt lt))

/-- Evaluation and bit charge. Each subtree is evaluated once per use. -/
structure Meter where
  value : ℚ
  bits : ℕ
  gates : ℕ

namespace Meter

def read (x : ℚ) : Meter := ⟨x, charge (width x), 1⟩

def binary (f : ℚ → ℚ → ℚ) (a b : Meter) : Meter :=
  ⟨f a.value b.value, a.bits + b.bits + charge (max (width a.value) (width b.value)), a.gates + b.gates + 1⟩

def add := binary (· + ·)
def sub := binary (· - ·)
def mul := binary (· * ·)
def div := binary (· / ·)
def smaller := binary min
def larger := binary max

def budget (L n : ℕ) := n * charge (n * (L+1) + 1)

structure Fits (a : Meter) (L n : ℕ) (x : ℚ) : Prop where
  eq : a.value = x
  size : Small (n*(L+1)) x
  work : a.bits ≤ budget L n
  count : a.gates ≤ n

variable {a b : Meter} {L n k : ℕ} {x y : ℚ}

theorem input (h : Small L x) : (read x).Fits L 1 x := by
  refine ⟨rfl, h.mono (by simp), ?_, le_rfl⟩
  simp only [read, budget, one_mul]
  exact charge_mono ((width_le h).trans (Nat.le_succ _))

namespace Fits

theorem more (ha : a.Fits L n x) (hk : n ≤ k) : a.Fits L k x := by
  have h := Nat.mul_le_mul_right (L+1) hk
  exact ⟨ha.eq, ha.size.mono h, ha.work.trans (Nat.mul_le_mul hk
    (charge_mono (Nat.add_le_add_right h 1))), ha.count.trans hk⟩

private theorem join (ha : a.Fits L n x) (hb : b.Fits L k y) (f : ℚ → ℚ → ℚ)
    (size : Small ((n+k+1)*(L+1)) (f x y)) :
    (binary f a b).Fits L (n+k+1) (f x y) := by
  refine ⟨congrArg₂ f ha.eq hb.eq, size, ?_, Nat.add_le_add_right (Nat.add_le_add ha.count hb.count) 1⟩
  have hn : n*(L+1)+1 ≤ (n+k+1)*(L+1)+1 :=
    Nat.add_le_add_right (Nat.mul_le_mul_right _ (by omega)) 1
  have hk : k*(L+1)+1 ≤ (n+k+1)*(L+1)+1 :=
    Nat.add_le_add_right (Nat.mul_le_mul_right _ (by omega)) 1
  simp only [binary, ha.eq, hb.eq]
  unfold budget
  rw [Nat.add_mul (n+k), Nat.add_mul n k, one_mul]
  exact Nat.add_le_add
    (Nat.add_le_add (ha.work.trans (Nat.mul_le_mul_left n (charge_mono hn)))
      (hb.work.trans (Nat.mul_le_mul_left k (charge_mono hk))))
    (charge_mono (max_le ((width_le ha.size).trans hn) ((width_le hb.size).trans hk)))

private theorem plus_bound (n k L : ℕ) :
    n*(L+1) + k*(L+1) + 1 ≤ (n+k+1)*(L+1) := by
  rw [Nat.add_mul, Nat.add_mul, one_mul]
  omega

theorem add (ha : a.Fits L n x) (hb : b.Fits L k y) : (a.add b).Fits L (n+k+1) (x+y) :=
  ha.join hb (· + ·) ((ha.size.add hb.size).mono (plus_bound ..))

theorem sub (ha : a.Fits L n x) (hb : b.Fits L k y) : (a.sub b).Fits L (n+k+1) (x-y) :=
  ha.join hb (· - ·) ((ha.size.sub hb.size).mono (plus_bound ..))

theorem mul (ha : a.Fits L n x) (hb : b.Fits L k y) : (a.mul b).Fits L (n+k+1) (x*y) :=
  ha.join hb (· * ·) ((ha.size.mul hb.size).mono ((Nat.le_succ _).trans (plus_bound ..)))

theorem div (ha : a.Fits L n x) (hb : b.Fits L k y) : (a.div b).Fits L (n+k+1) (x/y) :=
  ha.join hb (· / ·) ((ha.size.div hb.size).mono ((Nat.le_succ _).trans (plus_bound ..)))

theorem smaller (ha : a.Fits L n x) (hb : b.Fits L k y) :
    (a.smaller b).Fits L (n+k+1) (min x y) := by
  refine ha.join hb min ?_
  rcases min_choice x y with e|e <;> rw [e]
  · exact ha.size.mono (Nat.mul_le_mul_right _ (by omega))
  exact hb.size.mono (Nat.mul_le_mul_right _ (by omega))

theorem larger (ha : a.Fits L n x) (hb : b.Fits L k y) :
    (a.larger b).Fits L (n+k+1) (max x y) := by
  refine ha.join hb max ?_
  rcases max_choice x y with e|e <;> rw [e]
  · exact ha.size.mono (Nat.mul_le_mul_right _ (by omega))
  exact hb.size.mono (Nat.mul_le_mul_right _ (by omega))

end Fits

variable {I : Type*} [Fintype I]

def total (f : I → Meter) : Meter :=
  univ.toList.foldr (fun i a => (f i).add a) (read 0)

theorem total_fits {f : I → Meter} {g : I → ℚ} (h : ∀ i, (f i).Fits L n (g i)) :
    (total f).Fits L (Fintype.card I * (n+1)+1) (∑ i, g i) := by
  have aux (s : List I) :
      (s.foldr (fun i a => (f i).add a) (read 0)).Fits L (s.length * (n+1)+1) (s.map g).sum := by
    induction s with
    | nil => simpa using input (Small.zero L)
    | cons i s ih =>
      simp only [List.foldr_cons, List.length_cons, List.map_cons, List.sum_cons]
      exact ((h i).add ih).more (by rw [Nat.add_mul, one_mul]; omega)
  simpa [total] using aux univ.toList

end Meter

inductive Query (I : Type*) where
  | left
  | right
  | crossing (S T : Finset I)

variable {I : Type*} [Fintype I] [DecidableEq I]

namespace Model
open Meter

variable (m : Model I ℚ)

def measuredWeight (S : Finset I) : Meter :=
  total fun i => (read (m.w i)).mul (read (bit S i))

def measuredTerm (t : ℚ) (i : I) : Meter :=
  ((read (m.a i)).add (read (m.d i))).sub ((read t).mul (read (m.w i)))

def measuredCost (t : ℚ) (S : Finset I) : Meter :=
  (total fun i => (m.measuredTerm t i).mul (read (bit S i))).add
    (total fun i => total fun j => (read (m.pair i j)).mul
      ((read (bit S i)).smaller (read (bit S j))))

def parameter : Query I → ℚ
  | .left => m.left
  | .right => m.right
  | .crossing S T => m.crossing S T

def measuredParameter : Query I → Meter
  | .left => (read m.p).smaller ((read m.p).add (read m.q))
  | .right => (read m.p).larger ((read m.p).add (read m.q))
  | .crossing S T => ((m.measuredCost 0 T).sub (m.measuredCost 0 S)).div
      ((m.measuredWeight T).sub (m.measuredWeight S))

def measuredUnary (t : ℚ) (i : I) : Meter :=
  (m.measuredTerm t i).add (total fun j => read (m.pair i j))

def sourceCapacity (t : ℚ) (i : I) : Meter :=
  ((read 0).sub (m.measuredUnary t i)).larger (read 0)

/-- Recompute the empty-cut cost at every precedence arc. This also
bounds the implementation that computes it once and reuses it. -/
def measuredArc (t : ℚ) : Arc I → Meter := by
  classical
  exact Sum.elim (Sum.elim (m.sourceCapacity t)
    (fun i => (m.measuredUnary t i).larger (read 0)))
    (Sum.elim (fun ij => (read 0).sub (read (m.pair ij.1 ij.2)))
      (fun ij => if m.prec ij.1 ij.2 then (total (m.sourceCapacity t)).add (read 1) else read 0))

namespace InputSize
variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)

def weightOps (n : ℕ) := n*4+1

def costOps (n : ℕ) := n*10+1 + (n*(n*6+1+1)+1) + 1

def queryOps (n : ℕ) := costOps n+costOps n+1 + (weightOps n+weightOps n+1) + 1

def unaryOps (n : ℕ) := 7 + (n*2+1) + 1

def arcOps (n : ℕ) := (unaryOps n + 4) + (n*(unaryOps n+4+1)+1+1+1)

omit [Fintype I] in
private theorem bit_fits (S : Finset I) (i : I) : (read (bit S i)).Fits L 1 (bit S i) := by
  apply input
  by_cases hi : i ∈ S
  · simpa [bit,hi] using Small.one L
  simpa [bit,hi] using Small.zero L

include h

omit [Fintype I] [DecidableEq I] in
theorem raise {H : ℕ} (le : L ≤ H) : m.InputSize H where
  r := h.r.mono le
  v := h.v.mono le
  c := h.c.mono le
  p := h.p.mono le
  q := h.q.mono le
  a i := (h.a i).mono le
  d i := (h.d i).mono le
  w i := (h.w i).mono le
  pair i j := (h.pair i j).mono le

private theorem weight_fits (S : Finset I) :
    (m.measuredWeight S).Fits L (weightOps (Fintype.card I)) (m.weight S) :=
  total_fits fun i => (input (h.w i)).mul (bit_fits S i)

omit [Fintype I] [DecidableEq I] in
private theorem term_fits {t : ℚ} (ht : Small L t) (i : I) :
    (m.measuredTerm t i).Fits L 7 (m.a i + m.d i - t*m.w i) :=
  ((input (h.a i)).add (input (h.d i))).sub ((input ht).mul (input (h.w i)))

private theorem cost_fits {t : ℚ} (ht : Small L t) (S : Finset I) :
    (m.measuredCost t S).Fits L (costOps (Fintype.card I)) (m.cost t S) :=
  (total_fits fun i => (h.term_fits ht i).mul (bit_fits S i)).add
    (total_fits fun i => total_fits fun j => (input (h.pair i j)).mul
      ((bit_fits S i).smaller (bit_fits S j)))

theorem query_fits (q : Query I) :
    (m.measuredParameter q).Fits L (queryOps (Fintype.card I)) (m.parameter q) := by
  have hp := input h.p
  have he := hp.add (input h.q)
  cases q with
  | left => exact (hp.smaller he).more (by unfold queryOps costOps weightOps; omega)
  | right => exact (hp.larger he).more (by unfold queryOps costOps weightOps; omega)
  | crossing S T =>
    have hc := h.cost_fits (Small.zero L)
    exact ((hc T).sub (hc S)).div ((h.weight_fits T).sub (h.weight_fits S))

theorem parameter_size (q : Query I) :
    Small (queryBits (Fintype.card I) L) (m.parameter q) := by
  cases q with
  | left => exact h.query_size.1
  | right => exact h.query_size.2.1
  | crossing S T => exact h.query_size.2.2 S T

/-- At the point of use a query parameter is a stored rational input. -/
theorem arc_fits {t : ℚ} (ht : Small L t) (e : Arc I) :
    (m.measuredArc t e).Fits L (arcOps (Fintype.card I)) (m.capacity t e) := by
  let n := Fintype.card I
  have h0 := input (Small.zero L)
  have hu (i) : (m.measuredUnary t i).Fits L (unaryOps n) (m.unary t i) :=
    (h.term_fits ht i).add (total_fits fun j => input (h.pair i j))
  have hs (i) : (m.sourceCapacity t i).Fits L (unaryOps n+4) (max (-m.unary t i) 0) := by
    have hneg := (h0.sub (hu i)).larger h0
    rw [zero_sub] at hneg
    exact hneg.more (by omega)
  rcases e with (i|i)|(⟨i,j⟩|⟨i,j⟩)
  · exact (hs i).more (by unfold arcOps; dsimp only [n]; omega)
  · exact ((hu i).larger h0).more (by unfold arcOps; dsimp only [n]; omega)
  · have p := h0.sub (input (h.pair i j))
    rw [zero_sub] at p
    exact p.more (by unfold arcOps; omega)
  simp only [capacity, measuredArc, Sum.elim_inr]
  split
  · have hc : (total (m.sourceCapacity t)).Fits L (n*(unaryOps n+4+1)+1) (m.cut t ∅) := by
      simpa [cut, bit] using total_fits hs
    exact (hc.add (input (Small.one L))).more (by unfold arcOps; dsimp only [n]; omega)
  exact h0.more (by unfold arcOps; omega)

end InputSize
end Model

/-! ## Clearing all denominators -/

def multiply : List ℕ → ℕ × ℕ
  | [] => (1, 0)
  | x :: xs =>
    let p := multiply xs
    (x * p.1, p.2 + charge (max x.size p.1.size))

private theorem multiply_spec (b : ℕ) (xs : List ℕ) (small : ∀ a ∈ xs, a ≤ 2^b) :
    (multiply xs).1 = xs.prod ∧ (multiply xs).1 ≤ 2^(b*xs.length) ∧
    (multiply xs).2 ≤ xs.length * charge (b*xs.length + 1) := by
  induction xs with
  | nil => simp [multiply]
  | cons x xs ih =>
    obtain ⟨eq,hp,hc⟩ := ih fun a ha => small a (List.mem_cons_of_mem _ ha)
    have hx := small x (List.mem_cons_self ..)
    have h : b*xs.length ≤ b*(xs.length+1) := by rw [Nat.mul_add]; omega
    have hw : max x.size (multiply xs).1.size ≤ b*(xs.length+1)+1 := by
      have lt : (2:ℕ)^(b*(xs.length+1)) < 2^(b*(xs.length+1)+1) :=
        Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _)
      exact max_le (Nat.size_le.mpr ((hx.trans (Nat.pow_le_pow_right (by decide)
        (by rw [Nat.mul_add, Nat.mul_one]; omega))).trans_lt lt))
        (Nat.size_le.mpr ((hp.trans (Nat.pow_le_pow_right (by decide) h)).trans_lt lt))
    simp only [multiply, List.length_cons, List.prod_cons]
    refine ⟨by rw [eq],?_,?_⟩
    · rw [Nat.mul_add, Nat.mul_one, Nat.add_comm _ b, pow_add]
      exact Nat.mul_le_mul hx hp
    rw [Nat.add_mul xs.length, one_mul]
    exact Nat.add_le_add (hc.trans (Nat.mul_le_mul_left _ (charge_mono (Nat.add_le_add_right h 1))))
      (charge_mono hw)

namespace Model
open InputSize Meter

variable (m : Model I ℚ)

/-- Store the query parameter once, then store the resulting rational capacities. -/
def measuredCapacities (q : Query I) (e : Arc I) :=
  (m.measuredArc (m.measuredParameter q).value e).value

/-- The product for arc e contains its own numerator and all other denominators. -/
def multiplyArc (q : Query I) (e : Arc I) :=
  let c := m.measuredCapacities q
  multiply ((c e).num.natAbs :: ((univ.erase e).toList.map (fun j => (c j).den)))

def prepared (q : Query I) (e : Arc I) := (m.multiplyArc q e).1

def buildBits (q : Query I) :=
  (m.measuredParameter q).bits +
    ∑ e, ((m.measuredArc (m.measuredParameter q).value e).bits + (m.multiplyArc q e).2)

namespace InputSize

def buildBound (n L : ℕ) :=
  budget L (queryOps n) + arcs n *
    (budget (queryBits n L) (arcOps n) + arcs n * charge (capacityBits n L))

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

theorem capacities_eq (q : Query I) : m.measuredCapacities q = m.capacity (m.parameter q) := by
  have h' := h.raise (show L ≤ queryBits (Fintype.card I) L by unfold queryBits; omega)
  funext e
  rw [measuredCapacities, (h.query_fits q).eq]
  exact (h'.arc_fits (h.parameter_size q) e).eq

theorem product_work (q : Query I) (e : Arc I) :
    (m.multiplyArc q e).1 = m.integerCapacity (m.parameter q) e ∧
    (m.multiplyArc q e).2 ≤
      arcs (Fintype.card I) * charge (capacityBits (Fintype.card I) L) := by
  let n := Fintype.card I
  unfold multiplyArc
  rw [h.capacities_eq q]
  let t := m.parameter q
  let xs := (m.capacity t e).num.natAbs ::
    ((univ.erase e).toList.map (fun j => (m.capacity t j).den))
  have len : xs.length = arcs n := by
    have hcard := card_pos.mpr (show (univ : Finset (Arc I)).Nonempty from ⟨e, mem_univ _⟩)
    simp only [xs, List.length_cons, List.length_map, length_toList, card_erase_of_mem (mem_univ e),
      Nat.sub_add_cancel hcard]
    rw [card_univ, arc_count]
  have size (j : Arc I) := reduced_size (h.arc_size (h.parameter_size q) j)
  have small (a) (ha : a ∈ xs) : a ≤ 2^arcBits n L := by
    rcases List.mem_cons.mp ha with rfl|ha
    · exact (size e).1
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp ha
    exact (size j).2
  obtain ⟨eq,_,le⟩ := multiply_spec _ xs small
  rw [len] at le
  exact ⟨eq.trans (by simp [xs, integerCapacity, t, Nat.mul_comm]), le⟩

theorem prepared_eq (q : Query I) : m.prepared q = m.integerCapacity (m.parameter q) :=
  funext fun e => (h.product_work q e).1

theorem build_work (q : Query I) :
    m.buildBits q ≤ buildBound (Fintype.card I) L := by
  let n := Fintype.card I
  have h' := h.raise (show L ≤ queryBits n L by unfold queryBits; omega)
  rw [buildBits, (h.query_fits q).eq]
  refine Nat.add_le_add (h.query_fits q).work ?_
  have bound (e : Arc I) (_ : e ∈ univ) :=
    Nat.add_le_add (h'.arc_fits (h.parameter_size q) e).work (h.product_work q e).2
  simpa only [card_univ, arc_count, Nat.nsmul_eq_mul] using sum_le_card_nsmul _ _ _ bound

end InputSize

/-! ## Scalar comparisons -/

/-- The two endpoints and the possible interior stationary point. -/
abbrev Position := Option Bool

def location (S : Finset I) : Position → ℚ
  | some false => 0
  | some true => 1
  | none => (m.scalar S).vertex

def eligible (S : Finset I) (k : Position) :=
  m.location S k ∈ Set.Icc (0 : ℚ) 1 ∧ (k = none → 0 < m.r)

def measuredSlope (S : Finset I) :=
  (read m.v).sub ((read m.q).mul (m.measuredWeight S))

def measuredLocation (S : Finset I) : Position → Meter
  | some false => read 0
  | some true => read 1
  | none => ((read 0).sub (m.measuredSlope S)).div ((read m.r).add (read m.r))

def measuredValue (S : Finset I) (k : Position) :=
  let x := m.measuredLocation S k
  ((((read m.r).mul x).add (m.measuredSlope S)).mul x).add
    ((read m.c).add (m.measuredCost m.p S))

namespace InputSize

def slopeOps (n : ℕ) := 1 + (1 + weightOps n + 1) + 1
def vertexOps (n : ℕ) := 1 + slopeOps n + 1 + 3 + 1
def valueOps (n : ℕ) :=
  1 + vertexOps n + 1 + slopeOps n + 1 + vertexOps n + 1 + (1 + costOps n + 1) + 1

def guardBits (n L : ℕ) := valueOps n * (L+1) + 1

def scalarBound (n L : ℕ) :=
  3 * (budget L (vertexOps n) + budget L (valueOps n) + 4 * charge (guardBits n L))

end InputSize

/-- Four comparisons allow the curvature test, the two endpoint tests
and a comparison with the best eligible value seen so far. -/
def scalarBits (L : ℕ) (S : Finset I) :=
  ∑ k, ((m.measuredLocation S k).bits + (m.measuredValue S k).bits +
    4 * charge (guardBits (Fintype.card I) L))

namespace InputSize

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

private theorem slope_fits (S : Finset I) :
    (m.measuredSlope S).Fits L (slopeOps (Fintype.card I)) (m.scalar S).b :=
  (input h.v).sub ((input h.q).mul (h.weight_fits S))

theorem location_fits (S : Finset I) (k : Position) :
    (m.measuredLocation S k).Fits L (vertexOps (Fintype.card I)) (m.location S k) := by
  rcases k with _|(_|_)
  · have hh := ((input (Small.zero L)).sub (h.slope_fits S)).div ((input h.r).add (input h.r))
    rw [zero_sub, ← two_mul m.r] at hh
    exact hh
  · exact (input (Small.zero L)).more (by unfold vertexOps; omega)
  exact (input (Small.one L)).more (by unfold vertexOps; omega)

theorem value_fits (S : Finset I) (k : Position) :
    (m.measuredValue S k).Fits L (valueOps (Fintype.card I))
      (m.objective (m.location S k) (bit S)) := by
  have hx := h.location_fits S k
  rw [← m.scalar_eq]
  exact ((((input h.r).mul hx).add (h.slope_fits S)).mul hx).add
    ((input h.c).add (h.cost_fits h.p S))

theorem guard_widths (S : Finset I) (k : Position) :
    width m.r ≤ guardBits (Fintype.card I) L ∧
    width (m.location S k) ≤ guardBits (Fintype.card I) L ∧
    width (m.objective (m.location S k) (bit S)) ≤ guardBits (Fintype.card I) L := by
  have a : 1 ≤ valueOps (Fintype.card I) := by unfold valueOps; omega
  have b : vertexOps (Fintype.card I) ≤ valueOps (Fintype.card I) := by unfold valueOps; omega
  exact ⟨width_le ((input h.r).more a).size, width_le ((h.location_fits S k).more b).size,
    width_le (h.value_fits S k).size⟩

theorem scalar_work (S : Finset I) : m.scalarBits L S ≤ scalarBound (Fintype.card I) L := by
  have card : (univ : Finset Position).card = 3 := by simp [Position]
  unfold scalarBound
  rw [← card, ← Nat.nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ fun k _ => Nat.add_le_add
    (Nat.add_le_add (h.location_fits S k).work (h.value_fits S k).work) le_rfl

end InputSize
end Model

namespace Model
open InputSize

variable (m : Model I ℚ)

/-- Gates needing indexed accesses during capacity construction. The
product for an arc uses one factor per arc, starting at accumulator one. -/
def buildGates (q : Query I) :=
  (m.measuredParameter q).gates +
    ∑ e, ((m.measuredArc (m.measuredParameter q).value e).gates + Fintype.card (Arc I))

def scalarGates (S : Finset I) :=
  ∑ k, ((m.measuredLocation S k).gates + (m.measuredValue S k).gates + 4)

namespace InputSize

def buildSlots (n : ℕ) := queryOps n + arcs n * (arcOps n + arcs n)

def scalarSlots (n : ℕ) := 3 * (vertexOps n + valueOps n + 4)

variable {m : Model I ℚ} {L : ℕ} (h : m.InputSize L)
include h

theorem build_gates (q : Query I) : m.buildGates q ≤ buildSlots (Fintype.card I) := by
  have h' := h.raise (show L ≤ queryBits (Fintype.card I) L by unfold queryBits; omega)
  rw [buildGates, (h.query_fits q).eq]
  refine Nat.add_le_add (h.query_fits q).count ?_
  have bound (e : Arc I) (_ : e ∈ univ) :=
    Nat.add_le_add_right (h'.arc_fits (h.parameter_size q) e).count (Fintype.card (Arc I))
  simpa only [card_univ, arc_count, Nat.nsmul_eq_mul] using sum_le_card_nsmul _ _ _ bound

theorem scalar_gates (S : Finset I) : m.scalarGates S ≤ scalarSlots (Fintype.card I) := by
  have hc : (univ : Finset Position).card = 3 := by simp [Position]
  unfold scalarSlots scalarGates
  rw [← hc, ← Nat.nsmul_eq_mul]
  exact sum_le_card_nsmul _ _ _ fun k _ => Nat.add_le_add_right
    (Nat.add_le_add (h.location_fits S k).count (h.value_fits S k).count) 4

end InputSize
end Model

end Minlp.OneCore
