module

public import Minlp.ActivationWorkSearch

@[expose] public section

/-!
# Dimension-independent polynomial bounds for activation searches

The exponent must work simultaneously for every search, not just one
fixed input. Products and sums of charges can be bounded using one such
exponent. For the component problem the base is (N+2) times two to the
power d, where d denotes the supplied bound on component size.
-/

namespace Minlp.ActivationWork

def Poly {α : Type*} (base f : α → ℕ) := ∃ e : ℕ, ∀ x, f x ≤ (base x + 2)^e

namespace Poly
variable {α : Type*} {base f g : α → ℕ}

theorem const (n : ℕ) : Poly base (fun _ => n) :=
  ⟨n,fun _ => Nat.lt_two_pow_self.le.trans (Nat.pow_le_pow_left (Nat.le_add_left _ _) _)⟩

theorem self : Poly base base := ⟨1,fun _ => by rw [pow_one]; omega⟩

theorem mono (hg : Poly base g) (h : ∀ x, f x ≤ g x) : Poly base f := by
  obtain ⟨a,ha⟩ := hg
  exact ⟨a,fun x => (h x).trans (ha x)⟩

theorem add (hf : Poly base f) (hg : Poly base g) :
    Poly base (fun x => f x + g x) := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  refine ⟨a+b+1,fun x => ?_⟩
  have h : 0 < base x + 2 := by omega
  have e := Nat.add_le_add
    ((ha x).trans (Nat.pow_le_pow_right h (Nat.le_add_right a b)))
    ((hb x).trans (Nat.pow_le_pow_right h (Nat.le_add_left b a)))
  rw [pow_succ]
  rw [← mul_two] at e
  exact e.trans (Nat.mul_le_mul_left _ (Nat.le_add_left _ _))

theorem mul (hf : Poly base f) (hg : Poly base g) :
    Poly base (fun x => f x * g x) := by
  obtain ⟨a,ha⟩ := hf
  obtain ⟨b,hb⟩ := hg
  exact ⟨a+b,fun x => by rw [pow_add]; exact Nat.mul_le_mul (ha x) (hb x)⟩

theorem pow (hf : Poly base f) (j : ℕ) : Poly base (fun x => (f x)^j) := by
  obtain ⟨a,ha⟩ := hf
  exact ⟨a*j,fun x => by rw [pow_mul]; exact Nat.pow_le_pow_left (ha x) j⟩

theorem parameter {N d : α → ℕ} (hf : Poly (fun x => (N x+2)*2^d x) f) :
    ∃ a, ∀ x, f x ≤ (N x+2)^a * 2^(a*d x) := by
  obtain ⟨a,ha⟩ := hf
  refine ⟨2*a,fun x => (ha x).trans ?_⟩
  have h : 2 ≤ (N x+2)*2^d x :=
    (Nat.le_add_left _ _).trans (Nat.le_mul_of_pos_right _ (by positivity))
  rw [Nat.mul_comm (2*a) (d x),pow_mul _ (d x),← mul_pow,pow_mul]
  apply Nat.pow_le_pow_left
  nlinarith

end Poly

open ActivationCharts

/-- Dimensions and counts of the actual reduction, including rejected trials. -/
structure Stats where
  N : ℕ
  d : ℕ
  b : ℕ
  t : ℕ
  f : ℕ
  q : ℕ
  blocks : b ≤ N
  calls : t + q ≤ 768*(3*b+1)^6 * 2^(24*d)
  kept : f ≤ t+1

namespace Stats

def base (x : Stats) := (x.N+2)*2^x.d

def L (x : Stats) := rows x.b x.d

theorem input : Poly base N := Poly.self.mono fun x =>
  (Nat.le_add_right _ 2).trans (Nat.le_mul_of_pos_right _ (by positivity))

theorem components : Poly base b := input.mono fun x => x.blocks

theorem exp : Poly base (fun x => 2^x.d) :=
  Poly.self.mono fun _ => Nat.le_mul_of_pos_left _ (by positivity)

theorem width : Poly base d := exp.mono fun _ => Nat.lt_two_pow_self.le

theorem power (a : ℕ) : Poly base (fun x => (2^a)^x.d) := by
  apply (exp.pow a).mono
  intro x
  rw [← pow_mul,← pow_mul,Nat.mul_comm]

theorem charts : Poly base (fun x => 4^x.d) := power 2

theorem labels : Poly base L :=
  components.mul ((((Poly.const 2).mul width).mul charts).add (power 4))

theorem count : Poly base (fun x => x.t + x.q) := by
  have h := ((Poly.const 768).mul ((((Poly.const 3).mul components).add
    (Poly.const 1)).pow 6)).mul (exp.pow 24)
  exact h.mono fun x => by rw [← pow_mul,Nat.mul_comm x.d]; exact x.calls

theorem trials : Poly base t := count.mono fun _ => Nat.le_add_right _ _

theorem programs : Poly base q := count.mono fun _ => Nat.le_add_left _ _

theorem retained : Poly base f := (trials.add (Poly.const 1)).mono fun x => x.kept

end Stats

open Finset ActivationFaces

theorem Search.retained {I : Type*} [Fintype I] [DecidableEq I] {r : I → Row 5}
    {S : Finset I} {L : Finset (I → Ordering)} {v : List (Entry I)} {k : ℕ}
    (h : Search r k S L v) : L.card ≤ v.length+1 := by
  induction h with
  | start => simp
  | step =>
    rw [List.length_append,List.length_map,length_toList]
    exact (card_filter_le _ _).trans (by omega)

variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] {D : Model J} {m N : ℕ} {d : ℤ}

open scoped Classical in
noncomputable def Prepared.stats (w : Prepared D m N) (hp : Packed D d N) : Stats where
  N := N
  d := m
  b := Fintype.card C
  t := w.log.length
  f := w.cover.record.faces.card
  q := (D.jobs w.cover).card
  blocks := hp.comp
  calls := by rw [w.tests]; exact solve_count w.cover
  kept := w.run.retained

end Minlp.ActivationWork
