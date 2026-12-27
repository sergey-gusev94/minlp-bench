module

public import Minlp.PottsElimination
public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Recognizing and solving one-hot Potts objectives

The two distinguished labels are arbitrary and distinct. Group identifiers and
labels may be any finite types. The full reduction combines the gauge test,
elimination, traceback, and re-encoding as a feasible Boolean solution.
-/

noncomputable section
namespace Minlp.Potts
open Finset

variable {V L : Type*} [DecidableEq L]

def delta (a b : L) : ℝ := if a = b then 1 else 0

abbrev Matrix (L : Type*) := L → L → ℝ

def residual (z : L) (M : Matrix L) (a b : L) :=
  M a b - M a z - M z b + M z z

def weight (z o : L) (M : Matrix L) := residual z M o o / 2

def Recognized (z o : L) (M : Matrix L) : Prop :=
  ∀ a b, residual z M a b =
    weight z o M * (delta a b - delta a z - delta b z + 1)

def rowCost (z o : L) (M : Matrix L) (a : L) := M a z - weight z o M * delta a z

def colCost (z o : L) (M : Matrix L) (b : L) := M z b - weight z o M * delta b z

def shift (z o : L) (M : Matrix L) := weight z o M - M z z

theorem decompose {z o : L} {M : Matrix L} (h : Recognized z o M) (a b : L) :
    M a b = rowCost z o M a + colCost z o M b + shift z o M + weight z o M * delta a b := by
  unfold rowCost colCost shift
  have he := h a b
  unfold residual at he
  linarith

theorem weight_unique {z o : L} (hz : o ≠ z) {M : Matrix L} {A B : L → ℝ} {d w : ℝ}
    (h : ∀ a b, M a b = A a + B b + d + w * delta a b) :
    weight z o M = w := by
  simp [weight, residual, h, delta, hz, Ne.symm hz]
  ring

/-- The residual test detects exactly the matrices that admit the gauge. -/
theorem gauge {z o : L} (hz : o ≠ z) (M : Matrix L) :
    Recognized z o M ↔ ∃ (A B : L → ℝ) (d w : ℝ),
      ∀ a b, M a b = A a + B b + d + w * delta a b := by
  constructor
  · intro h
    exact ⟨_, _, _, _, decompose h⟩
  · rintro ⟨A, B, d, w, h⟩ a b
    have hz' : delta z b = delta b z := by simp [delta, eq_comm]
    rw [weight_unique hz h, residual, h, h, h, h, hz', show delta z z = 1 by simp [delta]]
    ring

theorem binary_matrix {z o : L} (hz : o ≠ z) (two : ∀ a, a = z ∨ a = o) (M : Matrix L) :
    Recognized z o M := by
  intro a b
  rcases two a with rfl | rfl <;> rcases two b with rfl | rfl <;>
    simp [weight, residual, delta, hz, Ne.symm hz]
  ring

def encode (y : V → L) (i : V) (a : L) := delta a (y i)

variable [Fintype L]

def OneHot (b : V → L → ℝ) : Prop :=
  (∀ i a, b i a = 0 ∨ b i a = 1) ∧ ∀ i, ∑ a, b i a = 1

theorem encoded (y : V → L) : OneHot (encode y) := by
  constructor
  · intro i a
    by_cases h : a = y i <;> simp [encode, delta, h]
  · intro i
    simp [encode, delta]

theorem one_hot_iff (b : V → L → ℝ) : OneHot b ↔ ∃ y, b = encode y := by
  constructor
  · rintro ⟨hb, hs⟩
    have select (i : V) : ∃ j, ∀ a, b i a = delta a j := by
      let t := univ.filter fun a => b i a = 1
      have he : (t.card : ℝ) = 1 := by
        rw [← hs i]
        calc
          _ = ∑ _a ∈ t, (1 : ℝ) := by simp
          _ = ∑ a, b i a := by
            unfold t
            rw [sum_filter]
            apply sum_congr rfl
            intro a _
            rcases hb i a with h | h <;> simp [h]
      obtain ⟨j, hj⟩ := Finset.card_eq_one.mp (show t.card = 1 by exact_mod_cast he)
      refine ⟨j, fun a => ?_⟩
      have ha : b i a = 1 ↔ a = j := by
        simpa [t] using show a ∈ t ↔ a ∈ ({j} : Finset L) by rw [hj]
      by_cases e : a = j
      · rw [ha.mpr e, delta, ite_eq_left e]
      · rw [(hb i a).resolve_right (mt ha.mp e), delta, ite_eq_right e]
    exact ⟨fun i => (select i).choose, funext fun i => funext (select i).choose_spec⟩
  · rintro ⟨y, rfl⟩
    exact encoded y

/-- Group the quadratic monomials by their two endpoints. A diagonal block
includes squares and products of distinct bits in the same group. -/
structure Model (V L : Type*) where
  c : ℝ
  linear : V → L → ℝ
  diagonal : V → Matrix L
  edges : Finset (V × V)
  pair : V × V → Matrix L

namespace Model
variable [Fintype V] (m : Model V L) (z o : L)

def polynomial (b : V → L → ℝ) : ℝ :=
  m.c + (∑ i, ((∑ a, m.linear i a * b i a) +
    (∑ a, ∑ t, m.diagonal i a t * b i a * b i t))) +
    ∑ e ∈ m.edges, ∑ a, ∑ t, m.pair e a t * b e.1 a * b e.2 t

theorem reduce (y : V → L) :
    m.polynomial (encode y) =
      m.c + (∑ i, (m.linear i (y i) + m.diagonal i (y i) (y i))) +
      ∑ e ∈ m.edges, m.pair e (y e.1) (y e.2) := by
  simp [polynomial, encode, delta, mul_ite]

def constant := m.c + ∑ e ∈ m.edges, shift z o (m.pair e)

variable [DecidableEq V]

def unary (i : V) (a : L) :=
  m.linear i a + m.diagonal i a a +
    (∑ e ∈ m.edges, if e.1 = i then rowCost z o (m.pair e) a else 0) +
    (∑ e ∈ m.edges, if e.2 = i then colCost z o (m.pair e) a else 0)

def interaction (e : V × V) (x : V → L) := weight z o (m.pair e) * delta (x e.1) (x e.2)

def energy (x : V → L) := m.constant z o +
  (∑ i, m.unary z o i (x i)) + (∑ e ∈ m.edges, m.interaction z o e x)

theorem collect (h : ∀ e ∈ m.edges, Recognized z o (m.pair e)) (x : V → L) :
    m.polynomial (encode x) = m.energy z o x := by
  rw [reduce, sum_congr (s₁ := m.edges) rfl (fun e he => decompose (h e he) (x e.1) (x e.2))]
  unfold energy constant interaction unary
  simp only [sum_add_distrib]
  rw [sum_comm (s := univ) (t := m.edges), sum_comm (s := univ) (t := m.edges)]
  simp only [sum_ite_eq, mem_univ, ite_true]
  ring

/-- Unrestricted unary costs permit the labelled variant. Constant unary
costs additionally permit quotienting by label permutations. -/
def Permitted (q : Bool) : Prop :=
  q = true → ∀ i a b, m.unary z o i a = m.unary z o i b

def single {q : Bool} (h : m.Permitted z o q) (i : V) : Factor q V L where
  scope := {i}
  cost := fun x => m.unary z o i (x i)
  stable := by
    intro x y he
    cases q
    · rw [he.labels rfl i (mem_singleton_self _)]
    · exact h rfl _ _ _

def edge (q : Bool) (e : V × V) : Factor q V L where
  scope := {e.1, e.2}
  cost := m.interaction z o e
  stable := by
    intro x y he
    have hh := he.same e.1 (by simp) e.2 (by simp)
    simp only [interaction, delta, hh]

/-- A pair whose weight vanishes has already been absorbed into the
unary and constant terms and does not increase any separator. -/
def active := m.edges.filter fun e => weight z o (m.pair e) ≠ 0

def factors {q : Bool} (h : m.Permitted z o q) : Factors q V L :=
  ⟨∅, fun _ => m.constant z o, fun _ => rfl⟩ ::
    (univ.toList.map (m.single z o h) ++ (m.active z o).toList.map (m.edge z o q))

omit [Fintype L] in
theorem factorization {q : Bool} (h : m.Permitted z o q) (x : V → L) :
    score (m.factors z o h) x = m.energy z o x := by
  simp only [score, factors, List.map_cons, List.sum_cons, List.map_append, List.sum_append,
    List.map_map, energy, add_assoc]
  rw [← List.sum_toFinset _ (nodup_toList univ), ← List.sum_toFinset _ (nodup_toList (m.active z o)),
    toList_toFinset, toList_toFinset]
  change m.constant z o + ((∑ i, m.unary z o i (x i)) +
      (∑ e ∈ m.active z o, m.interaction z o e x)) = _
  rw [show (∑ e ∈ m.active z o, m.interaction z o e x) =
      ∑ e ∈ m.edges, m.interaction z o e x from by
    apply sum_subset (filter_subset _ _)
    intro e he hn
    have hz : weight z o (m.pair e) = 0 := by simpa [active, he] using hn
    simp [interaction, hz]]

variable [Nonempty L]

/-- Complete reduction, solve and traceback in either mode. -/
theorem solve {q : Bool} (h : m.Permitted z o q)
    (ht : ∀ e ∈ m.edges, Recognized z o (m.pair e))
    (vs : List V) (order : ∀ i, i ∈ vs) (seed : V → L) :
    let F := m.factors z o h
    let b := encode (traceback vs F seed)
    OneHot b ∧ m.polynomial b = score (eliminate vs F) seed ∧
      ∀ b', OneHot b' → score (eliminate vs F) seed ≤ m.polynomial b' := by
  let F := m.factors z o h
  obtain ⟨he, hl⟩ := optimal vs F (fun i _ => List.mem_toFinset.mpr (order i)) seed
  have same (x : V → L) : m.polynomial (encode x) = score F x :=
    (m.collect z o ht x).trans (m.factorization z o h x).symm
  refine ⟨encoded _, (same _).trans he, ?_⟩
  intro b hb
  obtain ⟨x, rfl⟩ := (one_hot_iff b).mp hb
  exact (hl x).trans_eq (same x).symm

/-- The pattern and labelled runs agree even for different orders and seeds. -/
theorem quotient (h : m.Permitted z o true)
    (ht : ∀ e ∈ m.edges, Recognized z o (m.pair e))
    (vs ws : List V) (hv : ∀ i, i ∈ vs) (hw : ∀ i, i ∈ ws) (x y : V → L) :
    score (eliminate vs (m.factors z o h)) x =
      score (eliminate ws (m.factors z o (q := false) (by simp [Permitted]))) y := by
  obtain ⟨hx, ex, lx⟩ := m.solve z o h ht vs hv x
  obtain ⟨hy, ey, ly⟩ := m.solve z o (q := false) (by simp [Permitted]) ht ws hw y
  exact le_antisymm ((lx _ hy).trans_eq ey) ((ly _ hx).trans_eq ex)

end Model

/-- For the sole carrier row only the objective-facing endpoint is needed.
The opposite endpoint and the variable bounds must separately admit the lift. -/
theorem carrier_floor (a c P s t : ℝ) (ha : a ^ 2 = 1) (hc : c ^ 2 = 1)
    (side : (0 < c*a → s ≤ P + a*t) ∧ (c*a < 0 → P + a*t ≤ s)) :
    c*a*(s-P) ≤ c*t ∧
    let m := c*a*(s-P)
    c*(c*m) = m ∧ P + a*(c*m) = s := by
  have he : (c*a)^2 = 1 := by rw [mul_pow, hc, ha, one_mul]
  have hm : c*a*(a*t) = c*t := by
    rw [← mul_assoc, mul_assoc c a a, ← sq, ha, mul_one]
  constructor
  · rw [← hm]
    rcases lt_trichotomy (c*a) 0 with h | h | h
    · exact mul_le_mul_of_nonpos_left (by linarith [side.2 h]) h.le
    · rw [h] at he
      norm_num at he
    · exact mul_le_mul_of_nonneg_left (by linarith [side.1 h]) h.le
  · dsimp
    constructor
    · rw [← mul_assoc, ← sq, hc, one_mul]
    · rw [← mul_assoc a c, mul_comm a c, ← mul_assoc, ← sq, he, one_mul]
      ring

end Minlp.Potts
